"""
Generate and load the CNAM CoeurDATA BIAC demo dataset.

Reproduces (synthetically) the 7 real tables from the CNAM POC "federation SNIIRAM <-> Erasme"
(project CoeurDATA), with column names and sensitivity taken verbatim from:
  - account/CNAM/poc/coeurdata/POC_DATA_donnees sensibles_V0.6.xlsx (sensitivity classification)
  - account/CNAM/poc/coeurdata/queries/POC 0- Croisement SNIIRAM et SIAM Erasme_V0.2.sql (real queries)
  - account/CNAM/poc/coeurdata/CNAM-POC-Colonnes-Requises.md (Evreux/SNIIRAM column list)

Goal of this dataset: validate the two-profile BIAC access model (profil "libre" vs profil
"limite") on synthetic data, before touching the real Oracle sources. Five schemas, simulating
the real national architecture (12 regional Erasme bases) with the 1 real Erasme source split
by caisse group (request from Kader Kassed, email 2026-09-04 "RE: POC Starburst - atelier
Roles"):
  - sniiram_evreux   : DA_PRA_R, RF_PFS_R, RF_PSC_R  (sensitivity NOT YET classified by CNAM)
  - erasme1..erasme4 : VACT, VPRN_BDO, VPRA, VPIJ    (sensitivity classified, color-coded) —
    same 4 tables replicated in 4 schemas, each holding only the rows for its assigned caisses:
    erasme1={741,151}, erasme2={011,631}, erasme3={431,031}, erasme4={072,422,261}

Sensitivity colors carried in this script as comments next to each column:
  VERT=visible | ROUGE=fully sensitive (mask to NULL) | ORANGE=to hash/pseudonymize
  BLEU=join key (never masked) | TEAL=caisse column (row-level security) | JAUNE=pending
  MOA arbitration (masked to NULL by default, conservative) | GRIS=technical, low value (mask to NULL)

Required pip packages: pandas, faker, trino, sqlalchemy
(no pystarburst - segfaults on macOS Python 3.11)
"""
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta, date
from concurrent.futures import ProcessPoolExecutor, as_completed
import logging
import argparse
import time
from sqlalchemy import create_engine, text

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
log = logging.getLogger(__name__)
fake = Faker("fr_FR")
random.seed(42)

# --- Volume ---
NUM_PRATICIENS = 400          # DA_PRA_R / RF_PFS_R / RF_PSC_R rows (one practitioner per row)
NUM_VACT = 3000                # actes liquides
NUM_VPRN_BDO = 2500             # prescriptions de repos
NUM_VPRA = 2500                 # praticiens Erasme (recopie/enrichissement des memes praticiens)
NUM_VPIJ = 2000                 # paiements IJ

# Real caisse codes seen in the POC SQL (commented "decommenter pour interroger" lines)
CAISSES = ["741", "151", "011", "631", "431", "031", "072", "422", "261"]

# Erasme is split into 4 schemas by caisse group, simulating 4 of the real 12 regional
# Erasme bases (mapping requested by Kader Kassed, email 2026-09-04, RE: POC Starburst -
# atelier Roles). Each schema physically holds only the rows for its assigned caisses.
ERASME_SCHEMAS = ["erasme1", "erasme2", "erasme3", "erasme4"]
CAISSE_TO_ERASME = {
    "741": "erasme1", "151": "erasme1",
    "011": "erasme2", "631": "erasme2",
    "431": "erasme3", "031": "erasme3",
    "072": "erasme4", "422": "erasme4", "261": "erasme4",
}
# TEAL column (row-level security / caisse) used to split each Erasme table by schema.
TABLE_CAISSE_COL = {
    "VACT": "caiexe_act",
    "VPRN_BDO": "gescai_prn",
    "VPRA": "pracai_pra",
    "VPIJ": "caiorg_pij",
}

# A small pool of deliberately repeated dates/beneficiary ids on ORANGE columns,
# to validate that hashing an ORANGE column is deterministic and does not change
# GROUP BY / COUNT results (same raw value -> same hash -> same group).
REPEATED_EXNDRD_ACT = [date(2017, 1, d) for d in (5, 12, 18, 23, 27)]
REPEATED_BENIDF_ACT = [f"BEN{n:04d}" for n in range(1, 21)]

# --- DDL ---
DDL = {
    # ============================================================
    # sniiram_evreux — sensitivity NOT YET classified by CNAM (see plan note).
    # All columns here are the ones actually used by the 4 POC queries
    # (cf. CNAM-POC-Colonnes-Requises.md). Treated as visible/VERT by default
    # in this demo until CNAM provides the real classification.
    # ============================================================
    "DA_PRA_R": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.da_pra_r (
            pfs_pfs_num  VARCHAR,   -- join key -> VACT.exenum_act (sensitivity: not classified)
            sta_pfs_num  VARCHAR,   -- not classified
            pfs_pra_spe  VARCHAR,   -- not classified (specialite : 01=medecine generale, 12=pediatrie)
            exc_exc_nat  VARCHAR,   -- not classified (07=fin activite, 09=PS fictif)
            dte_ann_trt  VARCHAR,   -- not classified
            dte_moi_fin  VARCHAR    -- not classified
        )
    """,
    "RF_PFS_R": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.rf_pfs_r (
            pfs_rpp_num  VARCHAR,   -- not classified
            pfs_rpp_cle  VARCHAR,   -- not classified
            sta_pfs_num  VARCHAR,   -- not classified
            pfs_pfs_num  VARCHAR,   -- not classified
            pfs_pfs_cle  VARCHAR,   -- not classified
            pfs_adl_num  VARCHAR,   -- not classified
            pfs_adl_cle  VARCHAR    -- not classified
        )
    """,
    "RF_PSC_R": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.rf_psc_r (
            pst_pps_num  VARCHAR,   -- not classified
            psc_pps_num  VARCHAR,   -- not classified
            pst_pro_cod  VARCHAR,   -- not classified
            pst_fct_cod  VARCHAR,   -- not classified
            psc_pro_cod  VARCHAR,   -- not classified
            psc_fct_cod  VARCHAR    -- not classified
        )
    """,
    # ============================================================
    # erasme1..erasme4 — sensitivity classified in POC_DATA_donnees sensibles_V0.6.xlsx
    # ============================================================
    "VACT": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.vact (
            exenum_act  VARCHAR(8),    -- BLEU: join key -> DA_PRA_R.pfs_pfs_num
            exndrd_act  DATE,          -- ORANGE: to hash (used in WHERE filter)
            prsnat_act  VARCHAR(3),    -- VERT: visible
            benidf_act  VARCHAR(7),    -- ORANGE: to hash
            paimnt_act  DECIMAL(9,2),  -- JAUNE: pending MOA arbitration -> masked
            caiexe_act  VARCHAR(3),    -- TEAL: caisse gestionnaire -> row-level security
            assmac_act  VARCHAR(13),   -- ROUGE: matricule assure -> fully masked
            asscle_act  VARCHAR(2)     -- GRIS: technical key fragment -> masked
        )
    """,
    "VPRN_BDO": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.vprn_bdo (
            rpsnum_prn  VARCHAR(11),   -- BLEU: join key -> RF_PFS_R.pfs_rpp_num||pfs_rpp_cle
            prenum_prn  VARCHAR(9),    -- BLEU: join key -> RF_PFS_R.pfs_pfs_num||pfs_pfs_cle
            prnnat_prn  VARCHAR(3),    -- VERT: visible
            prndsd_prn  DATE,          -- JAUNE: pending MOA arbitration (used in filter + MIN/MAX/duree)
            prndsf_prn  DATE,          -- JAUNE: pending MOA arbitration (used in MIN/MAX/duree)
            gescai_prn  VARCHAR(3),    -- TEAL: caisse gestionnaire -> row-level security
            assmac_prn  VARCHAR(13),   -- ROUGE: matricule assure -> fully masked
            liearc_prn VARCHAR(22)    -- ROUGE: lien archives -> fully masked
        )
    """,
    "VPRA": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.vpra (
            pranum_pra  VARCHAR(8),    -- BLEU: join key -> RF_PFS_R.pfs_pfs_num
            cabadl_pra  VARCHAR(9),    -- BLEU: join key -> RF_PFS_R.pfs_adl_num||pfs_adl_cle
            agecls_pra  VARCHAR(2),    -- VERT: visible
            pracai_pra  VARCHAR(3),    -- TEAL: caisse gestionnaire -> row-level security
            telnum_pra  VARCHAR(15)    -- ROUGE: telephone -> fully masked
        )
    """,
    "VPIJ": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.vpij (
            norpps_pij  VARCHAR(11),   -- BLEU: join key -> RF_PSC_R.pst_pps_num / psc_pps_num
            remmnt_pij  DECIMAL(9,2),  -- JAUNE: pending MOA arbitration -> masked
            caiorg_pij  VARCHAR(3),    -- TEAL: caisse origine -> row-level security
            macben_pij  VARCHAR(13),   -- ROUGE: matricule beneficiaire -> fully masked
            cleben_pij  VARCHAR(2)     -- GRIS: technical key fragment -> masked
        )
    """,
}

# Which site each table belongs to — two sites, so cross-catalog/cross-schema
# joins in the demo actually exercise a real Evreux <-> Dijon federation, not a
# single flat schema. "dijon" tables are further replicated across the 4
# erasme1..erasme4 schemas (see ERASME_SCHEMAS above), not a single schema.
TABLE_SITE = {
    "DA_PRA_R": "evreux",
    "RF_PFS_R": "evreux",
    "RF_PSC_R": "evreux",
    "VACT": "dijon",
    "VPRN_BDO": "dijon",
    "VPRA": "dijon",
    "VPIJ": "dijon",
}


def _all_schema_table_pairs(args):
    """Yield (schema, table) for every table x schema combination to create/load.
    Evreux tables live in one schema; each Erasme ("dijon") table is replicated
    across the 4 erasme1..4 schemas."""
    for table in DDL:
        if TABLE_SITE[table] == "evreux":
            yield args.schema_evreux, table
        else:
            for schema in ERASME_SCHEMAS:
                yield schema, table


def setup(args):
    engine = create_engine(
        f"trino://{args.user}:{args.password}@{args.host}:{args.port}/{args.catalog}",
        connect_args={"http_scheme": "https"},
    )
    # NOTE: we deliberately do NOT drop+recreate the schema itself on each run —
    # a DROP SCHEMA immediately followed by CREATE SCHEMA of the same name confuses
    # the Postgres connector's metadata cache (tables silently never become visible,
    # even minutes later). Schemas are created once, idempotently; only the tables
    # are dropped/recreated on each run.
    for schema in [args.schema_evreux] + ERASME_SCHEMAS:
        full = f'"{args.catalog}"."{schema}"'
        with engine.connect() as conn:
            log.info(f"Ensuring schema {full} exists...")
            conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {full}"))
    log.info("Dropping and recreating tables...")
    for schema, table in _all_schema_table_pairs(args):
        try:
            with engine.connect() as conn:
                conn.execute(text(f'DROP TABLE "{args.catalog}"."{schema}"."{table.lower()}"'))
        except Exception:
            pass  # table did not exist yet — fine
        with engine.connect() as conn:
            conn.execute(text(DDL[table].format(catalog=args.catalog, schema=schema)))
    log.info("Waiting for tables to become visible (connector metadata cache)...")
    for schema, table in _all_schema_table_pairs(args):
        _wait_for_table(args.host, args.port, args.user, args.password,
                         args.catalog, schema, table.lower())
    log.info("Schemas and tables ready.")


def _wait_for_table(host, port, user, password, catalog, schema, table, max_wait=30):
    """Poll until the table appears in SHOW TABLES, up to max_wait seconds.
    Guards against Postgres-connector metadata cache lag right after CREATE TABLE."""
    engine = create_engine(
        f"trino://{user}:{password}@{host}:{port}/{catalog}",
        connect_args={"http_scheme": "https"},
    )
    deadline = time.time() + max_wait
    attempt = 0
    while time.time() < deadline:
        attempt += 1
        try:
            with engine.connect() as conn:
                result = conn.execute(text(f'SHOW TABLES FROM "{catalog}"."{schema}"'))
                tables_found = [row[0] for row in result]
                if table in tables_found:
                    log.info(f"  {catalog}.{schema}.{table} visible after {attempt} poll(s)")
                    return True
        except Exception as e:
            log.warning(f"  poll {attempt}: SHOW TABLES error: {str(e)[:120]}")
        time.sleep(2)
    log.error(f"  {catalog}.{schema}.{table} never became visible after {max_wait}s")
    return False


def teardown(args):
    engine = create_engine(
        f"trino://{args.user}:{args.password}@{args.host}:{args.port}/{args.catalog}",
        connect_args={"http_scheme": "https"},
    )
    targets = [f'"{args.catalog}"."{args.schema_evreux}"'] + [f'"{args.catalog}"."{s}"' for s in ERASME_SCHEMAS]
    confirm = input(f"Drop {' and '.join(targets)} and ALL their tables? [yes/N] ").strip().lower()
    if confirm != "yes":
        log.info("Aborted.")
        return
    with engine.connect() as conn:
        for target in targets:
            log.info(f"Dropping {target}...")
            conn.execute(text(f"DROP SCHEMA IF EXISTS {target} CASCADE"))
    log.info("Done - schemas dropped.")


def _rand_date(start_year=2016, end_year=2018):
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))


def generate_data():
    log.info("Generating data...")

    # ---------------------------------------------------------------
    # SNIIRAM (Evreux) — praticiens: one coherent identity per row shared
    # across DA_PRA_R / RF_PFS_R / RF_PSC_R so cross-catalog joins have
    # real matches on the Erasme side.
    # ---------------------------------------------------------------
    # Digit widths below are picked to satisfy the REAL declared lengths on the
    # Dijon (Erasme) side, so cross-catalog joins never overflow a VARCHAR(n):
    #   pfs_pfs_num(8)                     -> direct join to EXENUM_ACT(8) / PRANUM_PRA(8)
    #   pfs_pfs_num(8) || pfs_pfs_cle(1)   -> concat join to PRENUM_PRN(9)
    #   pfs_rpp_num(9) || pfs_rpp_cle(2)   -> concat join to RPSNUM_PRN(11)
    #   pfs_adl_num(7) || pfs_adl_cle(2)   -> concat join to CABADL_PRA(9)
    #   pps_num(11)                        -> direct join to NORPPS_PIJ(11)
    praticiens = []
    for i in range(NUM_PRATICIENS):
        pfs_pfs_num = f"{random.randint(10**7, 10**8 - 1)}"        # 8 digits
        pfs_pfs_cle = f"{random.randint(0, 9)}"                    # 1 digit
        pfs_rpp_num = f"{random.randint(10**8, 10**9 - 1)}"        # 9 digits
        pfs_rpp_cle = f"{random.randint(10, 99)}"                  # 2 digits
        pfs_adl_num = f"{random.randint(10**6, 10**7 - 1)}"        # 7 digits
        pfs_adl_cle = f"{random.randint(10, 99)}"                  # 2 digits
        pps_num = f"{random.randint(10**10, 10**11 - 1)}"          # 11 digits (distinct id system, cf. RF_PSC_R/VPIJ)
        praticiens.append({
            "pfs_pfs_num": pfs_pfs_num,
            "pfs_pfs_cle": pfs_pfs_cle,
            "pfs_rpp_num": pfs_rpp_num,
            "pfs_rpp_cle": pfs_rpp_cle,
            "pfs_adl_num": pfs_adl_num,
            "pfs_adl_cle": pfs_adl_cle,
            "pps_num": pps_num,
            "sta_pfs_num": f"{random.randint(1000000, 9999999)}",
            "pfs_pra_spe": random.choice(["01", "12", "03", "09"]),
            "exc_exc_nat": random.choice(["00", "01", "07", "09"]),
        })

    da_pra_r = pd.DataFrame([{
        "pfs_pfs_num": p["pfs_pfs_num"],
        "sta_pfs_num": p["sta_pfs_num"],
        "pfs_pra_spe": p["pfs_pra_spe"],
        "exc_exc_nat": p["exc_exc_nat"],
        "dte_ann_trt": "2007",
        "dte_moi_fin": "12",
    } for p in praticiens])
    log.info(f"  DA_PRA_R: {len(da_pra_r)} rows")

    rf_pfs_r = pd.DataFrame([{
        "pfs_rpp_num": p["pfs_rpp_num"],
        "pfs_rpp_cle": p["pfs_rpp_cle"],
        "sta_pfs_num": p["sta_pfs_num"],
        "pfs_pfs_num": p["pfs_pfs_num"],
        "pfs_pfs_cle": p["pfs_pfs_cle"],
        "pfs_adl_num": p["pfs_adl_num"],
        "pfs_adl_cle": p["pfs_adl_cle"],
    } for p in praticiens])
    log.info(f"  RF_PFS_R: {len(rf_pfs_r)} rows")

    rf_psc_r = pd.DataFrame([{
        "pst_pps_num": p["pps_num"],
        "psc_pps_num": p["pps_num"] if random.random() < 0.3 else f"{random.randint(10**10, 10**11 - 1)}",
        "pst_pro_cod": random.choice(["10", "21", "50"]),
        "pst_fct_cod": random.choice(["A", "B", "C"]),
        "psc_pro_cod": random.choice(["10", "21", "50"]),
        "psc_fct_cod": random.choice(["A", "B", "C"]),
    } for p in praticiens])
    log.info(f"  RF_PSC_R: {len(rf_psc_r)} rows")

    # ---------------------------------------------------------------
    # Erasme (Dijon) — fact tables referencing the same practitioner identities
    # ---------------------------------------------------------------
    vact_rows = []
    for i in range(NUM_VACT):
        p = random.choice(praticiens)
        use_repeat = random.random() < 0.4  # 40% of rows reuse a repeated date/benef for hash determinism test
        vact_rows.append({
            "exenum_act": p["pfs_pfs_num"],
            "exndrd_act": random.choice(REPEATED_EXNDRD_ACT) if use_repeat else _rand_date(2017, 2017),
            "prsnat_act": random.choice(["01", "02", "03"]),
            "benidf_act": random.choice(REPEATED_BENIDF_ACT) if use_repeat else f"BEN{random.randint(1000, 9999)}",
            "paimnt_act": round(random.uniform(15, 350), 2),
            "caiexe_act": random.choice(CAISSES),
            "assmac_act": f"{random.randint(1, 2)}{random.randint(10**11, 10**12 - 1)}",
            "asscle_act": f"{random.randint(0, 99):02d}",
        })
    vact = pd.DataFrame(vact_rows)
    log.info(f"  VACT: {len(vact)} rows")

    vprn_bdo_rows = []
    for i in range(NUM_VPRN_BDO):
        p = random.choice(praticiens)
        d1 = _rand_date(2017, 2017)
        d2 = d1 + timedelta(days=random.randint(1, 30))
        vprn_bdo_rows.append({
            "rpsnum_prn": p["pfs_rpp_num"] + p["pfs_rpp_cle"],
            "prenum_prn": p["pfs_pfs_num"] + p["pfs_pfs_cle"],
            "prnnat_prn": random.choice(["01", "02"]),
            "prndsd_prn": d1,
            "prndsf_prn": d2,
            "gescai_prn": random.choice(CAISSES),
            "assmac_prn": f"{random.randint(1, 2)}{random.randint(10**11, 10**12 - 1)}",
            "liearc_prn": fake.bothify(text="ARCH-########-??"),
        })
    vprn_bdo = pd.DataFrame(vprn_bdo_rows)
    log.info(f"  VPRN_BDO: {len(vprn_bdo)} rows")

    vpra_rows = []
    for i in range(NUM_VPRA):
        p = random.choice(praticiens)
        vpra_rows.append({
            "pranum_pra": p["pfs_pfs_num"],
            "cabadl_pra": p["pfs_adl_num"] + p["pfs_adl_cle"],
            "agecls_pra": random.choice(["", "1", "2", "3", "4", "5"]),
            "pracai_pra": random.choice(CAISSES),
            "telnum_pra": fake.phone_number()[:15],
        })
    vpra = pd.DataFrame(vpra_rows)
    log.info(f"  VPRA: {len(vpra)} rows")

    vpij_rows = []
    for i in range(NUM_VPIJ):
        p = random.choice(praticiens)
        vpij_rows.append({
            "norpps_pij": p["pps_num"],
            "remmnt_pij": round(random.uniform(20, 900), 2) if random.random() > 0.05 else None,
            "caiorg_pij": random.choice(CAISSES),
            "macben_pij": f"{random.randint(1, 2)}{random.randint(10**11, 10**12 - 1)}",
            "cleben_pij": f"{random.randint(0, 99):02d}",
        })
    vpij = pd.DataFrame(vpij_rows)
    log.info(f"  VPIJ: {len(vpij)} rows")

    return {
        "DA_PRA_R": da_pra_r,
        "RF_PFS_R": rf_pfs_r,
        "RF_PSC_R": rf_psc_r,
        "VACT": vact,
        "VPRN_BDO": vprn_bdo,
        "VPRA": vpra,
        "VPIJ": vpij,
    }


# --- Upload (parallel INSERT via trino/sqlalchemy) ---
_BATCH = 200  # rows per INSERT statement


def _val(v):
    """Convert a Python value to a Trino SQL literal."""
    if v is None:
        return "NULL"
    if isinstance(v, (bool, np.bool_)):
        return "true" if v else "false"
    if isinstance(v, datetime):
        return f"TIMESTAMP '{v.strftime('%Y-%m-%d %H:%M:%S')}'"
    if isinstance(v, date):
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
        engine = create_engine(
            f"trino://{user}:{password}@{host}:{port}/{catalog}",
            connect_args={"http_scheme": "https"},
        )
        full = f'"{catalog}"."{schema}"."{table.lower()}"'
        cols = df.columns.tolist()
        rows = df.where(pd.notnull(df), None).to_dict(orient="records")
        n = (len(rows) + _BATCH - 1) // _BATCH

        with engine.connect() as conn:
            for i in range(n):
                chunk = rows[i * _BATCH:(i + 1) * _BATCH]
                values = ", ".join(
                    "(" + ", ".join(_val(row[c]) for c in cols) + ")"
                    for row in chunk
                )
                conn.execute(text(f"INSERT INTO {full} VALUES {values}"))

        return {"schema": schema, "table": table, "status": "ok", "rows": len(df)}
    except Exception as e:
        return {"schema": schema, "table": table, "status": "error", "error": str(e)}


def upload(args, tables):
    """tables: dict {table_name: df} from generate_data(), full (unsplit) data.
    Evreux tables upload as-is to args.schema_evreux; each Erasme table is split
    by caisse group (TABLE_CAISSE_COL) into its erasme1..4 schema before upload."""
    jobs = {}  # (schema, table) -> df
    for table, df in tables.items():
        if TABLE_SITE[table] == "evreux":
            jobs[(args.schema_evreux, table)] = df
        else:
            caisse_col = TABLE_CAISSE_COL[table]
            for schema in ERASME_SCHEMAS:
                caisses = [c for c, s in CAISSE_TO_ERASME.items() if s == schema]
                jobs[(schema, table)] = df[df[caisse_col].isin(caisses)].reset_index(drop=True)

    workers = min(4, len(jobs))
    log.info(f"Uploading {len(jobs)} table x schema combinations ({workers} workers)...")
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {
            ex.submit(_upload_one, args.host, args.port, args.user, args.password,
                      args.catalog, schema, table, df): (schema, table)
            for (schema, table), df in jobs.items()
        }
        for f in as_completed(futs):
            r = f.result()
            if r["status"] == "ok":
                log.info(f"  OK {r['schema']}.{r['table']}: {r['rows']} rows")
            else:
                log.error(f"  ERROR {r['schema']}.{r['table']}: {r['error']}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Generate and load CNAM CoeurDATA BIAC demo dataset.")
    p.add_argument("--host", required=True, help="Starburst hostname")
    p.add_argument("--port", default="443", help="Starburst port")
    p.add_argument("--user", required=True, help="Starburst username")
    p.add_argument("--password", required=True, help="Starburst password")
    p.add_argument("--catalog", default="postgres", help="Target catalog (raw layer — e.g. postgres)")
    p.add_argument("--schema-evreux", default="sniiram_evreux", help="Target schema for the SNIIRAM (Evreux) tables")
    p.add_argument("--teardown", action="store_true", help="Drop the Evreux schema + the 4 erasme1..4 schemas and all tables, then exit")
    args = p.parse_args()

    if args.teardown:
        teardown(args)
    else:
        setup(args)
        tables = generate_data()
        upload(args, tables)
        log.info("Done. Raw data available at %s.%s and %s.{%s}",
                  args.catalog, args.schema_evreux, args.catalog, ",".join(ERASME_SCHEMAS))
