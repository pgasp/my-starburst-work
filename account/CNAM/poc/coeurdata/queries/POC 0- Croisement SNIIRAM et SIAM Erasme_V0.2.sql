
/************************************************Requête n°1**************************************************************/
/* Croisement de la table DA_PRA_R Données administratives des praticiens pour le SNIIRAM et de la vue du domaine prestations Erasme Régional VACT Actes liquidés par les CPAM
Requête regroupant le nombre d'actes, le nombre de bénéficiaires uniques ainsi que le montant total de la dépense par N° de cabinet principal 
et la spécialité limitée à la médecine générale et à la pédiatrie sur le mois de janvier 2017*/
 SELECT 
	act.caiexe_act,
	pra.sta_pfs_num, 
	pra.pfs_pra_spe, 
	COUNT(act.prsnat_act) AS nb_total_actes, 
	COUNT(distinct act.benidf_act) AS nb_benef_uniques, 
	SUM(act.paimnt_act)AS mnt_total
FROM DA_PRA_R pra 
INNER JOIN
 VACT act ON pra.PFS_PFS_NUM = act.EXENUM_ACT
WHERE
	pra.exc_exc_nat  not in ('07','09') -- fin activité = 07 et PS Fictif = 09
	AND pra.dte_ann_trt = '2007'-- date du Référentiel présent dans l'environnement de RF
	AND pra.dte_moi_fin = '12' -- à confirmer sur le dernier mois de traitement en  environnement de RFONC est bien 12
	AND pra.pfs_pra_spe in ( '01','12') -- médecine générale et pédiatrie, peut être commentée pour augmenter la volumétrie
	AND TO_CHAR(act.exndrd_act, 'YYYYMM') = '201701'-- à élargir en fonction du volume de données restituées
	/*lancement requête globale : toutes les caisses puis lancement des requêtes caisse par caisse*/
	-- AND act.caiexe_act = '741'-- Annecy décommenter pour interroger chaque caisse du MIAM 42 CTI RAA
	-- AND act.caiexe_act = '151' -- Aurillac à décommenter pour interroger les caisses une par une
	-- AND act.caiexe_act = '011' -- Bourg en Bresse à décommenter pour interroger les caisses une par une
	-- AND act.caiexe_act = '631' -- Clermont-Ferrand à décommenter pour interroger les caisses une par une
	-- AND act.caiexe_act = '431' -- Le Puy à décommenter pour interroger les caisses une par une
	-- AND act.caiexe_act = '031' -- Moulins à décommenter pour interroger les caisses une par une
	-- AND act.caiexe_act = '072' -- Ardéche à décommenter pour interroger les caisses une par une
	-- AND act.caiexe_act = '422' -- Loire à décommenter pour interroger les caisses une par une
	-- AND act.caiexe_act = '261' -- Valence à décommenter pour interroger les caisses une par une
GROUP BY act.caiexe_act,pra.sta_pfs_num, pra.pfs_pra_spe; /*afin d'avoir un récapitulatif par caisse pour comparer les résultats entre la requête globale (toutes caisses)
et les requêtes caisse par caisse*/


/*****************************************************************************************************************************/

/************************************************Requête n°2**************************************************************/
/* Croisement avec RF_PFS_R Référentiel RPPS du SNIIRAM et de la vue du domaine bénéficiaire Erasme Régional VPRN_BDO Prescriptions de repos avec bénéficiaires présents dans la BDO
Requête retournant le nombre de lignes,les dates minimales et maximales de début et de fin de prescription,la moyenne de jours de repos prescrits par N° RPPS,N° de cabinet principal et nature des prescription*/
SELECT
	prn.gescai_prn, 
	pfs.pfs_rpp_num, 
	pfs.sta_pfs_num, 
	prn.prnnat_prn,
	COUNT (*) AS nb_total_prescriptions,
	MIN(prn.prndsd_prn) AS date_deb_min,
	MAX (prn.prndsd_prn) AS date_deb_max, 
	MIN (prn.prndsf_prn) AS date_fin_min,
	MAX (prn.prndsf_prn) AS date_fin_max,
	AVG(prn.prndsf_prn-prn.prndsd_prn) AS duree_moyenne -- ou AVG(DATEDIFF(prn.prndsf_prn, prn.prndsd_prn)) selon starburst mais normalement OK car s'utilise dans Oracle
FROM RF_PFS_R pfs
INNER JOIN
VPRN_BDO prn
	ON (pfs.pfs_rpp_num||pfs.pfs_rpp_cle) = prn.rpsnum_prn -- cette jointure pourrait ne pas être valide par rapport à la date des données- pas de date d'ajout du N° RPPS dans la VPRN, info 2012 dans la VACT et derniers ajouts en 2024 dans d'autres tables
	AND (pfs.pfs_pfs_num||pfs.pfs_pfs_cle) = prn.prenum_prn
	AND TO_CHAR(prn.prndsd_prn, 'YYYYMM') = '201701'-- à élargir en fonction du volume de données restituées
	/*lancement requête globale : toutes les caisses puis lancement des requêtes caisse par caisse*/
	-- WHERE prn.gescai_prn = '741'-- Annecy décommenter pour interroger chaque caisse du MIAM 42 CTI RAA
	-- WHERE prn.gescai_prn = '151' -- Aurillac à décommenter pour interroger les caisses une par une
	-- WHERE prn.gescai_prn = '011' -- Bourg en Bresse à décommenter pour interroger les caisses une par une
	-- WHERE prn.gescai_prn = '631' -- Clermont-Ferrand à décommenter pour interroger les caisses une par une
	-- WHERE prn.gescai_prn = '431' -- Le Puy à décommenter pour interroger les caisses une par une
	-- WHERE prn.gescai_prn = '031' -- Moulins à décommenter pour interroger les caisses une par une
	-- WHERE prn.gescai_prn = '072' -- Ardéche à décommenter pour interroger les caisses une par une
	-- WHERE prn.gescai_prn = '422' -- Loire à décommenter pour interroger les caisses une par une
	-- WHERE prn.gescai_prn = '261' -- Valence à décommenter pour interroger les caisses une par une
GROUP BY  prn.gescai_prn,pfs.pfs_rpp_num, pfs.sta_pfs_num, prn.prnnat_prn;  /*afin d'avoir un récapitulatif par caisse pour comparer les résultats entre la requête globale (toutes caisses)
et les requêtes caisse par caisse*/


/*****************************************************************************************************************************/

/************************************************Requête n°3**************************************************************/
/*  Croisement avec RF_PFS_R Référentiel RPPS du SNIIRAM et de la vue du domaine praticiens Erasme Régional VPRA
Requête retournant le cabinet principal, le N° RPPS associé à la classe d'âge du PS si absente remplacer par 'NA' et le nombre de lignes*/
SELECT
	pra.pracai_pra,
	pfs.sta_pfs_num,
	pfs.pfs_rpp_num,
	NVL(NULLIF(pra.agecls_pra, ''), 'NA') AS classe_age,
	COUNT(*) AS nb_lignes  
FROM RF_PFS_R pfs
INNER JOIN VPRA pra ON (pfs.pfs_adl_num || pfs.pfs_adl_cle) = pra.cabadl_pra
                  AND pfs.pfs_pfs_num = pra.pranum_pra
	/*lancement requête globale : toutes les caisses puis lancement des requêtes caisse par caisse*/
	-- WHERE pra.pracai_pra = '741'-- Annecy décommenter pour interroger chaque caisse du MIAM 42 CTI RAA
	-- WHERE pra.pracai_pra = '151' -- Aurillac à décommenter pour interroger les caisses une par une
	-- WHERE pra.pracai_pra = '011' -- Bourg en Bresse à décommenter pour interroger les caisses une par une
	-- WHERE pra.pracai_pra = '631' -- Clermont-Ferrand à décommenter pour interroger les caisses une par une
	-- WHERE pra.pracai_pra = '431' -- Le Puy à décommenter pour interroger les caisses une par une
	-- WHERE pra.pracai_pra = '031' -- Moulins à décommenter pour interroger les caisses une par une
	-- WHERE pra.pracai_pra = '072' -- Ardéche à décommenter pour interroger les caisses une par une
	-- WHERE pra.pracai_pra = '422' -- Loire à décommenter pour interroger les caisses une par une
	-- WHERE pra.pracai_pra  = '261' -- Valence à décommenter pour interroger les caisses une par une
GROUP BY pra.pracai_pra,pfs.sta_pfs_num, pfs.pfs_rpp_num, NVL(NULLIF(pra.agecls_pra, ''), 'NA');  /*afin d'avoir un récapitulatif par caisse pour comparer les résultats entre la requête globale (toutes caisses)
et les requêtes caisse par caisse*/


/*****************************************************************************************************************************/

/************************************************Requête n°4**************************************************************/
/*Croisement avec RF_PSC_R Référentiel des PS collaborateurs et de la vue du domaine prestations Erasme Régional
VPIJ Paiement d'IJ
Requête retournant le nombre de paiements IJ,le montant total remboursé pour IJ par N°RPPS titulaire et collaborateur, code profession du PS titulaire, code fonction du PS titulaire, code profession du collaborateur, code fonction du collaborateur*/
SELECT pij.caiorg_pij,
    psc.pst_pps_num,
    psc.psc_pps_num,
    psc.pst_pro_cod,
    psc.pst_fct_cod,
    psc.psc_pro_cod,
    psc.psc_fct_cod,
	COUNT(*) AS nb_paiements_ij,
    SUM(COALESCE(pij.remmnt_pij, 0)) AS montant_total_ij
FROM RF_PSC_R psc
INNER JOIN VPIJ pij ON psc.pst_pps_num = pij.norpps_pij -- cette jointure pourrait ne pas être valide par rapport à la date des données- pas de date d'ajout du N° RPPS dans la VPRN, info 2012 dans la VACT et derniers ajouts en 2024 dans d'autres tables


/*lancement requête globale : toutes les caisses puis lancement des requêtes caisse par caisse*/
	-- WHERE pij.caiorg_pij = '741'-- Annecy décommenter pour interroger chaque caisse du MIAM 42 CTI RAA
	-- WHERE pij.caiorg_pij = '151' -- Aurillac à décommenter pour interroger les caisses une par une
	-- WHERE pij.caiorg_pij = '011' -- Bourg en Bresse à décommenter pour interroger les caisses une par une
	-- WHERE pij.caiorg_pij = '631' -- Clermont-Ferrand à décommenter pour interroger les caisses une par une
	-- WHERE pij.caiorg_pij = '431' -- Le Puy à décommenter pour interroger les caisses une par une
	-- WHERE pij.caiorg_pij = '031' -- Moulins à décommenter pour interroger les caisses une par une
	-- WHERE pij.caiorg_pij = '072' -- Ardéche à décommenter pour interroger les caisses une par une
	-- WHERE pij.caiorg_pij = '422' -- Loire à décommenter pour interroger les caisses une par une
	-- WHERE pij.caiorg_pij  = '261' -- Valence à décommenter pour interroger les caisses une par une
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
	COUNT(*) AS nb_paiements_ij,
    SUM(COALESCE(pij.remmnt_pij, 0)) AS montant_total_ij
FROM RF_PSC_R psc
INNER JOIN VPIJ pij ON psc.psc_pps_num = pij.norpps_pij
	WHERE psc.pst_pps_num <> pij.norpps_pij  -- pour éviter doublon
/*lancement requête globale : toutes les caisses puis lancement des requêtes caisse par caisse*/
	-- AND pij.caiorg_pij = '741'-- Annecy décommenter pour interroger chaque caisse du MIAM 42 CTI RAA
	-- AND pij.caiorg_pij = '151' -- Aurillac à décommenter pour interroger les caisses une par une
	-- AND pij.caiorg_pij = '011' -- Bourg en Bresse à décommenter pour interroger les caisses une par une
	-- AND pij.caiorg_pij = '631' -- Clermont-Ferrand à décommenter pour interroger les caisses une par une
	-- AND pij.caiorg_pij = '431' -- Le Puy à décommenter pour interroger les caisses une par une
	-- AND pij.caiorg_pij = '031' -- Moulins à décommenter pour interroger les caisses une par une
	-- AND pij.caiorg_pij = '072' -- Ardéche à décommenter pour interroger les caisses une par une
	-- AND pij.caiorg_pij = '422' -- Loire à décommenter pour interroger les caisses une par une
	-- AND pij.caiorg_pij  = '261' -- Valence à décommenter pour interroger les caisses une par une
GROUP BY pij.caiorg_pij,
	psc.pst_pps_num, psc.psc_pps_num,
    psc.pst_pro_cod, psc.pst_fct_cod,
    psc.psc_pro_cod, psc.psc_fct_cod;


/****************************************************************************************************************/
