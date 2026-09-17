-- CNAM CoeurDATA BIAC demo — "profil limite" views
-- Catalog: iceberg | Schema: coeurdata
--
-- Design (validated with Pascal, 2026-09-04):
--   - profil_libre  : full access to the raw Oracle/Postgres tables (all columns,
--                     no restriction) + ownership/maintenance rights on these views
--   - profil_limite : access ONLY to these 7 views, never to the raw tables directly
--
-- Column treatment by sensitivity color (POC_DATA_donnees sensibles_V0.6.xlsx):
--   VERT / BLEU (join key) / TEAL (caisse, row-level security target) -> included as-is
--   ROUGE (fully sensitive) / GRIS (technical, low value)             -> EXCLUDED from the view (confirmed unnecessary for the 4 real POC queries)
--   ORANGE (to pseudonymize)                                         -> exposed AS-IS in the view; hashing is done via a native BIAC column mask on poc_profil_limite (see note below), UNLESS used in a WHERE filter on the real value (see EXNDRD_ACT below)
--   JAUNE (pending MOA arbitration)                                  -> included in clear FOR THIS DEMO ONLY (see note below) -- REVISIT once CNAM arbitrates
--
-- Row-level security (caisse filtering) is NOT done in these views — it is applied
-- separately as a native Starburst BIAC row filter on the poc_profil_limite role,
-- targeting the TEAL column of each view (decoupled from the view definition).
--
-- MULTI-SCHEMA ERASME SPLIT (added 2026-09-07, request from Kader Kassed, email
-- 2026-09-04 "RE: POC Starburst - atelier Roles"): in reality there are 12 regional
-- Erasme bases nationally; this demo has only 1 real Erasme source (Dijon). To
-- simulate the national architecture, the 4 Erasme tables are now physically split
-- across 4 schemas (erasme1..erasme4) by caisse group — see
-- cnam-coeurdata-biac-demo-data.py for the generation/loading side. The 4 views
-- below UNION ALL across these schemas, each branch carrying its own explicit
-- WHERE IN (...) on the TEAL column — redundant with the physical split, but kept
-- as an explicit logical guarantee of scope rather than an implicit one (Pascal,
-- 2026-09-07). The views' external identity (iceberg.coeurdata.vact, etc.) is
-- unchanged, so the BIAC column mask on benidf_act and the row filter on
-- poc_profil_limite keep working with zero configuration change.
--
-- NOTE ON JAUNE COLUMNS (paimnt_act, prndsd_prn, prndsf_prn, remmnt_pij):
--   The sensitivity grid marks these "pending MOA arbitration -> not displayed by
--   default". However they are functionally REQUIRED by 3 of the 4 real POC queries
--   (SUM(paimnt_act), MIN/MAX/duration on prndsd_prn/prndsf_prn, SUM(remmnt_pij)).
--   Excluding them would make profil_limite unable to run those queries at all,
--   contradicting the "no functional limitation" requirement from the 2026-09-02
--   workshop. Decision (Pascal, 2026-09-04): include them in clear for this demo,
--   clearly flagged here — MUST be revisited once CNAM's MOA arbitrates.
--
-- NOTE ON EXNDRD_ACT (ORANGE, VACT):
--   Normally ORANGE = hash. But EXNDRD_ACT is used in a WHERE filter
--   (TO_CHAR(exndrd_act,'YYYYMM') = '201701') in the real query 1 — hashing it would
--   make that filter meaningless. Decision (Pascal, 2026-09-04): keep EXNDRD_ACT in
--   clear (same treatment as JAUNE, for the same functional reason). BENIDF_ACT
--   (the other ORANGE column in VACT) is only ever used in COUNT(DISTINCT ...), so
--   hashing it is safe (a deterministic hash preserves distinctness) and is applied.
--
-- NOTE ON BENIDF_ACT MASKING — MOVED FROM VIEW SQL TO A NATIVE BIAC COLUMN MASK (Pascal, 2026-09-04):
--   benidf_act is exposed AS-IS in this view (raw passthrough, see below). The hash
--   is NOT applied here in SQL — it is applied by a BIAC column mask attached to the
--   poc_profil_limite role (and inherited by the cnam_coeurdata_demo parent role),
--   on entity iceberg.coeurdata.vact, column benidf_act. This decouples masking from
--   the view definition, the same way row-level security (caisse filtering) is
--   already decoupled — consistent architecture, one mechanism (BIAC) for both.
--   profil_libre never queries this view for data (it reads the raw postgres table
--   directly), so it always sees the true value regardless.
--
--   Column mask expression (BIAC "vact_benidf_hash_salt", id=7):
--     to_hex(sha256(to_utf8(benidf_act || '|' || current_user)))
--
--   Salt = current_user: an unsalted hash is deterministic ACROSS users too, meaning
--   two different profil_limite holders (e.g. agents from two different caisses)
--   could correlate the same beneficiary by comparing identical hash values in their
--   respective exports — defeating the point of pseudonymization. Salting with
--   current_user makes the hash unique PER VIEWER, preventing that cross-user
--   correlation. This does NOT break COUNT(DISTINCT benidf_act): current_user is
--   constant for the whole duration of a single query, so within one query execution
--   the salt never changes — identical raw values still produce identical salted
--   hashes, and distinct raw values still produce distinct hashes (for that user).
--   Only comparisons ACROSS different users' query results become meaningless, which
--   is the intended effect. Verified: 235 = 235 distinct values on the same scope
--   (caisse 741), raw vs. hashed.
--
--   TRUNCATION (accepted, deliberate — Pascal, 2026-09-04): a BIAC column mask must
--   return a value matching the ORIGINAL column's declared type. benidf_act is
--   VARCHAR(7) (per POC_DATA_donnees sensibles_V0.6.xlsx: type CAR, longueur 7), so
--   the 64-hex-char SHA-256 output is silently truncated by the engine to 7
--   characters. Decision: accepted as-is, not worked around (e.g. not widening the
--   column or moving the hash back into view SQL to avoid the type constraint).
--   Rationale: benidf_act is NEVER used as a join key in the 4 real POC queries
--   (checked line by line) — only in COUNT(DISTINCT act.benidf_act) (query 1) — so
--   truncation cannot corrupt a join. The only residual risk is a COUNT(DISTINCT)
--   collision if two different beneficiaries truncate to the same 7-hex-char value;
--   negligible at this demo's scale (235 distinct values, 16^7 ≈ 268M possible
--   truncated hashes) but WOULD become a real risk at production scale (CNAM's real
--   beneficiary volumes) — flag for the real POC implementation, not blocking here.

-- ============================================================
-- sniiram_evreux side — NOT YET CLASSIFIED by CNAM (see plan note).
-- Included as-is (VERT-equivalent) until CNAM provides real classification.
-- ============================================================

CREATE OR REPLACE VIEW iceberg.coeurdata.da_pra_r AS
SELECT
    pfs_pfs_num,   -- not classified yet
    sta_pfs_num,   -- not classified yet
    pfs_pra_spe,   -- not classified yet
    exc_exc_nat,   -- not classified yet
    dte_ann_trt,   -- not classified yet
    dte_moi_fin    -- not classified yet
FROM postgres.sniiram_evreux.da_pra_r;

CREATE OR REPLACE VIEW iceberg.coeurdata.rf_pfs_r AS
SELECT
    pfs_rpp_num,   -- not classified yet
    pfs_rpp_cle,   -- not classified yet
    sta_pfs_num,   -- not classified yet
    pfs_pfs_num,   -- not classified yet
    pfs_pfs_cle,   -- not classified yet
    pfs_adl_num,   -- not classified yet
    pfs_adl_cle    -- not classified yet
FROM postgres.sniiram_evreux.rf_pfs_r;

CREATE OR REPLACE VIEW iceberg.coeurdata.rf_psc_r AS
SELECT
    pst_pps_num,   -- not classified yet
    psc_pps_num,   -- not classified yet
    pst_pro_cod,   -- not classified yet
    pst_fct_cod,   -- not classified yet
    psc_pro_cod,   -- not classified yet
    psc_fct_cod    -- not classified yet
FROM postgres.sniiram_evreux.rf_psc_r;

-- ============================================================
-- erasme1..erasme4 side — classified. asscle_act/assmac_act (VACT),
-- assmac_prn/liearc_prn (VPRN_BDO), telnum_pra (VPRA), macben_pij/cleben_pij (VPIJ)
-- are ROUGE/GRIS and are simply not selected below.
--
-- Each Erasme table is physically split across 4 schemas by caisse group (see
-- MULTI-SCHEMA ERASME SPLIT note above). Every UNION ALL branch carries its own
-- explicit WHERE IN (...) on the TEAL column.
-- ============================================================

CREATE OR REPLACE VIEW iceberg.coeurdata.vact AS
SELECT
    exenum_act,     -- BLEU: join key
    exndrd_act,     -- ORANGE, but used in a WHERE filter (see note above) -> kept in clear
    prsnat_act,     -- VERT
    benidf_act,     -- ORANGE: exposed as-is here — masked via BIAC column mask on poc_profil_limite (see note above), not in SQL
    paimnt_act,     -- JAUNE, pending MOA arbitration -> kept in clear for this demo, REVISIT
    caiexe_act      -- TEAL: row-level security target (BIAC row filter)
    -- assmac_act (ROUGE) and asscle_act (GRIS) intentionally excluded
FROM postgres.erasme1.vact WHERE caiexe_act IN ('741','151')
UNION ALL
SELECT exenum_act, exndrd_act, prsnat_act, benidf_act, paimnt_act, caiexe_act
FROM postgres.erasme2.vact WHERE caiexe_act IN ('011','631')
UNION ALL
SELECT exenum_act, exndrd_act, prsnat_act, benidf_act, paimnt_act, caiexe_act
FROM postgres.erasme3.vact WHERE caiexe_act IN ('431','031')
UNION ALL
SELECT exenum_act, exndrd_act, prsnat_act, benidf_act, paimnt_act, caiexe_act
FROM postgres.erasme4.vact WHERE caiexe_act IN ('072','422','261');

CREATE OR REPLACE VIEW iceberg.coeurdata.vprn_bdo AS
SELECT
    rpsnum_prn,     -- BLEU: join key
    prenum_prn,     -- BLEU: join key
    prnnat_prn,     -- VERT
    prndsd_prn,     -- JAUNE, pending MOA arbitration -> kept in clear for this demo, REVISIT (used in filter + MIN/MAX/duration)
    prndsf_prn,     -- JAUNE, pending MOA arbitration -> kept in clear for this demo, REVISIT (used in MIN/MAX/duration)
    gescai_prn      -- TEAL: row-level security target (BIAC row filter)
    -- assmac_prn (ROUGE) and liearc_prn (ROUGE) intentionally excluded
FROM postgres.erasme1.vprn_bdo WHERE gescai_prn IN ('741','151')
UNION ALL
SELECT rpsnum_prn, prenum_prn, prnnat_prn, prndsd_prn, prndsf_prn, gescai_prn
FROM postgres.erasme2.vprn_bdo WHERE gescai_prn IN ('011','631')
UNION ALL
SELECT rpsnum_prn, prenum_prn, prnnat_prn, prndsd_prn, prndsf_prn, gescai_prn
FROM postgres.erasme3.vprn_bdo WHERE gescai_prn IN ('431','031')
UNION ALL
SELECT rpsnum_prn, prenum_prn, prnnat_prn, prndsd_prn, prndsf_prn, gescai_prn
FROM postgres.erasme4.vprn_bdo WHERE gescai_prn IN ('072','422','261');

CREATE OR REPLACE VIEW iceberg.coeurdata.vpra AS
SELECT
    pranum_pra,     -- BLEU: join key
    cabadl_pra,     -- BLEU: join key
    agecls_pra,     -- VERT
    pracai_pra      -- TEAL: row-level security target (BIAC row filter)
    -- telnum_pra (ROUGE) intentionally excluded
FROM postgres.erasme1.vpra WHERE pracai_pra IN ('741','151')
UNION ALL
SELECT pranum_pra, cabadl_pra, agecls_pra, pracai_pra
FROM postgres.erasme2.vpra WHERE pracai_pra IN ('011','631')
UNION ALL
SELECT pranum_pra, cabadl_pra, agecls_pra, pracai_pra
FROM postgres.erasme3.vpra WHERE pracai_pra IN ('431','031')
UNION ALL
SELECT pranum_pra, cabadl_pra, agecls_pra, pracai_pra
FROM postgres.erasme4.vpra WHERE pracai_pra IN ('072','422','261');

CREATE OR REPLACE VIEW iceberg.coeurdata.vpij AS
SELECT
    norpps_pij,     -- BLEU: join key
    remmnt_pij,     -- JAUNE, pending MOA arbitration -> kept in clear for this demo, REVISIT
    caiorg_pij      -- TEAL: row-level security target (BIAC row filter)
    -- macben_pij (ROUGE) and cleben_pij (GRIS) intentionally excluded
FROM postgres.erasme1.vpij WHERE caiorg_pij IN ('741','151')
UNION ALL
SELECT norpps_pij, remmnt_pij, caiorg_pij
FROM postgres.erasme2.vpij WHERE caiorg_pij IN ('011','631')
UNION ALL
SELECT norpps_pij, remmnt_pij, caiorg_pij
FROM postgres.erasme3.vpij WHERE caiorg_pij IN ('431','031')
UNION ALL
SELECT norpps_pij, remmnt_pij, caiorg_pij
FROM postgres.erasme4.vpij WHERE caiorg_pij IN ('072','422','261');
