# Crédit Agricole — Context
_Consolidé : 2026-09-28 — 8 fichiers traités ; mis à jour le 2026-10-22 (mail Gilles « Point licences » du 21/10)_

## Résumé Exécutif
Crédit Agricole est un compte actif multi-entités (CAGIP, CACIB/Radar, CACIB/ICA, CAE, EDFG/CASA, CA Assurance). CAGIP négocie un ramp de licences vCPU (200 avant le 31/10/2026, puis 800→1000→1200 sur 3 ans) et prépare un événement Starburst le 18 novembre. Le POC RADAR CACIB est cadré pour Q4 2026 mais dépend de prérequis non confirmés (flux cross-DC, sandbox). Inventaire CAGIP au 21/10 : 200 vCPU consommés sur 11 clusters (base licenciée de 300 vCPU à confirmer). CA Egypt reste bloqué : en phase de RFP, retour attendu de CASA, pas de champion actif, ROI en attente de recalcul après révision du sizing (448→352 vCPU Y1). _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[Credit Agricole.md]]
- **ARR** : $147,168 → [[Credit Agricole.md]]
- **Fin contrat** : 30 nov. 2028 → [[Credit Agricole.md]]
- **SFDC** : [CAGIP / Lakehouse](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000006ZglhYAC/view) → [[Credit Agricole.md]]
- **Pipeline** : $185k EDFG + $23,998 PS. Amendement Agentic tier en cours ; +200 vCPUs avant 31/10/2026 ; ramp 800→1000→1200 vCPUs sur 3 ans → [[Credit Agricole.md]], [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]
- **Consommation au 21/10/2026** : **200 vCPU** sur 11 clusters CAGIP (ptfdata 64, ptfdata-hp 32, datafactory-poc 24, b4-dev 16, maestro-dev 16, 6 clusters à 8) ; Thierry parle de « 300 vCPUs » licenciés → ~67 % d'utilisation, base à confirmer → [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]]

## Dernière interaction
- 2026-10-20 — [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]] (CAGIP) — Tarek demande un point sur la case 24169 : gestion déléguée des catalogues dynamiques sans `sysadmin`, avec secrets Vault cloisonnés par rôle
- 2026-10-21 — [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]] (CAGIP) — inventaire vCPU envoyé par Gilles ; CA Egypt en RFP, retour attendu de CASA
- 2026-09-21 — [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]] (CAGIP)
- "Gilles — Envoyer une première invitation "save the date" (sans agenda détaillé) avant le 30 septembre 2026"

## Open Action Items
- [ ] **Pascal** — Proposer un point à Tarek (case 24169) avec Gilles, Mohamed, Sabri, Frédéric et Thierry → [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]]
- [ ] **Pascal** — Remonter la case 24169 au PM (PRD « Dynamic Catalogs GA ») : statut / date ; manques = secrets par rôle, garde-fous → [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]]
- [ ] **Gilles** — Envoyer save-the-date événement CAGIP avant le 30/09/2026 → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- [ ] **Gilles** — Transmettre teasing/abstract à Antoine Rousseau (CPO CAGIP, sponsor) → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- [ ] **Pascal** — Retravailler l'abstract (mettre "données fédérées" avant IA) → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- [ ] **Thierry** — Sécuriser commande +200 vCPUs avant le 31 octobre 2026 → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]] — inventaire reçu le 21/10 (200 vCPU consommés) → [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]]
- [ ] **À clarifier** — Base licenciée actuelle CAGIP (300 vCPU ?) et répartition de l'inventaire par entité (seul cacib-mutu-hp est rattaché à CACIB) → [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]]
- [ ] **Gilles** — Finaliser collecte besoins vCPU par projet/entité (CAGIP, CATS, LCL, Assurance, BPCR) — fin septembre 2026 ; l'inventaire du 21/10 ne couvre que l'existant, pas les besoins à venir → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]
- [ ] Identifier un sponsor/champion interne CAE motivé (aucun signal actuel) → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- [ ] Confirmer le volume scanné par requête chez CAE (sizing driver non validé) → [[CAE/2026-09-03 - Cluster Sizing Recommendation (Revised).md]]
- [ ] **Mohamed Hassan (CAE)** — Partager calendrier révisé du projet une fois le sizing corrigé → [[CAE/2026-08-31 - CA Egypt - Revue Sizing Starburst.md]]
- [ ] **Thierry / Pascal** — Envoyer estimation sizing + fourchette prix à Anthony/Refaat (CACIB ICA/LMAI) → [[CACIB/ICA/2026-08-07 - Discovery CACIB Internal Audit LMAI.md]]
- [ ] Obtenir confirmation écrite de Gilles Barthe sur l'usage du sandbox CAGIP pour le PoV RADAR → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- _(+ 5 items non affichés — voir _context.md précédent / fichiers sources : CACIB ISAP hands-on, checklist pré-déploiement CAE, amendement CAGIP, flux cross-DC RADAR, LDAP/Kerberos RADAR)_

## Points de blocage
- CAGIP : création de catalogues dynamiques réservée à `sysadmin` dans SEP 480 → pas de self-service pour les projets de la plateforme mutualisée ; feature request case 24169 → [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]]
- CAE en **phase de RFP** (21/10) : CAGIP a fait une première revue, retour attendu de CASA ; manque les hypothèses métiers pour dimensionner — Gilles ne peut pas en dire plus → [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]]
- Tamer Hanna (CTO CAE) bloque tant que le calcul de ROI n'est pas refait sur un sizing stabilisé → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- Economic Buyer non confirmé côté CAE — aucun nom individuel avec autorité budgétaire identifié → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- Aucun champion actif côté CAE — contact technique en posture de contestation, pas de sponsorship établi → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- Cross-DC latency is a known risk — opening of data flow CliMar (CACIB DC) ↔ DiDal/Denver (CAGIP DC) non confirmé → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- ICA (Audit Interne CACIB) a été refusé sur FLH — étudie une option autonome Starburst "dans leur coin" → [[CACIB/ICA/2026-08-07 - Discovery CACIB Internal Audit LMAI.md]]

## Milestones
- +200 vCPUs à commander avant le 31 octobre 2026 (CAGIP) → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]
- Vue consolidée besoins vCPU par entité — fin septembre 2026 (CAGIP) → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]
- Ramp incrémental contrat 3 ans : 800 → 1000 → 1200 vCPUs (CAGIP) → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]
- Événement Starburst CAGIP : 18 novembre 2026, Paris ("Le Berry") → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- POC RADAR CACIB : Q4 2026, start indicatif 2026-10-05, durée 5 semaines, fin 2026-11-09 → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- Deadline projet CAE : clôture exigée au 1er janvier 2028 (engagement CEO groupe) → [[Credit Agricole.md]]

## Stack Technique
- Starburst embarqué dans FLH — partage ressources Kubernetes avec Spark et MinIO → [[Credit Agricole.md]]
- Cible Stargate : 3 points de présence (AWS + GCP + OnPrem) — fédération cross-cluster → [[Credit Agricole.md]]
- CAGIP t-shirt sizing minimal projet par projet : 64 vCPU (coordinateur + 3 workers de 16) → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]
- CATS : projet ML sur données Prometheus, besoin ~200 To stockage objet → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]
- CACIB RADAR : plateforme risque crédit, SQL Server monolithe ~44 To (+2-3%/mois), cible ~30 To fin 2028 → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- CACIB RADAR : architecture hot (SQL Server, ASOF ≥ auj.-2ans) / cold (Iceberg sur MinIO CAGIP FLH) via vue unifiée ASOF → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- CACIB RADAR : sizing POC — coordinator 12 vCPU/64Go + 3 workers 12 vCPU/64Go, SEP 480-e.1 → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- CACIB ICA/LMAI : 5 sources SQL Server/Oracle, ~500 Go structuré + 1 To pièces jointes, 40 snapshots/5 ans → [[CACIB/ICA/2026-08-07 - Discovery CACIB Internal Audit LMAI.md]]
- CACIB ICA/LMAI : architecture médaillon ETL (Astro/Airflow) → S3+Iceberg → Starburst → Power BI ; sizing prod 1 coordinator + 3 workers → [[CACIB/ICA/2026-08-07 - Discovery CACIB Internal Audit LMAI.md]]
- CAE : sizing révisé 352 vCPU Y1 (vs 448 en juin, -21.4%) — PROD 192 vCPU flat, UAT 96, DR Cold 32 steady-state → [[CAE/2026-09-03 - Cluster Sizing Recommendation (Revised).md]]
- CAE : contrainte réglementaire CBE/PDPL (Égypte) — data residency on-prem, air-gapped, Red Hat OpenShift → [[CAE/2026-09-03 - Cluster Sizing Recommendation (Revised).md]]
- CAE : stack mandatory imposée par Kajib (Starburst/MinIO/Iceberg/Spark), architecture médaillon, OpenShift, Kafka → [[Credit Agricole.md]]
- CAE : concurrents Denodo+Informatica (Boussma) et Cloudera éliminés au stade RFP → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- CAE : partenaire favori InfaTech ($520/vCPU) vs IDC ($560/vCPU) — IDC sans actualité depuis juillet 2026 → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- CAGIP : POV AIDA v4.8.0 sandbox — Data Products Basel IV déployés → [[CAGIP/POV/2026-05-21 - POV AIDA CAGIP - Note d'avancement.md]]

## Matrice RACI locale
- Champion / PO Flexible Lakehouse (CAGIP) : Gilles Barthe → [[Credit Agricole.md]]
- Data Architect opérationnel (CAGIP) : Mohamed Biyan → [[Credit Agricole.md]]
- Enterprise Data Architect (CACIB Radar) : Christophe Jourdan → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- Tech Lead RADAR ISAP Singapore : Sivakumar Sivaprakasam → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- Audit Interne CACIB (projet LMAI) : Anthony Saade, Refaat Bouricha → [[CACIB/ICA/2026-08-07 - Discovery CACIB Internal Audit LMAI.md]]
- CTO CA Egypt : Tamer Hanna → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- Chef de projet CA Egypt : Mohamed Hassan → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- Data Marketplace (EDFG/CASA) : Arnaud de Valois → [[Credit Agricole.md]]
- Responsable Programme ESG IT (CACIB) : François Painlong → [[Credit Agricole.md]]
- AE Starburst (compte groupe) : Thierry Salmon-Legagneur / SA Starburst : Pascal Gasp → [[Credit Agricole.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
[[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]], [[CAGIP/2026-09-17 - Préparation Demi-Journée Événement Starburst CAGIP.md]], [[CAGIP/2026-09-10 - Point Projets CAGIP.md]], [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]], [[CAE/2026-09-03 - Cluster Sizing Recommendation (Revised).md]], [[CAE/2026-08-31 - CA Egypt - Revue Sizing Starburst.md]], [[CAE/2026-08-31 - Questionnaire Sizing Starburst - CA Egypt.md]], [[CACIB/ICA/2026-08-07 - Discovery CACIB Internal Audit LMAI.md]]
