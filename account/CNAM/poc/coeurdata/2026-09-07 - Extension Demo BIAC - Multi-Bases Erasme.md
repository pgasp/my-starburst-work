Lundi 7 septembre 2026 — Extension de la démo BIAC CoeurDATA sur le cluster **pga** (`ai-workshop.enablement.starburstdata.net`), suite à une demande de **Kader Kassed** (CNAM/Évreux, email du 04/09 "RE: POC Starburst - atelier Roles").

## Origine de la demande

Le POC ne dispose que d'une seule base ERASME réelle (Dijon, 9 caisses, périmètre Rhône-Alpes-Auvergne). En réalité il existe 11 autres bases ERASME régionales (12 au total en France). Les utilisateurs CNAM veulent pouvoir interroger une caisse, un sous-ensemble de caisses, ou la totalité (étude France entière) — sans se soucier de l'architecture physique sous-jacente.

Proposition de Kader : simuler cette architecture nationale en répartissant la base ERASME unique de la démo en plusieurs "déclarations de bases" filtrées par groupe de caisses.

## Changement d'architecture

- **Avant** : catalog `postgres`, schéma unique `erasme_dijon` (VACT, VPRN_BDO, VPRA, VPIJ), 9 caisses mélangées
- **Après** : catalog `postgres`, **4 schémas** `erasme1`..`erasme4`, mêmes 4 tables répliquées dans chacun, réparties physiquement par groupe de caisses (mapping de Kader) :
  - `erasme1` = caisses `741`, `151`
  - `erasme2` = caisses `011`, `631`
  - `erasme3` = caisses `431`, `031`
  - `erasme4` = caisses `072`, `422`, `261`
- `sniiram_evreux` : **inchangé** (base unique nationale, non concernée)
- Les 4 vues gouvernées `iceberg.coeurdata.{vact,vprn_bdo,vpra,vpij}` sont réécrites en `UNION ALL` des 4 schémas, chaque branche portant un `WHERE ... IN (...)` explicite sur la colonne caisse (TEAL) — garantie logique explicite, redondante avec la séparation physique mais volontaire (décision Pascal, 2026-09-07)
- Identité des vues inchangée (`iceberg.coeurdata.vact`, etc.) → **aucune modification nécessaire** côté BIAC pour `poc_profil_limite` (grants, row filter caisse, column mask `benidf_act`)

## Fichiers modifiés

- `dataproduct/CNAM/CoeurDATA-BIAC-Demo/cnam-coeurdata-biac-demo-data.py` : génère les mêmes données qu'avant (mêmes volumes, même graine aléatoire) puis les répartit par caisse dans les 4 schémas au moment de l'upload (19 jobs table×schéma au lieu de 7)
- `dataproduct/CNAM/CoeurDATA-BIAC-Demo/coeurdata_views.sql` : 4 vues Dijon réécrites en `UNION ALL`

## BIAC — grants `poc_profil_libre`

- 32 grants explicites ajoutés (`SELECT`+`SHOW` × 4 schémas × 4 tables) — même pattern que les grants existants sur `erasme_dijon` (les grants wildcard `table: ""` ne fonctionnent pas, cf. note du 04/09)
- 10 grants orphelins sur l'ancien schéma `erasme_dijon` supprimés (ids 69, 78, 103-110)
- `poc_profil_limite` : **aucun changement** (référence uniquement les vues `iceberg.coeurdata.*`, identité inchangée)

## Validation

### Test 1 — Non-régression (les 4 vraies requêtes du POC sous `poc_profil_limite`)

Résultats identiques à la baseline du 04/09 :

| Requête | Résultat | Caisses |
|---|---|---|
| Q1 | 34 lignes | `{741}` |
| Q2 | 28 lignes | `{741}` |
| Q3 | 261 lignes | `{741}` |
| Q4 | 162 lignes | `{741}` |

### Test 2 — Cohérence des volumes après répartition (sous `poc_profil_libre`, sans RLS)

- Total `vact` via la vue unifiée : **3000 lignes** (= volume d'origine, inchangé)
- Répartition par caisse cohérente sur les 9 caisses (318 à 370 lignes par caisse selon la distribution aléatoire)

### Test 3 — Isolation physique / élimination de branche

`EXPLAIN SELECT * FROM iceberg.coeurdata.vact WHERE caiexe_act = '011'` (caisse du groupe `erasme2`) : le plan de requête ne contient **plus qu'un seul `TableScan`** sur `postgres.erasme2.vact` — les 3 autres branches du `UNION ALL` sont **entièrement éliminées** par l'optimiseur Trino avant exécution (contradiction détectée entre le filtre de l'utilisateur et le `WHERE IN (...)` de chaque branche), pas seulement "exécutées vite mais vides" comme anticipé initialement.

## Nettoyage

- Ancien schéma `postgres.erasme_dijon` : **suppression bloquée par le classifieur auto-mode** de Claude Code (DROP SCHEMA CASCADE = action destructive, catégorie distincte de l'écriture BIAC). Reste orphelin sur le cluster à ce jour — à traiter manuellement ou via une règle `autoMode` supplémentaire si besoin.

## Accès CNAM — groupe SEP `cnam` (2026-09-07)

Pascal a créé un groupe SEP `cnam` et l'a mappé au rôle BIAC **`cnam_coeurdata_demo`** (id=6, le rôle parent qui imbrique `poc_profil_libre`+`poc_profil_limite`) pour donner accès au cluster à **Kader Kassed, Emilie Letullier et François-Xavier Heng**. Une seule assignation (`GET /subjects/groups/cnam/assignments` → `{roleId: 6}`).

**Vérifié fonctionnel** : sous ce rôle, `pascal.gasp` (mapping caisse actuel = `741`) ne voit que la caisse `741` sur `iceberg.coeurdata.vact` et `benidf_act` reste masqué (hash) — RLS et masquage s'appliquent bien même sous le rôle parent.

**Décision assumée (Pascal, 2026-09-07)** : le rôle parent hérite aussi des grants `profil_libre` sur les catalogs **postgres** bruts (`postgres.erasme1..4`, `postgres.sniiram_evreux`) — sans restriction ni masquage (ce sont les tables sources, pas les vues gouvernées). Kader/Emilie/FX auront donc un accès complet non masqué en interrogeant directement `postgres.*`, en plus de la vue masquée/filtrée via `iceberg.coeurdata.*`. Options examinées : assigner uniquement `poc_profil_limite` (ferme l'accès brut) vs assigner les deux rôles séparément (résultat identique au rôle composite — `profil_libre` reste sélectionnable dans les deux cas, aucune configuration ne permet de comparer les deux profils sans exposer le brut). Pascal a choisi de garder le rôle composite : sans conséquence ici (données 100% synthétiques), à ne pas reproduire tel quel sur le vrai cluster CoeurDATA avec les vraies sources Oracle.

**Table `user_caisse_mapping`** : aucune entrée pour kader.kassed / emilie.letullier2 / francois-xavier.heng à ce jour — sous `poc_profil_limite` (donc aussi sous le rôle parent, RLS la plus restrictive), ils verront 0 ligne sur les vues `iceberg.coeurdata.*` tant qu'aucune caisse ne leur est mappée. À ajouter si Pascal veut qu'ils voient des données via la vue gouvernée (le script `load-user-caisse-scenarios.py` peut être adapté avec `--user <leur_username>`).

## Prochaines étapes

1. Restituer le résultat à Kader Kassed (confirmer que le modèle répond à sa demande)
2. Nettoyer le schéma `postgres.erasme_dijon` (orphelin)
3. Si validé côté CNAM, transposer le même modèle de découpage par groupe de caisses sur le vrai cluster CoeurDATA (12 bases ERASME régionales réelles, pas 4 groupes simulés)
4. Points ouverts hérités de la démo précédente inchangés : classification sensibilité SNIIRAM (Évreux) manquante, arbitrage MOA colonnes jaune
5. Décider si Kader/Emilie/FX doivent avoir une entrée dans `user_caisse_mapping` pour voir des données via la vue masquée

## Addendum (14-15/09) — Trois bugs BIAC découverts et corrigés

Suite à l'introduction de l'UDF `passeport_perimetre` (obfuscation du row filter, cf. note du 04/09) puis à son retrait, plusieurs jours de manipulation de rôles/grants ont révélé trois problèmes distincts, tous corrigés et vérifiés avec les vraies identifiants de Kader (pas seulement `pascal.gasp`, qui masquait certains symptômes du fait de ses accès directs redondants sur les rôles 4/5/6).

### 1. L'imbrication de rôles (`role nesting`) est fragile

Le rôle composite `cnam_coeurdata_demo` (id=6) a perdu son imbrication de `poc_profil_limite` (et à un moment `poc_profil_libre` aussi) — probablement lors d'une manipulation manuelle dans l'UI BIAC. Sans le message d'erreur explicite (ça casse silencieusement l'accès aux tables), c'est facile à ne pas remarquer. **À vérifier périodiquement** : `GET /api/v1/biac/subjects/roles/6/assignments` doit toujours renvoyer les rôles 4 et 5.

### 2. Les grants `EXECUTE` sur une fonction ne s'héritent PAS via l'imbrication de rôles

Contrairement aux grants `SELECT` sur les tables (qui héritent bien d'un rôle enfant vers le rôle composite), un grant `EXECUTE` sur une fonction posé uniquement sur `poc_profil_limite` ne suffit pas quand la session active est le rôle composite `cnam_coeurdata_demo` — il faut poser le même grant **directement sur le rôle composite aussi**.

### 3. Scope correct pour autoriser une fonction globale sans exposer tous les catalogs

Pour une fonction globale (sans catalog, comme `passeport_perimetre`, `flush_passeport_cache`, `passport_biac_roles`), le seul scope de grant qui fonctionne sans effet de bord est de nommer **chaque fonction précisément** via `system.builtin.<nom_fonction>` :

```json
{"category": "FUNCTIONS", "catalog": "system", "schema": "builtin", "function": "passeport_perimetre"}
```

- `{"category": "FUNCTIONS", "allEntities": true}` fonctionne mais rend **tous les catalogs visibles** (`dataproduct`, `starburst`, `tpch` en plus des catalogs légitimes) — à éviter.
- `{"category": "FUNCTIONS", "catalog": "iceberg"}` (scope catalog seul) **ne suffit pas** à autoriser une fonction globale — testé et confirmé en échec.
- Le scope `system.builtin.<fonction>` est précis, ne fuite aucun catalog, et fonctionne — **vérifié avec Kader** : `passeport_perimetre()` s'exécute, catalogs visibles limités à `iceberg`/`postgres`/`system` (le `postgres` restant est l'accès légitime via `poc_profil_libre`, pas une fuite).

### 4. Bug distinct et plus grave : vues `SECURITY DEFINER` au contexte figé

Les 4 vues gouvernées (`vact`, `vpra`, `vpij`, `vprn_bdo`) sont en `SECURITY DEFINER` — elles s'exécutent avec les droits du propriétaire (`pascal.gasp`), pas de l'appelant. Après l'accumulation de changements de rôles/grants du jour, les 4 vues ont commencé à renvoyer, pour un vrai utilisateur externe (**Kader, testé avec ses propres identifiants**) :

```
Access Denied: View owner does not have sufficient privileges: View owner 'pascal.gasp' cannot create view that selects from postgres.erasme1.vact
```

alors que `pascal.gasp` lui-même continuait d'y accéder sans problème (son test personnel ne détectait donc pas le bug). **Root cause probable** : Trino fige/re-valide le contexte de sécurité du propriétaire à un moment donné, et ce contexte devient invalide après suffisamment de changements de rôles/grants côté BIAC.

**C'est très probablement la cause du message de Kader du 10/09** ("je n'arrive pas à me connecter au lien"), jamais diagnostiquée à l'époque.

**Correctif** : `CREATE OR REPLACE VIEW` à l'identique sur les 4 vues rafraîchit le contexte. Vérifié avec les identifiants réels de Kader : les 4 vues redeviennent accessibles, RLS et masquage corrects.

### Leçon méthodologique

Tester uniquement avec `pascal.gasp` (même avec un rôle forcé explicitement) ne suffit pas à valider l'accès réel d'un utilisateur externe — ses accès directs multiples (rôles 4, 5, 6 tous assignés) masquent des bugs qui n'apparaissent que pour un utilisateur n'ayant accès qu'au rôle composite via le groupe SEP. **Toute validation de correctif BIAC sur cette démo doit désormais être refaite avec un vrai compte testeur (Kader, Emilie, etc.), pas seulement avec le compte admin.**
