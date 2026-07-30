"""
exposition-credit-regionale-data.py
Generates and loads the Exposition Crédit Régionale dataset for Groupe Horizon demo.
Demo: AI + DataNova Paris — 9 juin 2026, cluster warpspeed2

pip install pandas faker trino sqlalchemy
"""

import random
from concurrent.futures import ProcessPoolExecutor, as_completed
import logging
import argparse

import pandas as pd
import numpy as np
from faker import Faker
from sqlalchemy import create_engine, text

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
log = logging.getLogger(__name__)
fake = Faker("fr_FR")
random.seed(42)
np.random.seed(42)

# ---------------------------------------------------------------------------
# Volumes
# ---------------------------------------------------------------------------
NUM_COMPANIES = 400   # unique contreparties dans le portefeuille
NUM_CONTRACTS = 2000  # lignes totales (contrats)

# ---------------------------------------------------------------------------
# Référentiels métier
# ---------------------------------------------------------------------------

# (nom, villes, region_code, poids GDP)
REGIONS = [
    ("Île-de-France",           ["Paris", "Boulogne-Billancourt", "Saint-Denis", "Versailles", "Créteil"],  "idf",  31),
    ("Auvergne-Rhône-Alpes",    ["Lyon", "Grenoble", "Saint-Étienne", "Clermont-Ferrand"],                  "ara",  12),
    ("Nouvelle-Aquitaine",      ["Bordeaux", "Bayonne", "Poitiers"],                                        "naq",   7),
    ("Occitanie",               ["Toulouse", "Montpellier", "Nîmes"],                                       "occ",   7),
    ("PACA",                    ["Marseille", "Nice", "Toulon"],                                             "paca",  7),
    ("Hauts-de-France",         ["Lille", "Amiens", "Valenciennes"],                                        "hdf",   6),
    ("Grand Est",               ["Strasbourg", "Reims", "Metz"],                                            "gest",  6),
    ("Pays de la Loire",        ["Nantes", "Le Mans"],                                                      "pdl",   5),
    ("Bretagne",                ["Rennes", "Brest"],                                                        "bzh",   4),
    ("Normandie",               ["Rouen", "Caen"],                                                          "norm",  4),
    ("Centre-Val de Loire",     ["Orléans"],                                                                "cvl",   3),
    ("Bourgogne-Franche-Comté", ["Dijon", "Besançon"],                                                      "bfc",   8),
]

# (secteur, poids)
SECTEURS = [
    ("Industrie",               30),
    ("Banque & Finance",        20),
    ("Public & Collectivités",  15),
    ("Assurance",               10),
    ("Énergie",                 10),
    ("Transport & Logistique",   8),
    ("Santé",                    7),
]

# (risk_score, poids, exposition_min, exposition_max)
RISK_SCORES = [
    ("AAA",  5,  150_000_000, 500_000_000),
    ("AA",  10,   80_000_000, 150_000_000),
    ("A",   20,   15_000_000,  50_000_000),
    ("BBB", 35,    3_000_000,  15_000_000),
    ("BB",  20,      500_000,   3_000_000),
    ("B",    5,      100_000,     500_000),
    ("CCC",  5,       20_000,     100_000),
]
RISK_NAMES   = [r[0] for r in RISK_SCORES]
RISK_WEIGHTS = [r[1] for r in RISK_SCORES]
RISK_RANGES  = {r[0]: (r[2], r[3]) for r in RISK_SCORES}

# (product_line, poids)
PRODUCT_LINES = [
    ("Crédit Corporate",      40),
    ("Financement de Projet", 25),
    ("Leasing",               20),
    ("Assurance Crédit",      15),
]

# (trimestre, poids — plus récents surpondérés)
TRIMESTRES = [
    ("Q1 2025", 10),
    ("Q2 2025", 10),
    ("Q3 2025", 15),
    ("Q4 2025", 20),
    ("Q1 2026", 22),
    ("Q2 2026", 23),
]

# (statut_contrat, poids)
STATUTS = [
    ("Actif",             70),
    ("En renouvellement", 20),
    ("En défaut",         10),
]

# ---------------------------------------------------------------------------
# DDL
# ---------------------------------------------------------------------------
DDL = {
    "exposition_credit": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.exposition_credit (
            client_id       INTEGER,
            client_name     VARCHAR,
            secteur         VARCHAR,
            region          VARCHAR,
            ville           VARCHAR,
            region_code     VARCHAR,
            exposition_eur  BIGINT,
            risk_score      VARCHAR,
            product_line    VARCHAR,
            trimestre       VARCHAR,
            statut_contrat  VARCHAR
        ) WITH (format = 'PARQUET')
    """
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _wc(choices):
    """Weighted choice from list of (value, weight) tuples."""
    vals, wts = zip(*choices)
    return random.choices(vals, weights=wts, k=1)[0]


def _val(v):
    """Convert a Python value to a Trino SQL literal."""
    from datetime import date as date_t, datetime as dt_t
    if v is None:
        return "NULL"
    if isinstance(v, (bool, np.bool_)):
        return "true" if v else "false"
    if isinstance(v, dt_t):
        return f"TIMESTAMP '{v.strftime('%Y-%m-%d %H:%M:%S')}'"
    if isinstance(v, date_t):
        return f"DATE '{v.isoformat()}'"
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    if isinstance(v, (float, np.floating)):
        return "NULL" if np.isnan(v) else str(float(v))
    return "'" + str(v).replace("'", "''") + "'"


# ---------------------------------------------------------------------------
# Setup / Teardown
# ---------------------------------------------------------------------------

def _engine(args):
    return create_engine(
        f"trino://{args.user}:{args.password}@{args.host}:{args.port}/{args.catalog}",
        connect_args={"http_scheme": "https"},
    )


def setup(args):
    eng  = _engine(args)
    full = f'"{args.catalog}"."{args.schema}"'
    with eng.begin() as conn:
        log.info("Dropping schema %s if exists...", full)
        conn.execute(text(f"DROP SCHEMA IF EXISTS {full} CASCADE"))
        log.info("Creating schema %s at %s...", full, args.location)
        conn.execute(text(f"CREATE SCHEMA {full} WITH (location = '{args.location}')"))
    with eng.begin() as conn:
        for ddl in DDL.values():
            conn.execute(text(ddl.format(catalog=args.catalog, schema=args.schema)))
    log.info("Schema and tables ready.")


def teardown(args):
    eng    = _engine(args)
    target = f'"{args.catalog}"."{args.schema}"'
    confirm = input(f"Drop {target} and ALL its tables? [yes/N] ").strip().lower()
    if confirm != "yes":
        log.info("Aborted.")
        return
    with eng.begin() as conn:
        log.info("Dropping %s...", target)
        conn.execute(text(f"DROP SCHEMA IF EXISTS {target} CASCADE"))
    log.info("Done — schema dropped.")


# ---------------------------------------------------------------------------
# Data generation
# ---------------------------------------------------------------------------

def generate_data():
    log.info("Generating data...")

    # ------------------------------------------------------------------
    # 1. Company pool — 400 contreparties uniques
    #    Chaque entreprise est ancré dans une région et un secteur.
    #    Le même nom réapparaît sur plusieurs trimestres (anomalie 3).
    # ------------------------------------------------------------------
    region_weights = [r[3] for r in REGIONS]

    companies = []
    for _ in range(NUM_COMPANIES):
        reg = random.choices(REGIONS, weights=region_weights, k=1)[0]
        region_name, cities, region_code, _ = reg
        companies.append({
            "client_name": fake.company(),
            "secteur":     _wc(SECTEURS),
            "region":      region_name,
            "ville":       random.choice(cities),
            "region_code": region_code,
        })
    log.info("  Company pool: %d unique companies", len(companies))

    # ------------------------------------------------------------------
    # 2. Génération des 2000 contrats
    # ------------------------------------------------------------------
    records = []
    for i in range(NUM_CONTRACTS):
        co = random.choice(companies)
        rs = random.choices(RISK_NAMES, weights=RISK_WEIGHTS, k=1)[0]
        lo, hi = RISK_RANGES[rs]
        records.append({
            "client_id":      i + 1,
            "client_name":    co["client_name"],
            "secteur":        co["secteur"],
            "region":         co["region"],
            "ville":          co["ville"],
            "region_code":    co["region_code"],
            "exposition_eur": random.randint(lo, hi),
            "risk_score":     rs,
            "product_line":   _wc(PRODUCT_LINES),
            "trimestre":      _wc(TRIMESTRES),
            "statut_contrat": _wc(STATUTS),
        })

    df = pd.DataFrame(records)

    # ------------------------------------------------------------------
    # Anomalie 1 — Mismatch risk/défaut (~2%)
    # Contrats "En défaut" avec un bon risk_score (AA ou A) :
    # signal d'alerte pour le comité risque — contreparties bien notées
    # qui se retrouvent en défaut (détérioration soudaine).
    # ------------------------------------------------------------------
    n_mismatch = max(1, int(NUM_CONTRACTS * 0.02))
    idx_default = df[df["statut_contrat"] == "En défaut"].index.tolist()
    if len(idx_default) >= n_mismatch:
        mismatch_idx = random.sample(idx_default, n_mismatch)
        for idx in mismatch_idx:
            rs = random.choice(["AA", "A"])
            lo, hi = RISK_RANGES[rs]
            df.at[idx, "risk_score"]     = rs
            df.at[idx, "exposition_eur"] = random.randint(lo, hi)
        log.info("  Anomalie 1 — mismatch risk/défaut : %d lignes", n_mismatch)

    # ------------------------------------------------------------------
    # Anomalie 2 — Tail risk CCC avec exposition > 300K EUR (~1%)
    # Quelques contreparties très dégradées avec des montants non nuls :
    # outlier visible dans les dashboards risque.
    # ------------------------------------------------------------------
    n_tailrisk = max(1, int(NUM_CONTRACTS * 0.01))
    idx_ccc = df[df["risk_score"] == "CCC"].index.tolist()
    if len(idx_ccc) >= n_tailrisk:
        tailrisk_idx = random.sample(idx_ccc, n_tailrisk)
        for idx in tailrisk_idx:
            df.at[idx, "exposition_eur"] = random.randint(300_000, 800_000)
        log.info("  Anomalie 2 — tail risk CCC élevé : %d lignes", n_tailrisk)

    # Anomalie 3 est structurelle : ~400 entreprises sur 2000 contrats
    # → en moyenne 5 contrats par entreprise → présence multi-trimestres naturelle
    multi = (df.groupby("client_name").size() > 1).sum()
    log.info("  Anomalie 3 — double exposition : %d entreprises sur plusieurs contrats", multi)

    # ------------------------------------------------------------------
    # Type enforcement
    # ------------------------------------------------------------------
    df["client_id"]      = df["client_id"].astype(int)
    df["exposition_eur"] = df["exposition_eur"].astype(int)

    # ------------------------------------------------------------------
    # Résumé distribution
    # ------------------------------------------------------------------
    log.info("  exposition_credit : %d lignes", len(df))
    summary = (
        df.groupby("region")["exposition_eur"]
        .sum()
        .sort_values(ascending=False)
        .apply(lambda x: f"{x / 1e9:.1f}G€")
    )
    log.info("  Distribution régionale :\n%s", summary.to_string())

    return {"exposition_credit": df}


# ---------------------------------------------------------------------------
# Upload
# ---------------------------------------------------------------------------

_BATCH = 200


def _upload_one(host, port, user, password, catalog, schema, table, df):
    try:
        from sqlalchemy import create_engine, text
        eng  = create_engine(
            f"trino://{user}:{password}@{host}:{port}/{catalog}",
            connect_args={"http_scheme": "https"},
        )
        full = f'"{catalog}"."{schema}"."{table}"'
        cols = df.columns.tolist()
        rows = df.to_dict(orient="records")
        n    = (len(rows) + _BATCH - 1) // _BATCH
        with eng.begin() as conn:
            for i in range(n):
                chunk  = rows[i * _BATCH:(i + 1) * _BATCH]
                values = ", ".join(
                    "(" + ", ".join(_val(row[c]) for c in cols) + ")"
                    for row in chunk
                )
                conn.execute(text(f"INSERT INTO {full} VALUES {values}"))
        return {"table": table, "status": "ok", "rows": len(df)}
    except Exception as exc:
        return {"table": table, "status": "error", "error": str(exc)}


def upload(args, tables):
    workers = min(4, len(tables))
    log.info("Uploading %d table(s) (%d worker(s))...", len(tables), workers)
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {
            ex.submit(
                _upload_one,
                args.host, args.port, args.user, args.password,
                args.catalog, args.schema, t, df,
            ): t
            for t, df in tables.items()
        }
        for f in as_completed(futs):
            r = f.result()
            if r["status"] == "ok":
                log.info("  ✅ %s: %d rows", r["table"], r["rows"])
            else:
                log.error("  ❌ %s: %s", r["table"], r["error"])


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    p = argparse.ArgumentParser(
        description="Generate and load Exposition Crédit Régionale demo dataset."
    )
    p.add_argument("--host",     required=True,       help="Starburst hostname")
    p.add_argument("--port",     default="443",        help="Starburst port (default: 443)")
    p.add_argument("--user",     required=True,       help="Starburst username")
    p.add_argument("--password", required=True,       help="Starburst password")
    p.add_argument("--catalog",  default="iceberg",   help="Target catalog (default: iceberg)")
    p.add_argument("--schema",   required=True,       help="Target schema (raw layer)")
    p.add_argument("--location", default="",          help="S3/GCS/ADLS path (required for load)")
    p.add_argument("--teardown", action="store_true", help="Drop schema and all tables, then exit")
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
