"""
radar-expositions-credit-data.py
Synthetic RADAR credit exposure dataset — CACIB demo (Starburst hot/cold pattern).

Requires: pip install pandas faker trino sqlalchemy

Pattern:
  radar_hot.expositions_credit   — ASOF >= today-2y  (annee_asof >= year(current_date)-2)
  radar_cold.expositions_credit  — ASOF <  today-2y  (annee_asof <  year(current_date)-2)
  radar_demo.v_expositions       — UNION ALL view with tier column

Usage:
  python radar-expositions-credit-data.py \\
    --host <host> --user <user> --password <password> \\
    --catalog iceberg \\
    --location-base s3://bucket/cacib/radar/

Teardown:
  python radar-expositions-credit-data.py \\
    --host <host> --user <user> --password <password> \\
    --catalog iceberg --teardown
"""

import argparse
import logging
import random
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import date, timedelta

import numpy as np
import pandas as pd
from faker import Faker
from sqlalchemy import create_engine, text

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)
fake = Faker("fr_FR")
random.seed(42)
np.random.seed(42)

# ── Volumes ──────────────────────────────────────────────────────────────────
NUM_CONTREPARTIES = 5_000
NUM_HOT_ROWS      = 100_000
NUM_COLD_ROWS     = 500_000

# ── Reference data ───────────────────────────────────────────────────────────
PAYS = [
    ("FR","France","Europe de l'Ouest","EU","AA"),
    ("DE","Allemagne","Europe de l'Ouest","EU","AAA"),
    ("US","États-Unis","Amérique du Nord","G10","AA+"),
    ("GB","Royaume-Uni","Europe de l'Ouest","G10","AA"),
    ("IT","Italie","Europe de l'Ouest","EU","BBB"),
    ("ES","Espagne","Europe de l'Ouest","EU","A-"),
    ("NL","Pays-Bas","Europe de l'Ouest","EU","AAA"),
    ("BE","Belgique","Europe de l'Ouest","EU","AA-"),
    ("CH","Suisse","Europe de l'Ouest","G10","AAA"),
    ("JP","Japon","Asie-Pacifique","G10","A+"),
    ("CN","Chine","Asie-Pacifique","Emerging","A+"),
    ("BR","Brésil","Amérique Latine","Emerging","BB-"),
    ("AE","Émirats Arabes Unis","Moyen-Orient","Emerging","AA-"),
    ("SG","Singapour","Asie-Pacifique","Emerging","AAA"),
    ("LU","Luxembourg","Europe de l'Ouest","EU","AAA"),
    ("PL","Pologne","Europe de l'Est","EU","A-"),
    ("IN","Inde","Asie-Pacifique","Emerging","BBB-"),
    ("MX","Mexique","Amérique Latine","Emerging","BBB"),
    ("KR","Corée du Sud","Asie-Pacifique","Emerging","AA"),
    ("AU","Australie","Asie-Pacifique","G10","AAA"),
    ("CA","Canada","Amérique du Nord","G10","AAA"),
    ("SE","Suède","Europe du Nord","EU","AAA"),
    ("NO","Norvège","Europe du Nord","G10","AAA"),
    ("DK","Danemark","Europe du Nord","EU","AAA"),
    ("AT","Autriche","Europe de l'Ouest","EU","AA+"),
    ("PT","Portugal","Europe de l'Ouest","EU","BBB"),
    ("GR","Grèce","Europe de l'Ouest","EU","BB+"),
    ("HU","Hongrie","Europe de l'Est","EU","BB+"),
    ("CZ","Rép. Tchèque","Europe de l'Est","EU","AA-"),
    ("RO","Roumanie","Europe de l'Est","EU","BB+"),
    ("TR","Turquie","Moyen-Orient","Emerging","B"),
    ("ZA","Afrique du Sud","Afrique","Emerging","BB-"),
    ("SA","Arabie Saoudite","Moyen-Orient","Emerging","A+"),
    ("QA","Qatar","Moyen-Orient","Emerging","AA-"),
    ("KW","Koweït","Moyen-Orient","Emerging","A+"),
    ("TH","Thaïlande","Asie-Pacifique","Emerging","BBB+"),
    ("ID","Indonésie","Asie-Pacifique","Emerging","BBB"),
    ("MY","Malaisie","Asie-Pacifique","Emerging","A-"),
    ("NG","Nigéria","Afrique","Emerging","B-"),
    ("EG","Égypte","Afrique","Emerging","B"),
    ("MA","Maroc","Afrique","Emerging","BB+"),
    ("CL","Chili","Amérique Latine","Emerging","A"),
    ("CO","Colombie","Amérique Latine","Emerging","BB+"),
    ("AR","Argentine","Amérique Latine","Emerging","CC"),
    ("PE","Pérou","Amérique Latine","Emerging","BBB"),
    ("HK","Hong Kong","Asie-Pacifique","Emerging","AA+"),
    ("TW","Taïwan","Asie-Pacifique","Emerging","AA"),
    ("PH","Philippines","Asie-Pacifique","Emerging","BBB"),
    ("VN","Viêt Nam","Asie-Pacifique","Emerging","BB+"),
    ("ZZ","Autre","Autre","Other","NR"),
]

BUSINESS_LINES = [
    ("BL01","Global Investment Banking","Corporate & Investment Banking"),
    ("BL02","Structured Finance","Corporate & Investment Banking"),
    ("BL03","Global Markets","Markets & Treasury"),
    ("BL04","Trade Finance","Corporate & Investment Banking"),
    ("BL05","Real Estate Finance","Real Estate"),
    ("BL06","Leveraged Finance","Corporate & Investment Banking"),
    ("BL07","Project Finance","Corporate & Investment Banking"),
    ("BL08","Financial Institutions","Markets & Treasury"),
    ("BL09","Sovereign & Public Sector","Markets & Treasury"),
    ("BL10","Transaction Banking","Corporate & Investment Banking"),
]

RATINGS = ["AAA","AA+","AA","AA-","A+","A","A-","BBB+","BBB","BBB-","BB+","BB","BB-","B+","B","B-","CCC","CC","C","D"]
RATING_WEIGHTS = [2,3,4,4,6,8,8,10,10,8,7,6,5,5,4,3,2,1,1,1]
RATING_PD = {
    "AAA":0.0001,"AA+":0.0002,"AA":0.0003,"AA-":0.0005,
    "A+":0.001,"A":0.002,"A-":0.003,
    "BBB+":0.005,"BBB":0.008,"BBB-":0.012,
    "BB+":0.02,"BB":0.03,"BB-":0.05,
    "B+":0.08,"B":0.12,"B-":0.18,
    "CCC":0.30,"CC":0.50,"C":0.70,"D":1.00,
}

SECTEURS_NACE = [
    "Energy & Natural Resources","Aerospace & Defense","Retail & Consumer Goods",
    "Financial Services","Real Estate","Healthcare & Pharma","Technology & Media",
    "Transportation & Logistics","Utilities","Construction & Infrastructure",
    "Automotive","Agriculture & Food","Telecom",
]

TYPES_PRODUITS = [
    "Prêt syndiqué","Obligation","Facilité bilatérale","Dérivé de crédit",
    "Ligne de liquidité","Financement export","Financement projet",
    "Garantie","Repo","Note structurée",
]
DEVISES        = ["EUR","USD","GBP","JPY","CHF","CNY","AED","SGD"]
DEVISE_WEIGHTS = [45,30,8,5,4,3,3,2]
TAILLES        = ["PME","ETI","Grande Entreprise"]
TAILLE_WEIGHTS = [30,40,30]

# ── DDL ──────────────────────────────────────────────────────────────────────
_EXPO_COLS = """(
    exposition_id   VARCHAR,
    asof_date       DATE,
    contrepartie_id VARCHAR,
    bl_id           VARCHAR,
    pays_code       VARCHAR,
    type_produit    VARCHAR,
    devise          VARCHAR,
    date_maturite   DATE,
    ead             DOUBLE,
    rwa             DOUBLE,
    pd              DOUBLE,
    lgd             DOUBLE,
    ecl             DOUBLE,
    rating_interne  VARCHAR,
    stage_ifrs9     INTEGER,
    anomalie_flag   BOOLEAN,
    annee_asof      INTEGER
) WITH (
    format = 'PARQUET',
    partitioning = ARRAY['annee_asof']
)"""

DDL_HOT = {
    "dim_contreparties": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema_hot}.dim_contreparties (
            contrepartie_id  VARCHAR,
            nom_contrepartie VARCHAR,
            secteur_nace     VARCHAR,
            pays_siege       VARCHAR,
            taille           VARCHAR,
            groupe_id        VARCHAR
        ) WITH (format = 'PARQUET')""",

    "ref_pays": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema_hot}.ref_pays (
            pays_code   VARCHAR,
            libelle     VARCHAR,
            region      VARCHAR,
            zone_eco    VARCHAR,
            rating_pays VARCHAR
        ) WITH (format = 'PARQUET')""",

    "ref_business_lines": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema_hot}.ref_business_lines (
            bl_id    VARCHAR,
            libelle  VARCHAR,
            division VARCHAR
        ) WITH (format = 'PARQUET')""",

    "expositions_credit": f"CREATE TABLE IF NOT EXISTS {{catalog}}.{{schema_hot}}.expositions_credit {_EXPO_COLS}",
}

DDL_COLD = {
    "expositions_credit": f"CREATE TABLE IF NOT EXISTS {{catalog}}.{{schema_cold}}.expositions_credit {_EXPO_COLS}",
}

VIEW_DDL = """
    CREATE OR REPLACE VIEW {catalog}.{schema_view}.v_expositions AS
    SELECT *, 'hot' AS tier
    FROM {catalog}.{schema_hot}.expositions_credit
    WHERE annee_asof >= year(current_date) - 2
    UNION ALL
    SELECT *, 'cold' AS tier
    FROM {catalog}.{schema_cold}.expositions_credit
    WHERE annee_asof < year(current_date) - 2
"""

# ── Engine helper ─────────────────────────────────────────────────────────────
def _engine(args):
    return create_engine(
        f"trino://{args.user}:{args.password}@{args.host}:{args.port}/{args.catalog}",
        connect_args={"http_scheme": "https"},
    )

# ── Setup ─────────────────────────────────────────────────────────────────────
def setup(args):
    engine = _engine(args)
    base   = args.location_base.rstrip("/")
    params = dict(
        catalog=args.catalog,
        schema_hot=args.schema_hot,
        schema_cold=args.schema_cold,
        schema_view=args.schema_view,
    )

    schemas = [
        (args.schema_hot,  f"{base}/hot/"),
        (args.schema_cold, f"{base}/cold/"),
        (args.schema_view, f"{base}/view/"),
    ]
    with engine.connect() as conn:
        for schema, loc in schemas:
            full = f'"{args.catalog}"."{schema}"'
            log.info("Dropping %s if exists...", full)
            conn.execute(text(f"DROP SCHEMA IF EXISTS {full} CASCADE"))
            log.info("Creating %s at %s...", full, loc)
            conn.execute(text(f"CREATE SCHEMA {full} WITH (location = '{loc}')"))

    with engine.connect() as conn:
        for ddl in DDL_HOT.values():
            conn.execute(text(ddl.format(**params)))
        for ddl in DDL_COLD.values():
            conn.execute(text(ddl.format(**params)))
        conn.execute(text(VIEW_DDL.format(**params)))

    log.info("Setup complete — schemas and view ready.")

# ── Teardown ──────────────────────────────────────────────────────────────────
def teardown(args):
    engine = _engine(args)
    targets = [
        f'"{args.catalog}"."{args.schema_view}"',
        f'"{args.catalog}"."{args.schema_hot}"',
        f'"{args.catalog}"."{args.schema_cold}"',
    ]
    confirm = input(
        f"Drop {args.schema_view}, {args.schema_hot}, {args.schema_cold} and ALL their objects? [yes/N] "
    ).strip().lower()
    if confirm != "yes":
        log.info("Aborted.")
        return
    with engine.connect() as conn:
        for t in targets:
            log.info("Dropping %s...", t)
            conn.execute(text(f"DROP SCHEMA IF EXISTS {t} CASCADE"))
    log.info("Done — all RADAR demo schemas dropped.")

# ── Data generation ───────────────────────────────────────────────────────────
def _monthly_dates(start: date, end: date) -> list:
    dates, d = [], start.replace(day=1)
    while d <= end:
        dates.append(d)
        d = d.replace(month=d.month + 1) if d.month < 12 else d.replace(year=d.year + 1, month=1)
    return dates

def _rating_to_stage(rating: str) -> int:
    idx = RATINGS.index(rating)
    if idx <= 11:   # AAA → BB
        return 1
    elif idx <= 15: # BB- → B-
        return 2
    else:           # CCC → D
        return 3

def _gen_expositions(n: int, asof_dates: list, prefix: str,
                     cpt_ids: list, pays_codes: list, bl_ids: list,
                     anomaly_rate: float = 0.03) -> list:
    rows = []
    for i in range(n):
        asof   = random.choice(asof_dates)
        cpt_id = random.choice(cpt_ids)
        cpt_num = int(cpt_id.split("-")[1])
        taille  = TAILLES[cpt_num % 3]

        if taille == "Grande Entreprise":
            ead = round(random.uniform(5_000_000, 500_000_000), 0)
        elif taille == "ETI":
            ead = round(random.uniform(1_000_000, 50_000_000), 0)
        else:
            ead = round(random.uniform(100_000, 10_000_000), 0)

        rating = random.choices(RATINGS, weights=RATING_WEIGHTS)[0]
        pd_val = min(RATING_PD[rating] * random.uniform(0.8, 1.2), 1.0)

        type_prod = random.choice(TYPES_PRODUITS)
        if type_prod in ("Prêt syndiqué", "Facilité bilatérale", "Financement projet"):
            lgd = random.uniform(0.25, 0.45)
        elif type_prod in ("Obligation", "Dérivé de crédit", "Note structurée"):
            lgd = random.uniform(0.40, 0.65)
        else:
            lgd = random.uniform(0.30, 0.55)

        ecl        = pd_val * lgd * ead
        risk_wt    = min(1.5, 12.5 * pd_val * lgd * 2.5)
        rwa        = ead * risk_wt
        stage      = _rating_to_stage(rating)
        anomalie   = False

        if random.random() < anomaly_rate:
            anomalie = True
            rating   = random.choice(["CCC", "CC", "C", "D"])
            pd_val   = RATING_PD[rating]
            stage    = 3

        rows.append({
            "exposition_id":   f"EXP-{prefix}-{i+1:07d}",
            "asof_date":       asof,
            "contrepartie_id": cpt_id,
            "bl_id":           random.choice(bl_ids),
            "pays_code":       random.choice(pays_codes),
            "type_produit":    type_prod,
            "devise":          random.choices(DEVISES, weights=DEVISE_WEIGHTS)[0],
            "date_maturite":   asof + timedelta(days=random.randint(180, 3650)),
            "ead":             ead,
            "rwa":             round(rwa, 0),
            "pd":              round(pd_val, 6),
            "lgd":             round(lgd, 4),
            "ecl":             round(ecl, 2),
            "rating_interne":  rating,
            "stage_ifrs9":     stage,
            "anomalie_flag":   anomalie,
            "annee_asof":      asof.year,
        })
    return rows

def generate_data() -> dict:
    today  = date.today()
    cutoff = (today - timedelta(days=730)).replace(day=1)

    # ── Dimensions ──────────────────────────────────────────────────────────
    num_groups = NUM_CONTREPARTIES // 5
    contreparties = [
        {
            "contrepartie_id":  f"CPT-{i+1:05d}",
            "nom_contrepartie": fake.company(),
            "secteur_nace":     random.choice(SECTEURS_NACE),
            "pays_siege":       random.choice(PAYS)[0],
            "taille":           random.choices(TAILLES, weights=TAILLE_WEIGHTS)[0],
            "groupe_id":        f"GRP-{(i % num_groups)+1:04d}",
        }
        for i in range(NUM_CONTREPARTIES)
    ]
    dim_contreparties = pd.DataFrame(contreparties)
    cpt_ids    = dim_contreparties["contrepartie_id"].tolist()
    log.info("  dim_contreparties: %d rows", len(dim_contreparties))

    ref_pays = pd.DataFrame([
        {"pays_code": p[0], "libelle": p[1], "region": p[2], "zone_eco": p[3], "rating_pays": p[4]}
        for p in PAYS
    ])
    pays_codes = ref_pays["pays_code"].tolist()
    log.info("  ref_pays: %d rows", len(ref_pays))

    ref_business_lines = pd.DataFrame([
        {"bl_id": bl[0], "libelle": bl[1], "division": bl[2]}
        for bl in BUSINESS_LINES
    ])
    bl_ids = ref_business_lines["bl_id"].tolist()
    log.info("  ref_business_lines: %d rows", len(ref_business_lines))

    # ── ASOF date ranges ─────────────────────────────────────────────────────
    hot_asof  = _monthly_dates(cutoff, today)
    cold_start = (today - timedelta(days=3650)).replace(day=1)
    cold_asof  = _monthly_dates(cold_start, cutoff - timedelta(days=1))

    log.info("HOT  ASOF range: %s → %s (%d snapshots)", hot_asof[0], hot_asof[-1], len(hot_asof))
    log.info("COLD ASOF range: %s → %s (%d snapshots)", cold_asof[0], cold_asof[-1], len(cold_asof))

    # ── Fact tables ──────────────────────────────────────────────────────────
    log.info("Generating %d HOT rows...", NUM_HOT_ROWS)
    expositions_hot = pd.DataFrame(
        _gen_expositions(NUM_HOT_ROWS, hot_asof, "HOT", cpt_ids, pays_codes, bl_ids, anomaly_rate=0.02)
    )
    log.info("  expositions_credit (HOT): %d rows", len(expositions_hot))

    log.info("Generating %d COLD rows...", NUM_COLD_ROWS)
    expositions_cold = pd.DataFrame(
        _gen_expositions(NUM_COLD_ROWS, cold_asof, "CLD", cpt_ids, pays_codes, bl_ids, anomaly_rate=0.04)
    )
    log.info("  expositions_credit (COLD): %d rows", len(expositions_cold))

    return {
        "dims": {
            "dim_contreparties":  dim_contreparties,
            "ref_pays":           ref_pays,
            "ref_business_lines": ref_business_lines,
        },
        "hot":  {"expositions_credit": expositions_hot},
        "cold": {"expositions_credit": expositions_cold},
    }

# ── Upload ────────────────────────────────────────────────────────────────────
_BATCH = 1000

def _val(v):
    from datetime import date as _date, datetime as _dt
    if v is None:
        return "NULL"
    if isinstance(v, (bool, np.bool_)):
        return "true" if v else "false"
    if isinstance(v, _dt):
        return f"TIMESTAMP '{v.strftime('%Y-%m-%d %H:%M:%S')}'"
    if isinstance(v, _date):
        return f"DATE '{v.isoformat()}'"
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    if isinstance(v, (float, np.floating)):
        return "NULL" if np.isnan(v) else str(float(v))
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
        return {"table": f"{schema}.{table}", "status": "ok", "rows": len(df)}
    except Exception as e:
        return {"table": f"{schema}.{table}", "status": "error", "error": str(e)}

def upload(args, data: dict):
    tasks = (
        [(args.schema_hot, t, df) for t, df in data["dims"].items()]
        + [(args.schema_hot,  t, df) for t, df in data["hot"].items()]
        + [(args.schema_cold, t, df) for t, df in data["cold"].items()]
    )
    workers = min(4, len(tasks))
    log.info("Uploading %d tables (%d workers)...", len(tasks), workers)
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {
            ex.submit(_upload_one, args.host, args.port, args.user, args.password,
                      args.catalog, schema, table, df): f"{schema}.{table}"
            for schema, table, df in tasks
        }
        for f in as_completed(futs):
            r = f.result()
            if r["status"] == "ok":
                log.info("  ✅ %s: %d rows", r["table"], r["rows"])
            else:
                log.error("  ❌ %s: %s", r["table"], r["error"])

# ── Main ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    p = argparse.ArgumentParser(description="RADAR credit exposure demo dataset — CACIB")
    p.add_argument("--host",          required=True,  help="Starburst hostname")
    p.add_argument("--port",          default="443",  help="Starburst port")
    p.add_argument("--user",          required=True,  help="Starburst username")
    p.add_argument("--password",      required=True,  help="Starburst password")
    p.add_argument("--catalog",       default="iceberg", help="Iceberg catalog")
    p.add_argument("--schema-hot",    default="radar_hot",  dest="schema_hot")
    p.add_argument("--schema-cold",   default="radar_cold", dest="schema_cold")
    p.add_argument("--schema-view",   default="radar_demo", dest="schema_view")
    p.add_argument("--location-base", default="",     dest="location_base",
                   help="Base S3 path (e.g. s3://bucket/cacib/radar/)")
    p.add_argument("--teardown",      action="store_true", help="Drop all schemas and exit")
    p.add_argument("--cold-only",     action="store_true", dest="cold_only",
                   help="Skip setup and hot upload — only generate and load cold data")
    args = p.parse_args()

    if args.teardown:
        teardown(args)
    elif args.cold_only:
        # Schemas and hot data already loaded — only upload cold expositions
        data = generate_data()
        cold_tables = {"expositions_credit": data["cold"]["expositions_credit"]}
        workers = 1
        log.info("COLD-ONLY mode: uploading %d rows to %s.expositions_credit...",
                 len(cold_tables["expositions_credit"]), args.schema_cold)
        with ProcessPoolExecutor(max_workers=workers) as ex:
            futs = {
                ex.submit(_upload_one, args.host, args.port, args.user, args.password,
                          args.catalog, args.schema_cold, t, df): t
                for t, df in cold_tables.items()
            }
            for f in as_completed(futs):
                r = f.result()
                if r["status"] == "ok":
                    log.info("  ✅ %s: %d rows", r["table"], r["rows"])
                else:
                    log.error("  ❌ %s: %s", r["table"], r["error"])
        log.info(
            "Done. Validate: SELECT tier, count(*) FROM %s.%s.v_expositions GROUP BY 1",
            args.catalog, args.schema_view,
        )
    else:
        if not args.location_base:
            p.error("--location-base is required when loading data")
        setup(args)
        data = generate_data()
        upload(args, data)
        log.info(
            "Done. Validate: SELECT tier, count(*) FROM %s.%s.v_expositions GROUP BY 1",
            args.catalog, args.schema_view,
        )
