# SEP 482-e.1 — August 2026 LTS | Notes de Release
*Source : deck d'enablement interne "482-e.1 Aug LTS Enablement" (Daniel Codeluppi, Google Slides, màj 2026-08-27) + Confluence "SEP Release Schedule" + Jira SEP-21157*

> ⚠️ **Statut au 2026-09-03 : PAS ENCORE GA.** Aucune page Confluence de release officielle (type "482-e.1 LTS") n'existe encore — contrairement aux LTS déjà sorties (476-e.1, 477-e.1, 479-e.1, 480-e.1), qui ont chacune une page dédiée avec liens de téléchargement.
> - Jira SEP-21157 indique une cible de sortie au **31 août 2026**.
> - La page Confluence "SEP Release Schedule" (source la plus fiable, màj 2026-08-19) indique une cible LTS Release au **9 septembre 2026**.
> - Ces deux dates divergent — retenir le **9 septembre 2026** comme cible de travail jusqu'à confirmation, et re-vérifier la sortie officielle (page Confluence + docs.starburst.io/482-e) avant toute communication client ferme.
> - Ce document est basé sur un deck d'enablement interne (marqué "do not share external to Starburst") — **contenu à ne pas transmettre tel quel en externe**.

---

## ⚠️ Breaking Changes

### 481-e (déjà livré, précède 482-e — pertinent pour les clients qui sautent une version)
- **Support Hadoop legacy pour le stockage objet supprimé** des connecteurs Delta Lake/Hive/Iceberg. Les catalogues utilisant `fs.hadoop.enabled=true` pour le cloud storage, ou les anciennes propriétés `hive.s3.*`/`hive.azure.*`/`hive.gcs.*`, ne démarrent plus.
  - **Action requise** : migrer vers le support FS natif avant l'upgrade — `fs.native-s3.enabled=true` (+ renommer `hive.s3.*`), `fs.native-azure.enabled=true` (+ renommer `hive.azure.*`), `fs.native-gcs.enabled=true` (+ renommer `hive.gcs.*`)
- `internal-communication.shared-secret` et `node.environment` ne sont plus supportés dans les fichiers de config connecteur quand les statistiques managées sont activées — la config échoue à s'initialiser. **Action requise** : retirer avant upgrade
- **Géospatial** : un WKT invalide auparavant corrigé silencieusement échoue désormais avec une erreur de parsing — valider/corriger les inputs WKT en amont
- `ST_Union()` retourne désormais une collection de géométries vide au lieu de NULL en l'absence de lignes en entrée
- `ST_Union()` n'insère plus de vertices supplémentaires aux points d'intersection lors de l'union d'un point avec une ligne — la géométrie de sortie change
- Propriété `ai.agent.persona-directory-path` et fichiers JSON de personas custom supprimés — le cluster ne démarre pas si la propriété reste présente. Les personas custom sont désormais gérés via l'UI
- **Implémentation Trino S3 filesystem (`io.trino.hdfs.s3.TrinoS3FileSystem`) supprimée dans Trino 481** — impacte les utilisateurs de Ranger Audit sur SEP : migrer vers un filesystem supporté nativement par Hadoop

### 482-e (la vraie August LTS)
- Support supprimé pour le stockage d'exchange Alluxio en exécution fault-tolerant — migrer avant upgrade
- Support supprimé du filesystem Alluxio dans les connecteurs Delta Lake/Hive/Hudi/Iceberg (n'affecte pas le *cache* filesystem Alluxio)
- **`snowflake_jdbc` supprimé** — `snowflake_parallel` est désormais la seule implémentation Snowflake. **Action requise** : migrer avant upgrade (déjà annoncé en fin de support dès la 480-e)
- Support supprimé pour la création de tables Hive externes avec Unity Catalog + Hive
- `hive.max-initial-splits` et `hive.max-initial-split-size` supprimés de la config du connecteur Hive
- **Coercion implicite CHAR/VARCHAR inversée** — une valeur char coerce désormais vers varchar avec les espaces de fin *retirés* (auparavant complétés/paddés) ; les comparaisons suivent la sémantique varchar, les espaces de fin deviennent significatifs. Lié à Trino 482 upstream (trinodb/trino#29939).
  - **SEP ne bascule PAS immédiatement** — le mode legacy reste activé par défaut jusqu'à la **November LTS**
  - **Action requise si on veut garder l'ancien comportement dès maintenant** : `deprecated.legacy-varchar-to-char-coercion=true`
  - Zone produit : connecteurs SEP
- Table de métadonnées Iceberg `$files` : colonnes `lower_bounds`/`upper_bounds` passent de `map(integer, varchar)` à des valeurs row typées — mettre à jour les requêtes qui lisent ces colonnes
- Propriétés de session Iceberg supprimées : `target_max_file_size`, `parquet_writer_row_group_size` (et son alias déprécié `parquet_writer_block_size`)
- **Connecteur Synapse** : le filtrage de colonnes varchar avec différences d'espaces de fin pouvait retourner des résultats incorrects — le pushdown de prédicats d'inégalité/plage est supprimé ; les DELETE/UPDATE affectés échouent désormais
- **Connecteur DB2** : ne pousse plus les prédicats d'inégalité/plage sur VARCHAR (même risque d'espaces de fin) ; les prédicats d'égalité/IN sont ré-évalués côté moteur après récupération — à surveiller côté perf
- **File system caching n'est plus configuré au niveau catalogue** — configuration désormais unique par nœud via `cache-manager.config-files` dans `config.properties`. **Action requise** : déplacer tous les `fs.cache.*` du niveau catalogue vers le niveau nœud
- **SPI (développeurs de connecteurs/plugins uniquement)** : paramètre `DynamicFilter` supprimé de `ConnectorSplitManager.getSplits` (remplacer par un set de colonnes dynamic filter + `DynamicFilterSnapshot` passé à `ConnectorSplitSource.getNextBatch`) ; API de prédicat supprimée de `io.trino.spi.connector.Constraint` (migrer vers `ConnectorExpressionEvaluator`) ; méthodes dépréciées sans `ConnectorTableCredentials` supprimées de `ConnectorPageSourceProvider`/`ConnectorPageSinkProvider` ; méthode dépréciée supprimée de `TableFunctionProcessorProvider` dans le SPI

### Nouveauté transverse — AIDA pour explorer les breaking changes
- AIDA propose désormais un Data Product "Notable Changes Analysis" pour aider à explorer les breaking changes — positionné comme argument pour que les SE utilisent AIDA de façon proactive avec les clients avant leurs upgrades

---

## Fondations / Control Plane

### Email Notifications (GA, toutes SKU)
- Ajout des notifications email aux options de notification du cluster SEP. Développé initialement pour BofA (détecter les échecs de refresh de MV hors ligne). Pas de gate de licence.

### Tag-based Routing (Public Preview)
- Devient le mode de routage **par défaut** du control plane, en remplacement du legacy MVEL (MVEL n'est plus un axe d'investissement R&D ; une migration est prévue mais pas encore livrée)
- **Licence : Elite avec la feature "routing"**
- Couvre aujourd'hui : load balancing + isolation de workloads. Scope futur : HA multi-cluster, déploiements Blue/Green

### Coordinator HA (Public Preview, GA ciblée novembre)
- Ajout de réplicas control-plane (élimine le single point of failure) + notifications in-app en cas de panne coordinateur
- **Licence : Elite + feature "routing"**
- Limite connue : le support transactionnel reste limité avec plusieurs instances CP ; les requêtes sont rejouées mais les pods ne se réactivent pas automatiquement

> ⚠️ **Non confirmé comme livré en 482-e.1** : "SEP Load Balancing v2" (AuthN termination, query queue, resource groups) et "Control Plane vCPU usage tracking" apparaissent comme cibles August LTS dans le doc de pilotage FY27, mais ne sont **pas listés comme features livrées** dans le deck d'enablement lui-même. Ne pas les présenter comme GA/disponibles sans vérification complémentaire.

---

## Query Editor (GA, toutes SKU)
- Autocomplete d'objets étendu aux catalogues/schémas/tables/colonnes (pas seulement les fonctions SQL)
- "Cluster explorer" renommé "Catalog explorer" ; "Saved queries" devient une nouvelle vue dans la nav de gauche
- Bouton Run redesigné : limite de lignes et "run all statements" sont désormais des toggles indépendants
- Barre d'onglets resserrée, plus d'espace vertical pour le panneau SQL

---

## Connecteurs & Metastores

### Starburst Metastore — Iceberg REST Catalog (Public Preview, toutes SKU)
- Support de l'Iceberg REST Catalog (IRC) pour le Starburst Metastore, avec **Enhanced Credentials** (tokens type PAT ; **Okta** ajouté comme IDP aux côtés de Keycloak et Entra ID)

### Generic / Open API Connector (Public Preview, toutes SKU)
- Permet d'interroger n'importe quel système décrit en OpenAPI, sans connecteur dédié

### Great Lakes Connector (GA, toutes SKU) — nouveau
- Connecteur unique couvrant les formats de table Hive, Iceberg et Delta Lake — consolide la prolifération de catalogues/connecteurs

### KDB+ Connector (Public Preview, toutes SKU) — nouveau
- Requêtage fédéré natif contre des données time-series kdb+ ; pushdown et credential passthrough encore en cours
- Cible : équipes quant/markets tech (Citi, BofA, JPMC, Morgan Stanley)

### OpenSearch Connector (GA, toutes SKU)
- Client library upgradée en 3.7.0, corrections de gestion des métadonnées, pagination scrollable pour les résultats volumineux

### Fin de support confirmée
- `snowflake_jdbc` supprimé (cf. Breaking Changes ci-dessus) — migrer vers `snowflake_parallel`
- **Rappel (depuis la 480-e)** : plus d'image HMS packagée à partir de cette August LTS — migrer vers Starburst Data Catalog (SDC) ou apporter sa propre image HMS. La connectivité HMS elle-même (y compris HMS 4.0) reste pleinement supportée

---

## Performance & Query Engine

### GPU Acceleration (Limited GA) — nouveau
- Nouvelle SKU GPU dédiée. Exploite les GPU sous-utilisés des clients pour accélérer les requêtes

### Optimisations générales (GA, toutes SKU)
- **Gains globaux de 10-20% vs la LTS précédente** sur les benchmarks TPC-DS (chiffre distinct des benchmarks de la 480-e, qui comparaient vs Open Source Trino — ne pas confondre les deux mesures)

### Automatic MV Substitution (Public Preview, SKU Elite + feature "routing")
- Certaines vues matérialisées sont substituées de façon transparente pour servir des requêtes plus rapides

### Queries Exceeding RAM (Public Preview, toutes SKU)
- Mode de résilience mémoire pour éviter les échecs OOM / repli FTE lent — passé de Private Preview (480-e) à Public Preview

### Arrow support pour PyStarburst (Public Preview, toutes SKU)
- Encodage Arrow dans le protocole de spooling pour récupération rapide des résultats en Python — passé de Private Preview (480-e, GA visée August LTS) à **Public Preview seulement** en 482-e, pas encore GA

### Incremental Iceberg Materialized Views (Public Preview, toutes SKU) — nouveau
- Les MV Iceberg héritent du modèle de refresh incrémental de Hive : `incremental_column` sur une MV Iceberg permet à un job schedulé de n'ajouter que les nouvelles lignes plutôt qu'un recalcul complet
- Fonctionne contre n'importe quelle source interrogeable par Trino (pas limité à une seule table/catalogue Iceberg) ; pas de nouveau service/config nécessaire ; sémantique append-only (REFRESH classique interdit sur ces MV)
- Cible : équipes bloquées sur une migration Hive→Iceberg à cause de contraintes de fenêtre de refresh

---

## Data Products & DX

### Data Products as Code — GA
- Passé de Public Preview (480-e) à **General Availability**. Définition/versioning/promotion en code, in-platform + CLI
- Cible : data engineers/stewards gérant 10+ data products en environnement régulé/code-first

---

## Trusted Agentic Interface / AIDA

### AIDA Agent Token Usage View — GA (SKU Agentic)
- Nouvelle page SEP Admin : consommation de tokens par plage de temps et par utilisateur, sur AIDA Assistant et AIDA Data Product Enrichment
- Première étape vers le contrôle de coût/usage IA ; design BYO-Model → les admins recalculent les coûts avec leur propre pricing vendor

### AIDA External MCP Server — support OAuth étendu (Public Preview, SKU Agentic)
- Ajoute OAuth Client ID/Client Secret et **OAuth PKCE** (nouveau) en plus du support OAuth Bearer Token existant — élargit les systèmes tiers connectables à AIDA via MCP

### AIDA Data Product Enrichment Agent v2 (Public Preview, SKU Agentic)
- Les utilisateurs peuvent fournir du contexte métier additionnel en texte libre ; l'agent échantillonne aussi les données pour enrichir les métadonnées capturées (au-delà du schéma/metastore)

### Cadence e.1 vs e.2 pour AIDA
- **482-e.1** (cette LTS) : Token Consumption View (GA, confirmé ci-dessus), MCP Client dans AIDA (Public Preview), Data Product Enrichment v2 (Public Preview, "en négociation"), File Upload (Private Preview)
- **482-e.2** (point release ultérieur, PAS dans cette LTS) : AIDA Observability metrics (GA), **Access Control for AIDA Skills** (Public Preview) — attention, cette dernière feature était pressentie pour l'August LTS mais est en réalité repoussée à la e.2

---

## Licensing / Packaging

- **SKU Elite** inclut désormais en base : `warpspeed`, `stargate`, `routing`, `ai-workflows` (+ autres features nommées)
- **SKU Agentic** : `agentic-layer`, `mcp` — requis pour les déploiements AIDA & MCP
- **⚠️ SKU Standard totalement décommissionnée** — déclaration explicite dans le deck : "We no longer sell Standard SKU / Licensing." Changement de packaging significatif à anticiper dans les discussions commerciales

---

## Pertinence Comptes (à enrichir au fil des discussions clients)

| Feature | Compte | Note |
|---|---|---|
| Coordinator HA (Public Preview) | CNAM | Directement pertinent pour l'arbitrage DR/PRA en cours sur le projet Matis (cf. [[2026-09-02 - CNAM Matis Sizing.md]]) — Warm/Active-Passive reste la voie retenue en attendant la GA (novembre) de cette feature côté Control Plane |
| Fin de la SKU Standard | Tous | À anticiper dans toute négociation de renouvellement/upsell en cours |
| `snowflake_jdbc` supprimé | Comptes avec connecteur Snowflake legacy | Vérifier la migration vers `snowflake_parallel` avant toute proposition d'upgrade vers 482-e |
| Great Lakes Connector (GA) | Comptes multi-format (Hive+Iceberg+Delta) | Simplifie la configuration catalogue — à évaluer au cas par cas |

*Section volontairement incomplète — à compléter avec Pascal au fil des discussions comptes, pas de mapping inventé.*

---

## Sources
- Deck interne "482-e.1 Aug LTS Enablement" (Google Slides, Daniel Codeluppi, màj 2026-08-27) — **usage interne uniquement**
- Confluence "SEP Release Schedule" (màj 2026-08-19)
- Jira SEP-21157 "SEP 482-e LTS release"
- Backports connexes déjà livrés (18-19 août 2026, sans nouvelles fonctionnalités) : 480-e.8, 479-e.15, 477-e.19, 476-e.27 — patchs de maintenance uniquement, pas de contenu additionnel notable
