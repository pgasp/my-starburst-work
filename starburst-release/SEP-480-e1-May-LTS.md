# SEP 480-e.1 — May LTS | Notes de Release
*Source : enablement session interne Starburst — juin 2026*

---

## ⚠️ Breaking Changes

### AI Agent — stockage de sessions
- Le stockage des sessions d'AI Agent en mémoire coordinateur est **supprimé**. Les sessions sont désormais stockées uniquement dans la base Insights.
- **Action requise** : supprimer les propriétés suivantes avant upgrade, sinon le cluster ne démarre pas :
  - `ai.agent.session-storage`
  - `ai.agent.max-sessions`
  - `ai.agent.session-inactivity-timeout`

### AWS Glue — passage à v2
- Support du SDK Glue v1 supprimé. Glue passe en v2 par défaut sur tous les connecteurs.
- **Action requise** : supprimer ces propriétés de config :
  - `hive.metastore-cache.cache-partitions`
  - `hive.metastore-cache.cache-missing`
  - `hive.metastore-cache.cache-missing-partitions`
  - `hive.metastore-cache.cache-missing-stats`

### Snowflake JDBC — fin de support
- `snowflake_jdbc` est en **end of support** dès la 480-e. Sera supprimé dans l'August 2026 LTS.
- **Action requise** : migrer vers `snowflake_parallel` avant upgrade. Clusters avec `snowflake_jdbc` ne démarrent pas.

### Dynamic filters
- `enable-large-dynamic-filters` et `enable_large_dynamic_filters` supprimés
- `dynamic-filtering.small*` et `dynamic-filtering.large-broadcast*` supprimés
- **Action requise** : retirer toutes les références de config avant upgrade

### Connecteurs Delta Lake, Hive, Hudi, Iceberg
- Propriétés supprimées :
  - `hive.write-validation-threads` (sans remplacement)
  - `hive.fs.new-file-inherit-ownership` (sans remplacement)
  - `gc.use-access-token` → mettre à jour l'auth GCS
  - `parquet.optimized-writer.validation-percentage` → utiliser `parquet.writer.validation-percentage`
  - `hive.parquet.writer.block-size` → utiliser `parquet.writer.block-size`
  - `hive.parquet.writer.page-size` → utiliser `parquet.writer.page-size`
- **Delta Lake** : live files table metadata cache supprimé — retirer `metadata.live-files.cache-size`, `metadata.live-files.cache-ttl`, `checkpoint-filtering.enabled`
- **Iceberg** : `iceberg.extended-statistics.enabled` supprimé (extended statistics toujours activées)

### Starburst Portal → SEP Control Plane
- Portail renommé "SEP Control Plane". Changement UI/docs uniquement — les artifacts de déploiement conservent les références "portal" pour éviter les breaking changes.
- **À partir de la 480-e.1** : SEP Control Plane nécessite une **licence Elite** sur le Control Plane ET sur tous les clusters SEP connectés. Sans ça, les fonctionnalités routing sont désactivées.

### Iceberg — Variant type mapping
- Le mapping par défaut du type `variant` Iceberg passe de JSON à `variant` pour les tables Iceberg format v3.
- Pour revenir à l'ancien comportement : `iceberg.legacy-variant-type-mapping=JSON`

### MySQL / SingleStore BIT(n)
- Support de lecture des colonnes `BIT(n)` avec n > 1 supprimé (comportement précédent incorrect). Les requêtes affectées échoueront.

### Kafka JAAS
- Confluent Kafka mis à jour vers 5.5.0. Si la config utilise `org.eclipse.jetty.jaas.spi.PropertyFileLoginModule`, remplacer par `org.eclipse.jetty.security.jaas.spi.PropertyFileLoginModule`. La propriété `serviceName` doit maintenant être configurée explicitement.

---

## AI / AIDA

### AIDA — Disponibilité Générale (GA)
- AIDA est désormais **GA** avec : UX conversationnelle, graphiques interactifs, personas personnalisés, white-labeling
- **Points clés pour les POVs** :
  - La précision d'AIDA dépend de la qualité du contexte business — prévoir un SME côté client pour co-construire les Data Products
  - Définir 3 à 5 questions clés + critères de succès avant de démarrer un POV
  - Éviter les POVs "off-roading" sans critères définis

### MCP Client Layer (Private Preview)
- AIDA peut se connecter à des sources MCP tierces (email, web search, etc.)
- **Limitations** : pas de support complet OAuth — les serveurs MCP doivent supporter username/password, bearer tokens, ou no-auth. Seuls sysadmin/accountadmin peuvent configurer les MCP servers.

### Skills AIDA (Private Preview)
- Les skills permettent de définir des workflows réutilisables : étapes, appels MCP, templates SQL, format d'emails
- Définis en fichiers `.md` (authoring possible via ChatGPT, Gemini, Claude)
- Seuls sysadmin/accountadmin peuvent définir les skills — tous les utilisateurs AIDA y accèdent
- **Limitation** : seul le spec "required" est implémenté. "recommended" entities (scripts, references) pas encore supportées. Des ambiguïtés dans les skills peuvent provoquer des comportements LLM inattendus.

### File Upload / Document Ingestion (Private Preview)
- AIDA peut intégrer des documents externes (PDF, MD) comme contexte additionnel pour ses réponses
- Fichiers scoped à une session AI unique — pas partagés entre sessions ou utilisateurs
- **Pas** un mécanisme pour importer de nouvelles tables dans Starburst

### Ratings & Reviews (Private Preview)
- Les utilisateurs peuvent noter les réponses AIDA (👍/👎 + commentaires)
- Sysadmin/accountadmin accèdent à toutes les sessions notées
- **N'est pas un audit log** — ne pas utiliser pour la conformité réglementaire

### Guardrails (Private Preview)
- Durcissement du system prompt, validation côté serveur des inputs, protection contre les injections de prompt, limite de longueur d'input
- **Protections Phase 0 uniquement** — attaques multi-turn sophistiquées peuvent encore réussir
- Pas de détection PII, pas de scan output — prévu Phase 1 (AWS uniquement)

---

## Data Products & SQL Jobs

### Multi-Statement SQL Jobs (GA)
- Possibilité d'exécuter plusieurs instructions SQL dans un seul job schedulé (DDL/DML : INSERT, MERGE, CREATE TABLE, maintenance)
- Les jobs s'exécutent 2 fois avant failure. **Recommander l'idempotence**.
- Si un statement échoue, les suivants sont skippés — mais le schedule continue

### Data Products as Code (Public Preview)
- Export/import des Data Products en YAML via UI, API, et **CLI**
- Permet les workflows CI/CD et le versioning externe
- Migration DEV → TEST → PROD simplifiée
- **Versionne les métadonnées uniquement** — pas les données sous-jacentes
- Activé par défaut dans la 480

### Editable Metadata Management
- Descriptions de colonnes éditables dans le Catalog Explorer
- Descriptions au niveau table/schéma/catalog
- Nouveau champ "Business Context" dans les Data Products — champ libre pour les instructions SQL et règles métier à destination de l'agent (AIDA)
- **Suggested Prompts** : nouveau champ `suggested_prompts` dans les usage examples — questions AIDA suggérées associées aux exemples

### Data Product Sharing (GA)
- Partage de Data Products entre plusieurs clusters désormais GA

---

## Performance & Query Engine

### CTE Reuse (GA)
- Réutilisation des Common Table Expressions (WITH clause et inlined CTEs)
- **Benchmarks** : +17-19% sans cache, +38% vs Open Source Trino (TPC-DS sf=1K), +48% (sf=10K) → ~2x plus rapide
- Nécessite activation manuelle, puis automatique
- Docs : https://docs.starburst.io/latest/admin/cte-reuse.html

### Query Performance — Optimisations diverses
- TopN/LimitN optimization pour les tables Iceberg triées
- Prédicats `LIKE '%abc%'` : +30%
- MERGE sur tables Iceberg MoR : 7–10x plus rapide
- **Benchmarks** (avec cache + CTE reuse) : +30% vs SEP sans, +25–38% vs Open Source Trino

### Queries Exceeding RAM (Private Preview)
- Nouveau mode d'exécution combinant fault-tolerant et BufferService intégré — réduit les OOM
- Amélioration ~10-25% vs le mode FTE classique
- Queries qui tiennent en RAM : légère dégradation (~10-25%)

### Arrow Spooling pour Python (Private Preview)
- Protocole de spooling avec encodage Arrow pour PyStarburst → export vers Pandas DataFrames
- **Jusqu'à 7x plus rapide** vs protocole direct sur 2M rows output
- GA ciblé pour August LTS

---

## Multi-Cluster SEP / Control Plane

### Coordinator High Availability (Public Preview)
- Failover automatique vers un coordinateur standby actif en cas de panne
- Failover en quelques secondes selon les tests internes
- Queries en vol lors du failover échouent et doivent être rejouées
- Recommandation : 2 instances Control Plane derrière un load balancer en config HA

### Tag-based Routing (Public Preview)
- Routage par tags depuis l'UI — load balancing et isolation de workloads
- Règles de routage déclenchables et validables depuis l'UI

### Licensing
- SEP Control Plane nécessite **licence Elite** sur Control Plane + tous les clusters connectés dès la 480-e.1
- Exception : Starburst Data Catalog — licence Standard suffit
- VCPU tracking du Control Plane prévu August LTS

---

## Connecteurs & Metastores

### Iceberg Tagging (Public Preview)
- Tags immuables sur les snapshots Iceberg pour audit et rétention historique
- Commande : `CREATE BRANCH audit WITH (type = 'TAG', snapshot_id = 12345, retention = '90d') IN TABLE orders`
- BIAC pas encore supporté — sysadmin uniquement en preview

### Iceberg REST Catalog — OAuth Passthrough AWS
- Support du passthrough OAuth vers AWS pour Unity Catalog
- Testé avec Okta. IDP custom (type JPMC IDAHO) non testé officiellement.

### Iceberg REST Catalog — SDC (Private Preview)
- Starburst Data Catalog supporte maintenant l'Iceberg REST catalog
- OAuth2 uniquement (Keycloak, Azure Entra ID supportés — Okta & Ping pas encore)

### Autres connecteurs
- `snowflake_jdbc` deprecated → migrer vers `snowflake_parallel`
- Support partitioned tables pour `add_files` procedure Iceberg
- Support `OPTIMIZE_POSITION_DELETES` pour la maintenance Iceberg
- Shell catalog pour BigQuery connector

---

## ODBC v3 — Linux & macOS (Public Preview)
- ODBC v3 disponible en Public Preview sur Linux (RPM/DEB) et macOS (universal binary) — en plus de Windows GA
- Pas de support ARM. Pas encore GA sur ces OS.
- Pertinent pour les clients FSI avec BI tooling ou pipelines ETL hors Windows

---

## Pertinence Comptes

| Feature | Compte | Note |
|---|---|---|
| AIDA GA + Skills + MCP | BNPP/PA3i, CA/CAGIP, CNAM | POV en cours — upgrade 4.80 priorisé |
| Skills AIDA | CAGIP | Piste exploration pour enrichissement requêtes partitionnées |
| Guardrails | BNPP (sécurité IBM Private Cloud) | Argument de sécurité pour adoption enterprise |
| CTE Reuse | Tous | Gain perf automatique après activation |
| Coordinator HA | BNPP (IBM PC), CNAM | Argument disponibilité pour workloads critiques |
| ODBC v3 Linux/macOS | BNPP Cardif (SAS/Linux), CAGIP | Déjà en test — passage Public Preview = signal positif |
| Data Products as Code | BCEF, Cardif | CI/CD Data Products — use case déjà actif |
| Arrow Spooling Python | BNPP Cardif (Domino), France Travail | Accélération PyStarburst / Pandas — à évaluer |
| Iceberg REST catalog | CAGIP (Spark), SNCF | Simplifie config Spark — à tester sur 4.80 |
