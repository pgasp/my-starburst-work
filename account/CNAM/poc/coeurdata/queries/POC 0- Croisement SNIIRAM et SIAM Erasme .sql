/* Croisement de la table DA_PRA_R Données administratives des praticiens pour le SNIIRAM et de la vue du domaine prestations Erasme Régional VACT Actes liquidés par les CPAM
Requête regroupant le nombre d'actes, le nombre de bénéficiaires et le montant total de la dépense par N° de cabinet principal et spécialité limitée à la médecine générale et à la pédiatrie du 01/01/2017 au 31/01/2017 inclus*/
 select pra.sta_pfs_num, pra.pfs_pra_spe, count(act.prsnat_act) as nb_total_actes, count(act.benidf_act) as nb_total_benef, sum(act.paimnt_act)as mnt_total
from DA_PRA_R pra 
inner join
 VACT act on pra.PFS_PFS_NUM = act.EXENUM_ACT
where 
	pra.exc_exc_nat  not in ('07','09') -- fin activité = 07 et PS Fictif = 09
	and pra.dte_ann_trt = '2007'
	and pra.dte_moi_fin = '12' -- à confirmer sur le dernier mois de traitement en RFONC est bien 12
	and pra.pfs_pra_spe in ( '01','12') -- médecine générale et pédiatrie
	and act.exndrd_act between '01/01/2017' and '31/01/2017' -- à élargir en fonction du volume de données restituées
group by pra.sta_pfs_num, pra.pfs_pra_spe ;

/* Croisement avec RF_PFS_R Référentiel RPPS du SNIIRAM et de la vue du domaine bénéficiaire Erasme Régional VPRN_BDO Prescriptions de repos avec bénéficiaires présents dans BDO
Requête retournant les dates minimales et maximales de début et de fin de prescription, moyenne de jours de repos prescrits par N° RPPS,N° de cabinet principal et nature des prescription*/
Select pfs.pfs_rpp_num, pfs.sta_pfs_num, prn.prnnat_prn, min (prn.prndsd_prn) as date_deb_min, max (prn.prndsd_prn) as date_deb_max, 
min (prn.prndsf_prn) as date_fin_min, max (prn.prndsf_prn) as date_fin_max,
Avg(prn.prndsf_prn-prn.prndsd_prn) as duree_moyenne -- ou AVG(DATEDIFF(prn.prndsf_prn, prn.prndsd_prn)) selon starburst mais normalement OK car s'utilise dans Oracle
From RF_PFS_R pfs
Inner join
VPRN_BDO prn
	On (pfs.pfs_rpp_num||pfs.pfs_rpp_cle) = prn.rpsnum_prn -- pas de date d'ajout du N° RPPS dans la VPRN, info 2012 dans la VACT et derniers ajouts en 2024 dans d'autres tables
	And pfs.pfs_pfs_num||pfs.pfs_pfs_cle = prn.prenum_prn
Group by  pfs.pfs_rpp_num, pfs.sta_pfs_num, prn.prnnat_prn;
	
	
/*  Croisement avec RF_PFS_R Référentiel RPPSdu SNIIRAM et de la vue du domaine praticiens Erasme Régional VPRA
Requête retournant le cabinet principal, le N° RPPS associé à la classe d'âge du PS si absente remplacer par 'NA*/
Select distinct pfs.sta_pfs_num, pfs.pfs_rpp_num, NVL(NULLIF(pra.agecls_pra, ''), 'NA')as classe_age
from RF_PFS_R pfs
inner join
VPRA pra on (pfs.pfs_adl_num||pfs.pfs_adl_cle) = pra.cabadl_pra
		and  pfs.pfs_pfs_num= pra.pranum_pra ;

/*Croisement avec RF_PSC_R Référentiel des PS collaborateurs et de la vue du domaine prestations Erasme Régional
VIJP Paiement d'IJ
Requête retournant le montant total remboursé pour IJ par N°RPPS titulaire et collaborateur, code profession du PS titulaire, code fonction du PS titulaire, code profession du collaborateur, code fonction du collaborateur*/
Select
    psc.pst_pps_num,
    psc.psc_pps_num,
    psc.pst_pro_cod,
    psc.pst_fct_cod,
    psc.psc_pro_cod,
    psc.psc_fct_cod,
    SUM(COALESCE(pij.remmnt_pij, 0)) as total
from RF_PSC_R psc
inner join VPIJ pij on psc.pst_pps_num = pij.norpps_pij
group by
    psc.pst_pps_num, psc.psc_pps_num,
    psc.pst_pro_cod, psc.pst_fct_cod,
    psc.psc_pro_cod, psc.psc_fct_cod

union all

select
    psc.pst_pps_num,
    psc.psc_pps_num,
    psc.pst_pro_cod,
    psc.pst_fct_cod,
    psc.psc_pro_cod,
    psc.psc_fct_cod,
    SUM(COALESCE(pij.remmnt_pij, 0)) as total
from RF_PSC_R psc
inner join VPIJ pij on psc.psc_pps_num = pij.norpps_pij
where psc.pst_pps_num <> pij.norpps_pij  -- aucun doublon
group by psc.pst_pps_num, psc.psc_pps_num,
    psc.pst_pro_cod, psc.pst_fct_cod,
    psc.psc_pro_cod, psc.psc_fct_cod;

