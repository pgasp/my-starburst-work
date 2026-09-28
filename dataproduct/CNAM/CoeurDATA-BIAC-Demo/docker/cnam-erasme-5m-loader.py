"""
Generate and load the CNAM CoeurDATA "erasme_5M" synthetic scale-test dataset.

Companion script to cnam-coeurdata-biac-demo-data.py, but purpose-built to push
5,000,000 synthetic Erasme "vact" rows (plus their referenced practitioners)
into a NEW Iceberg schema on the Starburst "pga" cluster, to scale-test the
CoeurDATA BIAC demo queries and exercise a new AES-256-GCM encrypted column.
Does NOT touch or modify the existing sniiram_evreux / erasme1..4 (postgres
catalog) demo schemas or their loader script.

Tables created (catalog.schema defaults to iceberg.erasme_5m):

  1. da_pra_r  — practitioners. Generated FIRST. Columns: pfs_pfs_num,
     sta_pfs_num, pfs_pra_spe, exc_exc_nat. Cardinality is derived from the
     target vact volume, not hardcoded: with --practitioner-min-acts /
     --practitioner-max-acts (default 500-2000 acts/practitioner over the
     whole dataset), num_vact / avg_acts_per_practitioner gives ~4,000
     practitioners for the 5,000,000-row default — inside the intended
     2,500-10,000 range (override with --num-practitioners to pin it
     explicitly).

  2. vact — acts. Exactly --num-vact rows (default 5,000,000). Columns:
     exenum_act, exndrd_act (DATE), prsnat_act, benidf_act, paimnt_act,
     caiexe_act (reuses the 9 real caisse codes from the existing demo
     script), and the NEW assmac_act column (AES-256-GCM encrypted).

REFERENTIAL CONCORDANCE
------------------------
exenum_act is NEVER generated independently. Both da_pra_r.pfs_pfs_num and
vact.exenum_act are sampled from the exact same in-memory practitioner-id
array, using the exact same non-uniform (Zipf-like power-law) weight vector,
so that `da_pra_r.pfs_pfs_num = vact.exenum_act` actually matches at realistic
join fan-out (a handful of very active practitioners carry a large share of
acts, the long tail carries the rest) instead of degenerating into an
almost-empty join. The weight vector is computed once in the parent process
and handed to every worker process unchanged.

exndrd_act is spread uniformly across 2016-01-01..2018-12-31 (3 full years,
~1,096 days) so that a `WHERE exndrd_act >= DATE '2017-01-01' AND <
DATE '2017-02-01'` filter (the shape used by the real POC queries) returns a
normal ~1/36th slice of the data — not a sliver, not most of the table.

ENCRYPTION CONTRACT (assmac_act) — must match byte-for-byte on any consumer
(e.g. a Java-side decryptor); do not deviate from this on either side:
  - Algorithm : AES-256-GCM
                (Java: Cipher.getInstance("AES/GCM/NoPadding");
                 Python: cryptography.hazmat.primitives.ciphers.aead.AESGCM)
  - Key       : 32 raw bytes, base64-encoded in the ERASME_ASSMAC_KEY env var
  - Nonce/IV  : 12 random bytes, freshly generated per value, never reused
  - Tag       : the 16-byte GCM tag is NOT handled separately — AESGCM.encrypt()
                returns ciphertext with the tag already appended, and that
                combined blob is treated as one opaque value throughout
                (matches Java Cipher#doFinal() with AES/GCM/NoPadding)
  - Encoding  : stored value = base64( nonce(12B) || ciphertext_with_tag )
  - AAD       : none
  - Failure   : decrypt_assmac() below fails CLOSED — any error (bad key,
                truncated/corrupted input, tag mismatch) raises
                DecryptionError and never returns partial/garbage plaintext.
                This script never decrypts (it only encrypts to load), the
                helper exists purely as the documented reference
                implementation of the contract's other half.

The plaintext behind assmac_act is a synthetic-looking "matricule" (Faker
numeric string) — it does not need to resemble a real matricule format since
assmac_act is a brand-new column introduced solely to scale-test encrypted
storage/BIAC masking, not a stand-in for real CNAM data.

USAGE
-----
Connection: --host/--port/--user/--password fall back to the SB_HOST /
SB_PORT / SB_USER / SB_PASSWORD env vars (same names as dataproduct/servers/
.env.<cluster> and the same names the erasme-5m-loader Kubernetes Job injects
via envFrom/secretRef) — never logged or printed.

ERASME_ASSMAC_KEY (base64 of 32 raw bytes) is REQUIRED and read only from the
environment (never as a CLI flag, so it never shows up in `ps`/shell history/
Job specs) — the script fails fast with a clear message if it is missing,
not valid base64, or does not decode to exactly 32 bytes.

Required pip packages: pandas, numpy, faker, sqlalchemy, trino, cryptography
"""
import argparse
import base64
import logging
import os
import random
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import date, datetime, timedelta

import numpy as np
import pandas as pd
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from faker import Faker
from sqlalchemy import create_engine, text

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
log = logging.getLogger(__name__)

# Reused verbatim from cnam-coeurdata-biac-demo-data.py — the 9 real caisse
# codes seen in the POC SQL.
CAISSES = ["741", "151", "011", "631", "431", "031", "072", "422", "261"]

# Small realistic specialty code set — '01' (medecine generale) and '12'
# (pediatrie) dominate, a handful of others fill out the tail.
SPECIALTY_CODES = ["01", "12", "03", "09", "14", "21"]
SPECIALTY_WEIGHTS = [0.40, 0.25, 0.12, 0.10, 0.08, 0.05]

# exc_exc_nat: '07' (fin activite) and '09' (PS fictif) are the real query's
# exclusion codes — deliberately rare here, everything else is common.
EXC_NAT_CODES = ["00", "01", "02", "03", "04", "07", "09"]
EXC_NAT_WEIGHTS = [0.35, 0.25, 0.15, 0.12, 0.09, 0.02, 0.02]

# sta_pfs_num — small status-code set (not a free-form id, unlike the
# original demo script's 7-digit filler).
STATUS_CODES = ["01", "02", "03", "09"]
STATUS_WEIGHTS = [0.70, 0.15, 0.10, 0.05]

DATE_RANGE_START = date(2016, 1, 1)
DATE_RANGE_END = date(2018, 12, 31)

DDL_DA_PRA_R = """
    CREATE TABLE IF NOT EXISTS {catalog}.{schema}.da_pra_r (
        pfs_pfs_num  VARCHAR(8),   -- BLEU: join key -> vact.exenum_act
        sta_pfs_num  VARCHAR(2),
        pfs_pra_spe  VARCHAR(2),
        exc_exc_nat  VARCHAR(2)
    )
    WITH (
        location = 's3://pascal-gasp-april2025/iceberg/demo/cnam-coeurdata-biac-demo/erasme_5m/da_pra_r'
    )
"""

DDL_VACT = """
    CREATE TABLE IF NOT EXISTS {catalog}.{schema}.vact (
        exenum_act  VARCHAR(8),    -- BLEU: join key -> da_pra_r.pfs_pfs_num
        exndrd_act  DATE,
        prsnat_act  VARCHAR(3),
        benidf_act  VARCHAR(7),
        paimnt_act  DECIMAL(9,2),
        caiexe_act  VARCHAR(3),
        assmac_act  VARCHAR(64)    -- AES-256-GCM: base64(nonce(12B) || ciphertext+tag(16B))
    )
    WITH (
        partitioning = ARRAY['caiexe_act'],
        location = 's3://pascal-gasp-april2025/iceberg/demo/cnam-coeurdata-biac-demo/erasme_5m/vact'
    )
"""


class DecryptionError(Exception):
    """Raised for any AES-GCM decrypt failure. Deliberately generic — never
    leaks whether the key, the nonce, or the tag was the problem."""


def load_encryption_key() -> bytes:
    """Read + validate ERASME_ASSMAC_KEY. Fails fast and loud; never prints
    the raw or decoded key."""
    raw = os.environ.get("ERASME_ASSMAC_KEY")
    if not raw:
        raise SystemExit(
            "ERASME_ASSMAC_KEY is not set. It must hold the base64 encoding "
            "of a 32-byte AES-256 key (see the encryption contract in this "
            "script's module docstring)."
        )
    try:
        key = base64.b64decode(raw, validate=True)
    except Exception:
        raise SystemExit("ERASME_ASSMAC_KEY is not valid base64.")
    if len(key) != 32:
        raise SystemExit(
            f"ERASME_ASSMAC_KEY must decode to exactly 32 bytes (AES-256); "
            f"got {len(key)} bytes."
        )
    return key


def encrypt_assmac(plaintext: str, key: bytes) -> str:
    """AES-256-GCM encrypt per the module's encryption contract.
    Returns base64(nonce(12B) || ciphertext_with_tag_appended)."""
    nonce = os.urandom(12)
    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(nonce, plaintext.encode("utf-8"), None)  # tag appended by AESGCM
    return base64.b64encode(nonce + ciphertext).decode("ascii")


def decrypt_assmac(value_b64: str, key: bytes) -> str:
    """AES-256-GCM decrypt per the module's encryption contract. Reference
    implementation of the other half of the contract — fails CLOSED: any
    problem (bad key, corrupt/truncated input, tag mismatch) raises
    DecryptionError, never returns partial or garbage plaintext."""
    try:
        raw = base64.b64decode(value_b64, validate=True)
        if len(raw) < 12 + 16:  # nonce + minimum GCM tag
            raise ValueError("ciphertext too short to contain nonce + tag")
        nonce, ciphertext = raw[:12], raw[12:]
        aesgcm = AESGCM(key)
        plaintext = aesgcm.decrypt(nonce, ciphertext, None)
        return plaintext.decode("utf-8")
    except Exception as e:
        raise DecryptionError("failed to decrypt assmac_act value") from e


def _zipf_weights(n: int, s: float = 1.2) -> np.ndarray:
    """Normalized power-law weights over n items — a handful of items get
    most of the mass, a long tail gets little. Not tied to generation order."""
    ranks = np.arange(1, n + 1, dtype=np.float64)
    w = 1.0 / np.power(ranks, s)
    return w / w.sum()


def _val(v):
    """Convert a Python value to a Trino SQL literal (same convention as
    cnam-coeurdata-biac-demo-data.py's _val helper)."""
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


def _make_engine(host, port, user, password, catalog):
    # sysadmin role required for CREATE SCHEMA/TABLE on iceberg — matches the
    # role scoping used elsewhere in this project for administrative writes
    # against pga (BIAC scripts, ad hoc DDL).
    return create_engine(
        f"trino://{user}:{password}@{host}:{port}/{catalog}",
        connect_args={"http_scheme": "https", "roles": {"system": "sysadmin"}},
    )


def _batched_insert(engine, full_table, df: pd.DataFrame, batch_size: int, log_prefix: str = ""):
    cols = df.columns.tolist()
    rows = df.where(pd.notnull(df), None).to_dict(orient="records")
    n_batches = (len(rows) + batch_size - 1) // batch_size
    with engine.connect() as conn:
        for i in range(n_batches):
            chunk = rows[i * batch_size:(i + 1) * batch_size]
            values = ", ".join(
                "(" + ", ".join(_val(row[c]) for c in cols) + ")" for row in chunk
            )
            conn.execute(text(f"INSERT INTO {full_table} VALUES {values}"))
            if (i + 1) % 20 == 0 or (i + 1) == n_batches:
                log.info(f"{log_prefix}  {(i + 1) * batch_size if (i + 1) < n_batches else len(rows)}/{len(rows)} rows inserted")


def setup_schema(args):
    engine = _make_engine(args.host, args.port, args.user, args.password, args.catalog)
    full_schema = f'"{args.catalog}"."{args.schema}"'
    with engine.connect() as conn:
        log.info(f"Ensuring schema {full_schema} exists...")
        conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {full_schema}"))
    for table, ddl in (("da_pra_r", DDL_DA_PRA_R), ("vact", DDL_VACT)):
        full_table = f'"{args.catalog}"."{args.schema}"."{table}"'
        try:
            with engine.connect() as conn:
                conn.execute(text(f"DROP TABLE {full_table}"))
        except Exception:
            pass  # did not exist yet — fine
        with engine.connect() as conn:
            conn.execute(text(ddl.format(catalog=args.catalog, schema=args.schema)))
    # Note: unlike the Postgres-connector demo tables in
    # cnam-coeurdata-biac-demo-data.py, Iceberg table visibility does not
    # suffer from that connector's metadata-cache lag, so no poll/wait loop
    # is needed here before inserting.
    log.info("Schema and tables ready.")


def teardown(args):
    engine = _make_engine(args.host, args.port, args.user, args.password, args.catalog)
    target = f'"{args.catalog}"."{args.schema}"'
    confirm = input(f"Drop {target} and ALL its tables? [yes/N] ").strip().lower()
    if confirm != "yes":
        log.info("Aborted.")
        return
    with engine.connect() as conn:
        log.info(f"Dropping {target}...")
        conn.execute(text(f"DROP SCHEMA IF EXISTS {target} CASCADE"))
    log.info("Done - schema dropped.")


def generate_and_load_practitioners(args, num_practitioners: int, seed: int):
    """Generates da_pra_r FIRST and returns (practitioner_ids, weights) so
    vact generation can sample exenum_act from the exact same domain."""
    rng = random.Random(seed)
    np_rng = np.random.default_rng(seed)

    # Sample from a large id space without materializing it (range supports
    # this efficiently) — 8-digit practitioner numbers, no collisions.
    practitioner_ids = [f"{n:08d}" for n in rng.sample(range(10_000_000, 100_000_000), num_practitioners)]
    weights = _zipf_weights(num_practitioners)  # index-aligned with practitioner_ids

    df = pd.DataFrame({
        "pfs_pfs_num": practitioner_ids,
        "sta_pfs_num": np_rng.choice(STATUS_CODES, size=num_practitioners, p=STATUS_WEIGHTS),
        "pfs_pra_spe": np_rng.choice(SPECIALTY_CODES, size=num_practitioners, p=SPECIALTY_WEIGHTS),
        "exc_exc_nat": np_rng.choice(EXC_NAT_CODES, size=num_practitioners, p=EXC_NAT_WEIGHTS),
    })

    log.info(f"da_pra_r: generated {len(df)} practitioners (Zipf-weighted activity)")
    engine = _make_engine(args.host, args.port, args.user, args.password, args.catalog)
    full_table = f'"{args.catalog}"."{args.schema}"."da_pra_r"'
    _batched_insert(engine, full_table, df, args.batch_size, log_prefix="da_pra_r")
    log.info(f"da_pra_r: {len(df)} rows loaded")

    return practitioner_ids, weights


def _generate_and_upload_vact_shard(shard_id, num_rows, practitioner_ids, weights, key,
                                     host, port, user, password, catalog, schema, batch_size, seed):
    """Runs in a worker process: vectorized-generates num_rows of vact and
    uploads them in batches. exenum_act is sampled from practitioner_ids
    using the SAME weight vector as da_pra_r — this is the referential
    concordance guarantee."""
    rng = np.random.default_rng(seed + shard_id)
    fake = Faker("fr_FR")
    fake.seed_instance(seed + shard_id)

    exenum_act = rng.choice(practitioner_ids, size=num_rows, p=weights)

    total_days = (DATE_RANGE_END - DATE_RANGE_START).days
    day_offsets = rng.integers(0, total_days + 1, size=num_rows)
    exndrd_act = [DATE_RANGE_START + timedelta(days=int(d)) for d in day_offsets]

    prsnat_act = rng.choice(["01", "02", "03"], size=num_rows)
    benidf_act = [f"BEN{n:04d}" for n in rng.integers(1000, 10000, size=num_rows)]
    paimnt_act = np.round(rng.uniform(15, 350, size=num_rows), 2)
    caiexe_act = rng.choice(CAISSES, size=num_rows)

    # Synthetic "matricule"-shaped plaintext (Faker) — format is not meant to
    # resemble a real matricule, only to look identifier-like before encryption.
    assmac_act = [
        encrypt_assmac(fake.numerify(text="#############"), key)  # 13 synthetic digits
        for _ in range(num_rows)
    ]

    df = pd.DataFrame({
        "exenum_act": exenum_act,
        "exndrd_act": exndrd_act,
        "prsnat_act": prsnat_act,
        "benidf_act": benidf_act,
        "paimnt_act": paimnt_act,
        "caiexe_act": caiexe_act,
        "assmac_act": assmac_act,
    })

    engine = _make_engine(host, port, user, password, catalog)
    full_table = f'"{catalog}"."{schema}"."vact"'
    try:
        _batched_insert(engine, full_table, df, batch_size, log_prefix=f"vact[shard {shard_id}]")
        return {"shard": shard_id, "status": "ok", "rows": num_rows}
    except Exception as e:
        return {"shard": shard_id, "status": "error", "error": str(e), "rows": num_rows}


def generate_and_load_vact(args, practitioner_ids, weights, key):
    shard_sizes = [args.num_vact // args.workers] * args.workers
    shard_sizes[-1] += args.num_vact - sum(shard_sizes)  # remainder to last shard

    log.info(f"vact: loading {args.num_vact} rows across {args.workers} worker(s)...")
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = {
            ex.submit(
                _generate_and_upload_vact_shard, shard_id, size, practitioner_ids, weights, key,
                args.host, args.port, args.user, args.password, args.catalog, args.schema,
                args.batch_size, args.seed,
            ): shard_id
            for shard_id, size in enumerate(shard_sizes)
        }
        total_ok = 0
        for f in as_completed(futs):
            r = f.result()
            if r["status"] == "ok":
                total_ok += r["rows"]
                log.info(f"  OK shard {r['shard']}: {r['rows']} rows")
            else:
                log.error(f"  ERROR shard {r['shard']}: {r['error']}")
    log.info(f"vact: {total_ok}/{args.num_vact} rows loaded successfully")


def main():
    p = argparse.ArgumentParser(
        description="Generate and load the CNAM CoeurDATA erasme_5M synthetic scale-test dataset "
                    "(da_pra_r + vact, with an AES-256-GCM encrypted assmac_act column).",
    )
    p.add_argument("--host", default=os.environ.get("SB_HOST"), help="Starburst hostname (env: SB_HOST)")
    p.add_argument("--port", default=os.environ.get("SB_PORT", "443"), help="Starburst port (env: SB_PORT)")
    p.add_argument("--user", default=os.environ.get("SB_USER"), help="Starburst username (env: SB_USER)")
    p.add_argument("--password", default=os.environ.get("SB_PASSWORD"), help="Starburst password (env: SB_PASSWORD) — never logged")
    p.add_argument("--catalog", default="iceberg", help="Target Iceberg catalog (default: iceberg)")
    p.add_argument("--schema", default="erasme_5m", help="Target schema (default: erasme_5m)")
    p.add_argument("--num-vact", type=int, default=5_000_000, help="Target row count for vact (default: 5,000,000)")
    p.add_argument("--num-practitioners", type=int, default=None,
                    help="Distinct practitioner count for da_pra_r / exenum_act domain. "
                         "Default: --num-vact / avg(--practitioner-min-acts, --practitioner-max-acts) "
                         "(e.g. ~4,000 for the 5,000,000-row default, within the intended 2,500-10,000 range).")
    p.add_argument("--practitioner-min-acts", type=int, default=500,
                    help="Assumed low end of acts/practitioner over the whole dataset, used only to derive the default practitioner count (default: 500)")
    p.add_argument("--practitioner-max-acts", type=int, default=2000,
                    help="Assumed high end of acts/practitioner over the whole dataset, used only to derive the default practitioner count (default: 2000)")
    p.add_argument("--batch-size", type=int, default=5000, help="Rows per batched INSERT statement (default: 5000)")
    p.add_argument("--workers", type=int, default=4, help="Parallel worker processes for vact generation/upload (default: 4)")
    p.add_argument("--seed", type=int, default=42, help="Random seed (default: 42)")
    p.add_argument("--teardown", action="store_true", help="Drop the target schema and all its tables, then exit")
    args = p.parse_args()

    if not args.teardown:
        missing = [n for n, v in (("--host/SB_HOST", args.host), ("--user/SB_USER", args.user), ("--password/SB_PASSWORD", args.password)) if not v]
        if missing:
            p.error(f"Missing required connection value(s): {', '.join(missing)}")

    if args.teardown:
        teardown(args)
        return

    key = load_encryption_key()

    if args.num_practitioners is not None:
        num_practitioners = args.num_practitioners
    else:
        avg_acts_per_practitioner = (args.practitioner_min_acts + args.practitioner_max_acts) / 2
        num_practitioners = max(1, round(args.num_vact / avg_acts_per_practitioner))
    log.info(f"Derived/using {num_practitioners} distinct practitioners for {args.num_vact} target vact rows")

    setup_schema(args)
    practitioner_ids, weights = generate_and_load_practitioners(args, num_practitioners, args.seed)
    generate_and_load_vact(args, practitioner_ids, weights, key)
    log.info(f"Done. Data available at {args.catalog}.{args.schema}.da_pra_r and {args.catalog}.{args.schema}.vact")


if __name__ == "__main__":
    main()
