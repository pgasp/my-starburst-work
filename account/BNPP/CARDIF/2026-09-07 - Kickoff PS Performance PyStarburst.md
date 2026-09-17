**Attendees:**
- Christine Carreiro — Cardif Support (BNP Paribas), Team Leader PMO
- GACIAS PASTOR Maria Alejandra — Cardif
- Olivier Besnard — Cardif, Senior Data Architect
- Patrice Campan — Cardif, Product Manager IT
- Pierre Ramel — Cardif, CoE Data Head
- Ravidhu Dissanayake — Starburst
- Thierry Salmon-Legagneur — Starburst, AE Sud (France — Europe)
- ACHOUR Roland — Cardif (usage/Python, présent et actif dans l'échange — non listé dans l'invitation transmise par Pascal)

> ⚠️ **Écart invitation / transcript** : Pascal Gasp était invité mais le transcript indique explicitement son absence ("Pascal il n'est pas dispo" — Ravidhu, 0:17). Roland Achour, non présent dans la liste d'invités transmise, intervient activement tout au long de la session côté Cardif.

**Action Items:**
- **Roland (Cardif)** → **Ravidhu** — Fournir les DDL (`show create table`) et la volumétrie de toutes les tables du traitement testé, pour reproduction en cluster local
- **Roland/Olivier (Cardif)** — Vérifier la version PyStarburst installée (`pip show`) et demander la mise à jour vers la 0.15 via le repo Artifactory interne BNP (sync PyPI)
- [x] **Olivier (Cardif)** — Solliciter Christophe (BCEF) pour obtenir la taille exacte (CPU/RAM) des nœuds coordinateur et workers via le "marketplace" cloud (info non visible dans l'overview Starburst) → **fait, via Abdou (2026-09-08)**, cf. section Sizing & infrastructure
- **Ravidhu (Starburst)** — Reproduire le cluster/la volumétrie côté Starburst pour analyser la lenteur des plans d'exécution (mémoire, CPU, skew des données)
- **Olivier (Cardif)** — Vérifier avec ITG si le download JSON du query plan / query overview peut être réactivé (droits admin partiellement coupés côté Cardif)
- **Ravidhu (Starburst)** — Confirmer l'avancement sur le pattern "fire-and-forget" des requêtes Airflow (évoqué comme "déjà dans le sujet")

**Meeting Summary:**
- Session en 2 temps : (1) présentation par Olivier Besnard de l'architecture data Cardif à Ravidhu (nouveau côté Starburst sur ce compte), (2) atelier technique sur la lenteur des plans d'exécution PyStarburst.
- **Architecture Cardif présentée** : plateforme "Cardiff Trusted Data Fabric" (CTDF), organisation en tribus Data & AI (tribu Platform vs tribu Usage), pattern Raw → Refine → Optimize (équivalent médaillon Bronze/Silver/Gold), stockage COS/S3 + Iceberg, orchestration Airflow (DAG Python appelant des scripts SQL versionnés en Git, exécutés via Starburst en select/insert), gouvernance Collibra (Enterprise Data Management + Data Quality Gateway). Droits gérés au niveau schéma (pas table) — pas encore de BIAC, Ranger toujours en place.
- **Environnements** : dev/int/cal/prod actuellement alignés sur le même sizing (3 workers, 6 processors visibles, ~39 de heap par worker côté cal/prod selon capture partagée). Thierry signale que le standard ITG en prod impose un minimum de 3 workers × 16 vCPU, sans quoi le support Starburst n'est pas garanti.
- **Sujet principal — lenteur des plans d'exécution PyStarburst** : un même traitement (tables de 5 000 à 17M lignes) peut passer de ~50 secondes à 9-10 minutes sans changement de volumétrie. Olivier a testé : extraction de la requête SQL finale générée par PyStarburst et exécution directe → 2min30, contre ~9-10 minutes en passant par la chaîne complète PyStarburst (chaque opération — select, rename, join, ajout de suffixe — génère un plan d'exécution distinct).
- Test intermédiaire : matérialiser chaque grande étape dans une table Iceberg a réduit le temps de 9min30 à 6min49, mais jugé insuffisant et peu "vendable" comme solution définitive.
- **Diagnostic Ravidhu** : le goulot n'est probablement pas la volumétrie des données mais la charge du **coordinateur** (analyse logique, cost-based optimizer, lecture des statistiques/metadata Iceberg) — un coordinateur sous-dimensionné explique la variabilité (jobs identiques tantôt à 50s, tantôt à 9-10min). Recommandation : prioriser le dimensionnement infra (coordinateur) avant l'accompagnement des utilisateurs sur les bonnes pratiques d'écriture — les actuaires travaillent par exploration pas-à-pas (notebook, show intermédiaires), un pattern jugé non modifiable côté usage.
- **Spooling** : amélioration ~25% constatée sur un test ponctuel de transfert de gros volume ; problème distinct signalé côté ETL Mutu Informatica / SAS (zone réseau Cloud IT vs DMZR Starburst) — timeouts sur gros volumes, cause réseau probable (lien avec le sujet ODBC v3 déjà suivi séparément).
- **Demande de Ravidhu à Roland** : transmettre les `show create table` + volumétrie de toutes les tables du traitement pour reproduire le cas en local et déterminer si la cause est mémoire, CPU, ou skew des données.
- **Sujet complémentaire (non résolu)** : retour terrain suggérant un impact performance des vues créées par les Data Products même sans agrégation (simple select) — à creuser, pas confirmé côté Starburst.
- **Backlog identifié par Olivier pour les prochaines sessions** : driver ODBC v3 / TLMutu (suivi en parallèle), plans d'exécution (sujet du jour), création de tables, impact des materialized views, transfert d'authentification Domino ↔ Starburst (SSO/token passthrough — attente BIAC côté PA3i avec Keycloak), UDF SQL (attente BIAC), pattern Airflow "fire and forget" plutôt que d'attendre le résultat de la requête, gestion mémoire/spill-to-disk (limite `max memory per query/user` à 9 Go sur CAL, config ITG), endpoints object storage soumis à throttling (pattern déjà rencontré côté BCEF).

*(Pas d'enregistrement Chorus mentionné dans le transcript fourni)*

---------

# Kickoff PS — Performance PyStarburst & Contexte Architecture Cardif

Lundi 7 septembre 2026

## Contexte Cardif — présentation architecture (Olivier Besnard)

- Organisation Data & AI côté Cardif : tribu **Platform** (construit les capacités/plateformes) et tribu **Usage** (accompagne les utilisateurs métier — majoritairement des actuaires, grands consommateurs de données chez Cardif).
- Plateforme **Cardiff Trusted Data Fabric (CTDF)** : data hub avec fédération/virtualisation (Starburst) au centre.
- Pattern **Raw → Refine → Optimize**, présenté comme équivalent au médaillon Bronze/Silver/Gold :
  - Raw/Bronze : fichiers bruts (CSV/JSON), stockage objet (COS/S3), exposés directement en table via Starburst
  - Refine/Silver : ISO source + détection de delta, ou vues enrichies
  - Optimize/Gold : orienté usage — vues sur le Refine, parfois re-stockage (Postgres pour les besoins de latence constante, ex. lookup par ID)
- Orchestration **Airflow**, DAGs Python générant des requêtes SQL (select from raw → insert into refine → select from refine → insert into optimize), SQL versionné en Git. Pas de dbt.
- Gouvernance **Collibra** : brique Enterprise Data Management (synchronisation dictionnaires/data products) + Data Quality Gateway (contrôle qualité systématique dans la CTDF).
- Droits gérés au niveau **schéma** (pas table) pour limiter la complexité de gestion — pas encore de BIAC, toujours Ranger.
- Sources externes fédérées via catalogues dédiés : Netezza (Maestro), Oracle.
- 4 environnements : dev, int, cal (proche de la prod), prod — actuellement tous alignés sur le même sizing (3 workers). Accès prod limité (Olivier n'a pas accès prod ; passage par l'équipe Data Platform DFS).

## Atelier technique — lenteur des plans d'exécution PyStarburst

- **Cas d'usage** : migration des actuaires depuis des DataFrames Pandas (chargement intégral en mémoire, jusqu'à 4h de traitement, saturation de la plateforme Domino/AI Factory) vers **PyStarburst** (lazy evaluation, calcul poussé côté cluster Starburst).
- **Problème observé (Roland)** : un traitement identique peut mettre 50 secondes ou 9-10 minutes selon l'exécution, sur des tables allant de 5 000 à 17 millions de lignes.
- Décomposition du temps : chaque opération PyStarburst (`select`, `withColumnRenamed`, `join`, ajout de suffixe...) génère son propre plan d'exécution — dans un bloc de code avec join + rename + suffixe, jusqu'à 3 plans d'exécution distincts peuvent se lancer et se cumuler dans le temps observé.
- Test de contrôle : extraction de la requête SQL finale générée par PyStarburst, exécution directe sur Starburst → **2min30**. Le SQL généré n'est pas en cause en tant que tel.
- Test d'optimisation (Roland) : matérialisation de chaque grande étape en table Iceberg intermédiaire → réduction de 9min30 à **6min49**, jugé insuffisant.
- **Hypothèse Ravidhu** : le temps perdu correspond à la phase d'analyse/planification côté **coordinateur** (lecture des statistiques et metadata Iceberg, cost-based optimizer) — indépendante du volume réel de données manipulées. Un coordinateur sous-dimensionné, sollicité en concurrence par plusieurs utilisateurs, expliquerait la variabilité observée. Recommandation : ne pas se précipiter sur du dimensionnement worker/CPU, mais investiguer/renforcer le coordinateur.
- Ravidhu précise que le pattern usage PyStarburst chez Cardif (nombreuses transformations séquentielles issues d'une logique exploratoire notebook) est atypique par rapport aux clients PyStarburst habituels (généralement 2-3 transformations).
- Les statistiques Iceberg sont bien écrites par Starburst lors des écritures/updates (pas de sujet de stats manquantes signalé).
- Rapprochement avec un cas similaire déjà traité par Ravidhu chez un autre client (data skew, sizing des nœuds) — pattern potentiellement transposable.

## Sizing & infrastructure

- Sizing actuel : 3 workers, 6 processors visibles côté overview (CPU applicatif Starburst, pas nécessairement la taille machine réelle).
- Ravidhu demande la taille réelle des nœuds (CPU/RAM machine, pas seulement ce qui est visible dans l'overview) — Christophe (BCEF) a accès à un "marketplace" cloud pour ce type d'info.
- Thierry rappelle le standard ITG : prod = minimum 3 workers × 16 vCPU, sinon pas de support Starburst garanti ; dev/int/cal actuellement alignés sur le même sizing que la prod (jugé non idéal par Thierry).
- Souhait Cardif : prévoir de la marge sur le sizing en anticipation de la montée en charge (nouveaux pays/usages à venir), sans réflexe "on teste et on voit si ça passe".

### Sizing réel des nœuds — retour Abdou (2026-09-08)

> Info non trouvée sur la MarketPlace cloud — fournie directement par Abdou.

| Env | Coordinator CPU | Coordinator RAM | Worker CPU | Worker RAM | Instance profile |
|---|---|---|---|---|---|
| DEV | 6 | 50 Go | 6 | 50 Go | mx2.8x64 |
| INT | 6 | 50 Go | 6 | 50 Go | mx2.8x64 |
| QUAL | 6 | 50 Go | 6 | 50 Go | mx2.8x64 |
| PROD | 12 | 50 Go | 12 | 50 Go | bx2.16x64 |

- ⚠️ **Écart vs standard ITG rappelé par Thierry** (minimum 3 workers × 16 vCPU en prod pour bénéficier du support Starburst) : le worker PROD Cardif est configuré à **12 vCPU**, en dessous de ce seuil.
- RAM coordinateur identique (50 Go) sur tous les environnements, y compris PROD malgré le doublement du CPU — la RAM du coordinateur n'a pas été augmentée avec le passage à 12 vCPU en PROD, à challenger vu l'hypothèse de Ravidhu sur le goulot côté coordinateur (CBO / lecture stats-metadata Iceberg).
- Les instances `mx2` (dev/int/qual) sont memory-optimized, les `bx2` (prod) balanced — le nombre de vCPU alloué à Starburst (6 ou 12) est inférieur à la capacité totale de la VM (8 vCPU pour mx2.8x64, 16 vCPU pour bx2.16x64), laissant de la marge non attribuée au cluster.
- Nombre de workers non précisé dans ce retour (à confirmer — le transcript du 07/09 évoquait 3 workers visibles côté overview).

## Spooling / ODBC / réseau

- Amélioration observée d'environ 25% sur le spooling depuis Domino sur un test ponctuel de gros volume.
- Problème distinct et non résolu côté ETL Mutu Informatica / SAS : timeouts sur gros volumes, hypothèse réseau (SAS et TLMutu situés en zone Cloud IT historique, Starburst en DMZR) — sujet suivi séparément (driver ODBC v3), non retesté avec TLMutu par manque de disponibilité.
- Rapprochement avec un pattern déjà rencontré côté BCEF : endpoints object storage soumis à throttling selon qu'ils sont mutualisés ou dédiés.

## Backlog Cardif — sujets à traiter dans les prochaines sessions

- Driver ODBC v3 / TLMutu (suivi séparé)
- Plans d'exécution PyStarburst (sujet du jour, priorité)
- Création de tables / impact des vues et materialized views sur les performances (retour terrain à creuser — vue simple sans agrégation questionnée)
- Transfert d'authentification Domino ↔ Starburst (SSO/token passthrough) — attente de l'avancement BIAC côté PA3i (Keycloak)
- UDF en SQL — attente de l'avancement BIAC
- Pattern Airflow "fire and forget" plutôt que d'attendre le résultat de la requête (Ravidhu indique être déjà sur le sujet)
- Gestion mémoire / spill-to-disk : limite `max memory per query/user` configurée à 9 Go sur CAL (config ITG) — question posée sur l'intérêt du spill-to-disk vs fault-tolerant execution (jugé non pertinent pour ce cas d'usage interactif)
- Endpoints object storage soumis à throttling (pattern déjà rencontré côté BCEF)
