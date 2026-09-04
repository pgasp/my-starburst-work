-- ============================================================
-- CNAM POC — Requêtes réécrites pour Trino / Starburst
-- Source : DIDD-DATA-084-NT-V0.2
-- Auteur : Pascal Gasp — Starburst SE
-- ============================================================
-- Remplacer les placeholders avant exécution :
--   oracle_evreux.<schema>  → catalog Évreux  (instance I4XVR1)
--   oracle_dijon.<schema>   → catalog Dijon   (instance IDMM42ZP)
-- ============================================================


-- ──────────────────────────────────────────────────────────
-- Q1 — DA_PRA_R (Évreux) × VACT (Dijon)
-- Actes liquidés par praticien — MG et pédiatrie (jan 2017)
-- Modifications : catalogs qualifiés + DATE ISO
-- ──────────────────────────────────────────────────────────
SELECT
    pra.sta_pfs_num,
    pra.pfs_pra_spe,
    COUNT(act.prsnat_act)  AS nb_total_actes,
    COUNT(act.benidf_act)  AS nb_total_benef,
    SUM(act.paimnt_act)    AS mnt_total
FROM oracle_evreux.<schema>.DA_PRA_R pra
INNER JOIN oracle_dijon.<schema>.VACT act
    ON pra.PFS_PFS_NUM = act.EXENUM_ACT
WHERE
    pra.exc_exc_nat NOT IN ('07', '09')
    AND pra.dte_ann_trt = '2007'          -- ⚠️ si colonne NUMBER : = 2007
    AND pra.dte_moi_fin = '12'            -- ⚠️ si colonne NUMBER : = 12
    AND pra.pfs_pra_spe IN ('01', '12')
    AND act.exndrd_act BETWEEN DATE '2017-01-01' AND DATE '2017-01-31'
    -- ⚠️ si exndrd_act est VARCHAR DD/MM/YYYY → remplacer par :
    -- AND act.exndrd_act BETWEEN '01/01/2017' AND '31/01/2017'
GROUP BY
    pra.sta_pfs_num,
    pra.pfs_pra_spe
;


-- ──────────────────────────────────────────────────────────
-- Q2 — RF_PFS_R (Évreux) × VPRN_BDO (Dijon)
-- Prescriptions de repos — durée moyenne par N° RPPS
-- Modifications : catalogs qualifiés + date_diff() remplace DATE - DATE
-- ──────────────────────────────────────────────────────────
SELECT
    pfs.pfs_rpp_num,
    pfs.sta_pfs_num,
    prn.prnnat_prn,
    MIN(prn.prndsd_prn)                                    AS date_deb_min,
    MAX(prn.prndsd_prn)                                    AS date_deb_max,
    MIN(prn.prndsf_prn)                                    AS date_fin_min,
    MAX(prn.prndsf_prn)                                    AS date_fin_max,
    AVG(date_diff('day', prn.prndsd_prn, prn.prndsf_prn))  AS duree_moyenne
    -- ⚠️ requiert colonnes de type DATE
    -- si VARCHAR DD/MM/YYYY → date_parse(col, '%d/%m/%Y')
FROM oracle_evreux.<schema>.RF_PFS_R pfs
INNER JOIN oracle_dijon.<schema>.VPRN_BDO prn
    ON  (pfs.pfs_rpp_num || pfs.pfs_rpp_cle) = prn.rpsnum_prn
    AND (pfs.pfs_pfs_num || pfs.pfs_pfs_cle) = prn.prenum_prn
GROUP BY
    pfs.pfs_rpp_num,
    pfs.sta_pfs_num,
    prn.prnnat_prn
;


-- ──────────────────────────────────────────────────────────
-- Q3 — RF_PFS_R (Évreux) × VPRA (Dijon)
-- Cabinet principal + N° RPPS + classe d'âge PS
-- Modifications : catalogs qualifiés + NVL → COALESCE
-- ──────────────────────────────────────────────────────────
SELECT DISTINCT
    pfs.sta_pfs_num,
    pfs.pfs_rpp_num,
    COALESCE(NULLIF(pra.agecls_pra, ''), 'NA') AS classe_age
FROM oracle_evreux.<schema>.RF_PFS_R pfs
INNER JOIN oracle_dijon.<schema>.VPRA pra
    ON  (pfs.pfs_adl_num || pfs.pfs_adl_cle) = pra.cabadl_pra
    AND  pfs.pfs_pfs_num = pra.pranum_pra
;


-- ──────────────────────────────────────────────────────────
-- Q4 — RF_PSC_R (Évreux) × VPIJ (Dijon)
-- Montant IJ remboursé par N° RPPS titulaire et collaborateur
-- Modifications : catalogs qualifiés (COALESCE + UNION ALL déjà compatibles)
-- ⚠️ confirmer nom exact de la vue : VPIJ ou VIJP ?
-- ──────────────────────────────────────────────────────────
SELECT
    psc.pst_pps_num,
    psc.psc_pps_num,
    psc.pst_pro_cod,
    psc.pst_fct_cod,
    psc.psc_pro_cod,
    psc.psc_fct_cod,
    SUM(COALESCE(pij.remmnt_pij, 0)) AS total
FROM oracle_evreux.<schema>.RF_PSC_R psc
INNER JOIN oracle_dijon.<schema>.VPIJ pij
    ON psc.pst_pps_num = pij.norpps_pij
GROUP BY
    psc.pst_pps_num, psc.psc_pps_num,
    psc.pst_pro_cod, psc.pst_fct_cod,
    psc.psc_pro_cod, psc.psc_fct_cod

UNION ALL

SELECT
    psc.pst_pps_num,
    psc.psc_pps_num,
    psc.pst_pro_cod,
    psc.pst_fct_cod,
    psc.psc_pro_cod,
    psc.psc_fct_cod,
    SUM(COALESCE(pij.remmnt_pij, 0)) AS total
FROM oracle_evreux.<schema>.RF_PSC_R psc
INNER JOIN oracle_dijon.<schema>.VPIJ pij
    ON psc.psc_pps_num = pij.norpps_pij
WHERE psc.pst_pps_num <> pij.norpps_pij
GROUP BY
    psc.pst_pps_num, psc.psc_pps_num,
    psc.pst_pro_cod, psc.pst_fct_cod,
    psc.psc_pro_cod, psc.psc_fct_cod
;
