# Configuration Cluster — BALE IV Corporate Credit Risk
## HITL ① — À remplir avant génération

Remplis les blancs ci-dessous. Les valeurs "Référence CAGIP" indiquent ce qui était utilisé
sur le cluster CAGIP POV — à remplacer intégralement pour le nouveau cluster.

---

## 1. Cluster cible

| Paramètre | Référence CAGIP (POV) | Nouveau cluster |
|---|---|---|
| **Cluster name** (slug pour .env) | `cagip` | `pga` |
| **SB_HOST** | `cagip-on-prem.internal` | `ai-workshop.enablement.starburstdata.net` |
| **SB_PORT** | `443` | `443` |
| **SB_USER** | *(service account CAGIP)* | `pascal.gasp` |
| **Fichier .env existant ?** | — | ✅ `.env.pga` |

---

## 2. Stockage — Tables sources (RAW)

Les 7 tables BALE IV seront créées dans un catalog Iceberg sur le nouveau cluster.

| Paramètre | Référence CAGIP (POV) | Nouveau cluster |
|---|---|---|
| **RAW_CATALOG** (catalog Iceberg) | `iceberg` | `iceberg` ✅ |
| **RAW_SCHEMA** (schema des tables brutes) | `bale_iv_raw` | `bale_iv_raw` |
| **S3 base path** (préfixe location tables) | `s3://kdp-mutu-hp-demo-default/iceberg/bale_iv_raw/` | `s3://pascal-gasp-april2025/iceberg/demo/bale_iv_raw` |

> Le script Python construira chaque `location` comme `{S3_BASE_PATH}/{TABLE_NAME}`.
> Exemple : `s3://pascal-gasp-april2025/iceberg/demo/bale_iv_raw/CORP_DET_EXPOSURE`

---

## 3. Data Product — Catalog & Domain

Ces valeurs **doivent exister sur le cluster** — ne pas inventer.

| Paramètre | Référence CAGIP (POV) | Nouveau cluster |
|---|---|---|
| **DP_CATALOG** (catalog data product) | `data_product` | `data_product` ✅ |
| **DP_SCHEMA** (schema des vues DP) | `b4_demo_dataproduct` | `b4_demo_dataproduct` |
| **DATA_DOMAIN_NAME** | `BALE 4` | `Credit Agricole` ✅ |

> Pour lister les domaines disponibles sur le cluster cible :
> ```sql
> SELECT * FROM system.metadata.data_domains;
> ```

---

## 4. Volume de données synthétiques

| Paramètre | Valeur suggérée | Valeur retenue |
|---|---|---|
| Nombre d'entités (`ent_id`) | `3` | `____________` |
| Nombre de contreparties | `200` | `____________` |
| Nombre d'expositions | `500` | `____________` |
| Nombre de `closing_date` | `4` (trimestriel sur 1 an) | `____________` |
| % contreparties en défaut | `8%` | `____________` |

---

## 5. Localisation des artefacts générés

| Artefact | Chemin suggéré | Chemin retenu |
|---|---|---|
| Script données `data.py` | `dataproduct/Credit Agricole/CAGIP/b4-corp-credit-risk-data.py` | `____________` |
| Data Product YAML | `dataproduct/Credit Agricole/CAGIP/b4-corp-credit-risk-data-product.yaml` | *(existant — mise à jour)* |
| Spec JSON | `dataproduct/Credit Agricole/CAGIP/b4-corp-credit-risk-spec.json` | `____________` |

---

## Validation

Une fois ce fichier rempli, réponds dans le chat — je génèrerai :
1. `b4-corp-credit-risk-spec.json` (source de vérité)
2. `b4-corp-credit-risk-data.py` (DDL + données synthétiques)
3. Mise à jour de `b4-corp-credit-risk-data-product.yaml` (corrections + nouveau cluster)

Puis je te présenterai un récap complet **(HITL ②)** avant toute exécution.
