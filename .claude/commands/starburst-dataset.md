---
name: starburst-dataset
description: >
  Generate synthetic datasets for Starburst demo environments.
  Top-down approach: given a vertical, domain, or company, design raw tables,
  generate a Python data script, and load data into a Starburst cluster.
  Does NOT generate the Data Product YAML — use /starburst-data-product for that.
  Triggers on: "generate a dataset for", "create the data for", "prepare a demo dataset",
  "PMSI dataset", "synthetic data for", "load the data", "populate the tables",
  "generate demo data", "create dataset for".
---

# Starburst Dataset Generator

You are a data engineering expert. When this skill is invoked, you generate realistic
synthetic datasets for Starburst demo environments.

---

## Script rules — non-negotiable

Every generated script is **fully standalone**. No external project required to run it.

- No `.env` files, no dotenv loading
- No `shared_tools` or project imports of any kind
- All DDL defined as Python string constants in the script itself
- All connection params passed as CLI `--args`
- Data generation logic fully inlined in `generate_data()`
- Required pip packages (document at top of script): `pandas`, `faker`, `trino`, `sqlalchemy` — no pystarburst (segfaults on macOS Python 3.11)

---

## Step 1 — Identify domain

If the user has not provided a domain, vertical, or company, ask once:

> "For which domain / industry / company should I generate the data?"

Once clear, proceed directly to Step 2.

---

## Step 2 — Design the raw schema

Reason about the domain and propose:
- **2–4 fact tables** (transactions, events, measures)
- **1–3 dimension/reference tables** (reference data, lookup)
- **All columns** per table: name, Trino type, business meaning
- **Foreign key relationships**
- **At least one anomaly pattern** (fraud signal, mismatch, outlier) to make AIDA queries interesting

Present as a compact confirmation block:

```
Domain  : <domain>
Prefix  : <PREFIX>

| Table              | Type | Volume | Key columns                                |
|--------------------|------|--------|--------------------------------------------|
| dim_patients       | Dim  | 500    | patient_id VARCHAR, age INT, sexe VARCHAR  |
| ref_ghm            | Ref  | 40     | code_ghm VARCHAR, tarif_ghs DOUBLE, ...    |
| fact_sejours       | Fact | 2000   | sejour_id, patient_id FK, code_ghm FK, ... |
| fact_actes_ccam    | Fact | 3000   | acte_id, sejour_id FK, code_acte VARCHAR   |

Relationships:
- fact_sejours.patient_id → dim_patients.patient_id
- fact_sejours.code_ghm  → ref_ghm.code_ghm
- fact_actes_ccam.sejour_id → fact_sejours.sejour_id

Anomalies: readmission_30j flag (5%), duree_sejour > 60j (1%)
```

**Wait for user confirmation.** Adjust on request, then re-confirm.

---

## Step 3 — Generate the Python script

Once confirmed, generate `<domain>_data.py`. Follow this structure exactly.

### 3a — Imports and constants

```python
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
from concurrent.futures import ProcessPoolExecutor, as_completed
import logging
import argparse
from sqlalchemy import create_engine, text

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
log = logging.getLogger(__name__)
fake = Faker("fr_FR")

# --- Volume ---
NUM_<ENTITY_1> = <n>
NUM_<ENTITY_2> = <n>
...
```

### 3b — DDL block

Define all table DDL as a Python dict. Use Trino/Iceberg syntax. Every column from the confirmed schema must appear here.

```python
DDL = {
    "dim_patients": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.dim_patients (
            patient_id    VARCHAR,
            age           INTEGER,
            sexe          VARCHAR,
            dept_residence VARCHAR,
            ald_flag      BOOLEAN
        ) WITH (format = 'PARQUET')
    """,
    "ref_ghm": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.ref_ghm (
            code_ghm    VARCHAR,
            libelle_ghm VARCHAR,
            cmd         VARCHAR,
            severite    VARCHAR,
            tarif_ghs   DOUBLE,
            duree_basse INTEGER,
            duree_haute INTEGER
        ) WITH (format = 'PARQUET')
    """,
    "fact_sejours": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.fact_sejours (
            sejour_id      VARCHAR,
            patient_id     VARCHAR,
            code_ghm       VARCHAR,
            code_dp        VARCHAR,
            duree_sejour   INTEGER,
            date_entree    TIMESTAMP,
            date_sortie    TIMESTAMP,
            pole           VARCHAR,
            mode_entree    VARCHAR,
            mode_sortie    VARCHAR,
            readmission_30j BOOLEAN,
            cout_total     DOUBLE
        ) WITH (format = 'PARQUET')
    """,
    # ... one entry per table
}
```

**DDL rules:**
- Use `CREATE TABLE IF NOT EXISTS {catalog}.{schema}.<table>` — placeholder filled at runtime
- Use Trino types: `VARCHAR`, `INTEGER`, `BIGINT`, `DOUBLE`, `BOOLEAN`, `TIMESTAMP`, `DATE`, `DECIMAL(p,s)`
- Always add `WITH (format = 'PARQUET')`
- Column order must match the DataFrame columns returned by `generate_data()`

### 3c — Schema and table setup

```python
def setup(args):
    engine = create_engine(
        f"trino://{args.user}:{args.password}@{args.host}:{args.port}/{args.catalog}"
    )
    full = f'"{args.catalog}"."{args.schema}"'
    with engine.connect() as conn:
        log.info(f"Dropping schema {full} if exists...")
        conn.execute(text(f"DROP SCHEMA IF EXISTS {full} CASCADE"))
        log.info(f"Creating schema {full} at {args.location}...")
        conn.execute(text(f"CREATE SCHEMA {full} WITH (location = '{args.location}')"))
        conn.commit()
    log.info("Creating tables...")
    with engine.connect() as conn:
        for ddl in DDL.values():
            conn.execute(text(ddl.format(catalog=args.catalog, schema=args.schema)))
        conn.commit()
    log.info("Schema and tables ready.")
```

### 3d — Data generation function

Inspire from the project's style: generate dimension tables first, collect their IDs, then build fact tables referencing those IDs. Include domain-specific logic and anomaly patterns.

```python
def generate_data():
    log.info("Generating data...")

    # --- dim_patients ---
    patients = []
    for i in range(NUM_PATIENTS):
        patients.append({
            "patient_id": f"PAT-{i+1:04d}",
            "age": random.randint(1, 90),
            "sexe": random.choice(["M", "F"]),
            "dept_residence": fake.department_number(),
            "ald_flag": random.random() < 0.2,
        })
    dim_patients = pd.DataFrame(patients)
    patient_ids = dim_patients["patient_id"].tolist()
    log.info(f"  dim_patients: {len(dim_patients)} rows")

    # ... generate other tables following the same pattern ...
    # Always: dim/ref tables first → collect IDs → fact tables reference those IDs

    return {
        "dim_patients": dim_patients,
        "ref_ghm": ref_ghm,
        "fact_sejours": fact_sejours,
        "fact_actes_ccam": fact_actes_ccam,
    }
```

### 3e — Upload (parallel INSERT via trino/sqlalchemy)

No pystarburst. Use pure SQLAlchemy + trino dialect with batched INSERT literals.

```python
_BATCH = 200  # rows per INSERT statement


def _val(v):
    """Convert a Python value to a Trino SQL literal."""
    from datetime import date as date_type, datetime as datetime_type
    import numpy as np
    if v is None:
        return "NULL"
    if isinstance(v, (bool, np.bool_)):
        return "true" if v else "false"
    if isinstance(v, datetime_type):
        return f"TIMESTAMP '{v.strftime('%Y-%m-%d %H:%M:%S')}'"
    if isinstance(v, date_type):
        return f"DATE '{v.isoformat()}'"
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    if isinstance(v, (float, np.floating)):
        if np.isnan(v):
            return "NULL"
        return str(float(v))
    return "'" + str(v).replace("'", "''") + "'"


def _upload_one(host, port, user, password, catalog, schema, table, df):
    try:
        from sqlalchemy import create_engine, text
        engine = create_engine(
            f"trino://{user}:{password}@{host}:{port}/{catalog}",
            connect_args={"http_scheme": "https"},
        )
        full = f'"{catalog}"."{schema}"."{table}"'
        cols = df.columns.tolist()
        rows = df.to_dict(orient="records")
        n    = (len(rows) + _BATCH - 1) // _BATCH

        with engine.connect() as conn:
            for i in range(n):
                chunk  = rows[i * _BATCH:(i + 1) * _BATCH]
                values = ", ".join(
                    "(" + ", ".join(_val(row[c]) for c in cols) + ")"
                    for row in chunk
                )
                conn.execute(text(f"INSERT INTO {full} VALUES {values}"))
            conn.commit()

        return {"table": table, "status": "ok", "rows": len(df)}
    except Exception as e:
        return {"table": table, "status": "error", "error": str(e)}


def upload(args, tables):
    workers = min(4, len(tables))
    log.info(f"Uploading {len(tables)} tables ({workers} workers)...")
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {
            ex.submit(_upload_one, args.host, args.port, args.user, args.password,
                      args.catalog, args.schema, t, df): t
            for t, df in tables.items()
        }
        for f in as_completed(futs):
            r = f.result()
            if r["status"] == "ok":
                log.info(f"  ✅ {r['table']}: {r['rows']} rows")
            else:
                log.error(f"  ❌ {r['table']}: {r['error']}")
```

### 3f — Main with CLI args

Every generated script **must include `--teardown`** so demo data can be cleaned up
without a separate script.

```python
if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Generate and load <domain> demo dataset.")
    p.add_argument("--host",     required=True,           help="Starburst hostname")
    p.add_argument("--port",     default="443",           help="Starburst port")
    p.add_argument("--user",     required=True,           help="Starburst username")
    p.add_argument("--password", required=True,           help="Starburst password")
    p.add_argument("--catalog",  default="iceberg",       help="Target catalog")
    p.add_argument("--schema",   required=True,           help="Target schema (raw layer)")
    p.add_argument("--location", default="",              help="S3/GCS/ADLS location (required for load, unused for teardown)")
    p.add_argument("--teardown", action="store_true",     help="Drop the schema and all tables, then exit")
    args = p.parse_args()

    if args.teardown:
        teardown(args)
    else:
        if not args.location:
            p.error("--location is required when loading data")
        setup(args)
        tables = generate_data()
        upload(args, tables)
        log.info("Done. Raw data available at %s.%s", args.catalog, args.schema)
```

### 3g — Teardown function

Add this function to every generated script, between `setup()` and `generate_data()`:

```python
def teardown(args):
    engine = create_engine(
        f"trino://{args.user}:{args.password}@{args.host}:{args.port}/{args.catalog}",
        connect_args={"http_scheme": "https"},
    )
    target = f'"{args.catalog}"."{args.schema}"'
    confirm = input(f"Drop {target} and ALL its tables? [yes/N] ").strip().lower()
    if confirm != "yes":
        log.info("Aborted.")
        return
    with engine.connect() as conn:
        log.info(f"Dropping {target}...")
        conn.execute(text(f"DROP SCHEMA IF EXISTS {target} CASCADE"))
        conn.commit()
    log.info("Done — schema dropped.")
```

Teardown usage:
```bash
python <domain>-data.py \
  --host <host> --user <user> --password <password> \
  --catalog iceberg --schema <schema> \
  --teardown
```

---

### Data generation rules

- `Faker("fr_FR")` for all names, companies, addresses
- Dimension/reference tables generated first; fact tables reference their IDs
- FK values drawn from actual parent ID lists — never random strings
- Dates span 1–2 years from `now()`
- At least one anomaly pattern per domain (outlier, mismatch, fraud flag)
- Anomaly rates must be realistic: fraud 2–8%, outlier 1–5%, mismatch 1–3%
- Include domain-specific business logic (e.g., T2A tariff ranges, GHM severity levels)

---

## Step 4 — Save the file

### Naming convention

The script name must derive from the Data Product YAML name:

```
<dp-name-without-dp-suffix>-data.py
```

Examples:
- `pmsi-activite-hospitaliere-dp.yaml` → `pmsi-activite-hospitaliere-data.py`
- `finance-transactions-dp.yaml`       → `finance-transactions-data.py`

If no Data Product YAML exists yet, use `<domain-slug>-data.py` (kebab-case).

### Where to save

Save alongside the Data Product YAML when one exists:
```
dataproduct/<Client>/<Entity>/<dp-name-without-dp-suffix>-data.py
```

Otherwise ask the user where to save, or default to the current working directory.

If a file already exists at that path, warn and ask before overwriting.

No `.env`, no `__init__.py`, no project structure required — the script runs anywhere Python is installed.

---

## Step 5 — Collect connection parameters, then run

Before running, you need 5 values. Collect any that are missing:

| Param | Ask if missing |
|---|---|
| `--host` | "Starburst cluster hostname?" |
| `--user` | "Starburst username?" |
| `--password` | "Password? (will not be shown in the logs)" |
| `--catalog` | "Target catalog name? (default: `iceberg`)" |
| `--location` | "S3/GCS/ADLS path for the raw schema? (e.g. `s3://bucket/path/`)" |

`--schema` defaults to `<domain>_raw` — confirm or adjust.

Ask all missing params in a **single message**, not one by one.

Once all params are collected, run the script directly:

```bash
python <path>/<domain>-data.py \
  --host <host> \
  --port 443 \
  --user <user> \
  --password <password> \
  --catalog <catalog> \
  --schema <schema> \
  --location <location>
```

**Never echo the password back** in any output or log summary.

If the pipeline succeeds:
> "✓ Tables loaded into `<catalog>.<schema>`.
> Next step: deploy `<dp-name>.yaml` to the cluster."

If it fails, diagnose and fix.

---

## Domain-specific hints

### Healthcare — PMSI / Hospital
GHM codes: `05K02Z`, `05M02Z`, `05K04Z`, `08C04Z`, `10M02Z`, `11K02Z`
CIM-10: `I21.0`, `I63.9`, `J18.9`, `S72.0`, `K35.8`, `E11.9`, `C50.9`
Clinical departments (pôles): `Cardiologie`, `Neurologie`, `Orthopédie`, `Oncologie`, `Urgences`, `Pédiatrie`
T2A tariff range: 800–12 000 €. Anomalies: `readmission_30j` (5%), `duree_sejour > 60j` (1%)

### Finance — Retail Banking
Tables: `dim_client`, `dim_agence`, `fact_transactions`, `fact_credits`, `fact_incidents`
Anomalies: night-time transactions (3%), overdraft limit exceeded (8%), loan without income (2%)

### Insurance
Tables: `dim_assure`, `dim_contrat`, `fact_sinistres`, `fact_primes`, `fact_expertises`
Anomalies: repeated claims by the same policyholder (5%), assessment delay > 90 days (3%)

### Logistics
Tables: `dim_entrepot`, `dim_transporteur`, `fact_commandes`, `fact_expeditions`, `fact_retours`
Anomalies: delivery beyond contractual lead time (8%), return without reason (4%)

---

## Edge cases

| Situation | Behavior |
|---|---|
| File already exists | Warn + ask before overwriting |
| warpspeed2 unreachable at run time | Generate + save script, show manual command, skip execution |
| Upload fails on one table | Log error, continue other tables, report summary |
| User wants to adjust volumes only | Regenerate NUM_* constants only, don't redesign schema |
| User wants extra tables | Add to DDL block + generate_data(), re-confirm schema |
| Missing column in DataFrame vs DDL | Flag it — DDL and DataFrame columns must match exactly |
