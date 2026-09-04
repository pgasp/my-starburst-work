# Demo Starburst — Projet RADAR CACIB ISAP
2026-07-29 — 10:01–11:28

**Cluster démo :** warpspeed2

---

## Attendees

| Nom | Organisation | Rôle |
|---|---|---|
| Pascal Gasp | Starburst | Solution Engineer (présentateur) |
| Thierry Salmon-Legagneur | Starburst | Account Executive |
| Christophe Jourdan | CACIB Paris | Enterprise Data Architect |
| Gilles Barthe | CAGIP | Product owner / architecte FLH |
| Siva (SIVAPRAKASAM Sivakumar) | CACIB ISAP Singapore | Lead technique ISAP |
| Architectes Singapore (×4) | CACIB ISAP Singapore | Architectes (Speakers 8, 9, 10, 11) |

---

## Action Items

- [ ] **Thierry** — Reprendre contact avec Gilles + équipe CACIB/ISAP début septembre pour planifier le POC dans le prochain PI (PI planning fin septembre / début octobre 2026)
- [ ] **Gilles** — Connecter Jean-Philippe Dallaire (Data Factory CAGIP) au processus de planification POC
- [ ] **Thierry / Pascal** — Proposer une session hands-on / sandbox pour l'équipe CACIB (Christophe + Singapore) avant le démarrage du POV
- [ ] **Gilles** — Identifier les ressources cluster CAGIP disponibles pour le POC CACIB ISAP Starburst
- [ ] **Pascal** — Stabiliser la démo AIDA (problèmes réseau sur warpspeed2 en fin de session)
- [x] **Pascal** — Répondre à Christophe Jourdan sur Spark vs Starburst ETL — ✅ 2026-07-29

---

## Meeting Summary

- Démo live du pattern hot/cold RADAR sur warpspeed2 — reçue très positivement par les architectes de Singapour
- L'équipe ISAP connaît Trino open-source ; présentation courte de la delta Trino → Starburst Enterprise (gouvernance, sécurité, SLA, UI)
- Session de Q&A technique dense (~40 min) : vues matérialisées, concurrence, fault tolerance, small file Iceberg, latence inter-DC
- Gilles Barthe a présenté l'infrastructure CAGIP FLH (40 clusters K8s, MinIO, "Balfour" 1 500 cores / 8 TB RAM / 1 100 TB storage)
- Pascal a montré la couche Data Product + AIDA (démo AIDA partiellement impactée par un problème réseau sur le cluster démo)
- **Conclusion Christophe Jourdan** : présentation très claire et intéressante — propose la séquence hands-on → sandbox → proof of value
- **Conclusion Gilles Barthe** : sprint août-septembre plein ; POC à intégrer dans le prochain PI planning (fin sept / début oct 2026) — contact : Jean-Philippe Dallaire (Data Factory)
- **Conclusion Thierry** : reprise de contact début septembre

---

## Demo Walkthrough

### Phase 1 — Trino vs Starburst Enterprise

Présentation du positionnement : Starburst = distribution enterprise de Trino (même moteur) + gouvernance / sécurité / SLA / UI Galaxy. Message central : l'équipe ISAP connaît déjà 90% de Starburst via Trino.

### Phase 2 — Architecture RADAR hot/cold

- `sqlserver.radar_hot` — données récentes (ASOF ≥ today-2y, SQL Server, ~100k lignes)
- `iceberg.radar_cold` — données archivées (ASOF < today-2y, Iceberg/S3, ~574k lignes)
- `iceberg.radar_demo.v_expositions` — vue UNION ALL unifiée (~674k lignes)

Points démontrés :
- `SHOW TABLES FROM sqlserver.radar_hot` et `iceberg.radar_cold` — exploration cross-source
- `SHOW CREATE VIEW iceberg.radar_demo.v_expositions` — lecture de la définition à voix haute
- Comptage par tier : hot ~100k / cold ~574k
- **EXPLAIN** sur `WHERE annee_asof = 2025` — partition pruning : seul le hot est scanné
- Requête hot-only (annee_asof = 2025) : résultat instantané
- Requête cold-only (annee_asof = 2019) : résultat depuis Iceberg uniquement
- Requête cross-tier 7 ans (2020–2026) + tier dans le résultat
- JOIN cross-tier avec `dim_contreparties` (top 10 contreparties par EAD 2026)

### Phase 3 — Data Product

- Démonstration du Data Marketplace Starburst
- Data Product `cacib-radar-credit-risk` dans le domaine CIB : 3 vues (`credit_exposures`, `counterparty_profiles`, `business_lines`), statut PUBLISHED
- Data Product = regroupement d'objets métier avec description, ownership, documentation et exemples de requêtes
- Intérêt : point d'accès unique pour les consommateurs, masque la complexité backend, permet la gouvernance fine

### Phase 4 — AIDA (Text-to-Data)

- AIDA = couche agentique au-dessus des data products (pas text-to-SQL brut)
- Architecture : question NL → lecture du contexte du data product → génération SQL → exécution Starburst → interprétation + visualisation
- Sécurité : AIDA interroge avec les permissions du user connecté (pas d'escalade de droits)
- BYOM : configuration du modèle LLM (on-prem ou commercial), gestion des droits d'accès par rôle
- MCP servers : AIDA peut se connecter à des outils externes (Gmail démontré — envoi du rapport par email)
- **Note** : démo AIDA partiellement impactée par des problèmes réseau sur le cluster partagé warpspeed2 (~11:17-11:22) ; résultats préalablement cachés montrés

### Phase 5 — Infrastructure CAGIP (Gilles Barthe)

- CAGIP exploite 40 clusters Kubernetes (AFLASH) — MinIO S3-compatible pour le stockage
- Cluster "Balfour" (projet CASA) : 1 500 cores, 8 TB RAM, 1 100 TB storage
- Architecture : start small, scale on demand, compute/storage décorrélés
- DCs CAGIP : Diderot de Lambert + Normandy 2 (+ Denver pour la partie Starburst)
- CACIB ISAP : SQL Server hébergé à "Clichy Markosic"
- **Enjeu latence** : CACIB DC et CAGIP DC différents → latence potentielle pour les requêtes SQL Server → besoin de co-location ou de vues matérialisées comme buffer
- Recommandation Gilles : co-loquer Starburst dans le DC CACIB pour minimiser la latence

---

## Q&A Technique (résumé)

| # | Question | Répondant | Réponse |
|---|---|---|---|
| Q1 | Le hot data est-il exécuté sur le moteur SQL Server ? | Pascal | Oui — Starburst délègue le compute au RDBMS pour le hot ; il pilote lui-même le compute pour Iceberg |
| Q2 | Mécanisme de cache avancé si bottleneck RDBMS ? | Pascal | Vues matérialisées : pré-calculent les agrégations, stockent le résultat en Iceberg, réponse sub-seconde. Pas de limite de taille (uniquement stockage S3) |
| Q3 | Le refresh des vues matérialisées est configurable ? | Pascal | Oui — mais best practice : ne pas mettre d'auto-refresh, orchestrer manuellement via Airflow/Kestra pour garantir la cohérence entre les vues |
| Q4 | Comportement lors d'un refresh concurrent ? | Pascal | Mécanisme de swap : build de la nouvelle version en parallèle, swap atomique, zéro downtime pour les consumers |
| Q5 | Ressources supplémentaires pour les vues matérialisées ? | Pascal | Non — inclus dans Starburst ; recommande un orchestrateur externe (Airflow, Kestra — déjà présent dans FLH) |
| Q6 | Remplacer toutes les views par des materialized views ? | Pascal | Oui, réduit les hits RDBMS au seul moment du refresh — mais challenge l'architecture : objectif long terme = tout sur Iceberg pour découpler compute/storage |
| Q7 | Adapté pour données temps-réel ou seulement stale ? | Pascal | Trade-off assumé : les vues matérialisées sont pour les données avec fraîcheur > refresh interval ; pour le temps réel, architecturer sur Iceberg directement |
| Q8 | Comportement avec centaines de rapports SAP BI concurrents ? | Pascal | Starburst gère des centaines / milliers de requêtes parallèles sur le lake sans impact ; le RDBMS reste le maillon faible — vues matérialisées mitigent, migration Iceberg résout structurellement |
| Q9 | Fault tolerance — Trino n'est pas fault-tolerant par défaut ? | Pascal | Active-passive coordinator HA implémenté dans SEP ; limitation : la requête en cours est perdue si le coordinator failover — best practice côté client : mécanisme de retry |
| Q10 | Small file problem sur Iceberg géré par Starburst ? | Pascal | Oui — connecteur gère la taille minimale de fichier à l'écriture ; table maintenance (compaction / statistics / snapshots) disponible dans l'UI et orchestrable via Airflow |

---

## Éléments de contexte POC

- Siva a confirmé que l'infra SQL Server RADAR est hébergée à Clichy Markosic (DC CACIB)
- CAGIP Starburst est hébergé à "Denver" (DC CAGIP) → latence inter-DC à mesurer dans le POC
- Christophe suggère la séquence : **hands-on/training** → **sandbox** → **proof of value**
- Gilles : sprint août-septembre complet ; le POC doit être intégré au prochain PI planning (fin septembre / début octobre 2026) → durée PI = 4 mois
- Contact CAGIP clé pour la planification POC : **Jean-Philippe Dallaire** (Data Factory)
- Thierry reprend contact début septembre avec Gilles + CACIB pour fixer les dates

---

## Contacts identifiés

| Nom | Organisation | Email / Note |
|---|---|---|
| Siva (SIVAPRAKASAM Sivakumar) | CACIB ISAP Singapore | SIVAPRAKASAM.Sivakumar@cacib.com |
| Jean-Philippe Dallaire | CAGIP Data Factory | Contact CAGIP côté planification POC |
