# Geodis — Context
_Consolidé : 2026-07-09 — 7 fichiers traités_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[Geodis.md]]
- **ARR** : $179,155 → [[Geodis.md]]
- **Fin contrat** : 12 mars 2028 → [[Geodis.md]]
- **SFDC** : [Geodis Renewal FY26 Q1](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000006DXXWYA4/view) → [[Geodis.md]]

## Dernière interaction
- 2026-07-08 — [[2026-07-08 - Internal Call Galaxy Privacera Integration.md]]
- "Call interne Pascal/Christophe/David PM. Motion Galaxy bloquée par Privacera (pas d'intégration native). Voie retenue : API-based policy sync (Privacera = system of record → BIAC APIs). Région Azure exacte Geodis à confirmer en priorité."

## Open Action Items

### ClickHouse Connector — Feature Requests (2026-07-27)
- [ ] **Pascal** — Suivre roadmap [PI-1912](https://starburstdata.atlassian.net/browse/PI-1912) : ClickHouse ReplacingMergeTree + FINAL modifier — communiquer timeline à Hicham Guelai
- [ ] **Pascal** — Informer Hicham que les 2 FRs sont loggées (Case #23382 → PI-1912) + partager workarounds en attendant

### Galaxy / Privacera — NOUVEAU 🔴
- [x] **Pascal** — Régions Azure Geodis confirmées : West Europe + East US 2 → [[2026-07-09 - Call Hicham Guelai - Azure Regions et BIAC API Strategy.md]]
- [x] **Pascal** — Hicham Guelai briefé sur stratégie BIAC API — réaction très positive → [[2026-07-09 - Call Hicham Guelai - Azure Regions et BIAC API Strategy.md]]
- [ ] **Pascal** — Vérifier disponibilité Galaxy sur East US 2 (Azure) → [[2026-07-09 - Call Hicham Guelai - Azure Regions et BIAC API Strategy.md]]
- [ ] **Pascal** — Continuer motion Galaxy avec Geodis — signal positif d'Hicham Guelai → [[2026-07-08 - Internal Call Galaxy Privacera Integration.md]]
- [ ] **Pascal** — Slack David sur l'idée marketplace / multi-cluster policy push design → [[2026-07-08 - Internal Call Galaxy Privacera Integration.md]]
- [ ] **Christophe** — Structurer le business case Galaxy (expansion internationale + migration workloads) → [[2026-07-08 - Internal Call Galaxy Privacera Integration.md]]

### Licence / Infrastructure
- [ ] **Pascal** — Générer nouvelle licence Geodis avec features portal correctement activées 🔴 → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- [ ] **Pascal** — Re-ouvrir ticket Keda Scaler (coordinator-as-worker bug) avec Hicham 🔴 → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- [ ] **Pascal** — Poster note interne sur Case #22318 dans SFDC (ENG-3816 In Review) + informer Hicham du timeline 🔴 → [[2026-05-12 - Research Brief.md]]
- [ ] **Hicham** — Récap complet tous clusters (nodes, vCPU, scaling on/off, config K8s) + projection vs contrat → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- [ ] **Christophe** — Mettre Hicham en contact avec Covea pour REX migration Impala → Starburst → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]

### Pipeline long terme
- [ ] **Christophe** — Identifier et recontacter WW VP Architecture post-AI Day 🟡 → [[2026-05-12 - Research Brief.md]]
- [ ] **Pascal + Christophe** — Qualifier opportunité AIDA sur les 60 Data Products 🟡 → [[2026-05-12 - Research Brief.md]]

## Contexte technique
- Déploiement on-prem avec Cloudera Ranger pour la sécurité → [[Geodis.md]]
- **60 Data Products** en production — fort candidat pour expansion AIDA → [[Geodis.md]]
- Modèle facturation : VCPU-EAR = vCPUs actifs × temps — coordinator inclus — trigger = cluster démarré (pas les requêtes) → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- PRD01 (Europe) : ~3 360 vCPU-h/jour, stable, 4 nœuds + coordinator dédié, 40-50% CPU → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- PRD02 (US/AMS) : ~2 890 vCPU-h/jour. Anomalie répétitive doublement conso → Blue-Green Deployment probable → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- 2 clusters US : PRD02 + PROD02DE (data engineering) — onboarding en cours → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- Hors prod : ~5% utilisation CPU — bug Keda + plateforme 24/7 (équipes Inde, US, Europe) → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- Bug Keda : coordinator-as-worker → Keda ne détecte pas worker → yo-yo scaling — escaladé il y a ~2 ans, pushback engineering → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- Migration Palantir → Starburst (Transoflex, Allemagne, logistique/pharma) — en cours — forte expansion vCPU à prévoir → [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
- Licence ECON — cible contractuelle An 2 : 3 711 840 h → ~309 320 h/mois → [[2026-06-18 - Analyse Consommation vCPU-h Nov 2025 - Jun 2026.md]]
- prd02 arrivé en mai : ~2 890 h/jour — projection juin ~364 000h (vs 309 320 contracté) → [[2026-06-18 - Analyse Consommation vCPU-h Nov 2025 - Jun 2026.md]]

## Motion Galaxy
- Objectif Geodis : migrer vers Galaxy (SaaS, réduction charge opérationnelle) → [[2026-07-08 - Internal Call Galaxy Privacera Integration.md]]
- Architecture cible : Databricks (processing) + Iceberg + Starburst (couche BI/consommation), multi-régions (EU, US, APAC)
- **Bloquant : Privacera** — standardisé cross-outils après évaluation Ranger/Immuta — pas d'intégration native Galaxy aujourd'hui
- Voie retenue : API-based policy sync (Privacera system of record → BIAC APIs) — exploratoire, comparable travail Immuta
- Risque Databricks : Privacera a un connecteur GA certifié Databricks/Unity Catalog — argument consolidation si gap non fermé
- Galaxy Azure EU footprint : West Europe (NL) + Frankfurt
- **Régions Azure Geodis confirmées (Hicham Guelai, 2026-07-09) : West Europe + East US 2** → [[2026-07-09 - Call Hicham Guelai - Azure Regions et BIAC API Strategy.md]]
- West Europe = disponible sur Galaxy ✅ — East US 2 = à vérifier footprint Galaxy Azure US
- PM : pas d'engagement native Privacera ; business case requis (ACV + pipeline + signal marché répété)
- Timeline AE : conclure dans l'année fiscale → [[2026-07-08 - Internal Call Galaxy Privacera Integration.md]]

## Fichiers récents (30j)
[[2026-07-08 - Internal Call Galaxy Privacera Integration.md]], [[2026-07-09 - PM Note - Privacera Galaxy Integration.md]], [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
