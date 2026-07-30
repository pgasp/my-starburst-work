"""
cnav-fraude-justificatifs-data.py — Starburst demo dataset loader (multi-source)

Domain  : Risk / Détection de fraude sur justificatifs de régularisation de trimestres
Tables  : iceberg.cnav_raw    — justificatifs (fact, 4 500 rows)
                               — dossiers_regularisation (fact, 3 000 rows)
          mysql.cnav_raw      — signaux_fraude (operational, 350 rows)
          postgresql.cnav_raw — referentiel_entreprises (ref, 800 rows)

Usage:
    pip install pandas faker trino sqlalchemy numpy

    python cnav-fraude-justificatifs-data.py \
      --host <host> --user <user> --password *** \
      --schema cnav_raw \
      --location s3://officialdemowarpspeed2/emea/cnav_raw

Teardown:
    python cnav-fraude-justificatifs-data.py --host ... --user ... --password ... \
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

NUM_REFERENTIEL_ENTREPRISES = 2000
NUM_DOSSIERS_REGULARISATION = 150000
NUM_JUSTIFICATIFS = 225000
NUM_SIGNAUX_FRAUDE = 12000

# ---------------------------------------------------------------------------
# DDL — split by connector type
# ---------------------------------------------------------------------------
DDL_ICEBERG = {
    "dossiers_regularisation": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.dossiers_regularisation (
            id_dossier              VARCHAR,
            nir                     VARCHAR,
            date_depot              DATE,
            periode_debut           DATE,
            periode_fin             DATE,
            nb_trimestres_demandes  INTEGER,
            statut                  VARCHAR,
            caisse_carsat           VARCHAR,
            date_traitement         DATE
        ) WITH (format = 'PARQUET')
    """,
    "justificatifs": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.justificatifs (
            id_justificatif         VARCHAR,
            id_dossier              VARCHAR,
            type_document           VARCHAR,
            employeur_declare       VARCHAR,
            siret_declare           VARCHAR,
            date_document           DATE,
            montant_salaire_brut    DECIMAL(10,2),
            template_id             VARCHAR,
            nb_occurrences_template INTEGER,
            fraude_flag             BOOLEAN
        ) WITH (format = 'PARQUET')
    """,
}

DDL_MYSQL = {
    "signaux_fraude": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.signaux_fraude (
            id_signal               VARCHAR(15),
            id_dossier              VARCHAR(15),
            type_signal             VARCHAR(30),
            score_risque            INTEGER,
            date_detection          DATE,
            detail                  VARCHAR(500),
            alerte_active           BOOLEAN,
            controleur_assigne      VARCHAR(20),
            nb_caisses_touchees     INTEGER
        )
    """,
}

DDL_PG = {
    "referentiel_entreprises": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.referentiel_entreprises (
            siret               VARCHAR,
            siren               VARCHAR,
            raison_sociale      VARCHAR,
            code_naf            VARCHAR,
            actif               BOOLEAN,
            date_creation       DATE,
            date_fermeture      DATE,
            code_postal         VARCHAR
        )
    """,
}

# table → catalog argparse attr
TABLE_CATALOG_KEY = {
    "justificatifs": "iceberg_catalog",
    "dossiers_regularisation": "iceberg_catalog",
    "signaux_fraude": "mysql_catalog",
    "referentiel_entreprises": "pg_catalog",
}

# ---------------------------------------------------------------------------
# Static / domain reference data helpers
# ---------------------------------------------------------------------------
_NAF_CODES = [
    "6201Z", "6202A", "6311Z", "6419Z", "6491Z",
    "7010Z", "7021Z", "4711A", "4711B", "4719A",
    "8510Z", "8520Z", "8531Z", "8532Z", "8551Z",
    "8610Z", "8621Z", "8622A", "8710A", "8810A",
    "4941A", "4941B", "4942Z", "5210B", "5221Z",
    "9001Z", "9002Z", "9004Z", "9311Z", "9312Z",
]

_CARSAT_CODES = [
    "CARSAT-ALS", "CARSAT-AQUI", "CARSAT-AURA", "CARSAT-BNO",
    "CARSAT-BRET", "CARSAT-CEN", "CARSAT-IDF", "CARSAT-LAN",
    "CARSAT-MPC", "CARSAT-NE", "CARSAT-NO", "CARSAT-PACA",
    "CARSAT-SE", "CARSAT-SVO",
]

_STATUTS_DOSSIER = ["EN_COURS", "VALIDE", "REJETE", "EN_CONTROLE"]
_STATUTS_WEIGHTS = [0.35, 0.40, 0.15, 0.10]

_TYPES_DOCUMENT = ["BULLETIN_SALAIRE", "ATTESTATION_EMPLOYEUR", "CONTRAT_TRAVAIL", "AUTRE"]
_TYPES_DOCUMENT_WEIGHTS = [0.60, 0.20, 0.15, 0.05]

_TYPES_SIGNAL = [
    "SIRET_INCONNU", "SIRET_INACTIF", "TEMPLATE_REUTILISE",
    "MONTANT_ANORMAL", "EMPLOYEUR_FICTIF",
]

_CONTROLEURS = [f"CTRL-{i:03d}" for i in range(1, 51)]


def _random_siret():
    siren = "".join([str(random.randint(0, 9)) for _ in range(9)])
    nic = "".join([str(random.randint(0, 9)) for _ in range(5)])
    return siren + nic


def _nir():
    sexe = random.choice(["1", "2"])
    annee = f"{random.randint(50, 99):02d}"
    mois = f"{random.randint(1, 12):02d}"
    dept = random.choice(["75", "69", "13", "31", "33", "06", "59", "67", "76", "44"])
    commune = f"{random.randint(1, 999):03d}"
    ordre = f"{random.randint(1, 999):03d}"
    base = sexe + annee + mois + dept + commune + ordre
    cle = 97 - (int(base) % 97)
    return base + f"{cle:02d}"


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

    # Iceberg — create schema if not exists, then drop/recreate only UC2 tables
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

    # MySQL — schema IF NOT EXISTS, drop only UC2 tables, then recreate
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
# generate_data
# ---------------------------------------------------------------------------
def generate_data():
    log.info("Generating data...")

    # referentiel_entreprises (→ postgresql)
    rows = []
    for i in range(NUM_REFERENTIEL_ENTREPRISES):
        siren = "".join([str(random.randint(0, 9)) for _ in range(9)])
        nic = "".join([str(random.randint(0, 9)) for _ in range(5)])
        siret = siren + nic
        actif = random.random() > 0.08
        date_creation = date(1990, 1, 1) + timedelta(days=random.randint(0, 365 * 30))
        date_fermeture = (date_creation + timedelta(days=random.randint(365, 365 * 15))) if not actif else None
        rows.append({
            "siret": siret,
            "siren": siren,
            "raison_sociale": fake.company(),
            "code_naf": random.choice(_NAF_CODES),
            "actif": actif,
            "date_creation": date_creation,
            "date_fermeture": date_fermeture,
            "code_postal": fake.postcode(),
        })
    referentiel_entreprises = pd.DataFrame(rows)
    siret_list = referentiel_entreprises["siret"].tolist()
    log.info(f"  referentiel_entreprises: {len(referentiel_entreprises)} rows")

    # dossiers_regularisation (→ iceberg)
    rows = []
    for i in range(NUM_DOSSIERS_REGULARISATION):
        date_depot = date(2023, 1, 1) + timedelta(days=random.randint(0, 365 * 2))
        p_start_year = random.randint(1980, 2010)
        p_start = date(p_start_year, random.randint(1, 12), 1)
        nb_trimestres = random.randint(1, 8)
        p_end = date(min(p_start_year + nb_trimestres // 4 + 1, 2020), random.randint(1, 12), 1)
        statut = random.choices(_STATUTS_DOSSIER, weights=_STATUTS_WEIGHTS)[0]
        date_traitement = (date_depot + timedelta(days=random.randint(10, 180))) if statut in ("VALIDE", "REJETE") else None
        rows.append({
            "id_dossier": f"DOS-{i + 1:06d}",
            "nir": _nir(),
            "date_depot": date_depot,
            "periode_debut": p_start,
            "periode_fin": p_end,
            "nb_trimestres_demandes": nb_trimestres,
            "statut": statut,
            "caisse_carsat": random.choice(_CARSAT_CODES),
            "date_traitement": date_traitement,
        })
    dossiers_regularisation = pd.DataFrame(rows)
    id_dossier_list = dossiers_regularisation["id_dossier"].tolist()
    log.info(f"  dossiers_regularisation: {len(dossiers_regularisation)} rows")

    # justificatifs (→ iceberg)
    legit_templates = [f"TPL-{i:03d}" for i in range(1, 21)]
    suspect_templates = [f"TPL-{i:03d}" for i in range(900, 911)]

    rows = []
    for i in range(NUM_JUSTIFICATIFS):
        fraude_flag = random.random() < 0.05
        if fraude_flag:
            siret_declare = _random_siret()
            while siret_declare in siret_list:
                siret_declare = _random_siret()
            template_id = random.choice(suspect_templates)
            nb_occurrences = random.randint(3, 12)
            montant = round(random.uniform(200, 800), 2)
        else:
            siret_declare = random.choice(siret_list)
            template_id = random.choice(legit_templates)
            nb_occurrences = random.randint(1, 2)
            montant = round(random.uniform(1500, 6000), 2)
        date_document = date(random.randint(1985, 2023), random.randint(1, 12), 1)
        rows.append({
            "id_justificatif": f"JUS-{i + 1:06d}",
            "id_dossier": random.choice(id_dossier_list),
            "type_document": random.choices(_TYPES_DOCUMENT, weights=_TYPES_DOCUMENT_WEIGHTS)[0],
            "employeur_declare": fake.company(),
            "siret_declare": siret_declare,
            "date_document": date_document,
            "montant_salaire_brut": montant,
            "template_id": template_id,
            "nb_occurrences_template": nb_occurrences,
            "fraude_flag": fraude_flag,
        })
    justificatifs = pd.DataFrame(rows)
    log.info(f"  justificatifs: {len(justificatifs)} rows (fraude_flag=True: {justificatifs['fraude_flag'].sum()})")

    # signaux_fraude (→ mysql)
    nb_dossiers_avec_signaux = int(NUM_DOSSIERS_REGULARISATION * 0.08)
    dossiers_avec_signaux = random.sample(id_dossier_list, nb_dossiers_avec_signaux)

    rows = []
    for i in range(NUM_SIGNAUX_FRAUDE):
        alerte_active = random.random() < 0.08
        type_signal = random.choices(_TYPES_SIGNAL, weights=[0.35, 0.20, 0.25, 0.12, 0.08])[0]
        score_risque = random.randint(50, 100) if alerte_active else random.randint(20, 85)
        id_dossier_signal = random.choice(dossiers_avec_signaux)
        if type_signal == "SIRET_INCONNU":
            detail = f"SIRET {_random_siret()} absent du référentiel Sirene"
        elif type_signal == "SIRET_INACTIF":
            detail = f"Établissement radié depuis le {date(2010, random.randint(1, 12), 1).isoformat()}"
        elif type_signal == "TEMPLATE_REUTILISE":
            tpl = random.choice(suspect_templates)
            detail = f"Template {tpl} détecté {random.randint(3, 12)} fois dans {random.randint(2, 6)} caisses CARSAT"
        elif type_signal == "MONTANT_ANORMAL":
            detail = f"Salaire brut déclaré {round(random.uniform(100, 500), 2)} € incohérent avec secteur NAF {random.choice(_NAF_CODES)}"
        else:
            detail = f"Aucune correspondance pour '{fake.company()}' dans le registre Sirene"
        rows.append({
            "id_signal": f"SIG-{i + 1:05d}",
            "id_dossier": id_dossier_signal,
            "type_signal": type_signal,
            "score_risque": score_risque,
            "date_detection": date(2023, 1, 1) + timedelta(days=random.randint(0, 365 * 2)),
            "detail": detail,
            "alerte_active": alerte_active,
            "controleur_assigne": random.choice(_CONTROLEURS) if not alerte_active else None,
            "nb_caisses_touchees": random.randint(1, 6),
        })
    signaux_fraude = pd.DataFrame(rows)
    log.info(f"  signaux_fraude: {len(signaux_fraude)} rows (alerte_active=True: {signaux_fraude['alerte_active'].sum()})")

    return {
        "referentiel_entreprises": referentiel_entreprises,
        "dossiers_regularisation": dossiers_regularisation,
        "justificatifs": justificatifs,
        "signaux_fraude": signaux_fraude,
    }


# ---------------------------------------------------------------------------
# _val — SQL literal converter (order is critical — do not reorder)
# ---------------------------------------------------------------------------
def _val(v, catalog=""):
    from datetime import date as date_type, datetime as datetime_type
    if v is None:
        return "NULL"
    if isinstance(v, (bool, np.bool_)):
        # MySQL maps BOOLEAN → tinyint(1); Trino rejects boolean literal for tinyint
        if "mysql" in catalog.lower():
            return "1" if v else "0"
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
                    "(" + ", ".join(_val(row[c], catalog) for c in cols) + ")"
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
        description="Generate and load fraude-justificatifs-retraite demo dataset (multi-source) into Starburst."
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
