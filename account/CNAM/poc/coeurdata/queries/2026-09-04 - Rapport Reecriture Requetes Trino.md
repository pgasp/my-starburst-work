# Rapport de réécriture — 4 requêtes POC CNAM (Oracle → Trino/Starburst)

Source : `POC 0- Croisement SNIIRAM et SIAM Erasme_V0.2.sql` (fourni par la CNAM, `DIDD-DATA-084-NT-V0.2`)
Résultat : `POC-Trino-Rewritten.sql` (même dossier)

> Ces requêtes ciblent le **vrai POC** (catalogs Oracle fédérés `oracle_evreux` / `oracle_dijon`), pas la démo BIAC synthétique sur `pga`. Les types de colonnes réels côté Oracle n'étant pas confirmés (voir `CNAM-POC-Colonnes-Requises.md`), certains points restent conditionnels et sont signalés ci-dessous — pas d'invention de type non vérifié.

---

## Q1 — DA_PRA_R (Évreux) × VACT (Dijon)

| Construction Oracle | Problème sur Trino | Réécriture |
|---|---|---|
| `TO_CHAR(act.exndrd_act, 'YYYYMM') = '201701'` | `TO_CHAR` n'est pas une fonction Trino standard ; même quand disponible côté Starburst (fonction de compatibilité), ses tokens de format ne sont pas ceux d'Oracle | `act.exndrd_act BETWEEN DATE '2017-01-01' AND DATE '2017-01-31'` — **conditionnel** : valable si `exndrd_act` est un vrai `DATE` Oracle. Si c'est un `VARCHAR 'DD/MM/YYYY'` (doute documenté), il faut `date_parse(act.exndrd_act, '%d/%m/%Y') BETWEEN ...` — variante commentée dans le fichier |
| `pra.dte_ann_trt = '2007'`, `pra.dte_moi_fin = '12'` | Aucune incompatibilité de syntaxe en soi — l'égalité fonctionne que la colonne soit VARCHAR ou NUMBER, à condition que le littéral corresponde | Inchangé, avec avertissement conservé : si colonne NUMBER côté Oracle, retirer les guillemets (`= 2007`, `= 12`) |
| `COUNT(DISTINCT act.benidf_act)` | Aucun problème — supporté nativement par Trino | Inchangé |
| Reste (`INNER JOIN`, `GROUP BY`, `NOT IN`, `IN`) | Aucun problème | Inchangé |

**Verdict** : une seule vraie incompatibilité (le format de date), le reste de la requête était déjà syntaxiquement valide sur Trino.

---

## Q2 — RF_PFS_R (Évreux) × VPRN_BDO (Dijon)

| Construction Oracle | Problème sur Trino | Réécriture |
|---|---|---|
| `TO_CHAR(prn.prndsd_prn, 'YYYYMM') = '201701'` | Identique à Q1 | `prn.prndsd_prn BETWEEN DATE '2017-01-01' AND DATE '2017-01-31'` (même réserve VARCHAR/`date_parse`) |
| `AVG(prn.prndsf_prn - prn.prndsd_prn)` | **Incompatibilité réelle et non conditionnelle** : Trino n'a pas d'opérateur `DATE - DATE` retournant un nombre de jours (contrairement à Oracle) | `AVG(date_diff('day', prn.prndsd_prn, prn.prndsf_prn))` — nécessite que les deux colonnes soient bien de type `DATE` (sinon `date_parse` en amont) |
| `MIN`/`MAX` sur `prndsd_prn`/`prndsf_prn` | Aucun problème si type `DATE` ; si `VARCHAR 'DD/MM/YYYY'`, le tri alphabétique ne correspond pas à l'ordre chronologique | Signalé en commentaire — nécessiterait un `date_parse` avant `MIN`/`MAX` dans ce cas |
| Reste (jointure par concaténation `\|\|`, `GROUP BY`) | Aucun problème — `\|\|` est l'opérateur de concaténation standard Trino | Inchangé |

**Verdict** : deux points à corriger, dont un (`date_diff`) est une vraie incompatibilité de fonctionnement, pas seulement de style — c'est celui qui avait produit un résultat erroné (243 lignes au lieu de 28) dans la démo synthétique tant que le filtre de date n'était pas correctement porté.

---

## Q3 — RF_PFS_R (Évreux) × VPRA (Dijon)

| Construction Oracle | Problème sur Trino | Réécriture |
|---|---|---|
| `NVL(NULLIF(pra.agecls_pra, ''), 'NA')` | **`NVL` n'existe pas sur Trino** (`FUNCTION_NOT_FOUND: Function 'nvl' not registered`, vérifié en direct sur `pga` y compris sous un rôle avec droits élargis) — ce n'est pas un problème de droits, la fonction n'est pas enregistrée | `COALESCE(NULLIF(pra.agecls_pra, ''), 'NA')` — remplacement direct, `NULLIF` est standard Trino et reste inchangé |
| Répétition de l'expression dans `GROUP BY` | Aucun problème, mais doit être répliquée à l'identique après le remplacement | `GROUP BY ..., COALESCE(NULLIF(pra.agecls_pra, ''), 'NA')` |
| Reste (jointure par concaténation, `INNER JOIN`) | Aucun problème | Inchangé |

**Verdict** : une seule fonction à remplacer, aucune ambiguïté — `NVL` → `COALESCE` est un remplacement systématique, indépendant du type de données.

---

## Q4 — RF_PSC_R (Évreux) × VPIJ (Dijon)

| Construction Oracle | Problème sur Trino | Réécriture |
|---|---|---|
| `SUM(COALESCE(pij.remmnt_pij, 0))` | Aucun problème — déjà en syntaxe Trino native | Inchangé |
| `UNION ALL` + double bloc `SELECT ... GROUP BY` | Aucun problème | Inchangé |
| Qualification des tables | Manquante pour une requête fédérée cross-catalog | Ajout de `oracle_evreux.<schema>.` / `oracle_dijon.<schema>.` |

**Verdict** : cette requête était déjà 100 % portable — c'est la seule des 4 qui ne contenait aucune fonction Oracle-spécifique. Seule la qualification catalog/schema a été ajoutée pour l'exécution fédérée sur Starburst.

---

## Synthèse des remplacements

| Motif Oracle | Remplacement Trino | Requêtes concernées | Statut |
|---|---|---|---|
| `TO_CHAR(date, 'YYYYMM') = 'YYYYMM'` | `date BETWEEN DATE '...' AND DATE '...'` (ou `date_parse` si VARCHAR) | Q1, Q2 | ⚠️ Conditionnel — type de colonne Oracle non confirmé |
| `date2 - date1` | `date_diff('day', date1, date2)` | Q2 | ✅ Fix ferme, indépendant du type (si colonnes DATE) |
| `NVL(a, b)` | `COALESCE(a, b)` | Q3 | ✅ Fix ferme, aucune ambiguïté |
| Table non qualifiée | `oracle_evreux.<schema>.TABLE` / `oracle_dijon.<schema>.TABLE` | Q1–Q4 | ✅ Nécessaire pour toute requête fédérée cross-catalog |
| Aucun changement requis | — | Q4 | ✅ Déjà portable |

## Points encore ouverts (non résolus par cette réécriture)

1. **Types réels des colonnes date** (`exndrd_act`, `prndsd_prn`, `prndsf_prn`) — DATE Oracle natif ou VARCHAR `DD/MM/YYYY` ? Conditionne le choix entre `BETWEEN DATE ...` et `date_parse(...) BETWEEN ...`. Voir `CNAM-POC-Colonnes-Requises.md`, point 1.
2. **Types de `dte_ann_trt` / `dte_moi_fin`** (VARCHAR ou NUMBER) — conditionne la présence ou non des guillemets dans le filtre Q1.
3. **Nom exact du schéma Oracle** de chaque table/vue (ex. `SNIIRAM_PROD.DA_PRA_R`) — actuellement `<schema>` en placeholder, nécessaire pour configurer les catalogs Starburst.
4. **Nom exact de la vue Dijon** utilisée en Q4 — `VPIJ` dans la requête, `VIJP` mentionné dans un commentaire du fichier source CNAM.

Ces 4 points ne sont pas des problèmes de syntaxe Trino — ce sont des informations à obtenir de la CNAM avant l'exécution réelle sur le cluster CoeurDATA (cf. `CNAM-POC-Colonnes-Requises.md`, section "Points critiques à confirmer").
