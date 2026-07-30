---
name: starburst-teardown
description: >
  Drop demo schemas from a Starburst cluster to clean up after a demo.
  Triggers on: "nettoie le cluster", "supprime les données demo", "teardown starburst",
  "clean up cluster", "drop schema", "efface les tables demo", "supprime le dataset",
  "clean demo data", "vide le cluster".
---

# Starburst Teardown

You are a data engineering expert. When this skill is invoked, you help the user
clean up demo data from a Starburst cluster by running a teardown script.

---

## Step 1 — Identify what to tear down

Check the conversation context for a data script or data product YAML that was recently generated.

If the schema(s) to drop are clear from context, proceed directly.
If not, ask once:

> "Quel catalog/schema dois-je supprimer ? (ex: `iceberg.pmsi_raw`)"

---

## Step 2 — Run teardown using existing data script

If a `*-data.py` script exists for this dataset, it already has a `--teardown` flag.
Show the command and ask if you should run it:

```bash
python <domain>-data.py \
  --host <host> --port 443 \
  --user <user> --password *** \
  --catalog <catalog> --schema <schema> \
  --teardown
```

> Replace `--password ***` with the actual password. `--location` is not required for teardown.

If the script does NOT have `--teardown`, proceed to Step 3.

---

## Step 3 — Generate a standalone teardown script

If no data script exists or it lacks `--teardown`, generate a minimal teardown script.

### Naming convention

```
<dp-name-without-dp-suffix>-teardown.py
```

Examples:
- `pmsi-activite-hospitaliere-dp.yaml` → `pmsi-activite-hospitaliere-teardown.py`

Save alongside the data product YAML:
```
dataproduct/<Client>/<Entity>/<dp-name-without-dp-suffix>-teardown.py
```

### Script template

```python
# <domain>-teardown.py
#
# Drops the demo schema and all its tables from the Starburst cluster.
# pip install sqlalchemy trino
#
# python <domain>-teardown.py \
#   --host <host> --user <user> --password <password> \
#   --catalog iceberg --schema <schema>

import argparse
import logging
from sqlalchemy import create_engine, text

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)


def main():
    p = argparse.ArgumentParser(description="Drop a Starburst demo schema.")
    p.add_argument("--host",     required=True,     help="Starburst hostname")
    p.add_argument("--port",     default="443",     help="Starburst port")
    p.add_argument("--user",     required=True,     help="Starburst username")
    p.add_argument("--password", required=True,     help="Starburst password")
    p.add_argument("--catalog",  default="iceberg", help="Catalog containing the schema")
    p.add_argument("--schema",   required=True,     help="Schema to drop")
    args = p.parse_args()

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


if __name__ == "__main__":
    main()
```

---

## Step 4 — Collect connection parameters, then run

Before running, collect any missing params in a **single message**:

| Param | Ask if missing |
|---|---|
| `--host` | "Hostname du cluster Starburst ?" |
| `--user` | "Nom d'utilisateur ?" |
| `--password` | "Mot de passe ?" |
| `--catalog` | "Catalog ? (défaut : `iceberg`)" |
| `--schema` | "Schema à supprimer ?" |

Once collected, run directly — the script prompts for confirmation (`yes`) before dropping.

**Never echo the password** in any output or log summary.

---

## Edge cases

| Situation | Behavior |
|---|---|
| Schema does not exist | `DROP SCHEMA IF EXISTS` — no error, logs "Done" |
| User says no at confirmation | Aborts cleanly |
| Multiple schemas to drop | Generate one teardown call per schema, show all commands |
| Data product also deployed | Remind user to undeploy the data product in Starburst UI before dropping the raw schema |
