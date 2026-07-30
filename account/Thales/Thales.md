# Thales

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Statut** | 🔴 Qualify Out |
| **Opportunité** | Thales - Big Data Architect |
| **ARR** | — |
| **Abonnement actif** | Non |
| **Produit évalué** | SEP on-prem |
| **Renouvellement** | — |
| **Close cible** | Déc. 2026 |
| **AE** | Sacha Bertrand |
| **SFDC** | — |

> ⚠️ Deux deals précédents **Closed Lost** en 2025-2026 : Dell Pipeline + Data Marketplace.

---

## Contexte

- **Thales Global Services** — leader mondial défense, aérospatiale, sécurité numérique ($25,1B de CA, ~78K employés)
- Projet **ATLAS** : Global Data Platform Thales Group — besoin d'une couche de virtualisation de données pour fédérer S3, OpenSearch, Apache Pulsar et exposer aux BI/ETL/API
- Déploiement envisagé : SEP on-prem (Kubernetes, Helm) — contexte souveraineté / air-gapped potentiel
- Blocage historique POC (nov. 2023) : **OAuth2 passthrough non supporté** sur Hive Connector pour MinIO — était classé must-have sécurité ; alternatives discutées : Ranger ou BIAC (table-level seulement, pas filesystem)
- Cycle de décision **lent et méthodique** — plusieurs entités très indépendantes (DIS, IS, SIX, cortAIx, Maritime)
- **Kast Data / Kast Core** : plateforme interne BU SIX intégrant Trino — signalée en difficulté de scaling → opportunité de remplacement ou de complémentarité
- **cortAIx** : accélérateur IA Thales — Arnaud Metral + Benoît Huyot ont eu des "discussions prometteuses" avec Starburst (juin 2025)
- Concurrence : **Dell** (travaille étroitement avec Didier Hugot / Thales DIS sur une plateforme IA) + **Dataiku** (utilisé par Thales DIS)

---

## Entités

| Entité | Contexte | Contact clé |
|---|---|---|
| **Thales IS (Group)** | ATLAS platform, Group CTO Axel Hurgon — porte d'entrée principale | Axel Hurgon, Yassir Salhi |
| **Thales DIS** | Digital Identity & Security — très indépendante, utilise Dataiku, Dell travaille avec eux sur IA | Didier Hugot (CDO) |
| **BU SIX** | Kast Data (Trino + scaling issues) — opportunité directe | — |
| **cortAIx** | Accélérateur IA groupe — discussions Starburst prometteuses | Arnaud Metral, Benoît Huyot |
| **Thales Maritime Systems** | À qualifier | — |

---

## Contacts clés

| Nom                      | Rôle                                                          | Notes                                                                |
| ------------------------ | ------------------------------------------------------------- | -------------------------------------------------------------------- |
| **Axel Hurgon**          | VP Group Chief Enterprise Architect & Group IS/IT CTO         | Dernier contact mai 2025 — décisions techno groupe                   |
| **Yassir Salhi**         | Tribe Lead Data — ATLAS platform                              | Sponsor Business POC 2023 ; en charge de la plateforme ATLAS         |
| **Clement Esminezhad**   | Chief People Officer, Data & AI Platforms                     | Customer Owner POC 2023 ; dernier contact juin 2025                  |
| **Oualid Chenni**        | Data, Digital & AI Lead Enterprise Architect                  | Data strategy + AI — dernier contact juin 2025                       |
| **Didier Hugot**         | VP Technology & Innovation, CDO (Digital Identity & Security) | Entité DIS — à contacter de la part de Boris (Dell)                  |
| **Marine Pace**          | Data Management Lead                                          | Dernier contact juin 2025                                            |
| **Grégory Marmin**       | Office Manager, Technical Architecture                        | Dans l'équipe Axel Hurgon                                            |
| **Stéphane Royer**       | Group CDO                                                     | Difficile à contacter — plusieurs tentatives sans succès             |
| **Victor Fauth**         | Tech Lead (POC 2023)                                          | —                                                                    |
| **Denis Bernard**        | Tech Lead (POC 2023)                                          | —                                                                    |
| **Arnaud Metral**        | Thales Engineering / cortAIx                                  | Discussions Starburst prometteuses (juin 2025)                       |
| **Benoît Huyot**         | cortAIx                                                       | Discussions Starburst prometteuses (juin 2025)                       |
| **Cédric Vanfrachem**    | —                                                             | Invité réunion 12 mai 2026 — cedric.vanfrachem@thalesgroup.com       |
| **Thomas Delavallade**   | —                                                             | Invité réunion 12 mai 2026 — thomas.delavallade@thalesgroup.com      |
| **Frédéric Ramage**      | —                                                             | Invité réunion 12 mai 2026 — frederic.ramage@thalesgroup.com         |
| Sacha Bertrand           | AE Starburst                                                  | Organisateur réunion 12 mai                                          |
| Thierry Salmon-Legagneur | AE Starburst                                                  | Sur le compte                                                        |
| Pascal Gasp              | SA Starburst                                                  | —                                                                    |
| Xavier Chabannes         | Alliances & Ecosystems EMEA — Dell                            | Partenaire Dell — a organisé déjeuner Starburst/Dell/Thales mai 2025 |

---

## Stack technique

| Catégorie | Outils |
|---|---|
| Big Data / Cloud | AWS Lambda, Apache Spark, Kafka, Hadoop, Databricks, Trino |
| BI | Power BI, Tableau, Qlik, SAP Analytics Cloud |
| Analytics avancé | Alteryx, SAS, MATLAB, Palantir, Splunk |
| IaC / DevOps | Ansible, Terraform, Puppet |
| API | Apigee, Postman |
| Sources données ATLAS | S3 (MinIO), OpenSearch, Apache Pulsar |

---

## Historique POC (nov. 2023)

- POC mené sur **ATLAS** — couche virtualisation SEP on-prem (K8s v1.22.9, Helm, Prometheus)
- Couverture requirements :

| Use case | Couverture | Notes |
|---|---|---|
| S3 + Power BI RS DirectQuery | ✅ 100% | — |
| OpenSearch + Power BI RS | 🟡 90% | Connecteur communautaire testé |
| Apache Pulsar + Power BI / Grafana | 🟡 50% | Connecteur open source non supporté SEP |
| Auto-scaling | ✅ 100% | Déploiement K8s |
| CI/CD (Helm) | ✅ 100% | — |
| Monitoring (Prometheus) | ✅ 100% | — |
| REST API (Data Products + BIAC) | ✅ 100% | — |
| **OAuth2 passthrough (Hive/MinIO)** | ❌ 0% | **Must-have sécurité — bloquant** |
| Branding | 🟡 Partiel | Modèle Dell à explorer |
| CI/CD artefacts data | 🟡 50% | Management REST API ou dbt-trino |

- Drive : [Thales - requirements](https://docs.google.com/spreadsheets/d/1SuzL0CldkCll9EDH-6NjZMgqvG7-yy4C1dheee3-7-c) · [POC doc](https://drive.google.com/drive/folders/1xM68qc3Wa6N0NxNcR31eIwYDO4282yEq)

---

## Événements clés

| Date | Événement |
|---|---|
| Nov. 2023 | POC ATLAS — déploiement SEP on-prem, blocage OAuth2 passthrough |
| Mai 2025 | Déjeuner Starburst + Dell + Thales — cartographie des entités et contacts |
| Juin 2025 | Discussions Starburst + cortAIx (Arnaud Metral, Benoît Huyot) "prometteuses" |
| 2025–2026 | 2 deals Closed Lost : Dell Pipeline + Data Marketplace |
| 6 mai 2026 | Opportunité "Thales - Big Data Architect" créée (M0) |
| **12 mai 2026** | **Réunion Échange Thales <> Starburst — 17h CEST, Teams** (Sacha, Thierry, Pascal) |
| **30 juin 2026** | **Démo + échange cortAIx (Benoît Huyot)** — pas de next step, Benoît en veille, GCP/Gemini préféré |
| **2 juillet 2026** | **Qualify Out — projet cortAIx** — aucun projet data mesh identifié, pas de contact décisionnel, environnements militaires incompatibles avec l'approche Starburst |

---

## Actions ouvertes

_Aucune action ouverte — compte en Qualify Out depuis le 2 juillet 2026._

> Raisons : environnements militaires incompatibles (réseau bunkerisé, pas de data mesh), pas de contact décisionnel identifié, GCP/Gemini déjà en place côté civil, 2 deals Closed Lost antérieurs. À réouvrir uniquement si un projet data mesh concret émerge dans le périmètre civil/DSI.
