## Objectif

Faire aboutir, en parallèle de l'approche applicative déjà en cours (chiffrement Python + UDF `decrypt_assmac()`, cf. [[2026-09-18 - Plan Implementation Chiffrement AES-256 assmac_act (erasme_5M).md]]), une **deuxième voie technique** : chiffrement natif **Parquet Modular Encryption (PME)**, testée sur le catalogue Starburst dédié **`hive_encrypted`** (cluster `pga`), déjà préconfiguré par Pascal.

Périmètre strictement limité à la requête réelle du POC **Q1** (`da_pra_r` × `vact`, cf. `queries/POC-Trino-Rewritten.sql`) — Q2-Q4 hors scope, comme pour l'approche UDF (H5 du plan du 18/09).

Dataset cible : **> 5 millions de lignes** sur `vact`, avec la seule colonne `assmac_act` protégée par chiffrement au niveau fichier Parquet (pas applicatif).

## Contexte et contrainte bloquante confirmée

Starburst Enterprise Platform (SEP) **ne sait pas écrire de fichiers Parquet chiffrés** (PME) — seulement les lire, si le catalogue est configuré avec le bon key retriever. La création de la table se fait donc obligatoirement **en deux temps** :
1. **Spark** écrit les fichiers Parquet chiffrés sur S3.
2. **SEP** déclare une **table Hive externe** par-dessus ces fichiers (`hive.non-managed-table-creates-enabled`, déjà actif sur `pga` — validé le 22/09).

## État validé côté Starburst (`pga`, 22-23/09/2026)

- Catalogue `hive_encrypted` opérationnel (connecteur `hive`), préconfiguré par Pascal.
- Le rôle BIAC `sysadmin` est requis pour créer schéma/table sur ce catalogue — **aucun rôle dédié n'existe encore** pour un usage courant (à créer si besoin, cf. point ouvert plus bas).
- Le mécanisme de déclaration de table externe fonctionne (`CREATE TABLE ... WITH (external_location = ...)` validé le 22/09 sur un Parquet non chiffré, vide).
- **Non validable en introspection SQL** : la configuration PME réelle du catalogue (`pme.environment-key-retriever`, clés KMS) est une propriété statique du fichier `.properties`, invisible via `SHOW SESSION` ou toute requête. Seul un test bout-en-bout avec un fichier réellement chiffré peut la valider.

## Risque technique n°1 — à lever AVANT tout chargement à 5M lignes

Point signalé lors d'une recherche interne (Glean), à traiter comme **gate bloquant** avant de lancer la génération complète du dataset :

Spark, en mode par défaut (`PropertiesDrivenCryptoFactory`), fait du **chiffrement d'enveloppe** : DEK aléatoire par fichier/colonne, chiffrée par les clés maîtres, avec double wrapping (KEK intermédiaires) activé par défaut. Le `key_metadata` écrit dans le fichier contient donc du **matériel de clé enveloppé**, pas un simple identifiant.

Or SEP (`pme.environment-key-retriever`) attend des paires `id:key` où `id` correspond exactement au `key_metadata` embarqué et `key` est la clé de colonne réelle en base64 — le modèle de l'**API bas niveau** `parquet-mr` (ex. `KeyMetadata("key1")`), pas le mode enveloppe.

**Test minimal obligatoire (étape 0, avant toute génération à volume) :**
1. Écrire un fichier Parquet de test (quelques lignes, une seule colonne chiffrée) avec Spark, configuration par défaut.
2. Inspecter le `key_metadata` du fichier produit avec `parquet-tools meta`.
3. Si le contenu est un JSON de clé enveloppée (pas une simple chaîne d'identifiant type `kc1`) → la voie Spark standard ne convient pas telle quelle. Deux options, dans l'ordre à essayer :
   - Désactiver le double wrapping : `parquet.encryption.double.wrapping=false`.
   - Si insuffisant : écrire via l'**API bas niveau `parquet-mr`**, avec clé et `keyMetadata` fixés explicitement, égal à l'identifiant attendu côté SEP.
4. Ne déclarer la table externe côté SEP et lancer un `SELECT` de vérification qu'une fois ce test concluant.

## Gestion des clés (KMS)

- Pour ce test de faisabilité : un KMS de type "in-memory" (fourni à titre d'illustration dans la doc source) est acceptable — **jamais en production**. Cohérent avec la position déjà prise pour l'approche applicative (H3 du plan du 18/09 : pas de KMS externe pour ce POC).
- **[Point à confirmer avec Pascal]** : si ce test PME est destiné à dépasser le stade du POC (ex. transposition sur le vrai cluster CoeurDATA), il faudra implémenter une vraie classe client KMS (`parquet.encryption.kms.client.class`) — scope Dev Java probable, à ne pas sous-estimer dans le chiffrage.

### Secret Kubernetes existant — réutilisé pour PME (décision Pascal, 23/09)

Un secret Kubernetes `erasme-5m-loader-secrets` (namespace `default`, EKS) existe déjà et porte la clé de l'**approche applicative** (`ERASME_ASSMAC_KEY`, AES-256-GCM, consommée par `cnam-erasme-5m-loader.py` — cf. `dataproduct/CNAM/CoeurDATA-BIAC-Demo/docker/k8s-secret-template.yaml`). Ce secret sert nativement un mécanisme de chiffrement différent (chiffrement applicatif de la valeur, pas chiffrement de fichier Parquet).

**Décision (Pascal, 23/09) : réutiliser cette même clé (`ERASME_ASSMAC_KEY`) pour le test PME**, malgré la réserve initialement soulevée (réutilisation d'une clé entre deux schémas cryptographiques distincts — chiffrement applicatif GCM par valeur vs enveloppe de clés Parquet/PME — élargit en théorie le rayon d'exposition si l'une des deux clés est compromise). Risque accepté pour ce test de faisabilité sur cluster sandbox (`pga`) ; **à ne pas reproduire tel quel si ce test doit dépasser le stade du POC** (cf. remarque KMS ci-dessus sur la transposition production).

Conséquence pratique pour le job Spark (Data Eng / OBE) : consommer `ERASME_ASSMAC_KEY` depuis le secret `erasme-5m-loader-secrets` existant (même `envFrom.secretRef`, pattern déjà en place dans `docker/k8s-job-erasme-5m-loader.yaml`) pour dériver la clé de colonne PME sur `assmac_act`, plutôt que créer un secret dédié.

## Répartition des rôles — proposition à valider avec l'équipe

| Rôle | Contribution attendue |
|---|---|
| **Data Engineering** | Génération du dataset synthétique 5M lignes (concordance référentielle `vact`/`da_pra_r`), écriture et exécution du job Spark de chargement, réalisation du test minimal (étape 0) |
| **Solution Architect** | Validation de l'architecture cible (table Hive externe vs Iceberg déjà utilisé pour l'approche UDF), arbitrage sur le point ouvert de contrôle d'accès par profil (voir ci-dessous), cohérence avec la cible CoeurDATA réelle |
| **Dev Java** | Implémentation de la classe KMS de production si ce test doit dépasser le stade POC ; support sur l'API bas niveau `parquet-mr` si le test minimal révèle une incompatibilité de format de clé |
| **OBE** | Déploiement/orchestration du job Spark (accès cluster, réseau vers S3 et vers `pga`), gestion des secrets/credentials (jamais en dur — voir note sécurité en fin de document) |

*(Répartition initiale à ajuster avec l'équipe selon vos conventions internes — pas une décision figée.)*

## Point ouvert critique — contrôle d'accès par profil

Contrairement à l'approche applicative (rôle BIAC dédié `poc_profil_dechiffrement`, déchiffrement conditionné par rôle), **PME déchiffre de façon transparente au niveau du catalogue** dès que celui-ci est configuré avec le bon key retriever — pas de granularité par rôle BIAC documentée dans la procédure.

Deux implications à trancher côté Solution Architect avant d'aller au-delà de ce test :
- Si un contrôle différencié par profil est requis (comme pour le reste du POC CoeurDATA), il faudra probablement **deux catalogues** pointant sur les mêmes fichiers : un avec le key retriever configuré (profils autorisés), un sans (profils non autorisés — contenu chiffré illisible mais pas d'erreur).
- Si PME est positionné uniquement comme protection **"at rest"** (contre un accès direct aux fichiers hors Trino/BIAC, cf. la note du 18/09 sur la valeur ajoutée du chiffrement par rapport à la simple exclusion de colonne), l'absence de granularité applicative n'est pas un problème — mais c'est un choix à documenter explicitement, pas un oubli.

## Concordance référentielle — dataset 5M lignes

Mêmes principes que l'approche applicative (cf. plan du 18/09, section "Concordance référentielle") :
1. Générer d'abord le domaine `da_pra_r` (praticiens/spécialités/codes caisse), cardinalité réaliste — H6 déjà tranchée le 18/09 : ~500-2000 actes/praticien/an → ~2 500 à 10 000 praticiens distincts pour 5M actes. **Chiffre purement synthétique/fictif, jamais à présenter comme une statistique métier réelle.**
2. Générer les 5M lignes `vact` en tirant `exenum_act` dans le domaine `pfs_pfs_num` déjà généré (distribution non uniforme, pas de valeurs indépendantes).
3. Même logique pour `exndrd_act` (dates couvrant janvier 2017 et au-delà, pour tester le filtre de plage).
4. `caiexe_act`, `sta_pfs_num`, `pfs_pra_spe` : cardinalité faible et connue (9 codes caisse existants), distribution réaliste non uniforme.
5. Chiffrer uniquement `assmac_act` au moment de l'écriture Spark (`parquet.encryption.column.keys`) — toutes les autres colonnes restent en clair, y compris côté `da_pra_r` (aucune colonne sensible identifiée sur ce périmètre Q1 en dehors de `assmac_act`).

## Schéma cible (Hive externe, catalogue `hive_encrypted`)

Colonnes alignées sur Q1 (`queries/POC-Trino-Rewritten.sql`), mêmes noms que la version Iceberg déjà en place pour l'approche UDF (`dataproduct/CNAM/CoeurDATA-BIAC-Demo/erasme-5m-ddl.sql`), pour rester comparables :

- **`hive_encrypted.erasme_5m_pme.vact`** — `exenum_act`, `exndrd_act`, `prsnat_act`, `benidf_act`, `paimnt_act`, `caiexe_act`, `assmac_act` (seule colonne chiffrée PME)
- **`hive_encrypted.erasme_5m_pme.da_pra_r`** — `pfs_pfs_num`, `sta_pfs_num`, `pfs_pra_spe`, `exc_exc_nat`

*(Nommage `erasme_5m_pme` proposé pour ne pas entrer en collision avec `iceberg.erasme_5M` de l'approche applicative — à ajuster si l'équipe préfère un autre nom.)*

## Étapes d'implémentation

0. **Test minimal de compatibilité clé** (voir Risque n°1) — gate bloquant, sur un échantillon de quelques lignes, avant toute génération à volume.
1. Générer le domaine `da_pra_r` (cardinalité H6).
2. Générer les 5M lignes `vact` en cohérence référentielle avec `da_pra_r`.
3. Écrire le job Spark de chargement :
   - `da_pra_r` : écriture standard, aucune colonne chiffrée.
   - `vact` : écriture avec `parquet.encryption.column.keys` sur `assmac_act` uniquement, `parquet.encryption.footer.key` sur une clé de footer distincte.
4. Déployer/exécuter le job Spark — écriture des fichiers Parquet bruts sur S3 (chemin à définir ; PME ne passe pas par un catalogue Iceberg/Glue).
5. Déclarer les deux tables externes Hive sur `hive_encrypted.erasme_5m_pme` (avec `sysadmin`, ou un rôle BIAC dédié si créé — cf. point d'accès ci-dessus).
6. Vérifier sur un échantillon (avant la volumétrie complète) : un `SELECT` sur `assmac_act` retourne bien la valeur en clair depuis `hive_encrypted` — sinon, retour à l'étape 0.
7. Vérifier le taux de correspondance de jointure `exenum_act` / `pfs_pfs_num` sur un échantillon avant de considérer le chargement complet des 5M lignes (piège déjà rencontré sur l'approche applicative, cf. plan du 18/09).
8. Charger le dataset complet, exécuter Q1 à volume, `EXPLAIN ANALYZE` à l'appui.
9. Documenter les résultats (perf, compatibilité, limites) pour comparaison avec l'approche applicative (UDF).

## Sécurité — note pour toute l'équipe

- **Jamais de clé ou de secret en dur** dans le code du job Spark, un commit, ou un fichier de config versionné en clair — utiliser le mécanisme de secrets déjà en place côté infra (variable d'environnement, vault, ou équivalent).
- ⚠️ **L'exemple de connexion Spark/Starburst fourni comme référence** (`/Users/pascal.gasp/git/starburst-python/cagip/spark_SDC_demo.py`, projet CAGIP) **contient des credentials AWS/MinIO codés en dur en clair dans le script**. Il ne doit servir que de référence de *pattern* de connexion (catalogue compatible Glue côté Starburst Data Catalog + accès S3/MinIO) — **ne jamais réutiliser ces clés telles quelles, ni les committer dans un nouveau repo.** Si ces clés sont encore actives, elles doivent être rotées sans délai.
- Autre point important sur ce même fichier : il **n'utilise pas Spark** (aucun import `pyspark`) — c'est un script `pyIceberg` + `PyArrow` + `s3fs`, qui écrit directement dans un catalogue Iceberg via une API Glue. Il n'est utile que comme référence du **pattern de connectivité** (endpoint Glue côté Starburst Data Catalog, accès S3/MinIO) — **pas comme base de code pour le job PME** : PME nécessite un vrai job Spark (`pyspark`) avec la configuration Hadoop `spark.hadoop.parquet.crypto.*`, qui écrit du Parquet brut sur S3, sans passer par un catalogue Iceberg/Glue.

## Références

- [[2026-09-18 - Plan Implementation Chiffrement AES-256 assmac_act (erasme_5M).md]] — approche applicative (UDF), menée en parallèle sur `iceberg.erasme_5M`
- `dataproduct/CNAM/CoeurDATA-BIAC-Demo/erasme-5m-ddl.sql` — DDL de référence pour les colonnes Q1 (version Iceberg)
- `account/CNAM/poc/coeurdata/queries/POC-Trino-Rewritten.sql` — requêtes réelles du POC
- Procédure PME (key retriever, risque de compatibilité de clé) — retour transmis par Pascal le 23/09/2026
- Exemple de connectivité Spark/Starburst (pattern uniquement, voir avertissement sécurité ci-dessus) : `/Users/pascal.gasp/git/starburst-python/cagip/spark_SDC_demo.py`
