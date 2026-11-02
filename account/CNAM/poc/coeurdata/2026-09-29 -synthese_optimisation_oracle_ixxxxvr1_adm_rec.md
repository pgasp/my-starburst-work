# Note de synthèse — Optimisation du catalogue Oracle `oracle_ixxxxvr1_adm_rec` (CNAM)

## Contexte

Le catalogue interroge la base Oracle `IXXXXVR1` (`dm14clu03-scan.csh-evreux.ramage:1521`), dans l'environnement CNAM. La configuration initiale se limitait aux paramètres de connexion et à `oracle.synonyms.enabled=false` (qui correspond déjà à la valeur par défaut du connecteur). Cet environnement a déjà connu des incidents `ORA-02391` (dépassement de `SESSIONS_PER_USER`), ce qui oriente une partie des optimisations vers la maîtrise du nombre de connexions ouvertes vers Oracle.

## Objectifs des optimisations

* Réduire le risque de dépassement des limites de sessions Oracle (`ORA-02391` / `UCP-29`).
* Réduire la charge de metadata sur Oracle en mettant en cache schémas/tables/statistiques côté SEP.
* Maximiser les pushdowns (jointures, prédicats) pour limiter le volume de données transférées.
* Fiabiliser le typage des colonnes Oracle non supportées nativement.
* Ajouter une traçabilité des requêtes côté logs Oracle.

## Points de vigilance identifiés (et corrections apportées)

| Sujet | Point initial | Vérification | Décision finale |
|---|---|---|---|
| Dimensionnement du pool de connexions | Hypothèse "par worker" | La documentation Starburst et un article de la base de connaissance support indiquent que **chaque nœud SEP** (coordinateur **et** workers) ouvre son propre pool. Le total de sessions Oracle ≈ `max-size × (nb_workers + 1)`. | Dimensionner `max-size` en tenant compte de **tous** les nœuds, coordinateur inclus, et valider ce total contre le profil `SESSIONS_PER_USER` côté Oracle. |
| `aggregation-pushdown.enabled` / `topn-pushdown.enabled` | Propriétés proposées initialement | Absentes de la documentation officielle du connecteur Oracle. L'aggregation pushdown (avg/count/max/min/sum) est natif, sans propriété d'activation dédiée ; le TopN pushdown n'est pas documenté pour ce connecteur. | Retirées de la configuration finale. |
| `join-pushdown.strategy` | `EAGER` proposé initialement | La documentation officielle déconseille `EAGER` en production ("only recommended for testing and troubleshooting purposes") car il peut pousser des jointures même sans statistiques, avec un risque de dégradation de performance. Valeur par défaut : `AUTOMATIC` (cost-based). | `AUTOMATIC` retenu. |
| `statistics.enabled` | Proposé initialement | Propriété absente de la documentation officielle du connecteur Oracle ; les statistiques Oracle sont utilisées automatiquement par le CBO dès qu'elles existent côté base (`DBMS_STATS.GATHER_TABLE_STATS`). | Retirée (à tester en dev si un besoin spécifique apparaît). |
| `oracle.parallelism-type=NO_PARALLELISM` | Présenté comme une action à faire | C'est déjà la valeur par défaut du connecteur (pas de parallélisme actif tant qu'il n'est pas explicitement configuré en `PARTITIONS`, `ORA_HASH` ou `AUTO`). | Laissé en commentaire, à activer seulement si le parallélisme est explicitement utilisé ailleurs. |
| `query.comment-format` avec `;` | `trino_query=$QUERY_ID;user=$USER;source=$SOURCE` | Le point-virgule n'appartient pas à la liste blanche de caractères acceptés par cette propriété (`letters, digits, underscores, commas, spaces, equal signs`). Un cas support confirme qu'un format non conforme provoque une erreur de configuration au démarrage du catalogue. | Remplacé par des virgules : `trino_query=$QUERY_ID, user=$USER, source=$SOURCE`. À noter aussi : la valeur substituée dans `$SOURCE` par le client (driver, outil BI) doit elle-même rester alphanumérique (lettres/chiffres/underscore/tiret), sous peine d'échec de requête. |
| `oracle.synonyms.enabled=false` | Présenté comme une optimisation active | C'est en réalité déjà la valeur par défaut du connecteur SEP. | Conservé par explicité, mais ce n'est pas un gain de performance en soi. |

## Configuration finale recommandée

```properties
connector.name=oracle
connection-url=jdbc:oracle:thin:@dm14clu03-scan.csh-evreux.ramage:1521/IXXXXVR1
connection-user={{ requiredEnv "ORACLE_IXXXXVR1_USER" }}
connection-password={{ requiredEnv "ORACLE_IXXXXVR1_SECRET_KEY" }}

# ---------- Pool de connexions ----------
# Par nœud SEP (coordinateur + workers).
# Total sessions Oracle ≈ max-size * (nb_workers + 1). À valider contre SESSIONS_PER_USER côté Oracle.
oracle.connection-pool.enabled=true
oracle.connection-pool.max-size=15
oracle.connection-pool.min-size=1
oracle.connection-pool.inactive-timeout=10m
oracle.connection-pool.wait-duration=5s

# Garde les connexions actives pour éviter leur fermeture côté Oracle en cas d'inactivité
oracle.keep-alive.enabled=true
oracle.keep-alive.interval=5m

# Limite le nombre de connexions parallèles par scan de table
oracle.parallel.max-splits-per-scan=5
# oracle.parallelism-type reste à NO_PARALLELISM par défaut : pas d'action requise,
# sauf si le parallélisme (PARTITIONS / ORA_HASH / AUTO) est explicitement activé ailleurs.

# Déjà la valeur par défaut du connecteur ; conservé de façon explicite.
oracle.synonyms.enabled=false

# ---------- Cache de métadonnées ----------
# Réduit les appels répétés à Oracle lors de la planification des requêtes.
metadata.cache-ttl=10m
metadata.schemas.cache-ttl=1h
metadata.tables.cache-ttl=10m
metadata.cache-maximum-size=100000
metadata.cache-missing=true

# ---------- Pushdowns ----------
join-pushdown.enabled=true
join-pushdown.strategy=AUTOMATIC
domain-compaction-threshold=512

# ---------- Typage ----------
unsupported-type-handling=CONVERT_TO_VARCHAR
# À activer uniquement si des colonnes NUMBER non bornées sont actuellement masquées :
# oracle.number.default-scale=15
# oracle.number.rounding-mode=HALF_UP

# ---------- Traçabilité (logs Oracle) ----------
query.comment-format=trino_query=$QUERY_ID, user=$USER, source=$SOURCE
```

## Actions à valider avant mise en production

* Confirmer le nombre total de nœuds SEP (coordinateur + workers, y compris capacité max d'autoscaling) pour caler `oracle.connection-pool.max-size` sous la limite `SESSIONS_PER_USER` du compte de service Oracle.
* Si des colonnes `NUMBER` non bornées sont actuellement invisibles dans le catalogue, activer `oracle.number.default-scale` et `oracle.number.rounding-mode`.
* Envisager la mise en place de resource groups pour plafonner la concurrence des requêtes sur ce catalogue, en complément du dimensionnement du pool.
* Vérifier avec `EXPLAIN ANALYZE` sur quelques requêtes représentatives que les pushdowns (jointure, prédicat) se déclenchent comme attendu après application de la config.

## Sources

* [Oracle connector — Starburst Enterprise (documentation officielle)](https://docs.starburst.io/latest/connector/oracle.html)
* [Best Practices: Starburst Oracle Connector (Confluence interne)](https://starburstdata.atlassian.net/wiki/spaces/STARBURST/pages/2766503976)
* [Oracle: Pushdowns vs Query-Pass-Through (Confluence interne)](https://starburstdata.atlassian.net/wiki/spaces/STARBURST/pages/4799397906)
* [Oracle Universal Connection Pool – Calculate expected connection counts and troubleshoot limits (Knowledge Base support)](https://starburstdata.lightning.force.com/lightning/r/KnowledgeArticle/kA0VK00000011Zx0AI/view)
* [SEP-12299 — Queries fail when query.comment-format includes unsupported characters (Jira)](https://starburstdata.atlassian.net/browse/SEP-12299)
