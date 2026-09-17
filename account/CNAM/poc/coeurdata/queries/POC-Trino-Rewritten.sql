-- ============================================================
-- CNAM POC — Requêtes réécrites pour Trino / Starburst
-- Source : POC 0- Croisement SNIIRAM et SIAM Erasme_V0.2.sql (DIDD-DATA-084-NT-V0.2)
-- Auteur : Pascal Gasp — Starburst SE
-- Dernière mise à jour : 2026-09-04
-- ============================================================
-- Remplacer les placeholders avant exécution :
--   oracle_evreux.<schema>  → catalog Évreux  (instance I4XVR1)
--   oracle_dijon.<schema>   → catalog Dijon   (instance IDMM42ZP)
-- Détail des changements et justification : voir le rapport
--   "2026-09-04 - Rapport Reecriture Requetes Trino.md" (même dossier)
-- ============================================================


-- ──────────────────────────────────────────────────────────
-- Q1 — DA_PRA_R (Évreux) × VACT (Dijon)
-- Actes liquidés par praticien, cabinet, spécialité — MG et pédiatrie (jan 2017)
-- ──────────────────────────────────────────────────────────
SELECT
    act.caiexe_act,
    pra.sta_pfs_num,
    pra.pfs_pra_spe,
    COUNT(act.prsnat_act)            AS nb_total_actes,
    COUNT(DISTINCT act.benidf_act)   AS nb_benef_uniques,
    SUM(act.paimnt_act)              AS mnt_total
FROM oracle_evreux.<schema>.DA_PRA_R pra
INNER JOIN oracle_dijon.<schema>.VACT act
    ON pra.PFS_PFS_NUM = act.EXENUM_ACT
WHERE
    pra.exc_exc_nat NOT IN ('07', '09')       -- fin activité = 07, PS fictif = 09
    AND pra.dte_ann_trt = '2007'              -- ⚠️ si colonne NUMBER : dte_ann_trt = 2007 (sans quotes)
    AND pra.dte_moi_fin = '12'                -- ⚠️ si colonne NUMBER : dte_moi_fin = 12 (sans quotes)
    AND pra.pfs_pra_spe IN ('01', '12')       -- médecine générale + pédiatrie
    AND act.exndrd_act BETWEEN DATE '2017-01-01' AND DATE '2017-01-31'
    -- ⚠️ ci-dessus valable SI exndrd_act est un DATE Oracle natif.
    -- Si exndrd_act est en réalité VARCHAR 'DD/MM/YYYY' (voir doute noté dans
    -- CNAM-POC-Colonnes-Requises.md), remplacer par :
    -- AND date_parse(act.exndrd_act, '%d/%m/%Y') BETWEEN DATE '2017-01-01' AND DATE '2017-01-31'
    /* lancement requête globale : toutes les caisses puis requêtes caisse par caisse */
    -- AND act.caiexe_act = '741' -- Annecy
    -- AND act.caiexe_act = '151' -- Aurillac
    -- AND act.caiexe_act = '011' -- Bourg en Bresse
    -- AND act.caiexe_act = '631' -- Clermont-Ferrand
    -- AND act.caiexe_act = '431' -- Le Puy
    -- AND act.caiexe_act = '031' -- Moulins
    -- AND act.caiexe_act = '072' -- Ardèche
    -- AND act.caiexe_act = '422' -- Loire
    -- AND act.caiexe_act = '261' -- Valence
GROUP BY act.caiexe_act, pra.sta_pfs_num, pra.pfs_pra_spe
;


-- ──────────────────────────────────────────────────────────
-- Q2 — RF_PFS_R (Évreux) × VPRN_BDO (Dijon)
-- Prescriptions de repos — volumétrie et durée moyenne par N° RPPS
-- ──────────────────────────────────────────────────────────
SELECT
    prn.gescai_prn,
    pfs.pfs_rpp_num,
    pfs.sta_pfs_num,
    prn.prnnat_prn,
    COUNT(*)                                               AS nb_total_prescriptions,
    MIN(prn.prndsd_prn)                                    AS date_deb_min,
    MAX(prn.prndsd_prn)                                    AS date_deb_max,
    MIN(prn.prndsf_prn)                                    AS date_fin_min,
    MAX(prn.prndsf_prn)                                    AS date_fin_max,
    AVG(date_diff('day', prn.prndsd_prn, prn.prndsf_prn))  AS duree_moyenne
    -- ⚠️ date_diff() requiert des colonnes de type DATE.
    -- Si prndsd_prn/prndsf_prn sont en réalité VARCHAR 'DD/MM/YYYY', appliquer
    -- date_parse(col, '%d/%m/%Y') AVANT le date_diff (et avant MIN/MAX si le tri
    -- alphabétique d'un VARCHAR ne correspond pas à l'ordre chronologique).
FROM oracle_evreux.<schema>.RF_PFS_R pfs
INNER JOIN oracle_dijon.<schema>.VPRN_BDO prn
    ON  (pfs.pfs_rpp_num || pfs.pfs_rpp_cle) = prn.rpsnum_prn
    AND (pfs.pfs_pfs_num || pfs.pfs_pfs_cle) = prn.prenum_prn
    AND prn.prndsd_prn BETWEEN DATE '2017-01-01' AND DATE '2017-01-31'
    -- ⚠️ idem Q1 : remplacer par date_parse(...) si VARCHAR 'DD/MM/YYYY'
    /* lancement requête globale : toutes les caisses puis requêtes caisse par caisse */
    -- AND prn.gescai_prn = '741' -- Annecy
    -- AND prn.gescai_prn = '151' -- Aurillac
    -- AND prn.gescai_prn = '011' -- Bourg en Bresse
    -- AND prn.gescai_prn = '631' -- Clermont-Ferrand
    -- AND prn.gescai_prn = '431' -- Le Puy
    -- AND prn.gescai_prn = '031' -- Moulins
    -- AND prn.gescai_prn = '072' -- Ardèche
    -- AND prn.gescai_prn = '422' -- Loire
    -- AND prn.gescai_prn = '261' -- Valence
GROUP BY prn.gescai_prn, pfs.pfs_rpp_num, pfs.sta_pfs_num, prn.prnnat_prn
;


-- ──────────────────────────────────────────────────────────
-- Q3 — RF_PFS_R (Évreux) × VPRA (Dijon)
-- Cabinet principal, N° RPPS et classe d'âge du praticien
-- ──────────────────────────────────────────────────────────
SELECT
    pra.pracai_pra,
    pfs.sta_pfs_num,
    pfs.pfs_rpp_num,
    COALESCE(NULLIF(pra.agecls_pra, ''), 'NA') AS classe_age,
    COUNT(*)                                   AS nb_lignes
FROM oracle_evreux.<schema>.RF_PFS_R pfs
INNER JOIN oracle_dijon.<schema>.VPRA pra
    ON  (pfs.pfs_adl_num || pfs.pfs_adl_cle) = pra.cabadl_pra
    AND pfs.pfs_pfs_num = pra.pranum_pra
    /* lancement requête globale : toutes les caisses puis requêtes caisse par caisse */
    -- WHERE pra.pracai_pra = '741' -- Annecy
    -- WHERE pra.pracai_pra = '151' -- Aurillac
    -- WHERE pra.pracai_pra = '011' -- Bourg en Bresse
    -- WHERE pra.pracai_pra = '631' -- Clermont-Ferrand
    -- WHERE pra.pracai_pra = '431' -- Le Puy
    -- WHERE pra.pracai_pra = '031' -- Moulins
    -- WHERE pra.pracai_pra = '072' -- Ardèche
    -- WHERE pra.pracai_pra = '422' -- Loire
    -- WHERE pra.pracai_pra = '261' -- Valence
GROUP BY pra.pracai_pra, pfs.sta_pfs_num, pfs.pfs_rpp_num,
         COALESCE(NULLIF(pra.agecls_pra, ''), 'NA')
;


-- ──────────────────────────────────────────────────────────
-- Q4 — RF_PSC_R (Évreux) × VPIJ (Dijon)
-- Paiements IJ — nombre et montant total par PS titulaire/collaborateur
-- Déjà syntaxiquement compatible Trino (COALESCE + UNION ALL) —
-- seule la qualification catalog.schema a été ajoutée.
-- ⚠️ confirmer le nom exact de la vue : VPIJ ou VIJP ?
-- ──────────────────────────────────────────────────────────
SELECT
    pij.caiorg_pij,
    psc.pst_pps_num,
    psc.psc_pps_num,
    psc.pst_pro_cod,
    psc.pst_fct_cod,
    psc.psc_pro_cod,
    psc.psc_fct_cod,
    COUNT(*)                              AS nb_paiements_ij,
    SUM(COALESCE(pij.remmnt_pij, 0))      AS montant_total_ij
FROM oracle_evreux.<schema>.RF_PSC_R psc
INNER JOIN oracle_dijon.<schema>.VPIJ pij
    ON psc.pst_pps_num = pij.norpps_pij
/* lancement requête globale : toutes les caisses puis requêtes caisse par caisse */
    -- WHERE pij.caiorg_pij = '741' -- Annecy
    -- WHERE pij.caiorg_pij = '151' -- Aurillac
    -- WHERE pij.caiorg_pij = '011' -- Bourg en Bresse
    -- WHERE pij.caiorg_pij = '631' -- Clermont-Ferrand
    -- WHERE pij.caiorg_pij = '431' -- Le Puy
    -- WHERE pij.caiorg_pij = '031' -- Moulins
    -- WHERE pij.caiorg_pij = '072' -- Ardèche
    -- WHERE pij.caiorg_pij = '422' -- Loire
    -- WHERE pij.caiorg_pij = '261' -- Valence
GROUP BY
    pij.caiorg_pij,
    psc.pst_pps_num, psc.psc_pps_num,
    psc.pst_pro_cod, psc.pst_fct_cod,
    psc.psc_pro_cod, psc.psc_fct_cod

UNION ALL

SELECT
    pij.caiorg_pij,
    psc.pst_pps_num,
    psc.psc_pps_num,
    psc.pst_pro_cod,
    psc.pst_fct_cod,
    psc.psc_pro_cod,
    psc.psc_fct_cod,
    COUNT(*)                              AS nb_paiements_ij,
    SUM(COALESCE(pij.remmnt_pij, 0))      AS montant_total_ij
FROM oracle_evreux.<schema>.RF_PSC_R psc
INNER JOIN oracle_dijon.<schema>.VPIJ pij
    ON psc.psc_pps_num = pij.norpps_pij
WHERE psc.pst_pps_num <> pij.norpps_pij   -- pour éviter les doublons avec le premier bloc
    -- AND pij.caiorg_pij = '741' -- Annecy
    -- AND pij.caiorg_pij = '151' -- Aurillac
    -- AND pij.caiorg_pij = '011' -- Bourg en Bresse
    -- AND pij.caiorg_pij = '631' -- Clermont-Ferrand
    -- AND pij.caiorg_pij = '431' -- Le Puy
    -- AND pij.caiorg_pij = '031' -- Moulins
    -- AND pij.caiorg_pij = '072' -- Ardèche
    -- AND pij.caiorg_pij = '422' -- Loire
    -- AND pij.caiorg_pij = '261' -- Valence
GROUP BY
    pij.caiorg_pij,
    psc.pst_pps_num, psc.psc_pps_num,
    psc.pst_pro_cod, psc.pst_fct_cod,
    psc.psc_pro_cod, psc.psc_fct_cod
;
