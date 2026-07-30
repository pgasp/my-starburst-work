"""
cnav-assure-360-data.py — Starburst demo dataset loader (multi-source)

Domain  : Sécurité Sociale — Retraite (CNAV)
Tables  : iceberg.cnav_raw    — carriere_trimestres (fact, 4 000 rows)
                               — prestations_sociales (fact, 2 500 rows)
          mysql.cnav_raw      — assures (dim, 500 rows)
          postgresql.cnav_raw — calcul_pension (ref, 50 rows)

Usage:
    pip install pandas faker trino sqlalchemy numpy

    python cnav-assure-360-data.py \
      --host <host> --user <user> --password *** \
      --schema cnav_raw \
      --location s3://officialdemowarpspeed2/emea/cnav_raw

Teardown:
    python cnav-assure-360-data.py --host ... --user ... --password ... \
      --schema cnav_raw --teardown
"""
import random
import logging
import argparse
from datetime import datetime, timedelta, date
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
import pandas as pd
from faker import Faker
from sqlalchemy import create_engine, text

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)
fake = Faker("fr_FR")
random.seed(42)
np.random.seed(42)

NUM_CALCUL_PENSION = 50
NUM_ASSURES = 25000
NUM_CARRIERE_TRIMESTRES = 200000
NUM_PRESTATIONS_SOCIALES = 25000

# ---------------------------------------------------------------------------
# Static reference data — calcul_pension
# Barème officiel par année de naissance (générations 1955–2004)
# Sources : réforme 2003 (Fillon), réforme 2010, réforme 2023 (Borne)
# ---------------------------------------------------------------------------
REF_CALCUL_PENSION = [
    {"annee_naissance_ref": 1955, "trimestres_taux_plein": 160, "taux_plein": 50.0, "plafond_sam_annuel": 43992.00, "age_depart_legal": 60, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1956, "trimestres_taux_plein": 161, "taux_plein": 50.0, "plafond_sam_annuel": 43992.00, "age_depart_legal": 60, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1957, "trimestres_taux_plein": 161, "taux_plein": 50.0, "plafond_sam_annuel": 43992.00, "age_depart_legal": 60, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1958, "trimestres_taux_plein": 162, "taux_plein": 50.0, "plafond_sam_annuel": 43992.00, "age_depart_legal": 60, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1959, "trimestres_taux_plein": 163, "taux_plein": 50.0, "plafond_sam_annuel": 43992.00, "age_depart_legal": 60, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1960, "trimestres_taux_plein": 163, "taux_plein": 50.0, "plafond_sam_annuel": 43992.00, "age_depart_legal": 60, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1961, "trimestres_taux_plein": 165, "taux_plein": 50.0, "plafond_sam_annuel": 43992.00, "age_depart_legal": 62, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1962, "trimestres_taux_plein": 165, "taux_plein": 50.0, "plafond_sam_annuel": 43992.00, "age_depart_legal": 62, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1963, "trimestres_taux_plein": 166, "taux_plein": 50.0, "plafond_sam_annuel": 43992.00, "age_depart_legal": 62, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1964, "trimestres_taux_plein": 167, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 62, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1965, "trimestres_taux_plein": 168, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 62, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1966, "trimestres_taux_plein": 168, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 63, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1967, "trimestres_taux_plein": 168, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 63, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1968, "trimestres_taux_plein": 169, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 63, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1969, "trimestres_taux_plein": 170, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 63, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1970, "trimestres_taux_plein": 171, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 63, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1971, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1972, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1973, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1974, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1975, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1976, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1977, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1978, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1979, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1980, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1981, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1982, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1983, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1984, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1985, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1986, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1987, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1988, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1989, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1990, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1991, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1992, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1993, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1994, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1995, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1996, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1997, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1998, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 1999, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 2000, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 2001, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 2002, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 2003, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
    {"annee_naissance_ref": 2004, "trimestres_taux_plein": 172, "taux_plein": 50.0, "plafond_sam_annuel": 46368.00, "age_depart_legal": 64, "decote_par_trimestre": 0.625, "surcote_par_trimestre": 1.25},
]

# ---------------------------------------------------------------------------
# DDL — split by connector type
# ---------------------------------------------------------------------------
DDL_ICEBERG = {
    "carriere_trimestres": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.carriere_trimestres (
            id_ligne                INTEGER,
            nir_fk                  VARCHAR,
            annee                   INTEGER,
            trimestres_valides      INTEGER,
            source_cotisation       VARCHAR,
            salaire_annuel_dsn      DECIMAL(10,2),
            trou_detecte            BOOLEAN,
            trou_legitime           BOOLEAN,
            duree_trou_mois         INTEGER,
            date_derniere_maj       DATE,
            risque_mauvais_calcul   BOOLEAN
        ) WITH (format = 'PARQUET')
    """,
    "prestations_sociales": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.prestations_sociales (
            id_prestation           INTEGER,
            nir_fk                  VARCHAR,
            type_prestation         VARCHAR,
            montant_verse           DECIMAL(10,2),
            date_debut              DATE,
            date_fin                DATE,
            organisme_payeur        VARCHAR,
            justifie_trou_carriere  BOOLEAN,
            anomalie_doublon        BOOLEAN
        ) WITH (format = 'PARQUET')
    """,
}

DDL_MYSQL = {
    "assures": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.assures (
            nir                     VARCHAR(20),
            nom                     VARCHAR(100),
            prenom                  VARCHAR(100),
            date_naissance          DATE,
            situation_familiale     VARCHAR(30),
            date_debut_activite     DATE,
            age_depart_cible        INTEGER,
            statut_dossier          VARCHAR(30),
            caisse_carsat           VARCHAR(20)
        )
    """,
}

DDL_PG = {
    "calcul_pension": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.calcul_pension (
            annee_naissance_ref     INTEGER,
            trimestres_taux_plein   INTEGER,
            taux_plein              DOUBLE,
            plafond_sam_annuel      DECIMAL(10,2),
            age_depart_legal        INTEGER,
            decote_par_trimestre    DOUBLE,
            surcote_par_trimestre   DOUBLE
        )
    """,
}

# table → catalog argparse attr
TABLE_CATALOG_KEY = {
    "carriere_trimestres": "iceberg_catalog",
    "prestations_sociales": "iceberg_catalog",
    "assures": "mysql_catalog",
    "calcul_pension": "pg_catalog",
}


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def _engine(args, catalog):
    return create_engine(
        f"trino://{args.user}:{args.password}@{args.host}:{args.port}/{catalog}",
        connect_args={"http_scheme": "https"},
    )


# ---------------------------------------------------------------------------
# setup — creates 3 schemas + tables
# ---------------------------------------------------------------------------
def setup(args):
    schema = args.schema

    # Iceberg — create schema if not exists, then drop/recreate only UC1 tables
    eng = _engine(args, args.iceberg_catalog)
    with eng.begin() as conn:
        log.info(f"Ensuring {args.iceberg_catalog}.{schema} exists...")
        conn.execute(text(
            f"CREATE SCHEMA IF NOT EXISTS \"{args.iceberg_catalog}\".\"{schema}\" "
            f"WITH (location = '{args.location}')"
        ))
        for tbl in DDL_ICEBERG:
            log.info(f"  Dropping {args.iceberg_catalog}.{schema}.{tbl} if exists...")
            conn.execute(text(f'DROP TABLE IF EXISTS "{args.iceberg_catalog}"."{schema}"."{tbl}"'))
        for ddl in DDL_ICEBERG.values():
            conn.execute(text(ddl.format(catalog=args.iceberg_catalog, schema=schema)))

    # MySQL — schema IF NOT EXISTS, drop only UC1 tables, then recreate
    # One fresh engine per statement to avoid transaction state issues after exceptions
    log.info(f"Ensuring {args.mysql_catalog}.{schema} exists...")
    try:
        with _engine(args, args.mysql_catalog).begin() as conn:
            conn.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{args.mysql_catalog}"."{schema}"'))
    except Exception:
        pass
    for tbl in DDL_MYSQL:
        log.info(f"  Dropping {args.mysql_catalog}.{schema}.{tbl} if exists...")
        try:
            with _engine(args, args.mysql_catalog).begin() as conn:
                conn.execute(text(f'DROP TABLE "{args.mysql_catalog}"."{schema}"."{tbl}"'))
        except Exception:
            pass
    for ddl in DDL_MYSQL.values():
        with _engine(args, args.mysql_catalog).begin() as conn:
            conn.execute(text(ddl.format(catalog=args.mysql_catalog, schema=schema)))

    # PostgreSQL — same pattern
    log.info(f"Ensuring {args.pg_catalog}.{schema} exists...")
    try:
        with _engine(args, args.pg_catalog).begin() as conn:
            conn.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{args.pg_catalog}"."{schema}"'))
    except Exception:
        pass
    for tbl in DDL_PG:
        log.info(f"  Dropping {args.pg_catalog}.{schema}.{tbl} if exists...")
        try:
            with _engine(args, args.pg_catalog).begin() as conn:
                conn.execute(text(f'DROP TABLE "{args.pg_catalog}"."{schema}"."{tbl}"'))
        except Exception:
            pass
    for ddl in DDL_PG.values():
        with _engine(args, args.pg_catalog).begin() as conn:
            conn.execute(text(ddl.format(catalog=args.pg_catalog, schema=schema)))

    log.info("All schemas and tables ready.")


# ---------------------------------------------------------------------------
# teardown — drops all 3 schemas
# ---------------------------------------------------------------------------
def teardown(args):
    schema = args.schema
    confirm = input(
        f"Drop {schema} from iceberg / mysql / postgresql and ALL its tables? [yes/N] "
    ).strip().lower()
    if confirm != "yes":
        log.info("Aborted.")
        return
    for catalog_attr in ("iceberg_catalog", "mysql_catalog", "pg_catalog"):
        catalog = getattr(args, catalog_attr)
        eng = _engine(args, catalog)
        with eng.begin() as conn:
            log.info(f"Dropping {catalog}.{schema}...")
            conn.execute(text(f'DROP SCHEMA IF EXISTS "{catalog}"."{schema}" CASCADE'))
    log.info("Done — all schemas dropped.")


# ---------------------------------------------------------------------------
# generate_data — strict order: ref → dim → fact
# ---------------------------------------------------------------------------
def generate_data():
    log.info("Generating data...")

    calcul_pension = pd.DataFrame(REF_CALCUL_PENSION)
    log.info(f"  calcul_pension: {len(calcul_pension)} rows")

    SITUATIONS_FAMILIALES = ["celibataire", "marie", "divorce", "veuf"]
    STATUTS_DOSSIER = ["en_cours", "liquide", "suspendu", "a_regulariser"]
    CARSAT_CODES = [
        "CARSAT-IDF", "CARSAT-SVO", "CARSAT-PACA", "CARSAT-AURA", "CARSAT-SE",
        "CARSAT-NO",  "CARSAT-CEN", "CARSAT-NE",   "CARSAT-LAN", "CARSAT-ALS",
        "CARSAT-BRET","CARSAT-AQUI","CARSAT-MPC",   "CARSAT-BNO",
    ]
    date_min_naissance = date(1955, 1, 1)
    date_max_naissance = date(2000, 12, 31)
    span_naissance = (date_max_naissance - date_min_naissance).days

    rows = []
    for i in range(NUM_ASSURES):
        date_naissance = date_min_naissance + timedelta(days=random.randint(0, span_naissance))
        annee_naissance = date_naissance.year
        debut_offset_years = random.randint(18, 25)
        date_debut_activite = date(annee_naissance + debut_offset_years, random.randint(1, 12), 1)
        if annee_naissance < 1961:
            age_depart_cible = 62
        elif annee_naissance < 1968:
            age_depart_cible = 62 + (annee_naissance - 1961) // 2
        else:
            age_depart_cible = 64
        sexe_digit = random.choice(["1", "2"])
        annee_str = str(annee_naissance)[2:]
        mois_str = f"{random.randint(1, 12):02d}"
        dept_str = f"{random.randint(1, 95):02d}"
        commune_str = f"{random.randint(1, 999):03d}"
        ordre_str = f"{random.randint(1, 999):03d}"
        cle_str = f"{random.randint(1, 97):02d}"
        nir = f"{sexe_digit}{annee_str}{mois_str}{dept_str}{commune_str}{ordre_str}{cle_str}"
        rows.append({
            "nir": nir,
            "nom": fake.last_name().upper(),
            "prenom": fake.first_name(),
            "date_naissance": date_naissance,
            "situation_familiale": random.choice(SITUATIONS_FAMILIALES),
            "date_debut_activite": date_debut_activite,
            "age_depart_cible": age_depart_cible,
            "statut_dossier": random.choices(STATUTS_DOSSIER, weights=[50, 30, 10, 10], k=1)[0],
            "caisse_carsat": CARSAT_CODES[int(nir[:6]) % 14],
        })
    assures = pd.DataFrame(rows)
    nir_list = assures["nir"].tolist()
    log.info(f"  assures: {len(assures)} rows")

    SOURCES_COTISATION = [
        "DSN_employeur", "MSA", "Agirc-Arrco", "RGCU",
        "service_militaire", "chomage", "invalidite",
    ]
    rows = []
    for i in range(NUM_CARRIERE_TRIMESTRES):
        trou_detecte = random.random() < 0.18
        risque_mauvais_calcul = random.random() < 0.05
        source = random.choice(SOURCES_COTISATION)
        if source in ("DSN_employeur", "Agirc-Arrco"):
            salaire_annuel_dsn = round(random.uniform(18000.0, 85000.0), 2)
        elif source in ("MSA", "RGCU"):
            salaire_annuel_dsn = round(random.uniform(12000.0, 40000.0), 2)
        else:
            salaire_annuel_dsn = 0.00
        if trou_detecte:
            trimestres_valides = 0
            trou_legitime = random.random() < 0.4
            duree_trou_mois = random.randint(1, 24)
        else:
            trimestres_valides = random.randint(1, 4)
            trou_legitime = False
            duree_trou_mois = 0
        rows.append({
            "id_ligne": i + 1,
            "nir_fk": random.choice(nir_list),
            "annee": random.randint(1990, 2025),
            "trimestres_valides": trimestres_valides,
            "source_cotisation": source,
            "salaire_annuel_dsn": salaire_annuel_dsn,
            "trou_detecte": trou_detecte,
            "trou_legitime": trou_legitime,
            "duree_trou_mois": duree_trou_mois,
            "date_derniere_maj": date(2024, 1, 1) + timedelta(days=random.randint(0, 730)),
            "risque_mauvais_calcul": risque_mauvais_calcul,
        })
    carriere_trimestres = pd.DataFrame(rows)
    log.info(f"  carriere_trimestres: {len(carriere_trimestres)} rows")

    TYPES_PRESTATION = [
        "IJ_maladie", "IJ_maternite", "invalidite_cat1",
        "invalidite_cat2", "reversion", "retraite_progressive",
    ]
    ORGANISMES_PAYEURS = ["CPAM", "MSA", "CNAV", "caisse_complementaire"]
    ref_date = date(2015, 1, 1)
    span_debut = (date(2025, 12, 31) - ref_date).days

    rows = []
    for i in range(NUM_PRESTATIONS_SOCIALES):
        anomalie_doublon = random.random() < 0.03
        date_debut = ref_date + timedelta(days=random.randint(0, span_debut))
        if random.random() < 0.20:
            date_fin = None
        else:
            date_fin = date_debut + timedelta(days=random.randint(7, 730))
        rows.append({
            "id_prestation": i + 1,
            "nir_fk": random.choice(nir_list),
            "type_prestation": random.choice(TYPES_PRESTATION),
            "montant_verse": round(random.uniform(200.0, 18000.0), 2),
            "date_debut": date_debut,
            "date_fin": date_fin,
            "organisme_payeur": random.choice(ORGANISMES_PAYEURS),
            "justifie_trou_carriere": random.random() < 0.35,
            "anomalie_doublon": anomalie_doublon,
        })
    prestations_sociales = pd.DataFrame(rows)
    log.info(f"  prestations_sociales: {len(prestations_sociales)} rows")

    return {
        "calcul_pension": calcul_pension,
        "assures": assures,
        "carriere_trimestres": carriere_trimestres,
        "prestations_sociales": prestations_sociales,
    }


# ---------------------------------------------------------------------------
# _val — SQL literal converter (order is critical — do not reorder)
# ---------------------------------------------------------------------------
def _val(v):
    from datetime import date as date_type, datetime as datetime_type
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


# ---------------------------------------------------------------------------
# _upload_one — per-table worker
# ---------------------------------------------------------------------------
_BATCH = 200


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
        n = (len(rows) + _BATCH - 1) // _BATCH
        with engine.begin() as conn:
            for i in range(n):
                chunk = rows[i * _BATCH:(i + 1) * _BATCH]
                values = ", ".join(
                    "(" + ", ".join(_val(row[c]) for c in cols) + ")"
                    for row in chunk
                )
                conn.execute(text(f"INSERT INTO {full} VALUES {values}"))
        return {"table": table, "status": "ok", "rows": len(df)}
    except Exception as e:
        return {"table": table, "status": "error", "error": str(e)}


# ---------------------------------------------------------------------------
# upload — parallel, routes each table to its catalog
# ---------------------------------------------------------------------------
def upload(args, tables):
    workers = min(4, len(tables))
    log.info(f"Uploading {len(tables)} tables ({workers} parallel workers)...")
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {
            ex.submit(
                _upload_one,
                args.host, args.port, args.user, args.password,
                getattr(args, TABLE_CATALOG_KEY[t]),
                args.schema, t, df,
            ): t
            for t, df in tables.items()
        }
        for f in as_completed(futs):
            r = f.result()
            if r["status"] == "ok":
                log.info(f"  OK {r['table']}: {r['rows']} rows")
            else:
                log.error(f"  ERROR {r['table']}: {r['error']}")


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    p = argparse.ArgumentParser(
        description="Generate and load assure-carriere-retraite-360 demo dataset (multi-source) into Starburst."
    )
    p.add_argument("--host",            required=True,              help="Starburst hostname")
    p.add_argument("--port",            default="443",              help="Starburst port (default 443)")
    p.add_argument("--user",            required=True,              help="Starburst username")
    p.add_argument("--password",        required=True,              help="Starburst password")
    p.add_argument("--iceberg-catalog", default="iceberg",          help="Iceberg catalog (default: iceberg)")
    p.add_argument("--mysql-catalog",   default="mysql",            help="MySQL catalog (default: mysql)")
    p.add_argument("--pg-catalog",      default="postgresql",       help="PostgreSQL catalog (default: postgresql)")
    p.add_argument("--schema",          default="cnav_raw",         help="Schema name, same on all 3 catalogs (default: cnav_raw)")
    p.add_argument("--location",        default="",                 help="S3 path for iceberg schema (required for load)")
    p.add_argument("--teardown",        action="store_true",        help="Drop all 3 schemas and exit")
    args = p.parse_args()

    if args.teardown:
        teardown(args)
    else:
        if not args.location:
            p.error("--location is required when loading data (iceberg schema)")
        setup(args)
        tables = generate_data()
        upload(args, tables)
        log.info(
            "Done. Data loaded to %s.%s / %s.%s / %s.%s",
            args.iceberg_catalog, args.schema,
            args.mysql_catalog, args.schema,
            args.pg_catalog, args.schema,
        )
