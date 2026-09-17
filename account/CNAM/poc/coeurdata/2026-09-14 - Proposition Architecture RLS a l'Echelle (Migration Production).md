# Proposition — Gouvernance RLS à l'échelle pour la vraie migration CoeurDATA/Matis

**Statut : proposition à discuter avec les architectes CNAM (Jean-Luc Cervantes, Stéphane Monlibert), pas implémentée sur `pga`.**

## Contexte

Pendant les tests de la démo BIAC CoeurDATA (multi-bases Erasme), on a buté sur une limite de fond : BIAC exige un objet "row filter" par table, avec une expression SQL figée référençant un nom de colonne précis. Sur la démo (4 vues, 4 noms de colonnes différents pour le concept "caisse" : `caiexe_act`, `pracai_pra`, `caiorg_pij`, `gescai_prn`), ce n'est pas un problème. Sur la vraie migration CoeurDATA/Matis (potentiellement des dizaines de tables), ça peut devenir difficile à maintenir.

Cette note documente deux pistes envisagées, pour discussion ultérieure — **rien de ceci n'a été implémenté sur le cluster `pga`**, qui reste sur le modèle BIAC standard (row filters classiques, cf. note du 07/09 et correctif du 14/09).

## Piste 1 — Plugin `SystemAccessControl` custom + table de registre

### Principe
Remplacer les row filters BIAC (un objet par table) par un plugin Java qui génère dynamiquement l'expression de filtre à partir de deux sources de métadonnées :

**Source 1 — mapping table→colonne à filtrer**

*v1 (initiale)* : liste statique en **config du plugin**, pas de table dédiée — plus simple à livrer, pas de process d'alimentation à construire tout de suite :
```properties
# etc/passeport-access-control.properties
passeport.row-filter-mappings=iceberg.coeurdata.vact:caiexe_act,iceberg.coeurdata.vpra:pracai_pra,iceberg.coeurdata.vpij:caiorg_pij,iceberg.coeurdata.vprn_bdo:gescai_prn
```
Parsée au démarrage du plugin en `Map<SchemaTableName, String>`, gardée en mémoire. **Compromis assumé** : ajouter une table à filtrer nécessite une modification de fichier + redémarrage du coordinateur (pas de mise à jour à chaud), contre une plus grande simplicité de mise en œuvre.

*v2 (si le besoin de mise à jour à chaud se confirme)* : table `row_filter_registry` en base, alimentée par import depuis la grille de classification MOA existante (le même type d'artefact que `POC_DATA_données sensibles_V0.6.xlsx` déjà utilisé pour la démo) — **le contenu (quelle colonne, sur quelle table) reste une décision de gouvernance métier CNAM, pas une décision technique**, quel que soit le mécanisme de stockage retenu :
```sql
CREATE TABLE row_filter_registry (
    catalog_name  VARCHAR(100) NOT NULL,
    schema_name   VARCHAR(100) NOT NULL,
    table_name    VARCHAR(100) NOT NULL,
    filter_column VARCHAR(100) NOT NULL,
    PRIMARY KEY (catalog_name, schema_name, table_name)
);
```

**Source 2 — `user_perimetre`** (qui a quelle caisse), alimentée automatiquement par le `PasseportGroupProvider` à chaque résolution réussie depuis l'API Passeport réelle (pas via la table `cnam_parameter.passeport`, qui est un artefact de test manuel) :
```sql
CREATE TABLE user_perimetre (
    upn         VARCHAR(255) NOT NULL,
    code_pa     VARCHAR(100) NOT NULL,
    perimetre   VARCHAR(50)  NOT NULL,
    updated_at  TIMESTAMP NOT NULL DEFAULT now(),
    PRIMARY KEY (upn, code_pa, perimetre)
);
```

### Modifications nécessaires

**`PasseportGroupProvider.java`** : capter les paires `(code_pa, perimetre)` par ligne JSON (pas de dédoublonnage indépendant comme aujourd'hui), écrire dans `user_perimetre` via JDBC/Trino (catalog+schéma+table configurables : `passeport.perimetre-catalog/-schema/-table`) **avant** de peupler le cache Guava (fail-closed si l'écriture échoue).

**Nouvelle classe `PasseportSystemAccessControl`** : implémente `getRowFilters(SystemSecurityContext, CatalogSchemaTableName)` → lookup dans la `Map` de mapping (v1: chargée depuis `passeport.row-filter-mappings` ; v2: depuis `row_filter_registry`), génère `{filter_column} IN (SELECT perimetre FROM {perimetre_catalog}.{perimetre_schema}.{perimetre_table} WHERE upn=current_user)`.

⚠️ **Exigence de conception non négociable (ajoutée le 15/09, suite aux bugs trouvés sur `pga`)** : l'expression générée DOIT être une sous-requête (`IN (SELECT ...)`), jamais un appel de fonction (`contains(fonction(), col)` ou `IN (SELECT * FROM UNNEST(fonction()))`). Deux raisons, prouvées empiriquement le 15/09 :
1. **Pushdown** : seule la forme sous-requête déclenche le dynamic filtering de Trino (élimination des branches `UNION ALL` hors périmètre) — les formes à base de fonction scannent toujours l'intégralité des sources.
2. **Permissions** : un appel de fonction nécessite un grant `EXECUTE` — et ce grant **ne s'hérite pas** à travers l'imbrication de rôles BIAC (contrairement à `SELECT` sur les tables), ce qui a cassé l'accès de Kader Kassed le 10/09 sans qu'on le diagnostique sur le moment. Une sous-requête n'a besoin d'aucun grant `EXECUTE` — elle élimine structurellement ce risque.

**Config coordinateur** : chaînage via `access-control.config-files=etc/biac.properties,etc/passeport-access-control.properties` (mécanisme confirmé documenté et supporté sur SEP 482-e, sémantique deny-wins entre les systèmes).

**Compte de service dédié** (`passeport_writer`) avec un rôle BIAC restreint (SELECT/INSERT/DELETE/CREATE) sur le seul schéma technique — le plugin écrit via le port interne du coordinateur, cluster-local.

### Limites identifiées (à trancher avant d'implémenter)

1. **Perte d'auditabilité BIAC** : les row filters générés par le plugin n'apparaissent pas dans l'UI BIAC ("Masks and filters") ni dans son audit trail (`/audit/changeLogs`) — pour un client manipulant des données de santé, c'est un vrai coût de gouvernance à peser contre le gain de maintenabilité.
2. **Rayon d'impact** : `access-control.config-files` est une config **cluster-wide** (coordinateur), pas scopée à un catalog/schéma — à valider avec l'équipe infra CNAM sur l'impact pour les autres usages du cluster de prod.
3. **Compatibilité version SEP** : SPI Java à revalider à chaque montée de version SEP (contrairement à BIAC, purement déclaratif).
4. **Sécurité du port interne 8080 sans authentification** (utilisé pour la v1 démo) : à durcir avant toute vraie prod (TLS + authentification, ou un mécanisme d'écriture différent).
5. **Deux risques structurels qui persistent, indépendants du plugin** (découverts le 15/09 sur `pga`, cf. addendum du 07/09 pour le détail complet) — le plugin ne les résout pas, il faut les traiter séparément :
   - **Imbrication de rôles BIAC fragile** : un rôle composite peut perdre silencieusement ses rôles imbriqués (constaté en prod de démo, cause inconnue — probablement une manipulation UI). Recommandation : éviter l'imbrication pour l'architecture cible — assigner directement les rôles nécessaires à l'utilisateur/groupe plutôt que de dépendre d'un rôle parent imbriqué, ou scripter une vérification périodique de `GET /subjects/roles/{id}/assignments`.
   - **Vues `SECURITY DEFINER` au contexte figé** : le contexte de sécurité du propriétaire peut devenir invalide après accumulation de changements de rôles/grants côté BIAC, bloquant l'accès pour tout appelant externe (symptôme reproduit et corrigé sur `pga` le 15/09 — probable cause du blocage de Kader depuis le 10/09). À surveiller sur l'architecture cible ; prévoir un `CREATE OR REPLACE VIEW` de rafraîchissement en cas de symptôme similaire, ou évaluer `SECURITY INVOKER` comme alternative (implique de donner l'accès direct aux tables sources à chaque rôle appelant, tradeoff à étudier).
6. **Méthodologie de validation** : toute vérification d'un correctif BIAC/plugin doit être faite avec un **vrai compte testeur** (pas le compte admin/service) — un compte disposant d'accès directs redondants sur plusieurs rôles masque des bugs qui n'apparaissent que pour un utilisateur n'ayant accès qu'au rôle composite via son groupe. Constaté à plusieurs reprises le 15/09.

## Piste 2 (alternative plus légère) — Scripter l'API REST BIAC en masse

Si le vrai besoin est "éviter les clics manuels dans l'UI BIAC" plutôt qu'un vrai problème d'hétérogénéité de schéma non gérable, un script Python lisant un CSV/table `(catalog, schema, table, colonne)` et appelant l'API BIAC (`POST /expressions/rowFilter` + `POST /roles/{id}/rowFilters`) pour chaque ligne obtient l'essentiel du gain de maintenabilité — **sans plugin Java, sans redéploiement de coordinateur, sans perte d'auditabilité** (les objets restent des row filters BIAC standards, juste créés en masse plutôt qu'à la main).

Recommandation : commencer par cette piste si le nombre de tables réelles à couvrir (à chiffrer avec CNAM — périmètre CoeurDATA mentionné : ~7 tables au démarrage) reste dans un ordre de grandeur raisonnable pour un script, avant d'investir dans la Piste 1.

## Prochaine étape

Présenter ces deux options aux architectes CNAM une fois le vrai périmètre de tables/colonnes de la migration Matis/CoeurDATA connu, pour choisir en fonction de l'échelle réelle plutôt que d'une hypothèse.

## Addendum (14/09) — Le pattern "WHERE littéral par source + row filter" n'est PAS optionnel à l'échelle nationale

Point critique découvert en testant la démo : le `WHERE` littéral par branche dans les vues `UNION ALL` (ex: `caiexe_act IN ('741','151')` sur la branche `erasme1`) n'a aucune valeur de sécurité (la RLS vient exclusivement du row filter BIAC), mais il est **indispensable à la performance** dès que le volume devient significatif — ce qui sera le cas ici : base des assurés sociaux France entière.

### Le mécanisme (vérifié empiriquement sur `pga`, puis confirmé dans le code source du connecteur)

Trino calcule l'intersection entre deux domaines :
- **Domaine statique** — connu au plan, depuis le `WHERE` littéral de chaque branche de la vue (ex: `erasme3` ne peut contenir que `{431,031}`)
- **Domaine dynamique** — le résultat réel de la sous-requête du row filter (`SELECT perimetre FROM ... WHERE upn=current_user`), collecté à l'exécution

Si l'intersection est vide pour une branche, Trino ne génère **aucun split** pour cette source — la base régionale correspondante n'est jamais interrogée, ni par une requête vide ni autrement. Vérifié sur `postgres.erasmeN.vact` (0 ligne, **aucun** `Physical input time` mesurable pour les branches hors périmètre).

**Sans le `WHERE` littéral par branche**, Trino n'a aucune preuve statique de ce que chaque source régionale peut contenir → il devrait interroger les 12 bases ERASME réelles à chaque requête, même pour un utilisateur n'ayant accès qu'à 1-2 caisses.

### Confirmation sur le connecteur Oracle (vérifié dans le code, pas supposé)

Le mécanisme d'élimination vit dans `DynamicFilteringJdbcSplitSource` (module partagé `plugin/trino-base-jdbc`, commun à tous les connecteurs JDBC) :

```java
JdbcTableHandle intersected = table.intersectedWithConstraint(dynamicFilterSnapshot.currentPredicate());
if (intersected.getConstraint().isNone()) {
    delegateSplitSource = Optional.of(new FixedSplitSource(ImmutableList.of()));
    return delegateSplitSource.get();
}
```

`OracleSplitManager` (spécifique au connecteur Oracle, gère le split par partition via `all_tab_partitions` ou par `ORA_HASH`) n'est **même pas appelé** si l'intersection est vide — la logique d'élimination est générique, héritée automatiquement, pas quelque chose qu'Oracle doit implémenter lui-même. Le même pattern (`WHERE` littéral par table/région + row filter) fonctionnera donc de façon identique sur les 12 vraies bases ERASME Oracle.

### Recommandation mise à jour

Le `WHERE` littéral par branche dans les vues fédérées multi-régions doit être traité comme une **exigence d'architecture non négociable** pour la migration Matis/CoeurDATA, pas un détail cosmétique — sans lui, chaque requête utilisateur risque de scanner les 12 bases Oracle nationales en entier, quel que soit son périmètre réel.

### Points de vigilance opérationnels (à valider avec CNAM avant mise en prod)

1. **Timeout d'attente du dynamic filter** (`JdbcDynamicFilteringSessionProperties`) — si la résolution du périmètre utilisateur est lente (jointure lourde, dépendance à un système externe type Passeport), Trino peut abandonner l'attente et perdre l'optimisation pour cette exécution (pas un risque de sécurité, un risque de performance). Rejoint directement le risque déjà noté sur le sizing Matis (SLA dépendante de l'efficacité du pushdown Oracle — cf. [[2026-09-02 - CNAM Matis Sizing.md]]).
2. **Propriété de session `dynamicFilteringEnabled`** doit être active sur le cluster de production — à vérifier explicitement, pas à supposer.
