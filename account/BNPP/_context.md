# BNPP — Context
_Consolidé : 2026-07-28 — maj ODBC PowerCenter depuis fil email 27/07_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[BNPP.md]]
- **ARR** : $550,710 → [[BNPP.md]]
- **Fin contrat** : 29 nov. 2027 → [[BNPP.md]]
- **SFDC** : [BNP Paribas - Renewal 11/30/2024](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000000jHnxYAE/view) → [[BNPP.md]]

## Dernière interaction
- 2026-08-05 — [[2026-08-05 - Atelier Connecteurs REST et MCP - Twin PA3i.md]] — Pascal + Dominique + Vinh-Thuy + Abdou + Quentin (Twin PA3i)
- 2026-07-22 — [[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]] — Pascal + Olivier Besnard + Antoine Coubray-Meillier (Cardif)
- 2026-07-20 — [[2026-07-20 - Meeting Son - Value Realization SEP.md]] — Akshat + Son (CTO PA3i) + Thierry + Pascal
- 2026-06-30 — [[2026-06-30 BNP CIB - Starburst Preparation meeting.md]]

## PA3i — Son (CTO) — Statut juillet 2026
- Son est **OK sur la licence de base** — résistance uniquement sur le surcoût AI (+50-60%)
- Il veut AI intégré dans la proposition de valeur globale, pas en premium
- Pression budget : mandat -30% coûts data d'ici 2030
- **Scope pilote retenu : Cash Management** (Workload Assessment)
- Demande explicite : 1-pager positionnement Starburst vs Denodo / Teradata / Databricks
- Fenêtre de décision stratégique (AI platform) : **2-3 prochains mois**
- Référence Geodis (Starburst + Databricks) pertinente — inclure David Pedoussaut

## Open Action Items — PA3i / Son (2026-07-20)
- [ ] **Pascal + Thierry** — 1-pager positionnement Starburst vs Denodo / Teradata / Databricks → [[2026-07-20 - Meeting Son - Value Realization SEP.md]]
- [ ] **Pascal + Akshat** — Template inputs ROI Teradata (analogue slide Hadoop) → [[2026-07-20 - Meeting Son - Value Realization SEP.md]]
- [ ] **Pascal** — Clarifier roadmap AI + tarification Starburst avec Product (AI inclus ou premium ?) → [[2026-07-20 - Meeting Son - Value Realization SEP.md]]
- [ ] **Pascal + Dominique** — Identifier contacts Cash Management pour Workload Assessment → [[2026-07-20 - Meeting Son - Value Realization SEP.md]]
- [ ] **Thierry** — Organiser reference call CEO Geodis (inclure David Pedoussaut) → [[2026-07-20 - Meeting Son - Value Realization SEP.md]]

## Open Action Items — Cardif (2026-07-27)
- [ ] **Pascal** — Envoyer commande `ALTER TABLE … SET PARTITIONING` Iceberg à Antoine pour repartitionner `client_aoc` → [[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]]
- [ ] **Olivier** — Proposer des dates pour atelier ODBC PowerCenter (Abdoul-Rahim + Laurent Poulain) — demandé par Pascal le 28/07
- [ ] **Olivier** — Répondre à Thierry (PS) : montants HT ou TTC ? → arbitrage budget CoDir Data & AI → [[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]]
- [ ] **Olivier/Abdoul-Rahim** — Tester `ODBCVersion=3.52` dans `odbc.ini` + remonter résultat

## Cardif — ODBC v3 Linux — Statut 2026-07-27
- **SAS** : ✅ tous les bugs requêtes corrigés — ⚠️ spooling timeout sur gros volumes (workaround : désactiver spooling côté SAS, non-bloquant) — cause réseau probable (SAS dans Cloud IT, Starburst dans dMZR) — tests avec experts réseau à organiser
- **ETL Mutu Informatica PowerCenter** : 🔴 bloquant
  - Old driver (2024) : ~800 rows/sec (NO GO)
  - Driver v3.2.4 : `isql` OK, mais connexion ETL KO — **hypothèse confirmée 27/07** : PowerCenter (via DataDirect) ne supporte que ODBC 3.52, driver Starburst annonce 3.80 → test `ODBCVersion=3.52` dans `odbc.ini` en cours côté Cardif
  - Logs driver ODBC Starburst inaccessibles depuis PowerCenter (était possible avant, plus maintenant) — bloque le diagnostic
  - Laurent Poulain (Support) ne peut pas reproduire le contexte PowerCenter en interne
  - **Contact PowerCenter Cardif** : Abdoul-Rahim Ouattara (abdoulrahim.ouattara@externe.bnpparibas.com) — ajouté en CC le 27/07
  - **Prochaine étape** : atelier commun équipe ETL Informatica Cardif + Laurent à organiser (proposé par Olivier)
- **Risque SECOIA/E0920** : projet E0920 envisage d'abandonner la CTDF si pas de résolution avant la rentrée — architectes impliqués (Damien TASTEYRE, Arnaud VIGREUX, Xavier ONOPTCHENKO) — autre app concernée : REPPI/Karapass
- **PS** : Thierry a proposé accompagnement avec consultant français — Olivier soumet au CoDir Data & AI

## Open Action Items — Autres
- [ ] **Pascal** — Répondre à David Pedoussaut sur ses 4 questions SAS migration 🔴 → [[2026-05-11 - Research Brief.md]]
- [ ] **Pascal + Thierry** — Lancer kick-off PA3i AIDA POC avec Hamza + Toan 🔴 → [[2026-05-11 - Research Brief.md]]
- [ ] Finalisation du scope POC ITAM — réunion restreinte fin de semaine (pilotes PR3004 + STA) → [[2026-06-22 - PoC Starburst AI - Point Avancement S2.md]]
- [ ] Démo MCP Server avec contexte métier ITAM (30 min, à planifier avec Twin) → [[2026-06-22 - PoC Starburst AI - Point Avancement S2.md]]
- [ ] **BCEF** — Activer logs plus détaillés sur QUAL pour capturer un "trou de run" → [[2026-06-02 - Atelier sur site BCEF.md]]
- [ ] **Thierry** — Identifier contact Fortis (Michael Khyber) + contenir décision Denodo 🔴 → [[BNPP.md]]
- [x] **Pascal** — Point de sync avec Olivier Besnard (Cardif) avant CoPil → fait le 22/07 → [[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]]

## Contexte technique
- Déploiement cloud privé IBM (Kubernetes), Ranger en migration vers BIAC → [[BNPP.md]]
- PA3i a réécrit les Helm charts et déploie une image light Starburst (raisons sécurité) → [[BNPP.md]]
- BCEF : cluster QUAL 1 coordinateur + 5 workers, 26–28 vCPU / 290 Gio RAM → [[2026-06-02 - Atelier sur site BCEF.md]]
- BCEF : DESCRIBE lents jusqu'à 45s sur Iceberg → accumulation metadata, pas de maintenance → [[2026-06-02 - Atelier sur site BCEF.md]]
- **BCEF — Architecture mainframe/Teradata (insight 2026-08-04)** : le Core Banking BCEF tourne sur mainframe. Teradata contient une copie des données mainframe — c'est le layer décisionnel, pas transactionnel. Conséquence : il n'y a pas de workload ultra-latence OLTP dans Teradata chez BCEF. La vraie valeur de Teradata dans la chaîne = son utilitaire d'extraction mainframe sans surcoût MIPS. C'est le point de stickiness réel. **À préparer pour Son** : si PA3i a un pattern similaire (mainframe → Teradata décisionnel), la question clé sera "qui remplace l'extraction mainframe sans coût MIPS additionnel ?" — Starburst n'a pas de réponse native aujourd'hui.
- ⚠️ Fortis quitte Starburst au profit de Denodo pour Data Marketplace → [[BNPP.md]]
- POC ITAM : scope fédération SQL CMDB + Open Data, LLM service BNP à connecter → [[2026-06-22 - PoC Starburst AI - Point Avancement S2.md]]
- **TigerGraph (Twin)** : demande de connexion Starburst ↔ TigerGraph via Generic JDBC Connector — validée par Pascal le 30/06
  - Option retenue : **Option 1** — exposer queries GSQL existantes comme tables SQL (Vinh-Thuy a confirmé qu'elles existent)
  - Port confirmé : **14200** — URL format : `jdbc:tg:http://HOST:14200`
  - JAR à déposer : `/usr/lib/starburst/plugin/generic-jdbc/`
  - ⏸️ **À relancer** : Abdou attend credentials TigerGraph de Vinh-Thuy — Vinh-Thuy de retour depuis le 20 juillet
  - Piste bonus : Graflo (technologie de génération de graphe avec manifest schéma) — expert Alexander Belikov — à explorer pour Data Products
  - Thread email : "Atelier Installation Starburst AI" (fil depuis 17 juin)

## Open Action Items — TigerGraph / Twin (2026-08-05)
- [x] TigerGraph **mis de côté** par Vinh-Thuy (2026-08-05) — pas d'API REST exposée, pas de chemin Starburst identifié → abandon
- [ ] **Pascal** — Intro call vendredi 08-08 15h30 : Abdou + spécialiste connecteur REST Starburst — scope expérimentation ServiceNow 🟡
- [x] **Pascal** — Étendre licence SEP trial PA3i → demande envoyée à Korbi (message Slack 2026-08-07)
- [ ] **Pascal** — Clarifier JWT passthrough Starburst → ServiceNow (token relay vs RLS BIAC) 🟡
- [ ] **Vinh-Thuy** — Organiser réunion avec Nicolas Reiner (ServiceNow BNPP) + Abdou + Dominique pour Expérimentation 1

## Plan couverture vacances Pascal — POC Twin / ServiceNow

_Communiqué à Korbi le 2026-08-07_

**Abdou (BNPP)** :
- Ouvrir les flux réseau vers l'API ServiceNow
- Récupérer les credentials d'accès ServiceNow et le swagger
- Organiser une session de workshop avec SP pour l'intégration du connecteur OpenAPI

**SP — Saravanan Prasadh (Starburst)** :
- Participer au workshop et intégrer le connecteur OpenAPI avec Abdou
- Cible : semaine du 20 août, livraison ~27 août

**Retour Pascal** : mise en place de la couche sémantique (Data Products) avec l'équipe PA3i et Abdou

## Fichiers récents (30j)
[[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]], [[2026-07-20 - Meeting Son - Value Realization SEP.md]], [[2026-06-30 BNP CIB - Starburst Preparation meeting.md]], [[2026-06-22 - PoC Starburst AI - Point Avancement S2.md]], [[2026-06-02 - Atelier sur site BCEF.md]]
