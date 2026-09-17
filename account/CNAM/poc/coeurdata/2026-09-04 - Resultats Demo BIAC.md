Vendredi 4 septembre 2026 — Résultats de la démo BIAC CoeurDATA sur le cluster **pga** (`ai-workshop.enablement.starburstdata.net`), déployée à partir du plan `2026-09-03 - Plan Implementation Demo BIAC.md`.

## Architecture déployée

- **Données brutes** : catalog `postgres`, 2 schémas — `sniiram_evreux` (DA_PRA_R, RF_PFS_R, RF_PSC_R) et `erasme_dijon` (VACT, VPRN_BDO, VPRA, VPIJ) — dataset synthétique (400 praticiens, 3000 actes, 2500 prescriptions, 2500 lignes VPRA, 2000 paiements IJ)
- **Vues "profil limité"** : catalog `iceberg`, schéma `coeurdata` — 7 vues en mode DEFINER par-dessus les tables Postgres, appliquant le masquage par sensibilité (voir `dataproduct/CNAM/CoeurDATA-BIAC-Demo/coeurdata_views.sql`)
- **Table de correspondance** : `iceberg.coeurdata.user_caisse_mapping` (username → caisse), utilisée par le row filter BIAC
- **BIAC** : 2 rôles (`poc_profil_libre` id=4, `poc_profil_limite` id=5), grants, row filters, assignation de `pascal.gasp` aux deux rôles pour test

## Décisions prises pendant l'implémentation (à faire valider par CNAM)

1. **Colonnes rouges confirmées non nécessaires** aux 4 vraies requêtes du POC (vérifié une à une) → exclues des vues sans impact fonctionnel
2. **Colonnes jaune (en attente d'arbitrage MOA)** : `PAIMNT_ACT`, `PRNDSD_PRN`, `PRNDSF_PRN`, `REMMNT_PIJ` — nécessaires au fonctionnement réel des requêtes 1, 2, 4 (SUM/MIN/MAX). Décision pour cette démo : incluses en clair, marquées "à revoir une fois l'arbitrage MOA rendu"
3. **Colonne orange `EXNDRD_ACT`** (VACT) : utilisée en filtre `WHERE`, un hash casserait la requête → gardée en clair (même logique que le jaune). `BENIDF_ACT` (autre colonne orange) est hashée normalement (usage `COUNT DISTINCT` uniquement, compatible avec le hash)
4. **RLS découplée des vues** : row filter BIAC natif sur le rôle `poc_profil_limite`, basé sur `current_user` via la table de mapping — pas de logique dans le SQL des vues elles-mêmes
5. **Sensibilité SNIIRAM (Évreux) toujours non classifiée** — les 3 vues côté Évreux restent en clair par défaut, à corriger dès réception de la classification CNAM

## Résultats de validation

### Test 1 — Isolation des profils (table VACT, 3000 lignes, 9 caisses)

| | profil_libre | profil_limite (pascal.gasp → caisse 741) |
|---|---|---|
| Lignes visibles | 3000 (toutes) | 357 (caisse 741 uniquement) |
| Caisses visibles | 9 (toutes) | 1 (`741`) |
| Accès catalog `postgres` (tables brutes) | ✅ Autorisé | ❌ Refusé ("Cannot access catalog postgres") |
| Colonne rouge `assmac_act` | ✅ Visible en clair | ❌ Inaccessible (absente de la vue + catalog bloqué) |
| Colonne orange `benidf_act` | Visible en clair (table brute) | Hashée (SHA-256 déterministe, valeurs identiques → hash identiques) |

### Test 2 — Les 4 vraies requêtes du POC, exécutées sous `poc_profil_limite`

| Requête | Résultat | Caisses dans le résultat |
|---|---|---|
| Q1 (VACT ↔ DA_PRA_R) | ✅ 34 lignes | `{741}` uniquement |
| Q2 (VPRN_BDO ↔ RF_PFS_R) | ✅ 28 lignes | `{741}` uniquement |
| Q3 (VPRA ↔ RF_PFS_R) | ✅ 261 lignes | `{741}` uniquement |
| Q4 (VPIJ ↔ RF_PSC_R) | ✅ 162 lignes | `{741}` uniquement |

**Conclusion** : les 4 requêtes réelles du POC s'exécutent sans erreur sous le profil limité, filtrées correctement par caisse, avec masquage transparent des colonnes sensibles — **le masquage n'altère pas la logique des requêtes** (jointures, filtres, agrégats), ce qui était l'exigence centrale de l'atelier du 02/09.

**Correction (2026-09-04)** : le chiffre Q2 initialement noté (243 lignes) correspondait à la jointure **sans le filtre de date** (`prndsd_prn` janvier 2017). Une fois le filtre réel de la requête POC appliqué (et la syntaxe adaptée Oracle → Trino, `TO_CHAR` → `date_format`), le résultat vérifié en direct sur pga est **28 lignes** (caisse 741). Q1/Q3/Q4 restent inchangées (34/261/162).

## Point d'implémentation notable (à retenir pour la vraie mise en œuvre)

Les grants BIAC avec `table: ""` (wildcard "toutes les tables du schéma") **n'ont pas fonctionné comme documenté** dans cette configuration — les requêtes échouaient avec `PERMISSION_DENIED` malgré la présence du grant. Il a fallu passer à des **grants explicites par table** (et par colonne pour la colonne référencée dans le row filter) pour que l'accès fonctionne. À garder en tête si le même schéma d'implémentation (rôles + grants + row filters) est repris sur le vrai cluster CoeurDATA — préférer les grants explicites par table dès le départ plutôt que les wildcards de schéma.

## Fichiers de la démo

- `dataproduct/CNAM/CoeurDATA-BIAC-Demo/cnam-coeurdata-biac-demo-data.py` — génération + chargement du dataset synthétique
- `dataproduct/CNAM/CoeurDATA-BIAC-Demo/coeurdata_views.sql` — définition des 7 vues `iceberg.coeurdata.*`
- Configuration BIAC : rôles `poc_profil_libre` (id 4) / `poc_profil_limite` (id 5) sur le cluster pga

## Prochaines étapes

1. Restitution à l'atelier de vendredi (rôles unitaires "partageables" évoqués par Christophe — sujet distinct, non traité ici)
2. Obtenir la classification de sensibilité SNIIRAM (Évreux) manquante
3. Faire trancher les colonnes jaune par la MOA (actuellement en clair par pragmatisme démo)
4. Si le modèle est validé côté CNAM, le reproduire sur le vrai cluster CoeurDATA avec les vraies sources Oracle (Évreux + Dijon) au lieu du Postgres synthétique
