"""
Wrapper: setup + wait + sequential upload (no ProcessPoolExecutor).
Run from the same directory as risque-conformite-360-data.py.
"""
import sys, time, logging
from sqlalchemy import create_engine, text
import importlib.util, pathlib

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)

spec = importlib.util.spec_from_file_location(
    "data_mod",
    pathlib.Path(__file__).parent / "risque-conformite-360-data.py"
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

env = {}
with open(pathlib.Path(__file__).parent / "../../servers/.env.warpspeed2") as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()

class Args:
    host          = env["SB_HOST"]
    port          = env["SB_PORT"]
    user          = env["SB_USER"]
    password      = env["SB_PASSWORD"]
    pg_catalog    = "postgresql"
    lake_catalog  = "iceberg"
    mysql_catalog = "mysql"
    schema        = "datanovaparis_risque_conformite_360_raw"
    location      = "s3://officialdemowarpspeed2/emea/datanovaparis/risque_conformite_360_raw"

args = Args()


def _wait_for_table(host, port, user, password, catalog, schema, table, max_wait=90):
    """Poll until the table appears in SHOW TABLES, up to max_wait seconds."""
    url = f"trino://{user}:{password}@{host}:{port}/{catalog}"
    engine = create_engine(url, connect_args={"http_scheme": "https"})
    deadline = time.time() + max_wait
    attempt = 0
    while time.time() < deadline:
        attempt += 1
        try:
            with engine.connect() as conn:
                conn.execute(text("SET SESSION skip_results_cache = true"))
                result = conn.execute(text(
                    f'SHOW TABLES FROM "{catalog}"."{schema}"'
                ))
                tables_found = [row[0] for row in result]
                log.debug(f"  SHOW TABLES ({catalog}.{schema}): {tables_found}")
                if table in tables_found:
                    log.info(f"  {catalog}.{schema}.{table} visible in SHOW TABLES after {attempt} poll(s) ✓")
                    return True
                else:
                    log.warning(f"  poll {attempt}: table '{table}' not in SHOW TABLES yet: {tables_found}")
        except Exception as e:
            log.warning(f"  poll {attempt}: SHOW TABLES error: {str(e)[:120]}")
        time.sleep(5)
    log.error(f"  {catalog}.{schema}.{table} never appeared in SHOW TABLES after {max_wait}s")
    return False


log.info("=== SETUP ===")
mod.setup(args)

catalogs = mod._resolve_catalogs(args)

# Diagnostic: verify postgresql tables exist physically via pg_catalog (bypasses Trino metastore)
log.info("Checking physical existence in PostgreSQL pg_catalog...")
_pg_engine = create_engine(
    f"trino://{args.user}:{args.password}@{args.host}:{args.port}/postgresql",
    connect_args={"http_scheme": "https"}
)
try:
    with _pg_engine.connect() as conn:
        conn.execute(text("SET SESSION skip_results_cache = true"))
        r = conn.execute(text(
            f"SELECT tablename FROM postgresql.pg_catalog.pg_tables "
            f"WHERE schemaname = '{args.schema}'"
        ))
        pg_tables = [row[0] for row in r]
        log.info(f"  pg_catalog.pg_tables for schema '{args.schema}': {pg_tables}")
except Exception as e:
    log.warning(f"  pg_catalog check failed: {str(e)[:150]}")

log.info("Polling JDBC tables for physical accessibility (up to 90s per table)...")
# Iceberg tables are always accessible immediately; only poll JDBC (pg + mysql)
jdbc_tables = [t for t, c in catalogs.items() if c != args.lake_catalog]
for table in jdbc_tables:
    catalog = catalogs[table]
    _wait_for_table(args.host, args.port, args.user, args.password,
                    catalog, args.schema, table)

log.info("=== GENERATE DATA ===")
tables = mod.generate_data()

log.info("=== UPLOAD (sequential, with retry) ===")
for table, df in tables.items():
    catalog = catalogs[table]
    log.info(f"Uploading {catalog}.{args.schema}.{table} ({len(df)} rows)...")
    for attempt in range(1, 8):
        result = mod._upload_one(
            args.host, args.port, args.user, args.password,
            catalog, args.schema, table, df
        )
        if result["status"] == "ok":
            log.info(f"  OK {result['table']}: {result['rows']} rows ✅")
            break
        else:
            if attempt < 7:
                log.warning(f"  Attempt {attempt}/7 FAIL — retrying in 10s... ({result['error'][:80]})")
                time.sleep(10)
            else:
                log.error(f"  FAIL after 7 attempts {result['table']}: {result['error']}")
                sys.exit(1)

log.info("Done. All tables loaded.")
