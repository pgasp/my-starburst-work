-- CNAM CoeurDATA — erasme_5M large-volume encrypted dataset (DDL only)
-- Catalog: iceberg | Schema: erasme_5M
--
-- Target schema for the new large-volume Erasme dataset described in
-- account/CNAM/poc/coeurdata/2026-09-18 - Plan Implementation Chiffrement
-- AES-256 assmac_act (erasme_5M).md — a >5M-row `vact` table used to test
-- the real POC query Q1 (queries/POC-Trino-Rewritten.sql) at volume, with
-- `assmac_act` protected by application-level encryption instead of the
-- ROUGE exclusion used in iceberg.coeurdata.vact (see coeurdata_views.sql).
--
-- This file is DDL TO BE RUN MANUALLY, later, against the `pga` cluster by
-- someone with the right privileges (e.g. via the Trino CLI or a BIAC
-- `sysadmin`-scoped session). It is not executed by any script in this repo.
--
-- STATUS (2026-09-18): already executed against pga — schema + both tables
-- exist. This catalog has no default warehouse dir configured
-- (hive.metastore.glue.default-warehouse-dir unset), so CREATE TABLE without
-- an explicit `location` fails with HIVE_DATABASE_LOCATION_ERROR — the
-- `location` clauses below were added after discovering this, following the
-- existing bucket convention seen on iceberg.cnam_parameter.passeport
-- (s3://pascal-gasp-april2025/iceberg/demo/cnam-coeurdata-biac-demo/...).
--
-- H7 (plan note, tranchée 2026-09-18): da_pra_r migrates to Iceberg here
-- (same schema as vact, per the plan's "même schéma ou schéma miroir"
-- option) so both sides of the Q1 join benefit from Iceberg metadata
-- pruning instead of a Postgres/Iceberg mixed join.

CREATE SCHEMA IF NOT EXISTS iceberg.erasme_5M;

-- vact — >5M synthetic rows, partitioned by caiexe_act (row-level security
-- target elsewhere in this project, and the natural pruning key for Q1's
-- date-range + caisse filters).
--
-- assmac_act stores base64(IV(12) || ciphertext || tag(16)) produced by
-- AES-256-GCM at ingestion time (Python, `cryptography.AESGCM`, per the
-- plan note section 1) — NOT the plaintext value. Decryption is exposed
-- only via the `decrypt_assmac()` UDF (starburst-cnam-passeport plugin,
-- pending build/deploy per the plan's steps 5-8) and gated by BIAC — see
-- setup-decrypt-role-grants.py in this same folder for the role/grant/mask
-- side of this. Column type is VARCHAR: no fixed ciphertext length is
-- assumed (base64 of IV||ciphertext||tag grows with plaintext length).
CREATE TABLE IF NOT EXISTS iceberg.erasme_5M.vact (
    exenum_act  VARCHAR,  -- join key (Q1: pra.pfs_pfs_num = act.exenum_act) — generated within da_pra_r's pfs_pfs_num domain, see plan note "concordance référentielle"
    exndrd_act  DATE,     -- used in Q1's WHERE range filter (exndrd_act >= 2017-01-01 AND < 2017-02-01)
    prsnat_act  VARCHAR,
    benidf_act  VARCHAR,
    paimnt_act  DOUBLE,
    caiexe_act  VARCHAR,  -- partition key; row-level security target on the iceberg.coeurdata.vact pattern
    assmac_act  VARCHAR   -- base64(IV || AES-256-GCM ciphertext || tag) — CIPHERTEXT ONLY, never plaintext. Decrypt only via decrypt_assmac() under BIAC control.
)
WITH (
    partitioning = ARRAY['caiexe_act'],
    location = 's3://pascal-gasp-april2025/iceberg/demo/cnam-coeurdata-biac-demo/erasme_5m/vact'
);

-- da_pra_r — dimension-like table (praticiens/spécialités), small relative
-- to vact, no partitioning needed. Columns match the existing
-- postgres.sniiram_evreux.da_pra_r columns actually used by Q1 (see
-- iceberg.coeurdata.da_pra_r in coeurdata_views.sql for the full/legacy
-- column set — this table only carries the 4 columns Q1 needs).
CREATE TABLE IF NOT EXISTS iceberg.erasme_5M.da_pra_r (
    pfs_pfs_num  VARCHAR,  -- join key (Q1: pra.pfs_pfs_num = act.exenum_act)
    sta_pfs_num  VARCHAR,  -- Q1 GROUP BY column
    pfs_pra_spe  VARCHAR,  -- Q1 filter (IN ('01','12')) + GROUP BY column
    exc_exc_nat  VARCHAR   -- Q1 filter (NOT IN ('07','09'))
)
WITH (
    location = 's3://pascal-gasp-april2025/iceberg/demo/cnam-coeurdata-biac-demo/erasme_5m/da_pra_r'
);
