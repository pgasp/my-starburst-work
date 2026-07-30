# France Travail — Context
_Consolidé : 2026-07-27 — questionnaire Discovery reçu_

## Pipeline
- **Statut** : 🟡 Open Pipeline → [[France Travail.md]]
- **ARR estimé** : ~$50,000 → [[France Travail.md]]
- **Opportunité** : France Travail - Head of Data Platform → [[France Travail.md]]
- **SFDC** : [France Travail - Head of Data Platform](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000QzNaDYAV/view) → [[France Travail.md]]

## Dernière interaction
- 2026-07-27 — Mail Guillaume : questionnaire Discovery Cloudera rempli reçu — demande de planification présentation (pas entre 3 et 14 août)
- 2026-07-22 — [[2026-07-22 - Call Sizing France Travail.md]]

## Open Action Items
- [x] **Guillaume** — Renvoyer questionnaire Discovery Cloudera rempli → reçu 2026-07-27
- [x] **Pascal** — Envoyer questionnaire cartographie Cloudera → envoyé 2026-07-22
- [ ] **Pascal** — Répondre à Guillaume : proposer date présentation sizing (pas 3–14 août) 🔴
- [ ] **Pascal** — Présenter sizing + livrable HTML à Guillaume/Agathe/Benoit
- [ ] **Pascal** — Envoyer slides + note technique SAS connector
- [ ] **Pascal** — Confirmer calendrier budgétaire avec Agathe

## Contacts
- **Guillaume Brisard** — interlocuteur principal, Product Manager ezTech / Architecte / DevOps, DSI/DROSD/Agence Data Service, Nantes
- **Agathe Ravilly** — impliquée côté business/budget
- **Benoit Wilcox** — troisième contact
- **François Réthoré** — DGA Tech, DDIA / DIA Plateforme DATA/IA (a rempli le questionnaire)
- **Yassin Bibi** — DDIA (cc questionnaire)
- **Thierry Salmon-Legagneur** — AE Starburst

## Contexte technique

### Infrastructure Cloudera actuelle
| Paramètre | Valeur |
|---|---|
| Workers prod | 18-20 (C Workers) |
| RAM / worker | 512 Go |
| vCPU / worker | 64 |
| Composants | HDFS, YARN, Hive/HMS, Impala |
| Workloads supplémentaires | Netezza (remplacement en cours), SAS files (potentiel) |

### Architecture cible France Travail
- **Phase 1 (fin 2026)** : MVP open source — S3 + Polaris + OPA + Keycloak + Trino
- **Phase 2 (2027)** : Éditeur commercial — Starburst comme moteur cible
- **Data catalog** : Open Metadata (synchronisé avec Starburst)
- **Approche** : open source d'abord pour monter en maturité, puis commercial avec besoins validés

### Sizing (questionnaire reçu 2026-07-27)
- **Concurrence peak confirmé : 100 requêtes simultanées**
- Requêtes Hive/jour : 10 000–15 000 (Prod) / 5 000–10 000 (Fab)
- Pic Prod : 18h–07h (nuit) | Fab : variable
- Requêtes longues (>5 min) : OUI, fréquentes
- Workload : Hive-dominant — Spark <5% YARN — ~100 jobs batch Spark (IBM TWS + K8S)
- BI client : IBM Cloud Pak for Data (ODBC)
- Sources JDBC : Oracle + Netezza (Sqoop actif)
- Orchestrateur : IBM TWS + K8S
- **Résultat sizing : T-shirt L, 15 workers, 736 vCPUs licensed** — artifact : https://claude.ai/code/artifact/f62df5b6-cb09-475a-8202-509b21ebf705
- **Gap** : section 3 CPU/RAM par service (export Cloudera Manager) non remplie

### Infrastructure Cloudera (questionnaire)
| Cluster | Workers | vCPU/nœud | RAM/nœud | Stockage/nœud |
|---|---|---|---|---|
| Prod (C1) | 24 | 64 | 512 Go | 87 To |
| Fab (C2) | 22 | 64 | 512 Go | 87 To |
Services actifs : HDFS, YARN, Hive, Spark, Ranger, Atlas, Sqoop (Netezza/Oracle) — Impala actif mais peu utilisé (1–2 CU max) — HBase actif peu utilisé
Services inactifs : Kafka, NiFi, Kudu, Oozie

### Points clés
- Polaris choisi comme metastore (vs Starburst Catalog — optionnel, non forcé)
- SAS connector Starburst : intérêt confirmé — lire fichiers SAS directement, chemin de migration sans rupture
- Licence expliquée : Enterprise (WarpSpeed + Stargate inclus) vs Elite (+ AIDA/MCP)
- Budget : timeline incertaine (n'est plus octobre) — Agathe à consulter

## Timeline
- **Fin 2026** : MVP open source (Trino open source)
- **2027** : potentiellement Starburst (si budget validé)
- **Budget** : calendrier incertain, à reconfirmer avec Agathe
