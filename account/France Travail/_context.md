# France Travail — Context
_Consolidé : 2026-09-28 — 4 fichiers traités_

## Résumé Exécutif
France Travail est en pipeline ouvert (~$50,000 ARR estimé), sans abonnement actif. Le sizing Starburst est livré (T-shirt L, 15 workers, 736 vCPUs licensed) et la roadmap client vise un MVP open source fin 2026 puis potentiellement Starburst en 2027. Une action Pascal (proposer une date de présentation sizing) était en retard au dernier point. _(synthèse générée — à vérifier)_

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
- [ ] **Pascal** — Répondre à Guillaume : proposer date présentation sizing (pas 3–14 août) 🔴 → [[France Travail.md]]
- [ ] **Pascal** — Présenter sizing + livrable HTML à Guillaume/Agathe/Benoit → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- [ ] **Pascal** — Envoyer slides + note technique SAS connector → [[2026-07-22 - Call Sizing France Travail.md]]
- [ ] **Pascal** — Confirmer calendrier budgétaire avec Agathe → [[2026-07-22 - Call Sizing France Travail.md]]

## Points de blocage
- Pas de blocage externe — action Pascal overdue → [[France Travail.md]]
- PRA DNUM à confirmer avec la DSI — obligation réglementaire possible (opérateur de service public) pourrait imposer Active/Passive Warm (+192 vCPUs steady-state) → [[2026-07-22 - Cluster Sizing Recommendation.md]]

## Milestones
- Fin 2026 : MVP open source (Trino open source) → [[2026-07-22 - Call Sizing France Travail.md]]
- 2027 : potentiellement Starburst (si budget validé) → [[2026-07-22 - Call Sizing France Travail.md]]
- Prochain rendez-vous estimé : octobre 2026 (à confirmer) → [[2026-07-22 - Call Sizing France Travail.md]]
- Budget : calendrier incertain (n'est plus octobre), à reconfirmer avec Agathe → [[2026-07-22 - Call Sizing France Travail.md]]

## Stack Technique
- Infrastructure Cloudera actuelle : 18-20 workers prod (C Workers), 512 Go RAM / 64 vCPU par nœud, HDFS/YARN/Hive-HMS/Impala → [[2026-07-22 - Call Sizing France Travail.md]]
- Architecture cible Phase 1 (fin 2026) : S3 + Polaris + OPA + Keycloak + Trino (MVP open source) → [[2026-07-22 - Call Sizing France Travail.md]]
- Architecture cible Phase 2 (2027) : éditeur commercial, Starburst comme moteur cible → [[2026-07-22 - Call Sizing France Travail.md]]
- Data catalog : Open Metadata, synchronisé avec Starburst → [[2026-07-22 - Call Sizing France Travail.md]]
- Metadata catalog : Polaris (catalogue Iceberg, remplace HMS) → [[2026-07-22 - Call Sizing France Travail.md]]
- Sizing retenu : T-shirt L, 15 workers, 480 vCPUs prod, 736 vCPUs licensed (steady-state, toutes envs) → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- Nœuds : 32 vCPU / 128 Go (RAM override depuis 64 Go dérivé — présence ETL, risque spill-to-disk) → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- Option recommandée : 2 clusters séparés (ETL nuit 11 workers sans autoscaling / BI journée 10 workers avec Warp Speed) → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- DR retenu : Active/Passive Cold (+32 vCPUs) — sous réserve de confirmation PRA DNUM → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- Licences : Enterprise (WarpSpeed + Stargate inclus) vs Elite (+ AIDA/MCP/AI SQL) → [[2026-07-22 - Call Sizing France Travail.md]]
- SAS connector : intérêt confirmé (lecture directe fichiers SAS, migration sans rupture) → [[2026-07-22 - Call Sizing France Travail.md]]
- Netezza en cours de remplacement → workloads additionnels à intégrer au sizing (+10–20% concurrence ETL) → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- Sources JDBC : Oracle + PostgreSQL (pushdown critique) ; object storage S3/HDFS/MinIO (FlashBlade STS on-prem) → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- Sécurité : OIDC/SSO/JWT, fédération Kerberos avec Cloudera (transition), OPA pour habilitations/RGPD → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- Comparaison Cloudera : 18-20 workers/64 vCPU (1152-1280 vCPUs) vs Starburst 15 workers/32 vCPU (480 vCPUs) — réduction ~2.5× → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- Artifact sizing HTML publié : https://claude.ai/code/artifact/f62df5b6-cb09-475a-8202-509b21ebf705 → [[2026-07-22 - Cluster Sizing Recommendation.md]]
- Gap : section 3 CPU/RAM par service (export Cloudera Manager) non remplie → [[France Travail.md]]

## Matrice RACI locale
- Interlocuteur principal / Product Manager ezTech, Architecte, DevOps (DSI/DROSD/Agence Data Service, Nantes) : Guillaume Brisard → [[France Travail.md]]
- Business/budget : Agathe Ravilly → [[France Travail.md]]
- Troisième contact : Benoit Wilcox → [[France Travail.md]]
- DGA Tech, DDIA / DIA Plateforme DATA/IA : François Réthoré → [[France Travail.md]]
- DDIA (cc questionnaire) : Yassin Bibi → [[France Travail.md]]
- AE Starburst : Thierry Salmon-Legagneur → [[France Travail.md]]
- SA Starburst : Pascal Gasp → [[France Travail.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (fichiers > 30j)
