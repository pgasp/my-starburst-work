# TRIBE STARBURST - State of the Union (2026-09-23)

## 1. Contexte global du POC
- **Objectif :** Valider l'implémentation du chiffrement natif PME (Parquet Modular Encryption) sur une table Hive externe lue par Starburst Enterprise (Trino), tout en intégrant une refactorisation du plugin de sécurité `Passeport` pour une compatibilité totale avec le BIAC.
- **Environnement :** Cluster EKS (`pga`), catalogue `hive_encrypted`.

## 2. État des lieux technique (POC validé)
- **Plugin Java (Passeport Security v3.0.0) :**
    - Refactorisé en mode "passe-plat" pour BIAC (suppression des exceptions `AccessDeniedException`).
    - Maintien strict du Row-Level Security (RLS) via `getRowFilters`.
    - Déploiement : `initContainers` utilisant la release Git officielle (v3.0.0).
- **Chargement de données (PME/Spark) :**
    - Dataset : 5 millions de lignes générées (Concordance référentielle `da_pra_r` x `vact`).
    - Chiffrement : Colonne `assmac_act` chiffrée en PME (AES-256).
    - Format : Fichiers Parquet bruts sur S3 (Bucket `s3a://pascal-gasp-april2025/cnam_pme_5m/`).
    - Configuration Spark : `parquet.encryption.double.wrapping=false` (Essentiel pour lecture Trino).
- **Intégration Starburst (Trino) :**
    - Catalogue `hive_encrypted` configuré avec `pme.environment-key-retriever`.
    - Clé de chiffrement : `ERASME_ASSMAC_KEY` injectée via Secret K8s `erasme-5m-loader-secrets`.
    - Validation : `SELECT` en clair via l'utilisateur `pascal.gasp` (transparence PME + masques BIAC).

## 3. Matrice RACI (Gouvernance)
| Activité | Java Dev | Data Eng | AWS Eng | Solution Arch |
| :--- | :---: | :---: | :---: | :---: |
| **Architecture / Design** | I | I | I | **R/A** |
| **Code Métier (Java/Plugins)** | **R/A** | I | C | C |
| **Scripts Spark / Pipeline** | C | **R/A** | I | C |
| **Déploiement / Infra EKS** | I | I | **R/A** | C |
| **Variables d'env / Helm** | C | C | **R/A** | I |

## 4. Points ouverts pour demain
- **Performance :** Lancer `EXPLAIN ANALYZE` sur la requête Q1 avec la volumétrie nominale de 5M de lignes.
- **Sécurité :** Formaliser les Column Masks BIAC (rôle `poc_profil_dechiffrement`).
- **Rotation de clé :** Documentation à produire pour le passage en production (versionnement de clé).

## 5. Références projet
- Code PME Spark : `/Users/pascal.gasp/git/2025-starburts-pov/pov/cnam/coeurdata/encryption/spark_pme_loader.py`
- Matrice RACI : `/Users/pascal.gasp/git/2025-starburts-pov/REX/RACI_MATRIX.md`
- Documentation PME (Plan du 18 et 23 sept) : `Documents/Obsidian/Work/account/CNAM/poc/coeurdata/`
