## Contexte

Depuis le 17/09, problèmes de connexion sur le catalogue Starburst `oracle_idmm42zp_metier_rec` vers l'Oracle EDS de Dijon (CNAM, serveur `152101ag14.csh-dijon.cnamts.fr:1598/idmm42zp`, Oracle 19c sur AIX). EDS impose le chiffrement **3DES168** (non négociable côté serveur), ce qui posait deux problèmes distincts.

## Problèmes identifiés et corrigés

### 1. Checksum invalide (cause de TNS-12650 côté serveur, log du 17/09)

`oracle.net.crypto_checksum_types_client=(3DES168)` est invalide — ce paramètre n'accepte que MD5/SHA1/SHA256/SHA384/SHA512, jamais un algo de chiffrement.

→ Corrigé en `oracle.net.crypto_checksum_client=ACCEPTED` (sans imposer de type).

### 2. Driver JDBC 23.26 rejette 3DES par défaut (cause de ORA-18903 côté client)

Depuis OJDBC 23c, les algos faibles (3DES112/168, DES56C/40C, RC4_256) sont retirés par défaut (`EncryptionService.removeWeakEncryptionDrivers`). Il faut réactiver via la propriété `allow_weak_crypto=true`, **sans préfixe `oracle.net.`**, en tête de query string (priorité URL > propriétés de connexion) — confirmé dans la javadoc `OracleConnection.CONNECTION_PROPERTY_THIN_NET_ALLOW_WEAK_CRYPTO`.

## Chaîne de connexion finale à tester

```
jdbc:oracle:thin:@152101ag14.csh-dijon.cnamts.fr:1598/idmm42zp?allow_weak_crypto=true&oracle.net.encryption_client=REQUIRED&oracle.net.encryption_types_client=(3DES168)&oracle.net.crypto_checksum_client=ACCEPTED&oracle.net.crypto_seed=<SEED_10_A_70_CHARS>
```

Format alternatif (TNS Long avec `Security=`) si EZConnect+ pose souci :

```
jdbc:oracle:thin:@(DESCRIPTION=(ADDRESS=(PROTOCOL=tcp)(HOST=152101ag14.csh-dijon.cnamts.fr)(PORT=1598))(CONNECT_DATA=(SERVICE_NAME=idmm42zp))(Security=(ALLOW_WEAK_CRYPTO=true)(ENCRYPTION_CLIENT=REQUIRED)(ENCRYPTION_TYPES_CLIENT=3DES168)(CRYPTO_CHECKSUM_CLIENT=ACCEPTED)))
```

## Catalogue Starburst correspondant

```yaml
oracle_idmm42zp_metier_rec: |
    connector.name=oracle
    connection-url=jdbc:oracle:thin:@152101ag14.csh-dijon.cnamts.fr:1598/idmm42zp?allow_weak_crypto=true&oracle.net.encryption_client=REQUIRED&oracle.net.encryption_types_client=(3DES168)&oracle.net.crypto_checksum_client=ACCEPTED&oracle.net.crypto_seed={{ requiredEnv "ORACLE_IDMM42ZP_CRYPTO_SEED" }}
    connection-user={{ requiredEnv "ORACLE_IDMM42ZP_USER" }}
    connection-password={{ requiredEnv "ORACLE_IDMM42ZP_SECRET_KEY" }}
    oracle.connection-pool.enabled=true
    oracle.synonyms.enabled=false
```

## Statut au moment de la coupure (23/09)

- Fix `allow_weak_crypto=true` (sans préfixe) pas encore testé en conditions réelles côté SEP — le connecteur passe par UCP/`PoolDataSourceImpl`, qui pourrait ne pas forwarder correctement certaines properties (risque identifié, non confirmé).
- Dernier log serveur analysé (TNS-12650, capture d'écran) daté du 17/09 — antérieur aux corrections, pas encore de preuve post-fix.

## Point de vigilance sécurité

3DES168 + `allow_weak_crypto=true` est un compromis de sécurité obsolète (retiré des standards NIST depuis fin 2023, vulnérable à Sweet32, ~112 bits de sécurité effective). Dans un contexte CNAM (données de santé, HDS/RGPD), à documenter comme **dette technique temporaire**, avec un plan de migration vers AES256 côté serveur EDS (patch Oracle MOS 2118136.2 mentionné côté CNAM).

## Prochaine étape — client Java de diagnostic (24/09)

Objectif : écrire un client Java autonome avec le driver `ojdbc11` pour tester la chaîne de connexion **indépendamment de SEP/UCP** — permet d'isoler si le problème vient du driver/serveur (reproductible en JDBC nu) ou spécifiquement du wrapper UCP de Starburst.

→ Implémenté dans `/Users/pascal.gasp/git/starburst-pov-cnam-coeur-data/` (repo de dev, déplacé du vault Obsidian le 24/09 puis renommé le même jour — les projets de code vivent sous `~/git`, pas dans ce workspace de notes) :
- `OracleWeakCryptoConnectionTest.java` — teste les deux formats (EZConnect+ et TNS Long), lit user/password/seed via variables d'environnement (jamais en dur), affiche un diagnostic clair (TNS-12650 vs ORA-18903) en cas d'échec.
- `README.md` — usage, lecture des résultats, rappel sécurité.
- **⚠️ À faire avant tout lancement** : renseigner dans `pom.xml` la version exacte du driver `ojdbc11` réellement embarquée dans le plugin Oracle du cluster SEP testé — sinon la comparaison driver-nu vs SEP/UCP n'est pas valide.
- **Point à vérifier** : le format TNS Long ci-dessus ne porte pas de `crypto_seed` (contrairement au format EZConnect+) — à confirmer si c'est intentionnel avant de tirer des conclusions d'un test dans ce mode.

## Mise à jour 24/09 — tests Clément Boulay (mails 15h56 et 16h48)

**Test 1 — remplacement direct du jar dans l'image Starburst (connecteur Oracle natif) : échec**
- Jar `ojdbc11.21.23.0.0.jar` ajouté directement dans l'image Starburst, redéploiement
- Erreur : classe non trouvée à l'exécution (log coordinator fourni en pièce jointe par Clément, non lu en détail ici)
- Même résultat en remplaçant en plus les jars associés (`ucp11.jar`, `orai18n.jar`, `oraclepki.jar`, `ojdbc11.jar`) — Clément conclut que Starburst appelle une classe absente de cette version du jar (probable incompatibilité entre le connecteur Oracle natif de Starburst et cette version de driver)

**Test 2 — contournement via connecteur `generic-jdbc` : connexion établie, mais accès aux tables non résolu**
- Catalogue recréé avec `connector.name=generic_jdbc`, `generic-jdbc.driver-class=oracle.jdbc.OracleDriver`, même `connection-url` (3DES168 + `allow_weak_crypto=true`) et jar `ojdbc11.21.23.0.0.jar`
- Connexion réussie, **940 schémas** listés
- ⚠️ Pas encore identifié quel(s) schéma(s) correspond(ent) aux droits accordés côté Oracle — aucune table trouvée pour l'instant parmi les 940 schémas

**Implication** : le contournement `generic-jdbc` déverrouille la connexion (donc confirme que le chiffrement 3DES168 + `allow_weak_crypto` fonctionne dans ce mode), mais ne remplace pas encore un connecteur Oracle natif fonctionnel — sujet ouvert distinct : localiser le bon schéma/table dans les droits Oracle du compte de service, indépendamment du sujet driver/chiffrement.

## REX final — résolution 25/09 : le "Franken-JAR"

**Diagnostic confirmé** : le connecteur Oracle natif de Starburst embarque par défaut un driver JDBC 23.x, qui a physiquement retiré le support du 3DES — rendant `allow_weak_crypto=true` inopérant avec ce driver. D'où ORA-18903/TNS-12650 en configuration native.

**Tentatives de contournement, dans l'ordre :**
1. **Downgrade du driver vers 21.23.0.0** (qui supporte encore le 3DES) → **échec** : crash de Starburst au démarrage (`NoClassDefFoundError: oracle.jdbc.diagnostics.SecurityLabel`). Le connecteur natif Starburst est compilé en dur contre la 23.x et exige cette classe de diagnostic interne, absente en 21.x.
2. **Connecteur `generic-jdbc`** (cf. tests Clément Boulay ci-dessus) → **échec partiel** : connexion établie avec le driver 21.x, mais introspection cassée par les erreurs de permissions sur les 940 schémas système Oracle (SYS, SYSTEM, etc.).

**Solution retenue — "Franken-JAR" :**
Un JAR séparé ("dummy jar") pour fournir la classe manquante au connecteur natif était impossible : les JARs Oracle sont protégés par un mécanisme de *Sealed Package*, qui lève une `SecurityException` si des classes du même package sont injectées depuis un fichier différent.

Procédure appliquée :
1. Décompression de `ojdbc11-21.23.0.0.jar`.
2. Suppression des signatures cryptographiques (`META-INF/*.SF`, `.RSA`) pour éviter l'invalidation du JAR.
3. Injection du bytecode de l'Enum `oracle.jdbc.diagnostics.SecurityLabel`, reconstruit à partir des sources du driver 23c.
4. Re-packaging en `ojdbc11-21.23.0.0-patched.jar`.

**Résultat** : déployé seul dans `/usr/lib/starburst/plugin/oracle/` du pod Starburst — le connecteur natif démarre sans erreur, conserve le filtrage intelligent des schémas natif de Starburst, et négocie 3DES168 avec succès grâce au moteur réseau de la version 21.x.

**Recommandation actée pour la production** (dans le REX original) : ce Franken-JAR est un workaround de POC — la vraie solution est le patch Oracle MOS 2118136.2 côté EDS Dijon (support AES256), qui permettrait de revenir à un driver 23.x officiel non modifié.

### ⚠️ Point de vigilance ajouté (pas dans le REX original, à traiter avant tout usage au-delà du POC)

Ce contournement modifie un binaire Oracle propriétaire signé (suppression de signature + injection de bytecode reconstruit par rétro-ingénierie d'un autre driver). Deux risques distincts à faire valider par les bonnes personnes chez CNAM/Starburst avant d'aller plus loin :
- **Licence/legal** : les accords de licence Oracle JDBC (OTN/BCL) interdisent en général la modification, la décompilation ou la rétro-ingénierie du driver. Un JAR patché de cette façon est probablement hors des termes de licence — sujet pour le juridique/procurement avant tout déploiement qui dépasse un test de POC interne.
- **Intégrité/sécurité** : la suppression des signatures retire la garantie d'intégrité du binaire déployé ; dans un contexte de données de santé (HDS/RGPD), un binaire modifié et non signé tournant en environnement CNAM est un point à documenter explicitement comme dette/risque temporaire, pas seulement le choix du chiffrement 3DES.

**Ne pas committer le binaire patché lui-même** (`ojdbc11-21.23.0.0-patched.jar`) dans un repo — que ce soit le repo `starburst-pov-cnam-coeur-data` ou un backup personnel : ça distribue une copie modifiée d'un binaire Oracle propriétaire. Documenter la procédure (ce qui est fait ici) suffit pour la traçabilité ; le JAR lui-même doit rester local à l'environnement de déploiement, jamais versionné.

## Nouvelle erreur observée (25/09) — ORA-02391, distincte du sujet chiffrement

Une fois le connecteur natif Oracle démarré (donc après résolution du blocage 3DES168/NoClassDefFoundError ci-dessus), une nouvelle erreur apparaît lors d'un accès aux métadonnées (`getTableHandle` → `getTables`, via le connecteur natif `com.starburstdata.trino.plugin.oracle.StarburstOracleClient`) :

```
o.trino.spi.TrinoException: Exception occurred while getting connection: oracle.ucp.UniversalConnectionPoolException:
  Cannot get Connection from Datasource: java.sql.SQLException: ORA-02391: limite de SESSIONS_PER_USER simultanées dépassées
```

**Lecture de la pile** : l'échec se produit dans le pool de connexions UCP (`PoolDataSourceImpl.getConnection`) de Starburst, au moment de l'authentification côté Oracle (`T4CConnection.logon`). `ORA-02391` est une limite de **profil utilisateur Oracle** (`SESSIONS_PER_USER`, définie côté serveur via `CREATE PROFILE ... LIMIT SESSIONS_PER_USER <n>` ou le profil par défaut) — pas une erreur de chiffrement ni de driver. C'est un sujet **distinct** du diagnostic 3DES168 ci-dessus, qui se manifeste seulement maintenant que la connexion elle-même fonctionne.

**Hypothèses à vérifier avant de conclure quoi que ce soit (non confirmées) :**
- Le compte de service Oracle utilisé par le catalogue a un profil avec une limite `SESSIONS_PER_USER` basse — à vérifier via `SELECT * FROM DBA_PROFILES WHERE profile = (SELECT profile FROM DBA_USERS WHERE username = '<compte>')`.
- Des sessions restées ouvertes (non fermées proprement) suite aux multiples tests précédents sur ce même compte (client Java isolé, test `generic-jdbc`, itérations du Franken-JAR) pourraient avoir accumulé des sessions actives/inactives non libérées — à vérifier via `SELECT sid, serial#, status, logon_time FROM V$SESSION WHERE username = '<compte>'` côté DBA Oracle CNAM.
- La taille du pool UCP configurée côté catalogue Starburst (`oracle.connection-pool.*`) pourrait dépasser la limite `SESSIONS_PER_USER` définie côté Oracle — à vérifier une fois la valeur du profil connue.

**Pas encore fait** : confirmer laquelle de ces causes est la bonne — nécessite un accès DBA côté Oracle CNAM (profil + sessions actives), pas résoluble uniquement côté Starburst.
