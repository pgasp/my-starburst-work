# Starburst Catalog — Intégration Apache Spark via Glue API

_Extrait d'un exemple de code testé sur l'environnement CAGIP (Crédit Agricole) — 2026-07-02_

## Architecture

```
Spark Job
  ├── Catalogue (métadonnées) → Starburst Portal  /api/v1/glue  (Glue-compatible API)
  └── Données                 → S3 / MinIO direct  (Spark lit sans passer par Starburst engine)
```

- Starburst Catalog expose une **API compatible AWS Glue** (pas Iceberg REST — prévu fin 2026)
- Spark utilise le type de catalogue `glue` d'Apache Iceberg, avec l'endpoint réécrit vers Starburst
- Les données sont lues **directement depuis le stockage objet** (S3 ou MinIO) — Starburst n'est pas dans le chemin de lecture

## JARs requis (Iceberg 1.6.0 / Spark 3.5)

```
iceberg-aws-bundle-1.6.0.jar
iceberg-spark-runtime-3.5_2.12-1.6.0.jar
nessie-spark-extensions-3.4_2.12-0.71.1.jar   # optionnel si pas de Nessie
spark-hadoop-cloud_2.12-3.4.0.jar
```

## Configuration SparkSession

```python
from pyspark.sql import SparkSession
import os

CATALOG_NAME = "iceberg_catalog"           # nom du catalogue dans Starburst
SDC_ACCESS_KEY    = "<starburst-catalog-access-key>"
SDC_SECRET_KEY    = "<starburst-catalog-secret-key>"

# Endpoint Glue de Starburst Portal
AWS_GLUE_ENDPOINT = "http://<starburst-portal-host>/api/v1/glue"
AWS_REGION        = "<region>"             # ex: eu-west-2

# Credentials stockage objet (S3 ou MinIO)
S3_ACCESS_KEY     = "<s3-access-key>"
S3_SECRET_KEY     = "<s3-secret-key>"
S3_ENDPOINT       = "http://<s3-or-minio-host>:<port>"   # omit for real AWS S3
ICEBERG_WAREHOUSE = "s3://<bucket>/iceberg_warehouse"

# Les credentials SDC sont passés comme env vars AWS (le client Glue les lit ainsi)
os.environ["AWS_ACCESS_KEY_ID"]     = SDC_ACCESS_KEY
os.environ["AWS_SECRET_ACCESS_KEY"] = SDC_SECRET_KEY

spark = (
    SparkSession.builder
    .appName("IcebergWithStarburstCatalog")
    .config("spark.jars", "<path>/iceberg-aws-bundle-1.6.0.jar,<path>/iceberg-spark-runtime-3.5_2.12-1.6.0.jar,...")
    .config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions")

    # --- Catalogue Iceberg → Starburst Glue API ---
    .config(f"spark.sql.catalog.{CATALOG_NAME}",                       "org.apache.iceberg.spark.SparkCatalog")
    .config(f"spark.sql.catalog.{CATALOG_NAME}.type",                  "glue")
    .config(f"spark.sql.catalog.{CATALOG_NAME}.warehouse",             ICEBERG_WAREHOUSE)
    .config(f"spark.sql.catalog.{CATALOG_NAME}.glue.id",               CATALOG_NAME)
    .config(f"spark.sql.catalog.{CATALOG_NAME}.glue.endpoint",         AWS_GLUE_ENDPOINT)
    .config(f"spark.sql.catalog.{CATALOG_NAME}.client.region",         AWS_REGION)
    .config(f"spark.sql.catalog.{CATALOG_NAME}.client.credentials-provider",
            "software.amazon.awssdk.auth.credentials.EnvironmentVariableCredentialsProvider")

    # --- Accès stockage objet (S3 / MinIO) — lecture directe par Spark ---
    .config(f"spark.sql.catalog.{CATALOG_NAME}.s3.endpoint",           S3_ENDPOINT)   # omit for real AWS S3
    .config(f"spark.sql.catalog.{CATALOG_NAME}.s3.path-style-access",  "true")        # requis pour MinIO
    .config(f"spark.sql.catalog.{CATALOG_NAME}.s3.access-key-id",      S3_ACCESS_KEY)
    .config(f"spark.sql.catalog.{CATALOG_NAME}.s3.secret-access-key",  S3_SECRET_KEY)

    .getOrCreate()
)
```

## Utilisation

```python
# Explorer le catalogue
spark.sql(f"SHOW NAMESPACES IN {CATALOG_NAME}").show()
spark.sql(f"SHOW TABLES IN {CATALOG_NAME}.mon_schema").show()

# Lire une table Iceberg
df = spark.sql(f"SELECT * FROM {CATALOG_NAME}.mon_schema.ma_table")

# Créer un namespace et écrire
spark.sql(f"CREATE NAMESPACE IF NOT EXISTS {CATALOG_NAME}.mon_nouveau_schema")
df.writeTo(f"{CATALOG_NAME}.mon_nouveau_schema.ma_table").createOrReplace()
```

## Points d'attention

| Point | Détail |
|---|---|
| **API Glue, pas REST** | Starburst expose `/api/v1/glue` — l'Iceberg REST Catalog API (`/api/v1/catalog`) est prévue fin 2026 |
| **Credentials SDC ≠ credentials S3** | Deux paires de clés distinctes : une pour le catalogue (Starburst Portal), une pour le stockage |
| **`glue.id`** | Doit correspondre au nom du catalogue côté Starburst (pas un vrai AWS Account ID) |
| **Path-style access** | Obligatoire pour MinIO, optionnel pour S3 AWS standard |
| **Sécurité** | Spark lit S3 directement → les politiques RLS/masking Starburst ne s'appliquent **pas** — le job Spark a les droits IAM bruts |
| **Spark 3.5 / Iceberg 1.6.0** | Versions validées dans l'exemple de code testé |

## Cas d'usage recommandés

- ✅ **Pipelines ETL/ingestion** : Spark transforme des données avant qu'elles soient exposées via Starburst aux utilisateurs finaux
- ✅ **Écriture Iceberg depuis Spark** : créer ou alimenter des tables Iceberg gérées par Starburst Catalog
- ❌ **Accès utilisateur final à des données gouvernées** : utiliser Starburst via JDBC ou Arrow Flight SQL pour que RLS/masking s'appliquent

## Roadmap

- **Iceberg REST Catalog API** sur Starburst Catalog :
  - **Private Preview** : SEP 480-e (mai 2026) — désactivé par défaut, activation manuelle requise
  - **Public Preview ciblée** : août 2026 LTS (RM-1219)
  - **GA** : pas de date committée à ce jour
  - Permettra d'utiliser `catalog-impl=org.apache.iceberg.rest.RESTCatalog` sans passer par l'émulation Glue

### Activation Private Preview 480-e

**Côté Starburst Portal (SDC) :**
```properties
catalog.iceberg.enabled=true
catalog.iceberg.static-catalog.enabled=false
catalog.iceberg.authentication.type=oauth2
catalog.iceberg.oauth2.issuer=https://<idp>/realms/<realm>
catalog.iceberg.oauth2.jwk-url=https://<idp>/realms/<realm>/protocol/openid-connect/certs
```

**Côté SEP (client consommant l'API REST) :**
```properties
iceberg.catalog.type=rest
iceberg.rest-catalog.uri=http://<portal>:8080/iceberg
```

**Contraintes Private Preview :**
- Auth OAuth2 uniquement — IdP supportés : **Keycloak** et **Azure Entra ID** seulement (pas Okta, pas Ping)
- Source interne : doc interne 480-e + RM-1219
- **Arrow Flight SQL** : non supporté nativement dans SEP — roadmap item RM-887 en phase Discovery (pas committé). Ce qui existe en SEP 477 LTS+ : Arrow-encoded spooling (transport des résultats en format Arrow), pas du Flight SQL natif.
