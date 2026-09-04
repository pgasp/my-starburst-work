# CNAM POC — Colonnes requises par table

> Colonnes extraites des 4 requêtes SQL du POC (`DIDD-DATA-084-NT-V0.2`).


---

## Évreux — SNIIRAM (Instance `I4XVR1`)

### `DA_PRA_R` — Données administratives des praticiens

| Colonne | Usage | Type attendu | À confirmer |
|---|---|---|---|
| `sta_pfs_num` | SELECT, GROUP BY | VARCHAR / NUMBER | |
| `pfs_pra_spe` | SELECT, WHERE (`IN '01','12'`), GROUP BY | VARCHAR | |
| `PFS_PFS_NUM` | Clé de jointure → `VACT.EXENUM_ACT` | VARCHAR / NUMBER | Type exact (join cross-catalog) |
| `exc_exc_nat` | Filtre (`NOT IN '07','09'`) | VARCHAR | |
| `dte_ann_trt` | Filtre (`= '2007'`) | VARCHAR ou NUMBER ? | ⚠️ Type critique pour Trino |
| `dte_moi_fin` | Filtre (`= '12'`) | VARCHAR ou NUMBER ? | ⚠️ Type critique pour Trino |

---

### `RF_PFS_R` — Référentiel RPPS du SNIIRAM

| Colonne | Usage | Type attendu | À confirmer |
|---|---|---|---|
| `pfs_rpp_num` | SELECT, GROUP BY, JOIN (concat `\|\|pfs_rpp_cle`) | VARCHAR | |
| `pfs_rpp_cle` | JOIN (concat avec `pfs_rpp_num`) | VARCHAR | Longueur du champ clé |
| `sta_pfs_num` | SELECT, GROUP BY | VARCHAR / NUMBER | |
| `pfs_pfs_num` | JOIN (concat `\|\|pfs_pfs_cle`) | VARCHAR | |
| `pfs_pfs_cle` | JOIN | VARCHAR | Longueur du champ clé |
| `pfs_adl_num` | JOIN (concat `\|\|pfs_adl_cle`) | VARCHAR | |
| `pfs_adl_cle` | JOIN | VARCHAR | Longueur du champ clé |

---

### `RF_PSC_R` — Référentiel des PS collaborateurs

| Colonne | Usage | Type attendu | À confirmer |
|---|---|---|---|
| `pst_pps_num` | SELECT, GROUP BY, JOIN → `VPIJ.norpps_pij` | VARCHAR | Type exact (join cross-catalog) |
| `psc_pps_num` | SELECT, GROUP BY, JOIN → `VPIJ.norpps_pij` | VARCHAR | Type exact (join cross-catalog) |
| `pst_pro_cod` | SELECT, GROUP BY | VARCHAR | |
| `pst_fct_cod` | SELECT, GROUP BY | VARCHAR | |
| `psc_pro_cod` | SELECT, GROUP BY | VARCHAR | |
| `psc_fct_cod` | SELECT, GROUP BY | VARCHAR | |

---

## Dijon — Erasme Régional SIAM (Instance `IDMM42ZP`)

### `VACT` — Actes liquidés par les CPAM

| Colonne | Usage | Type attendu | À confirmer |
|---|---|---|---|
| `EXENUM_ACT` | Clé de jointure → `DA_PRA_R.PFS_PFS_NUM` | VARCHAR / NUMBER | Type exact (join cross-catalog) |
| `exndrd_act` | Filtre BETWEEN `01/01/2017` et `31/01/2017` | DATE ou VARCHAR ? | ⚠️ Type critique — format DD/MM/YYYY incompatible Trino si DATE |
| `prsnat_act` | SELECT COUNT | ANY | |
| `benidf_act` | SELECT COUNT | ANY | |
| `paimnt_act` | SELECT SUM | NUMBER | |

---

### `VPRN_BDO` — Prescriptions de repos (bénéficiaires BDO)

| Colonne | Usage | Type attendu | À confirmer |
|---|---|---|---|
| `rpsnum_prn` | Clé de jointure ← `RF_PFS_R.pfs_rpp_num\|\|pfs_rpp_cle` | VARCHAR | Longueur = longueur concat Évreux |
| `prenum_prn` | Clé de jointure ← `RF_PFS_R.pfs_pfs_num\|\|pfs_pfs_cle` | VARCHAR | Longueur = longueur concat Évreux |
| `prnnat_prn` | SELECT, GROUP BY | VARCHAR | |
| `prndsd_prn` | SELECT MIN/MAX + arithmétique de durée | DATE ou VARCHAR ? | ⚠️ Type critique — `date_diff()` Trino requiert DATE |
| `prndsf_prn` | SELECT MIN/MAX + arithmétique de durée | DATE ou VARCHAR ? | ⚠️ Type critique — `date_diff()` Trino requiert DATE |

---

### `VPRA` — Praticiens Erasme Régional

| Colonne | Usage | Type attendu | À confirmer |
|---|---|---|---|
| `cabadl_pra` | Clé de jointure ← `RF_PFS_R.pfs_adl_num\|\|pfs_adl_cle` | VARCHAR | Longueur = longueur concat Évreux |
| `pranum_pra` | Clé de jointure ← `RF_PFS_R.pfs_pfs_num` | VARCHAR / NUMBER | |
| `agecls_pra` | SELECT (COALESCE → `'NA'` si vide) | VARCHAR | Valeurs possibles (nullable ?) |

---

### `VPIJ` — Paiement d'IJ ⚠️ nom à confirmer (`VIJP` dans le commentaire SQL)

| Colonne | Usage | Type attendu | À confirmer |
|---|---|---|---|
| `norpps_pij` | Clé de jointure ← `RF_PSC_R.pst_pps_num` / `psc_pps_num` | VARCHAR | Type exact + nom exact de la vue |
| `remmnt_pij` | SELECT SUM (COALESCE → 0 si NULL) | NUMBER | |

---

## Points critiques à confirmer 

| # | Question | Tables concernées |
|---|---|---|
| 1 | **Types des colonnes date** : `exndrd_act`, `prndsd_prn`, `prndsf_prn` — DATE Oracle ou VARCHAR ? | `VACT`, `VPRN_BDO` |
| 2 | **Types des colonnes filtre** : `dte_ann_trt`, `dte_moi_fin` — VARCHAR ou NUMBER ? | `DA_PRA_R` |
| 3 | **Longueurs des clés concaténées** : résultat de `num\|\|cle` doit correspondre à la clé Dijon | `RF_PFS_R` × `VPRN_BDO`, `VPRA` |
| 4 | **Nom exact de la vue** : `VPIJ` ou `VIJP` ? | `VPIJ` (Q4) |
| 5 | **Schéma Oracle** de chaque objet (ex. `SNIIRAM_PROD.DA_PRA_R`) | Toutes — nécessaire pour configurer les catalogs Starburst |

---

##  Volumétrie 

> Ces informations permettront de dimensionner les temps de réponse attendus et d'identifier les tables à prioriser pour les vues matérialisées (Phase 2).

### Évreux — SNIIRAM

| Table | Nb lignes total | Nb lignes après filtre POC | Taille estimée (GB) | Partitionnement Oracle ? |
|---|---|---|---|---|
| `DA_PRA_R` | ? | ? *(filtre : `pfs_pra_spe IN ('01','12')` + `dte_ann_trt = '2007'` + `dte_moi_fin = '12'`)* | ? | ? |
| `RF_PFS_R` | ? | ? *(pas de filtre dans les requêtes POC)* | ? | ? |
| `RF_PSC_R` | ? | ? *(pas de filtre dans les requêtes POC)* | ? | ? |

### Dijon — Erasme Régional SIAM

| Vue        | Nb lignes total | Nb lignes après filtre POC                                    | Taille estimée (GB) | Vue matérialisée possible ? |
| ---------- | --------------- | ------------------------------------------------------------- | ------------------- | --------------------------- |
| `VACT`     | ?               | ? *(filtre : `exndrd_act BETWEEN 01/01/2017 AND 31/01/2017`)* | ?                   | ?                           |
| `VPRN_BDO` | ?               | ? *(pas de filtre dans la requête POC)*                       | ?                   | ?                           |
| `VPRA`     | ?               | ? *(pas de filtre dans la requête POC)*                       | ?                   | ?                           |
| `VPIJ`     | ?               | ? *(pas de filtre dans la requête POC)*                       | ?                   | ?                           |

### Notes pour Laurence

- La **volumétrie totale** est nécessaire pour estimer le temps de scan complet (Phase 1 sans filtre pushdown).
- La **volumétrie filtrée** correspond aux données effectivement traversant le réseau inter-sites lors des requêtes POC — c'est le chiffre le plus important pour évaluer les performances réseau.
- Pour la **Phase 2** (vues matérialisées), les 2 tables les plus volumineuses de chaque côté seront matérialisées dans Starburst — d'où l'importance de connaître les tailles relatives.
