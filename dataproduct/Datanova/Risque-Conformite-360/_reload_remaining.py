"""
Targeted reload: keeps postgresql.clients (20 000 rows already loaded),
reloads iceberg.virements_transfrontaliers and mysql PEP/sanctions tables
with data consistent with the existing clients.
"""
import sys, time, logging, random
from datetime import date, timedelta
from sqlalchemy import create_engine, text
import importlib.util, pathlib
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)

# ── Load data module ────────────────────────────────────────────────────────
spec = importlib.util.spec_from_file_location(
    "data_mod",
    pathlib.Path(__file__).parent / "risque-conformite-360-data.py"
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

# ── Load env ────────────────────────────────────────────────────────────────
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
DEMO_DATE = mod.DEMO_DATE


# ── Step 1: read existing clients from PostgreSQL ───────────────────────────
log.info("Reading existing clients from postgresql...")
pg_engine = create_engine(
    f"trino://{args.user}:{args.password}@{args.host}:{args.port}/postgresql",
    connect_args={"http_scheme": "https"}
)
with pg_engine.connect() as conn:
    conn.execute(text("SET SESSION skip_results_cache = true"))
    r = conn.execute(text(
        f'SELECT client_id, prenom, nom, pays, date_ouverture_compte, segment_client '
        f'FROM "postgresql"."{args.schema}"."clients"'
    ))
    client_rows = [dict(row._mapping) for row in r]

log.info(f"  {len(client_rows)} clients read from PostgreSQL.")
client_id_list = [c["client_id"] for c in client_rows]

# Recent clients: date_ouverture_compte within 30 days of DEMO_DATE
cutoff = DEMO_DATE - timedelta(days=29)
recent_clients = [c for c in client_rows if c["date_ouverture_compte"] >= cutoff]
log.info(f"  {len(recent_clients)} recent clients (<30 days from {DEMO_DATE})")


# ── Step 2: generate PEP list with matches on existing recent clients ───────
log.info("Generating liste_pep...")
fake = mod.fake
FONCTIONS_PEP          = mod.FONCTIONS_PEP
NIVEAUX_RISQUE         = mod.NIVEAUX_RISQUE
PAYS_PERIMETRE         = mod.PAYS_PERIMETRE
PROGRAMMES_SANCTION    = mod.PROGRAMMES_SANCTION
PAYS_SANCTION          = mod.PAYS_SANCTION
NUM_LISTE_PEP          = mod.NUM_LISTE_PEP
NUM_SANCTIONS          = mod.NUM_SANCTIONS_INTERNATIONALES
N_PEP_MATCH            = mod.N_PEP_MATCH_CLIENTS
N_SANC_MATCH           = mod.N_SANCTION_MATCH_CLIENTS
DEVISES                = mod.DEVISES
TYPES_VIREMENT         = mod.TYPES_VIREMENT
STATUTS_VIREMENT       = mod.STATUTS_VIREMENT
PAYS_DESTINATION       = mod.PAYS_DESTINATION
RATE_VIREMENT_48H      = mod.RATE_VIREMENT_48H
RATE_MONTANT_ELEVE     = mod.RATE_MONTANT_ELEVE
DEMO_DATETIME          = mod.DEMO_DATETIME
NUM_VIREMENTS          = mod.NUM_VIREMENTS_TRANSFRONTALIERS

pep_rows = []
used_pep = set()

n_pep_match = min(N_PEP_MATCH, len(recent_clients))
matched_recent = random.sample(recent_clients, n_pep_match) if recent_clients else []
for c in matched_recent:
    nom_complet = f"{c['prenom']} {c['nom']}"
    if nom_complet in used_pep:
        continue
    used_pep.add(nom_complet)
    pep_rows.append({
        "nom_pep": nom_complet,
        "fonction_politique": random.choice(FONCTIONS_PEP),
        "pays": c["pays"],
        "niveau_risque": "Élevé",
    })

while len(pep_rows) < NUM_LISTE_PEP:
    nom_complet = f"{fake.first_name()} {fake.last_name()}"
    if nom_complet in used_pep:
        continue
    used_pep.add(nom_complet)
    pep_rows.append({
        "nom_pep": nom_complet,
        "fonction_politique": random.choice(FONCTIONS_PEP),
        "pays": random.choice(PAYS_PERIMETRE + ["ESP", "BEL", "CHE"]),
        "niveau_risque": random.choice(NIVEAUX_RISQUE),
    })

liste_pep_df = pd.DataFrame(pep_rows)
log.info(f"  liste_pep: {len(liste_pep_df)} rows ({n_pep_match} matching recent clients)")


# ── Step 3: generate sanctions with matches on existing clients ──────────────
log.info("Generating sanctions_internationales...")
sanction_rows = []
used_sanc = set()

n_sanc_match = min(N_SANC_MATCH, len(client_rows))
matched_clients = random.sample(client_rows, n_sanc_match)
for c in matched_clients:
    nom_complet = f"{c['prenom']} {c['nom']}"
    if nom_complet in used_sanc:
        continue
    used_sanc.add(nom_complet)
    sanction_rows.append({
        "entite_sanctionnee": nom_complet,
        "pays": c["pays"],
        "programme_sanction": random.choice(PROGRAMMES_SANCTION),
        "date_inscription": DEMO_DATE - timedelta(days=random.randint(60, 365 * 4)),
    })

while len(sanction_rows) < NUM_SANCTIONS:
    if random.random() < 0.5:
        nom_complet = fake.company()
    else:
        nom_complet = f"{fake.first_name()} {fake.last_name()}"
    if nom_complet in used_sanc:
        continue
    used_sanc.add(nom_complet)
    sanction_rows.append({
        "entite_sanctionnee": nom_complet,
        "pays": random.choice(PAYS_SANCTION),
        "programme_sanction": random.choice(PROGRAMMES_SANCTION),
        "date_inscription": DEMO_DATE - timedelta(days=random.randint(30, 365 * 6)),
    })

sanctions_df = pd.DataFrame(sanction_rows)
log.info(f"  sanctions: {len(sanctions_df)} rows ({n_sanc_match} matching existing clients)")


# ── Step 4: generate virements (uses client_id_list from real clients) ───────
log.info(f"Generating virements_transfrontaliers ({NUM_VIREMENTS} rows)...")
window_48h_start = DEMO_DATETIME - timedelta(hours=48)
window_7d_start  = DEMO_DATETIME - timedelta(days=7)
vir_rows = []
for i in range(NUM_VIREMENTS):
    in_48h = random.random() < RATE_VIREMENT_48H
    montant_eleve = random.random() < RATE_MONTANT_ELEVE
    if in_48h:
        dt = window_48h_start + timedelta(seconds=random.randint(0, int(48 * 3600)))
    else:
        if random.random() < 0.15:
            dt = window_7d_start + timedelta(seconds=random.randint(0, int(5 * 24 * 3600)))
        else:
            dt = DEMO_DATETIME - timedelta(days=random.randint(8, 730), seconds=random.randint(0, 86399))
    dt = dt.replace(microsecond=0)
    montant = round(random.uniform(80000, 950000), 2) if montant_eleve else round(random.uniform(50, 30000), 2)
    pays_origine = random.choice(PAYS_PERIMETRE)
    pays_destination = random.choice(PAYS_DESTINATION)
    while pays_destination == pays_origine:
        pays_destination = random.choice(PAYS_DESTINATION)
    vir_rows.append({
        "transaction_id": f"VIR-{i+1:06d}",
        "client_id": random.choice(client_id_list),
        "montant": montant,
        "devise": random.choice(DEVISES),
        "pays_origine": pays_origine,
        "pays_destination": pays_destination,
        "date_heure_execution": dt,
        "type_virement": random.choice(TYPES_VIREMENT),
        "statut": random.choices(STATUTS_VIREMENT, weights=[80, 10, 6, 4], k=1)[0],
        "montant_eleve_flag": montant_eleve,
    })
virements_df = pd.DataFrame(vir_rows)
n_48h = sum(1 for r in vir_rows if r["date_heure_execution"] >= window_48h_start)
log.info(f"  virements: {len(virements_df)} rows ({n_48h} dans les 48h)")


# ── Step 5: drop + recreate iceberg virements table ─────────────────────────
log.info("Resetting iceberg.virements_transfrontaliers...")
iceberg_engine = create_engine(
    f"trino://{args.user}:{args.password}@{args.host}:{args.port}/iceberg",
    connect_args={"http_scheme": "https"}
)
with iceberg_engine.begin() as conn:
    conn.execute(text(f'DROP TABLE IF EXISTS "iceberg"."{args.schema}"."virements_transfrontaliers"'))
    log.info("  Dropped existing virements table.")
with iceberg_engine.begin() as conn:
    conn.execute(text(
        f'CREATE TABLE IF NOT EXISTS "iceberg"."{args.schema}"."virements_transfrontaliers" ('
        f'  transaction_id VARCHAR, client_id VARCHAR, montant DECIMAL(10,2),'
        f'  devise VARCHAR, pays_origine VARCHAR, pays_destination VARCHAR,'
        f'  date_heure_execution TIMESTAMP, type_virement VARCHAR,'
        f'  statut VARCHAR, montant_eleve_flag BOOLEAN'
        f') WITH (format = \'PARQUET\')'
    ))
    log.info("  Created virements table.")


# ── Step 6: upload tables (sequential, with retry) ──────────────────────────
def upload_table(catalog, table, df):
    log.info(f"Uploading {catalog}.{args.schema}.{table} ({len(df)} rows)...")
    for attempt in range(1, 8):
        result = mod._upload_one(
            args.host, args.port, args.user, args.password,
            catalog, args.schema, table, df
        )
        if result["status"] == "ok":
            log.info(f"  ✅ {result['table']}: {result['rows']} rows")
            return True
        else:
            if attempt < 7:
                log.warning(f"  Attempt {attempt}/7 FAIL — retry in 10s ({result['error'][:80]})")
                time.sleep(10)
            else:
                log.error(f"  FAIL after 7 attempts {table}: {result['error'][:120]}")
                return False
    return False

tasks = [
    ("iceberg",      "virements_transfrontaliers", virements_df),
    ("mysql",        "sanctions_internationales",  sanctions_df),
    ("mysql",        "liste_pep",                  liste_pep_df),
]

all_ok = True
for catalog, table, df in tasks:
    ok = upload_table(catalog, table, df)
    if not ok:
        all_ok = False

if all_ok:
    log.info("✅ All remaining tables loaded successfully.")
else:
    log.error("Some tables failed to load.")
    sys.exit(1)
