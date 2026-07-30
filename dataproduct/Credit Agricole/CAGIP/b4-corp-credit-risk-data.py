"""
b4-corp-credit-risk-data.py — Starburst demo dataset loader

Domain  : Crédit Agricole — BALE IV Corporate Credit Risk
Cluster : iceberg.bale_iv_raw (7 tables Parquet/Iceberg)

Volumes:
  corp_det_exposure          500 rows  (125 exposures × 4 closing_dates)
  corp_calculation           500 rows  (1 per exposure row)
  counterparty_data_vertical 200 rows  (50 counterparties × 4 closing_dates)
  corp_exposure_counterparty ~620 rows
  corp_mitigant               80 rows  (20 mitigants × 4 closing_dates)
  corp_counterparty_mitigant  ~60 rows
  corp_provision_exposure      50 rows

Usage:
    pip install pandas faker trino sqlalchemy numpy

    python b4-corp-credit-risk-data.py --env dataproduct/servers/.env.pga

    python b4-corp-credit-risk-data.py \\
        --host ai-workshop.enablement.starburstdata.net \\
        --user pascal.gasp --password *** \\
        --catalog iceberg --schema bale_iv_raw \\
        --s3-base s3://pascal-gasp-april2025/iceberg/demo/bale_iv_raw

Teardown:
    python b4-corp-credit-risk-data.py --env dataproduct/servers/.env.pga --teardown
"""
import argparse
import logging
import random
from datetime import date

import numpy as np
import pandas as pd
from faker import Faker
from sqlalchemy import create_engine, text

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)

fake = Faker("fr_FR")
random.seed(42)
np.random.seed(42)

# ---------------------------------------------------------------------------
# Universe
# ---------------------------------------------------------------------------
N_COUNTERPARTIES = 50
N_EXPOSURES = 125
N_UNIQUE_MITIGANTS = 20
N_PROVISIONS = 50
PCT_DEFAULT = 0.08
ENT_IDS = [1001, 1002, 1003]
BAAPIDS = ["BAAP001", "BAAP002"]
CLOSING_DATES = [date(2024, 3, 31), date(2024, 6, 30), date(2024, 9, 30), date(2024, 12, 31)]

# ---------------------------------------------------------------------------
# Reference enumerations
# ---------------------------------------------------------------------------
RISK_TYPES       = ["bilan", "hors_bilan_confirme", "hors_bilan_revocable", "repo", "derive"]
RISK_WEIGHTS     = [0.60, 0.20, 0.10, 0.07, 0.03]

CALC_MODES       = ["IRB_AVANCE", "IRB_FONDATION", "STANDARD"]
CALC_MODE_W      = [0.70, 0.20, 0.10]
CALC_CDS         = {"IRB_AVANCE": "IRB-A_CORP", "IRB_FONDATION": "IRB-F_CORP", "STANDARD": "STD_CORP"}
WTG_METHD_CDS    = {"IRB_AVANCE": "IRB_AVANCE", "IRB_FONDATION": "IRB_FONDATION", "STANDARD": "STANDARD"}

ACTOR_TYPES      = ["GE", "ETI", "PME", "TPE", "collectivite_locale", "etablissement_credit"]
ACTOR_W          = [0.15, 0.25, 0.35, 0.10, 0.08, 0.07]

INTERNAL_GRADES  = ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-"]
GRADE_W          = [0.06, 0.11, 0.13, 0.16, 0.18, 0.15, 0.10, 0.07, 0.04]

BDF_RATINGS      = ["3++", "3+", "3", "4+", "4", "5+", "5", "6", "7", "8", "X"]
BDF_W            = [0.05, 0.08, 0.12, 0.15, 0.18, 0.15, 0.12, 0.08, 0.04, 0.02, 0.01]

MOODYS_RATINGS   = ["Aaa","Aa1","Aa2","Aa3","A1","A2","A3",
                    "Baa1","Baa2","Baa3","Ba1","Ba2","Ba3",
                    "B1","B2","B3","Caa1", None]
MOODYS_W         = [0.01,0.02,0.02,0.03,0.05,0.06,0.06,
                    0.08,0.08,0.07,0.05,0.04,0.03,
                    0.02,0.01,0.01,0.005, 0.295]

BASEL_PTFS       = ["corporate", "souverain", "etablissement", "clientele_de_detail"]
BASEL_W          = [0.75, 0.08, 0.10, 0.07]

RTG_AGENCIES     = ["SandP", "Moodys", "Fitch", "BDF"]
RTG_AGENCY_W     = [0.25, 0.25, 0.20, 0.30]

COUNTRIES        = ["FR","DE","IT","ES","GB","US","NL","BE","LU","CH","PT","PL","AT"]
COUNTRY_W        = [0.55,0.10,0.08,0.06,0.05,0.04,0.03,0.03,0.02,0.01,0.01,0.01,0.01]

# ---------------------------------------------------------------------------
# DDL
# ---------------------------------------------------------------------------
DDL_TABLES = {
    "corp_det_exposure": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.corp_det_exposure (
            closing_date     DATE,
            det_exposure_id  VARCHAR,
            ead_amt          DECIMAL(22, 4),
            ead_euro_amt     DECIMAL(22, 4),
            risk_type_cd     VARCHAR,
            ent_id           BIGINT,
            baapid           VARCHAR,
            gross_expo       DECIMAL(22, 4)
        ) WITH (
            format         = 'PARQUET',
            format_version = 2,
            location       = '{s3_base}/CORP_DET_EXPOSURE',
            partitioning   = ARRAY['ent_id', 'baapid']
        )""",
    "corp_calculation": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.corp_calculation (
            closing_date       DATE,
            det_exposure_id_fk VARCHAR,
            calculation_mode   VARCHAR,
            cap                VARCHAR,
            lgd_unsecured      DECIMAL(10, 5),
            ccf_calculated     DECIMAL(10, 5),
            gross_expo_ccr     DECIMAL(22, 4),
            sme_factor         DECIMAL(7, 6),
            rw_curve           DECIMAL(10, 0),
            wtg_rate_bfr_pi    DECIMAL(9, 7),
            wtg_methd_cd       VARCHAR,
            risk_wtg_cd        DECIMAL(9, 7),
            pd_cpy_init        DECIMAL(8, 7),
            eff_maturty_val    DECIMAL(11, 4),
            init_solvcy_base   DECIMAL(22, 4),
            gross_expo         DOUBLE,
            ent_id             BIGINT,
            baapid             VARCHAR,
            calculation_cd     VARCHAR
        ) WITH (
            format         = 'PARQUET',
            format_version = 2,
            location       = '{s3_base}/CORP_CALCULATION',
            partitioning   = ARRAY['ent_id', 'baapid', 'calculation_cd']
        )""",
    "corp_exposure_counterparty": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.corp_exposure_counterparty (
            det_exposure_id_fk VARCHAR,
            counterparty_id_fk VARCHAR,
            closing_date       DATE,
            ent_id             BIGINT,
            baapid             VARCHAR,
            cpy_role           VARCHAR
        ) WITH (
            format         = 'PARQUET',
            format_version = 2,
            location       = '{s3_base}/CORP_EXPOSURE_COUNTERPARTY',
            partitioning   = ARRAY['ent_id', 'baapid']
        )""",
    "corp_mitigant": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.corp_mitigant (
            mitigant_id              VARCHAR,
            mitigant_orignl_euro_amt DECIMAL(22, 4),
            ent_id                   BIGINT,
            baapid                   VARCHAR,
            closing_date             DATE
        ) WITH (
            format         = 'PARQUET',
            format_version = 2,
            location       = '{s3_base}/CORP_MITIGANT',
            partitioning   = ARRAY['ent_id', 'baapid']
        )""",
    "corp_counterparty_mitigant": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.corp_counterparty_mitigant (
            mitigant_id_fk     VARCHAR,
            counterparty_id_fk VARCHAR,
            ent_id             BIGINT,
            baapid             VARCHAR
        ) WITH (
            format         = 'PARQUET',
            format_version = 2,
            location       = '{s3_base}/CORP_COUNTERPARTY_MITIGANT',
            partitioning   = ARRAY['ent_id', 'baapid']
        )""",
    "counterparty_data_vertical": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.counterparty_data_vertical (
            prty_short_name       VARCHAR,
            prty_long_name        VARCHAR,
            actor_type_cd         VARCHAR,
            rtg_agncy_cd          VARCHAR,
            intrnl_risk_grade_val VARCHAR,
            monthly_rating_bdf    VARCHAR,
            trnvr_amt             DECIMAL(22, 4),
            turnover_cur          VARCHAR,
            risk_ctry_cd          VARCHAR,
            resid_ctry_cpy        VARCHAR,
            cntpty_qty            BIGINT,
            monthly_rating_moodys VARCHAR,
            basel_cpy_ptf         VARCHAR,
            def_date              DATE,
            closing_date          DATE,
            counterparty_id       VARCHAR,
            sme_factor            DECIMAL(7, 6),
            ent_id                BIGINT,
            baapid                VARCHAR
        ) WITH (
            format         = 'PARQUET',
            format_version = 2,
            location       = '{s3_base}/COUNTERPARTY_DATA_VERTICAL',
            partitioning   = ARRAY['ent_id', 'baapid']
        )""",
    "corp_provision_exposure": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.corp_provision_exposure (
            provision_exposure_id VARCHAR,
            det_exposure_id_fk    VARCHAR,
            ent_id                BIGINT,
            baapid                VARCHAR
        ) WITH (
            format         = 'PARQUET',
            format_version = 2,
            location       = '{s3_base}/CORP_PROVISION_EXPOSURE',
            partitioning   = ARRAY['ent_id', 'baapid']
        )""",
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _wc(choices, weights):
    return random.choices(choices, weights=weights, k=1)[0]


def _load_env(path):
    cfg = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip().strip('"').strip("'")
    return cfg


def _engine(host, port, user, password, catalog, schema):
    url = (
        f"trino://{user}:{password}@{host}:{port}/{catalog}/{schema}"
        "?protocol=https&requests_kwargs=%7B%22verify%22%3A+false%7D"
    )
    return create_engine(url)


def _val(v):
    """Format a Python value for inclusion in a Trino VALUES clause."""
    if v is None:
        return "NULL"
    try:
        if pd.isna(v):
            return "NULL"
    except (TypeError, ValueError):
        pass
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, pd.Timestamp):
        return f"DATE '{v.date()}'"
    if isinstance(v, date):
        return f"DATE '{v}'"
    if isinstance(v, str):
        return "'" + v.replace("'", "''") + "'"
    return str(v)


def _chunk_insert(engine, fqn, df, chunk_size=200):
    cols = [c for c in df.columns if not c.startswith("_")]
    df = df[cols]
    total = len(df)
    for i in range(0, total, chunk_size):
        chunk = df.iloc[i: i + chunk_size]
        rows = ["(" + ", ".join(_val(v) for v in row) + ")"
                for row in chunk.itertuples(index=False, name=None)]
        sql = f"INSERT INTO {fqn} VALUES {', '.join(rows)}"
        with engine.connect() as conn:
            conn.execute(text(sql))
        log.info("  %s: %d/%d rows", fqn.split(".")[-1], min(i + chunk_size, total), total)


# ---------------------------------------------------------------------------
# Data generators
# ---------------------------------------------------------------------------
def _make_ead():
    return round(float(np.random.lognormal(mean=15.0, sigma=1.5)), 4)


def _make_pd(is_default=False):
    if is_default:
        return round(min(random.uniform(0.50, 0.9999999), 0.9999999), 7)
    return round(min(float(np.random.lognormal(mean=-4.5, sigma=0.8)), 0.9999999), 7)


def _make_lgd():
    return round(random.uniform(0.25, 0.75), 5)


def _make_ccf(risk_type):
    if risk_type == "bilan":
        return round(random.uniform(0.95, 1.0), 5)
    if risk_type == "hors_bilan_confirme":
        return round(random.uniform(0.50, 1.0), 5)
    if risk_type == "hors_bilan_revocable":
        return round(random.uniform(0.0, 0.40), 5)
    return round(random.uniform(0.0, 1.0), 5)


def _make_rw(calc_mode):
    if calc_mode == "STANDARD":
        return float(random.choice([75, 100, 150]))
    return float(max(5, min(150, round(random.uniform(10, 130)))))


def gen_universe():
    partitions = [(e, b) for e in ENT_IDS for b in BAAPIDS]
    n_default = max(1, round(N_COUNTERPARTIES * PCT_DEFAULT))

    cpy_ids = [f"CPY-{i:04d}" for i in range(1, N_COUNTERPARTIES + 1)]
    default_ids = set(random.sample(cpy_ids, n_default))

    counterparties = []
    for idx, cid in enumerate(cpy_ids):
        ent_id, baapid = partitions[idx % len(partitions)]
        actor = _wc(ACTOR_TYPES, ACTOR_W)
        is_sme = actor in ("PME", "TPE")
        is_def = cid in default_ids
        country = _wc(COUNTRIES, COUNTRY_W)
        counterparties.append({
            "counterparty_id": cid,
            "ent_id": ent_id,
            "baapid": baapid,
            "_is_default": is_def,
            "_is_sme": is_sme,
            "prty_short_name": fake.last_name().upper() + " " + fake.company_suffix(),
            "prty_long_name": fake.company(),
            "actor_type_cd": actor,
            "rtg_agncy_cd": _wc(RTG_AGENCIES, RTG_AGENCY_W),
            "intrnl_risk_grade_val": "D" if is_def else _wc(INTERNAL_GRADES, GRADE_W),
            "monthly_rating_bdf": "P" if is_def else _wc(BDF_RATINGS, BDF_W),
            "trnvr_amt": round(float(np.random.lognormal(14.5 if is_sme else 18.5, 1.5)), 4),
            "turnover_cur": "EUR",
            "risk_ctry_cd": country,
            "resid_ctry_cpy": country,
            "cntpty_qty": random.randint(1, 5) if is_sme else random.randint(1, 50),
            "monthly_rating_moodys": "D" if is_def else _wc(MOODYS_RATINGS, MOODYS_W),
            "basel_cpy_ptf": _wc(BASEL_PTFS, BASEL_W),
            "def_date": date(random.randint(2022, 2023), random.randint(1, 12), 1) if is_def else None,
            "sme_factor": 0.761900 if is_sme else 1.000000,
        })

    exposures = []
    exp_ids = [f"EXP-{i:05d}" for i in range(1, N_EXPOSURES + 1)]
    for idx, eid in enumerate(exp_ids):
        ent_id, baapid = partitions[idx % len(partitions)]
        exposures.append({
            "det_exposure_id": eid,
            "ent_id": ent_id,
            "baapid": baapid,
            "_risk_type": _wc(RISK_TYPES, RISK_WEIGHTS),
            "_calc_mode": _wc(CALC_MODES, CALC_MODE_W),
        })

    return counterparties, exposures


def gen_counterparty_data_vertical(counterparties):
    rows = []
    for cdt in CLOSING_DATES:
        for c in counterparties:
            rows.append({
                "prty_short_name": c["prty_short_name"],
                "prty_long_name": c["prty_long_name"],
                "actor_type_cd": c["actor_type_cd"],
                "rtg_agncy_cd": c["rtg_agncy_cd"],
                "intrnl_risk_grade_val": c["intrnl_risk_grade_val"],
                "monthly_rating_bdf": c["monthly_rating_bdf"],
                "trnvr_amt": c["trnvr_amt"],
                "turnover_cur": c["turnover_cur"],
                "risk_ctry_cd": c["risk_ctry_cd"],
                "resid_ctry_cpy": c["resid_ctry_cpy"],
                "cntpty_qty": c["cntpty_qty"],
                "monthly_rating_moodys": c["monthly_rating_moodys"],
                "basel_cpy_ptf": c["basel_cpy_ptf"],
                "def_date": c["def_date"],
                "closing_date": cdt,
                "counterparty_id": c["counterparty_id"],
                "sme_factor": c["sme_factor"],
                "ent_id": c["ent_id"],
                "baapid": c["baapid"],
            })
    return pd.DataFrame(rows)


def gen_corp_det_exposure(exposures):
    rows = []
    for cdt in CLOSING_DATES:
        for e in exposures:
            ead = _make_ead()
            rows.append({
                "closing_date": cdt,
                "det_exposure_id": e["det_exposure_id"],
                "ead_amt": ead,
                "ead_euro_amt": ead,
                "risk_type_cd": e["_risk_type"],
                "ent_id": e["ent_id"],
                "baapid": e["baapid"],
                "gross_expo": round(ead * random.uniform(1.0, 1.30), 4),
            })
    return pd.DataFrame(rows)


def gen_corp_calculation(exposures, df_exp):
    exp_map = {}
    for _, row in df_exp.iterrows():
        exp_map[(row["det_exposure_id"], row["closing_date"])] = row

    rows = []
    for cdt in CLOSING_DATES:
        for e in exposures:
            exp = exp_map.get((e["det_exposure_id"], cdt), {})
            calc_mode = e["_calc_mode"]
            risk_type = e["_risk_type"]
            ccf = _make_ccf(risk_type)
            pd_val = _make_pd()
            lgd = _make_lgd()
            rw = _make_rw(calc_mode)
            gross = float(exp.get("gross_expo", _make_ead()))
            ead = float(exp.get("ead_euro_amt", gross))
            is_sme = random.random() < 0.30
            rows.append({
                "closing_date": cdt,
                "det_exposure_id_fk": e["det_exposure_id"],
                "calculation_mode": calc_mode,
                "cap": random.choice(["OUI", "NON"]),
                "lgd_unsecured": lgd,
                "ccf_calculated": ccf,
                "gross_expo_ccr": round(gross * ccf * 0.1 if risk_type == "derive" else 0.0, 4),
                "sme_factor": 0.761900 if is_sme else 1.000000,
                "rw_curve": rw,
                "wtg_rate_bfr_pi": round(rw / 100 * 0.98, 7),
                "wtg_methd_cd": WTG_METHD_CDS[calc_mode],
                "risk_wtg_cd": round(rw / 100, 7),
                "pd_cpy_init": pd_val,
                "eff_maturty_val": round(random.uniform(0.5, 5.0), 4) if calc_mode != "STANDARD" else 2.5000,
                "init_solvcy_base": round(ead * ccf, 4),
                "gross_expo": gross,
                "ent_id": e["ent_id"],
                "baapid": e["baapid"],
                "calculation_cd": CALC_CDS[calc_mode],
            })
    return pd.DataFrame(rows)


def gen_corp_exposure_counterparty(exposures, counterparties):
    cpy_by_part = {}
    for c in counterparties:
        cpy_by_part.setdefault((c["ent_id"], c["baapid"]), []).append(c["counterparty_id"])

    rows = []
    for cdt in CLOSING_DATES:
        for e in exposures:
            pool = cpy_by_part.get((e["ent_id"], e["baapid"]), [])
            if not pool:
                continue
            n = random.choices([1, 2], weights=[0.80, 0.20])[0]
            chosen = random.sample(pool, min(n, len(pool)))
            for i, cid in enumerate(chosen):
                rows.append({
                    "det_exposure_id_fk": e["det_exposure_id"],
                    "counterparty_id_fk": cid,
                    "closing_date": cdt,
                    "ent_id": e["ent_id"],
                    "baapid": e["baapid"],
                    "cpy_role": "emprunteur" if i == 0 else "garant",
                })
    return pd.DataFrame(rows)


def gen_corp_mitigant(counterparties):
    partitions = [(e, b) for e in ENT_IDS for b in BAAPIDS]
    mit_list = []
    for idx in range(1, N_UNIQUE_MITIGANTS + 1):
        ent_id, baapid = partitions[idx % len(partitions)]
        mit_list.append({
            "_mit_id": f"MIT-{idx:04d}",
            "ent_id": ent_id,
            "baapid": baapid,
        })

    # Assign counterparties from same partition
    cpy_by_part = {}
    for c in counterparties:
        cpy_by_part.setdefault((c["ent_id"], c["baapid"]), []).append(c["counterparty_id"])

    mitigant_rows = []
    junction_rows = []
    for m in mit_list:
        for cdt in CLOSING_DATES:
            mitigant_rows.append({
                "mitigant_id": m["_mit_id"],
                "mitigant_orignl_euro_amt": round(float(np.random.lognormal(13.5, 1.2)), 4),
                "ent_id": m["ent_id"],
                "baapid": m["baapid"],
                "closing_date": cdt,
            })
        pool = cpy_by_part.get((m["ent_id"], m["baapid"]), [])
        n_links = random.randint(2, min(4, len(pool))) if pool else 0
        for cid in random.sample(pool, n_links):
            junction_rows.append({
                "mitigant_id_fk": m["_mit_id"],
                "counterparty_id_fk": cid,
                "ent_id": m["ent_id"],
                "baapid": m["baapid"],
            })

    return pd.DataFrame(mitigant_rows), pd.DataFrame(junction_rows)


def gen_corp_provision_exposure(exposures):
    chosen = random.sample(exposures, N_PROVISIONS)
    rows = []
    for idx, e in enumerate(chosen, 1):
        rows.append({
            "provision_exposure_id": f"PROV-{idx:04d}",
            "det_exposure_id_fk": e["det_exposure_id"],
            "ent_id": e["ent_id"],
            "baapid": e["baapid"],
        })
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# DDL + Upload
# ---------------------------------------------------------------------------
def create_schema(engine, catalog, schema):
    with engine.connect() as conn:
        conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}"))
    log.info("Schema %s.%s ready.", catalog, schema)


def create_tables(engine, catalog, schema, s3_base):
    for name, tpl in DDL_TABLES.items():
        ddl = tpl.format(catalog=catalog, schema=schema, s3_base=s3_base)
        with engine.connect() as conn:
            conn.execute(text(ddl))
        log.info("Table %s.%s.%s created.", catalog, schema, name)


def drop_tables(engine, catalog, schema):
    for name in DDL_TABLES:
        with engine.connect() as conn:
            conn.execute(text(f"DROP TABLE IF EXISTS {catalog}.{schema}.{name}"))
        log.info("Dropped %s.%s.%s", catalog, schema, name)
    with engine.connect() as conn:
        conn.execute(text(f"DROP SCHEMA IF EXISTS {catalog}.{schema}"))
    log.info("Dropped schema %s.%s", catalog, schema)


def upload(engine, catalog, schema, df, table_name):
    fqn = f"{catalog}.{schema}.{table_name}"
    log.info("Uploading %d rows → %s", len(df), fqn)
    _chunk_insert(engine, fqn, df)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def parse_args():
    p = argparse.ArgumentParser(description="BALE IV demo data loader")
    p.add_argument("--env", help="Path to .env.<cluster> file")
    p.add_argument("--host")
    p.add_argument("--port", type=int, default=443)
    p.add_argument("--user")
    p.add_argument("--password")
    p.add_argument("--catalog", default="iceberg")
    p.add_argument("--schema", default="bale_iv_raw")
    p.add_argument("--s3-base", default="s3://pascal-gasp-april2025/iceberg/demo/bale_iv_raw")
    p.add_argument("--teardown", action="store_true")
    return p.parse_args()


def main():
    args = parse_args()

    if args.env:
        cfg = _load_env(args.env)
        host = cfg.get("SB_HOST", args.host)
        port = int(cfg.get("SB_PORT", args.port))
        user = cfg.get("SB_USER", args.user)
        password = cfg.get("SB_PASSWORD", args.password)
        base = cfg.get("SB_DATASET_LOCATION_BASE", "").rstrip("/")
        s3_base = (base + "/bale_iv_raw") if base else args.s3_base
    else:
        host, port, user, password, s3_base = (
            args.host, args.port, args.user, args.password, args.s3_base
        )

    catalog, schema = args.catalog, args.schema
    engine = _engine(host, port, user, password, catalog, schema)

    if args.teardown:
        log.info("=== TEARDOWN ===")
        drop_tables(engine, catalog, schema)
        return

    log.info("=== BALE IV data loader — %s ===", host)
    log.info("Target: %s.%s  |  S3: %s", catalog, schema, s3_base)

    create_schema(engine, catalog, schema)
    create_tables(engine, catalog, schema, s3_base)

    log.info("Generating synthetic data...")
    counterparties, exposures = gen_universe()

    df_cpy  = gen_counterparty_data_vertical(counterparties)
    df_exp  = gen_corp_det_exposure(exposures)
    df_calc = gen_corp_calculation(exposures, df_exp)
    df_ec   = gen_corp_exposure_counterparty(exposures, counterparties)
    df_mit, df_cpm = gen_corp_mitigant(counterparties)
    df_prov = gen_corp_provision_exposure(exposures)

    upload(engine, catalog, schema, df_cpy,  "counterparty_data_vertical")
    upload(engine, catalog, schema, df_exp,  "corp_det_exposure")
    upload(engine, catalog, schema, df_calc, "corp_calculation")
    upload(engine, catalog, schema, df_ec,   "corp_exposure_counterparty")
    upload(engine, catalog, schema, df_mit,  "corp_mitigant")
    upload(engine, catalog, schema, df_cpm,  "corp_counterparty_mitigant")
    upload(engine, catalog, schema, df_prov, "corp_provision_exposure")

    log.info("=== Done ===")
    for df, name in [
        (df_cpy,  "counterparty_data_vertical"),
        (df_exp,  "corp_det_exposure"),
        (df_calc, "corp_calculation"),
        (df_ec,   "corp_exposure_counterparty"),
        (df_mit,  "corp_mitigant"),
        (df_cpm,  "corp_counterparty_mitigant"),
        (df_prov, "corp_provision_exposure"),
    ]:
        log.info("  %-35s %d rows", name, len(df))


if __name__ == "__main__":
    main()
