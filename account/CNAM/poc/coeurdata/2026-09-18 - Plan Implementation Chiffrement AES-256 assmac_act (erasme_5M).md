## Exigence

Nouvelle exigence CoeurDATA (cluster `pga`) :
- Créer un nouveau schéma **`iceberg.erasme_5M`** contenant une table `vact` physique de **plus de 5M de lignes**.
- La colonne **`vact.assmac_act`** doit être **chiffrée** (clé AES-256) dans le stockage Iceberg.
- La **même clé** sert au **déchiffrement côté BIAC via un UDF**, pour les profils autorisés.
- Complément (18/09) : les **autres tables Erasme/SNIIRAM** doivent être mises en **concordance référentielle** avec ce nouveau volume, pour pouvoir exécuter à grande échelle les requêtes POC réelles — notamment **Q1** (`da_pra_r` × `vact`, cf. `queries/POC-Trino-Rewritten.sql`), donnée telle quelle par Pascal :

```sql
SELECT
  act.caiexe_act,
  pra.sta_pfs_num,
  pra.pfs_pra_spe,
  COUNT(act.prsnat_act) AS nb_total_actes,
  COUNT(DISTINCT act.benidf_act) AS nb_benef_uniques,
  SUM(act.paimnt_act) AS mnt_total
FROM
  iceberg.coeurdata.da_pra_r AS pra
  JOIN iceberg.coeurdata.vact AS act ON pra.pfs_pfs_num = act.exenum_act
WHERE
  pra.exc_exc_nat NOT IN ('07', '09')
  AND pra.pfs_pra_spe IN ('01', '12')
  AND act.exndrd_act >= DATE '2017-01-01'
  AND act.exndrd_act < DATE '2017-02-01'
GROUP BY
  act.caiexe_act,
  pra.sta_pfs_num,
  pra.pfs_pra_spe;
```

## Rappel — classification actuelle de `assmac_act`

Dans `dataproduct/CNAM/CoeurDATA-BIAC-Demo/coeurdata_views.sql`, `assmac_act` est classé **ROUGE** (avec `asscle_act`) et actuellement **exclu** de la vue `iceberg.coeurdata.vact` — pas de masquage, pas d'accès, point.

Cette nouvelle exigence change de stratégie : au lieu d'exclure la colonne, on veut la **rendre disponible mais protégée par chiffrement au repos**, avec déchiffrement réservé aux profils autorisés via BIAC. C'est un vrai gain de posture par rapport à l'exclusion pure : même un accès direct aux fichiers Iceberg (hors Trino/BIAC — autre moteur de calcul, accès filesystem/S3 direct) ne révèle pas la valeur en clair, alors qu'un `assmac_act` simplement exclu de la vue mais présent en clair dans la table source reste lisible par ce chemin de contournement.

## Hypothèses — toutes tranchées par Pascal le 18/09

| # | Décision | Conséquence |
|---|---|---|
| H1 | `assmac_act` n'a **pas** besoin d'être joignable/filtrable en clair chiffré | AES-256-GCM avec IV **aléatoire** par valeur (le plus sûr) — pas de schéma déterministe |
| H2 | Chiffrement en **Python à l'ingestion**, pas via un UDF Trino au chargement | Pas besoin de coder de fonction de chiffrement côté plugin — seul `decrypt_assmac()` est nécessaire |
| H3 | Stockage de la clé via le **mécanisme de secrets existant** (`${ENV:...}` dans les `.properties`), pas de KMS | Pas de dépendance externe supplémentaire pour ce POC |
| H4 | **Nouveau rôle BIAC dédié** (`poc_profil_dechiffrement`) pour le déchiffrement | Pas de réutilisation de `poc_profil_libre`/`poc_profil_limite` — grant EXECUTE isolé |

## Architecture cible

### 1. Chiffrement — AES-256-GCM (bibliothèque standard JDK, pas de crypto maison)

- Algorithme : **AES-256-GCM** (authentifié — protège aussi l'intégrité, pas seulement la confidentialité), implémenté via `javax.crypto.Cipher` (JDK standard), jamais de code crypto réinventé.
- IV (nonce) **aléatoire de 12 octets par valeur** (recommandation NIST pour GCM), stocké concaténé au ciphertext.
- Format de stockage en colonne Iceberg : `VARCHAR`, contenu = `base64(IV(12) || ciphertext || tag(16))`.
- H1 confirmée : pas de besoin de jointure/filtre sur `assmac_act` chiffré → IV aléatoire retenu définitivement, pas de schéma déterministe à implémenter.

### 2. Gestion de la clé

- Génération : clé 256 bits générée une fois via `openssl rand -base64 32` (ou `SecureRandom` côté Java) — **jamais dérivée d'un mot de passe faible**.
- Distribution :
  - Ingestion (script Python de chargement) : clé injectée via variable d'environnement (`ERASME_ASSMAC_KEY`), jamais commitée en clair dans un script.
  - Plugin Trino (UDF de déchiffrement) : même clé injectée via `passeport.assmac-encryption-key=${ENV:ERASME_ASSMAC_KEY}` dans `passeport-access-control.properties` — même mécanisme de secret déjà utilisé pour `passeport.jdbc-password`.
- **Jamais** la clé en dur dans le code source, un commit, ou un fichier de config versionné en clair.
- Rotation : hors scope pour ce POC (documenté comme limite connue) — une vraie rotation nécessiterait un versionnement de clé (`key_id` stocké à côté du ciphertext) pour permettre le déchiffrement multi-génération pendant la transition.

### 3. UDF de déchiffrement (plugin `starburst-cnam-passeport`)

Nouvelle fonction dans `PasseportFunctions.java`, même convention que `passeport_perimetre()` :

```java
@ScalarFunction("decrypt_assmac")
@Description("Decrypts an AES-256-GCM encrypted assmac_act value for authorized callers")
@SqlNullable
@SqlType(StandardTypes.VARCHAR)
public static Slice decryptAssmac(@SqlType(StandardTypes.VARCHAR) Slice ciphertextSlice) {
    try {
        return Slices.utf8Slice(AssmacCipher.decrypt(ciphertextSlice.toStringUtf8()));
    } catch (Exception e) {
        // fail-closed : ne jamais faire remonter une exception qui bloquerait la requête
        // ni renvoyer un fragment de texte partiellement déchiffré
        return null;
    }
}
```

- Classe `AssmacCipher` (nouvelle, package `io.starburst.cnam.passeport`) : encapsule `Cipher.getInstance("AES/GCM/NoPadding")`, lit la clé une fois au chargement du plugin (configurée via `PasseportSystemAccessControlFactory` ou une factory dédiée, cohérent avec le pattern JDBC déjà en place).
- **Fail-closed strict** : toute erreur de déchiffrement (mauvaise clé, ciphertext corrompu, tag d'authentification invalide) renvoie `NULL`, jamais une exception qui expose des détails, jamais un déchiffrement partiel.

### 4. Exposition — BIAC column mask (cohérent avec le pattern `benidf_act`)

Comme pour le masquage SHA-256 déjà en place sur `benidf_act`, exposer `assmac_act` via un **column mask BIAC** plutôt qu'un appel explicite dans chaque requête :

- Rôle autorisé (`poc_profil_dechiffrement`, H4 confirmée) : column mask = `decrypt_assmac(assmac_act)`.
- Rôles non autorisés : soit pas de mask (ils voient le ciphertext base64 — inexploitable sans clé, mais visible), soit un mask `'MASQUÉ'`/`NULL` explicite si on préfère qu'ils ne voient même pas le ciphertext brut. **Point à trancher avec Pascal** — recommandation : masquer aussi le ciphertext par défaut (`NULL`), pour éviter d'exposer un blob qui pourrait révéler la longueur/pattern des valeurs.

### 5. Grants BIAC — attention à la non-inhéritance EXECUTE (bug déjà documenté cette session)

Rappel du bug confirmé début septembre : **les grants EXECUTE sur une fonction ne s'héritent PAS via le nesting de rôles** (contrairement à SELECT sur une table). Donc :
- Accorder `EXECUTE` sur `system.builtin.decrypt_assmac` **directement** à chaque rôle qui doit déchiffrer — pas seulement au rôle composite parent.
- Scope précis : `{"category":"FUNCTIONS","catalog":"system","schema":"builtin","function":"decrypt_assmac"}` — jamais `allEntities:true` (fuite de visibilité catalogue, cf. bug déjà rencontré).

### 6. Pipeline de chargement des 5M lignes (H2 confirmée)

1. Génération/extraction des 5M lignes source (`assmac_act` en clair côté source).
2. Chiffrement en Python (librairie `cryptography`, `AESGCM` — équivalent vetted côté Python à `javax.crypto` côté Java, **même algorithme, même format IV||ciphertext||tag**, pour que le déchiffrement Java fonctionne sur les valeurs chiffrées en Python).
3. Écriture dans `iceberg.erasme_5M.vact` (via Trino INSERT batché ou écriture directe de fichiers Iceberg selon volumétrie — à trancher selon l'outillage de chargement déjà utilisé pour ce POC).
4. Vérification : déchiffrer un échantillon via `decrypt_assmac()` en tant que rôle autorisé, confirmer que la valeur correspond à la source.

### 7. Performance et partitionnement Iceberg

- Le déchiffrement AES-GCM est rapide (~microsecondes/valeur) — pas d'impact significatif attendu même sur des scans larges à 5M lignes, tant que le déchiffrement ne s'applique qu'aux lignes réellement retournées (pas à chaque ligne scannée avant filtrage).
- Contrairement à l'architecture erasme1-4 (Postgres, JDBC, dynamic filtering `DynamicFilteringJdbcSplitSource` documenté le 14/09), `erasme_5M` est nativement **Iceberg** : le pruning se fait via les métadonnées de partition/fichier (min/max stats), pas via dynamic filtering JDBC. Partitionner `vact` par `caiexe_act` (cohérent avec la cible du row filter existant) pour permettre l'élimination de fichiers entiers à la lecture.
- Le chiffrement de `assmac_act` est orthogonal au row filter sur `caiexe_act` — aucune interaction attendue entre les deux mécanismes.

## Concordance référentielle multi-tables (pour tester à volume les requêtes POC réelles)

`vact` ne suffit pas seul : la requête **Q1** jointe `da_pra_r` (côté SNIIRAM, `postgres.sniiram_evreux.da_pra_r` aujourd'hui) avec `vact` sur `pra.pfs_pfs_num = act.exenum_act`. Sans données concordantes des deux côtés, un `vact` à 5M lignes isolé donnerait un test de jointure trompeur (soit 0 résultat si les clés ne matchent pas, soit un volume non représentatif).

Pour rappel, **4 requêtes POC réelles** existent (`queries/POC-Trino-Rewritten.sql`), chacune joignant une table SNIIRAM (Évreux) avec une table Erasme (Dijon) :

| Requête | Table SNIIRAM | Table Erasme | Clé de jointure |
|---|---|---|---|
| Q1 (fournie ci-dessus) | `da_pra_r` | `vact` | `pfs_pfs_num = exenum_act` |
| Q2 | `rf_pfs_r` | `vprn_bdo` | `(pfs_rpp_num‖pfs_rpp_cle) = rpsnum_prn` et `(pfs_pfs_num‖pfs_pfs_cle) = prenum_prn` |
| Q3 | `rf_pfs_r` | `vpra` | `(pfs_adl_num‖pfs_adl_cle) = cabadl_pra` et `pfs_pfs_num = pranum_pra` |
| Q4 | `rf_psc_r` | `vpij` | `pst_pps_num = norpps_pij` |

**H5 tranchée par Pascal (18/09) : périmètre = Q1 uniquement** (`da_pra_r` + `vact`). Q2-Q4 restent hors périmètre pour ce cycle — pas de scaling de `vprn_bdo`/`vpra`/`vpij`/`rf_pfs_r`/`rf_psc_r` pour l'instant.

### Principe — générer les clés de jointure en concordance, pas indépendamment

Le piège classique d'un dataset synthétique à grand volume : générer `vact` et `da_pra_r` séparément avec des identifiants aléatoires indépendants donne un taux de correspondance de jointure quasi nul. Il faut inverser l'ordre de génération :

1. Générer d'abord le **domaine des praticiens** (`pfs_pfs_num` / `sta_pfs_num` / `pfs_pra_spe` / `exc_exc_nat`) dans `da_pra_r`, avec une cardinalité réaliste — **H6 tranchée (18/09) : ~500-2000 actes/praticien/an**, donnant environ **2 500 à 10 000 praticiens distincts** pour 5M actes. Chiffre **purement synthétique/fictif**, aucune source CNAM réelle — à ne jamais présenter comme une statistique métier.
2. Générer les 5M lignes de `vact` en tirant `exenum_act` **dans le domaine des `pfs_pfs_num` déjà généré** (distribution non uniforme si on veut simuler des praticiens plus/moins actifs), plutôt que des valeurs aléatoires indépendantes.
3. Même logique pour `exndrd_act` (date) : générer une distribution de dates couvrant janvier 2017 (et au-delà pour tester le filtre de plage), pas uniquement des valeurs hors de la fenêtre testée.
4. `caiexe_act`, `pra.sta_pfs_num`, `pra.pfs_pra_spe` (colonnes du `GROUP BY`) : cardinalité faible et connue (9 codes caisse existants, quelques codes spécialité) — les générer avec une distribution réaliste, pas uniforme non plus, pour que le `GROUP BY` produise un nombre de groupes représentatif d'un vrai jeu de données.

### Placement — Iceberg pour les deux côtés de la jointure

`da_pra_r` est aujourd'hui `postgres.sniiram_evreux.da_pra_r` (JDBC/Postgres), alors que le nouveau `vact` est nativement Iceberg. Une jointure Postgres↔Iceberg à 5M lignes fonctionne mais ne bénéficie pas du pruning par métadonnées Iceberg des deux côtés, et le côté Postgres peut devenir le goulot d'étranglement à ce volume.

**H7 tranchée par Pascal (18/09) : `da_pra_r` migre vers Iceberg** (même schéma `erasme_5M` ou un schéma miroir dédié — à préciser en étape 3 de l'implémentation) plutôt que de rester sur `postgres.sniiram_evreux`. Partitionnement cohérent (ex: par une colonne de date/année si disponible), plans d'exécution représentatifs de la prod sur du vrai Iceberg des deux côtés.

Toutes les hypothèses (H1-H7) sont désormais tranchées — voir tableau en tête de note et décisions H5/H7 ci-dessus. Le plan ci-dessous peut être exécuté directement.

## Plan d'implémentation — étapes

1. Générer la clé AES-256, la déposer en variable d'environnement sur le coordinateur `pga` (jamais en clair dans un fichier versionné).
2. Créer le schéma `iceberg.erasme_5M` + DDL de `vact` (partitionnée par `caiexe_act`) et de `da_pra_r` en Iceberg (H7 : migration confirmée — même schéma ou schéma miroir, à préciser).
3. Générer d'abord le domaine `da_pra_r` (praticiens/spécialités/codes caisse, cardinalité réaliste — H6), **puis** générer les 5M lignes `vact` en tirant `exenum_act` dans ce domaine (concordance référentielle, cf. section dédiée) — chiffrement de `assmac_act` en Python (`cryptography.AESGCM`) au même moment.
4. Charger les deux tables dans Iceberg ; vérifier le taux de correspondance de jointure (`exenum_act` vs `pfs_pfs_num`) sur un échantillon avant de considérer le chargement complet.
5. Ajouter `AssmacCipher` + fonction `decrypt_assmac()` dans `PasseportFunctions.java` (plugin `starburst-cnam-passeport`), lire la clé via la config du plugin.
6. Ajouter la lecture de `passeport.assmac-encryption-key` dans la factory du plugin.
7. Build + tests unitaires du plugin (chiffrer en Python un échantillon connu, vérifier le déchiffrement Java produit la valeur attendue — test d'interopérabilité Python↔Java critique, à ne pas sauter).
8. Déployer le plugin mis à jour sur `pga`.
9. Créer le rôle BIAC `poc_profil_dechiffrement` (H4), grant EXECUTE précis sur `decrypt_assmac`.
10. Configurer le column mask BIAC sur `iceberg.erasme_5M.vact.assmac_act` (et sur la vue fédérée si `erasme_5M` doit rejoindre `iceberg.coeurdata.vact`).
11. Exécuter la requête Q1 fournie par Pascal à volume, avec un compte réel (pas `sysadmin` — leçon du 15/09 : `sysadmin` bypasse les filtres/masks et masque les bugs), `EXPLAIN ANALYZE` à l'appui pour vérifier le pruning Iceberg.
12. Documenter la limite de rotation de clé (pas de versionnement de clé dans ce POC).

*(Q2-Q4 restent explicitement hors périmètre pour ce cycle — H5 tranchée le 18/09. À reprendre plus tard si besoin, même principe de concordance à appliquer à `vprn_bdo`/`vpra`/`vpij`/`rf_pfs_r`/`rf_psc_r`.)*

## Risques résiduels à documenter

- **Rotation de clé non gérée** — changer la clé rendrait les données déjà chiffrées illisibles sans ré-encodage complet de la table.
- **Interopérabilité Python/Java** — tout écart de format (ordre IV/ciphertext/tag, encodage base64, longueur d'IV) casse silencieusement le déchiffrement ; à couvrir par un test d'interopérabilité explicite (étape 7).
- **Fail-closed du déchiffrement** — s'assurer que `decrypt_assmac()` ne lève jamais d'exception visible côté client (fuite d'information sur la nature de l'erreur) ni ne renvoie de texte partiel.
- **Ciphertext visible aux non-autorisés** (si on choisit de ne pas le masquer complètement) — même inexploitable sans clé, ça reste un choix à documenter explicitement avec la MOA vu que `assmac_act` est classé ROUGE.
