# Crédit Agricole — Context
_Consolidé : 2026-11-03 — 6 fichiers traités_

## Résumé Exécutif
Crédit Agricole est un compte SEP actif (ARR $147,168, fin de contrat nov. 2028) avec un amendement vers le tier Agentic et une commande de vCPU supplémentaires CAGIP dont l'échéance était le 31/10/2026 ; l'inventaire du 21/10 montre 200 vCPU consommés sur 11 clusters, la base licenciée restant à confirmer. Côté CAGIP, la case 24169 (catalogues dynamiques sans `sysadmin`, secrets Vault par rôle) attend un point avec Tarek, et l'événement Starburst du 18 novembre se prépare. CA Egypt reste bloqué (RFP en cours, retour CASA attendu, pas de champion), et le PoV RADAR CACIB dépend de prérequis non confirmés (flux cross-DC). _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[Credit Agricole.md]]
- **ARR** : $147,168 → [[Credit Agricole.md]]
- **Fin contrat** : 30 nov. 2028 → [[Credit Agricole.md]]
- **SFDC** : [CAGIP / Lakehouse](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000006ZglhYAC/view) → [[Credit Agricole.md]]
- **Pipeline** : $185k EDFG + $23,998 PS. AE : Thierry Salmon-Legagneur. — **Amendement en cours** (mai 2026) — migration vers tier Agentic (procurement). → [[Credit Agricole.md]]
- **Consommation** : **200 vCPU consommés sur 11 clusters**, soit ~67 % si la base licenciée est de 300 vCPU (à confirmer). → [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]]

## Dernière interaction
- 2026-10-21 — [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]]
- "Thierry — exploiter l'inventaire pour la commande de vCPU supplémentaires (échéance 31/10/2026)"

## Open Action Items
- [ ] Thierry — exploiter l'inventaire pour la commande de vCPU supplémentaires (échéance 31/10/2026) → [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]]
- [ ] _À clarifier : le total licencié de référence (Thierry parle de « 300 vCPUs » dans sa relance ; le vault mentionnait jusqu'ici « +200 vCPUs avant le 31/10 »)_ → [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]]
- [ ] Pascal — Proposer des créneaux à Tarek pour le point (inviter Gilles, Mohamed, Sabri, Frédéric, Thierry) → [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]]
- [ ] Pascal — Relier la case 24169 à la PRD « Dynamic Catalogs GA » et demander au PM statut / date / version cible ; remonter les manques (secrets par rôle, garde-fous) → [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]]
- [ ] Gilles — Envoyer une première invitation "save the date" (sans agenda détaillé) avant le 30 septembre 2026 → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- [ ] Gilles — Transmettre le teasing/abstract à Antoine Rousseau (CPO CAGIP, sponsor — pas encore en copie) et récupérer son avis + celui de Julien → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- [ ] Pascal — Retravailler l'abstract : faire apparaître la notion de "données fédérées" dans la version courte, et réordonner la version longue pour mettre l'atelier "données fédérées" avant l'atelier IA — puis renvoyer à Gilles → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- [ ] Gilles — Tester en amont les accès réseau/Internet dans les deux salles (nouveaux locaux partagés, jamais éprouvés pour ce type d'usage) + tester le système interne "Cpm" → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- [ ] Gilles — Sonder informellement des contacts clients potentiels pour une éventuelle table ronde (minimum 2 clients distincts nécessaires) : CDH, CACIB, CRTS (projet iStudio) → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- [ ] Gilles — Planifier un point de coordination cette semaine avec Sylvie (communication) et Nathalie (logistique) — Thierry demande à y être inclus ; créneau évoqué : mercredi 10h-11h → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
_(+ 37 items non affichés — CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP: 4, CAGIP/2026-09-17 - Préparation Demi-Journée Événement Starburst CAGIP: 13, CAGIP/2026-09-10 - Point Projets CAGIP: 7, CAE/2026-09-08 - MEDDPICC CA Egypt: 1, CAE/2026-09-03 - Cluster Sizing Recommendation (Revised): 7, CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR: 3, CAE/2026-08-31 - CA Egypt - Revue Sizing Starburst: 1, CACIB/ICA/2026-08-07 - Discovery CACIB Internal Audit LMAI: 1)_

## Points de blocage
- Seul `sysadmin` peut exécuter `CREATE` / `ALTER` / `DROP CATALOG`. CAGIP ne veut pas diffuser `sysadmin` (tous les droits sur tout le cluster). → [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]]
- **Phase de RFP en cours** : Gilles ne peut pas en dire plus. (CA Egypt — retour attendu de **CASA** ; il manque **les hypothèses des métiers**) → [[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]]
- Côté prestataire événementiel — Fournir un devis accueil café + pot ; proposition de landing page d'inscription brandée CAGIP — en attente de décision de Gilles sur le canal de diffusion → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- Tamer Hanna (CTO CAE) bloque tant que le calcul de ROI n'est pas refait sur un sizing stabilisé → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- Economic Buyer non confirmé côté CAE — aucun nom individuel avec autorité budgétaire identifié → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- Aucun champion actif côté CAE — contact technique en posture de contestation, pas de sponsorship établi → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- Cross-DC latency is a known risk — opening of data flow CliMar (CACIB DC) ↔ DiDal/Denver (CAGIP DC) non confirmé → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- ICA a été refusé sur FLH → ils étudient une option autonome Starburst "dans leur coin" → [[CACIB/ICA/2026-08-07 - Discovery CACIB Internal Audit LMAI.md]]

## Milestones
- Accord de principe : commander **200 vCPUs supplémentaires avant le 31 octobre 2026**, pour couvrir le besoin fin d'année → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]
- Ramp sur 3 ans : **800 → 1000 → 1200 vCPUs** → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]
- Le 18 novembre reste la date retenue, salle réservée dès midi jusqu'à ~18h-19h, accueil café à partir de 13h, démarrage de l'événement ~14h, fin ~17h30 suivie d'un pot → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- Gilles sollicite un accompagnement côté Starburst (PS) pour aider certains projets à basculer vers Starburst […] — échéance évoquée : 2027. → [[CAGIP/2026-09-10 - Point Projets CAGIP.md]]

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
- CAGIP : POV AIDA v4.8.0 sandbox — Data Products Basel IV déployés → [[archive/CAGIP/POV/2026-05-21 - POV AIDA CAGIP - Note d'avancement.md]]
- SEP 480 sur Kubernetes, BIAC, `catalog.management=dynamic`, HashiCorp Vault comme gestionnaire de secrets. → [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]]
- Plateforme mutualisée : chaque projet a un rôle d'administration délégué `admin_<projet>`. → [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]]

## Matrice RACI locale
- Champion / PO Flexible Lakehouse (CAGIP) : Gilles Barthe → [[Credit Agricole.md]]
- Data Architect opérationnel (CAGIP) : Mohamed Biyan → [[Credit Agricole.md]]
- Demandeur case 24169, renfort FLH (CAGIP, prestataire) : Tarek Damak → [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]]
- CPO CAGIP, sponsor de l'événement : Antoine Rousseau → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
- Enterprise Data Architect (CACIB Radar) : Christophe Jourdan → [[CACIB/Radar/2026-09-02 - POC Architecture Document CACIB RADAR.md]]
- Audit Interne CACIB (projet LMAI) : Anthony Saade, Refaat Bouricha → [[CACIB/ICA/2026-08-07 - Discovery CACIB Internal Audit LMAI.md]]
- CTO / Chef de projet CA Egypt : Tamer Hanna / Mohamed Hassan → [[CAE/2026-09-08 - MEDDPICC CA Egypt.md]]
- Data Marketplace (EDFG/CASA) : Arnaud de Valois ; Programme ESG IT (CACIB) : François Painlong → [[Credit Agricole.md]]
- Global Account Manager Groupe CA : Thierry Salmon-Legagneur ; Sr Solution Architect : Pascal Gasp → [[CAGIP/2026-09-21 - Point Synchro Organisation Evenement CAGIP.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
[[CAGIP/2026-10-21 - Point licences - Inventaire vCPU Starburst.md]], [[CAGIP/2026-10-20 - Demande d'évolution Case 24169 - Catalogues dynamiques délégués.md]], [[Credit Agricole.md]] _(+ 31 fichiers déplacés vers `archive/` le 2026-11-02)_
