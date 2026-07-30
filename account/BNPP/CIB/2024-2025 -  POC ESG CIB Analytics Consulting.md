# POC ESG — BNPP CIB Analytics Consulting (Portugal)
## Note exhaustive des travaux 2024–2025

> Sources : POC Use Case Description (fév. 2024), POC Summary deck (juil. 2024), Champion Plan (fév. 2024), REX Data Tour (jan. 2025)

---

## 1. Contexte & Parties prenantes

### Entité
**CIB Analytics Consulting** — équipe Data basée au Portugal, au sein de BNP Paribas CIB. L'équipe est positionnée en Data Integrator & Distributor (DID) pour l'ensemble du CIB.

### Contacts

| Rôle | Nom |
|---|---|
| Customer Owner | Pierre Terver |
| Business Sponsor | Goulven Charlès |
| Technical Lead | João Manuel Alves |
| Champion | Nuno — Team Manager Data Platform, fort background technique, facilite l'accès aux décideurs |
| Partenaire SI | Thomas Gilles — Director, Co-Head Data & AI practice, Inetum |
| AE Starburst | Thierry Salmon-Legagneur |
| SA Starburst | Pascal Gasp + Victor Coustenoble |

---

## 2. Problématique business

L'équipe Analytics Consulting avait structuré son offre autour du **Core BI Reporting** depuis 2016, mais évoluait vers un rôle de **Data Integrator & Distributor (DID)** pour répondre à des besoins AI/BI plus larges. Le stack existant montrait ses limites pour ce nouveau rôle.

### Douleurs principales

- **Time-to-market** : onboarding d'un nouveau provider ESG = 3 à 9 mois avec l'approche ETL traditionnelle
- **Duplication de processus** : multiples pipelines similaires pour fédérer et distribuer la donnée aux consommateurs internes (Finance, Bankers, GDO, 2S…)
- **Opacité des transformations** : les end users n'ont pas de visibilité sur les règles appliquées
- **Complexité croissante** : ajout de providers ESG (MSCI, CDP, Bloomberg) a alourdi le stack technique existant

### Stack existant (avant Starburst)

| Couche | Technologie |
|---|---|
| Raw layer | IV2 NAS (Nasuni — propriétaire, non supporté par Starburst) |
| Ingestion | CFT / SFTP / API |
| Transformation | Alteryx |
| Federated layer | Oracle DB / SQL |
| Consommation | Power BI (ODBC → Oracle), JSON API (impACT) |

---

## 3. Chronologie des travaux

| Date | Étape |
|---|---|
| Q4 2023 | Innovation Process — présentation interne du projet DID |
| 11/01/2024 | Démo Starburst — premier contact technique |
| Fév. 2024 | Rédaction du **POC Use Case Description** + Champion Plan Nuno |
| 22/02/2024 | Réunion Starburst — cadrage technique |
| 13/03/2024 | Démo Starburst complémentaire |
| Avr.–Mai 2024 | Setup infrastructure (K8s, S3, Iceberg, Hive Metastore) — phase bloquante |
| 06/05/2024 | Obtention de la **licence Starburst** |
| Mai–Juil. 2024 | **Exécution du POC** |
| 23/07/2024 | **Deck de conclusion POC** — résultats validés |
| Jan. 2025 | **REX / Data Tour** — présentation Pascal Gasp + Thomas Gilles (Inetum) |

---

## 4. Architecture cible du POC

### Infrastructure déployée

- **Plateforme** : Starburst Enterprise Platform (SEP) on Kubernetes (cluster K8s CIB Marketplace, version 1.24)
- **Object storage** : S3 buckets (marketplace CIB) — substitution du Nasuni non supporté
- **Format de données** : conversion des fichiers raw (.csv / .xlsx / .txt) en **Parquet** via Python, puis ingestion dans Iceberg
- **Metastore** : Apache Hive Metastore (requis pour le connecteur Iceberg)
- **Sources internes** : Oracle DB (table `ESG_WeData` — codes impACT pour identifier les data points), SQL Server
- **Versioning / déploiement** : connexion Starburst ↔ GitHub pour déployer les changements de scripts

### Sources de données testées

| Provider | Périmètre | Fichiers raw | Tables fed |
|---|---|---|---|
| MSCI | Global Equity, Fund Ratings, Sustainable Finance, Controversies | 35 | 28 |
| CDP | Full scope | 38 | 10 |
| Bloomberg (BBG) | EU Taxonomy FI/LE, SFDR entity, SFDR ESG | 4 | 4 |
| Active Directory | Groups, Users | 2 | 2 |
| RefOG | OU, Personne | 2 | 2 |

### Data Products construits

- **GHG Emissions** — 3,5M rows, refresh quotidien
- **EU Taxonomy** — 14,4M rows, refresh quotidien
- Vues par "Data Family" construites sur la table `ESG_WeData` (Oracle) + données providers

### Modes de consommation testés

- Power BI via ODBC → Starburst (transparent pour l'end user)
- Web UI SEP — self-service SQL avec security appliquée (column masks + row filters par rôle)
- JSON API → Starburst (API agnostique du backend, changement transparent)
- ODBC client endpoint (accès direct partenaires/clients internes)

---

## 5. Critères de succès & Résultats

### Performance de traitement (batch)

| Provider | Avant | Résultat POC | Objectif |
|---|---|---|---|
| MSCI | 45 min | ~2 min | < 15 min ✓ |
| CDP | < 2h | ~11 min | < 15 min ✓ |
| Bloomberg (BBG) | < 2h | ~2 min | < 15 min ✓ |
| GHG Emissions + EU Taxonomy | 2h | ~5 min | < 5 min ✓ |

### Time-to-market provider (onboarding nouveau provider)

| Provider | Avant | Résultat POC | Objectif |
|---|---|---|---|
| MSCI | 6 mois | 1 semaine | 1 mois ✓ |
| CDP | 3 mois | 2 semaines | 1 mois ✓ |
| Bloomberg (BBG) | 3 mois | 1 semaine | 1 mois ✓ |

### Réactivité aux changements de source

| Provider | Avant | Résultat POC | Objectif |
|---|---|---|---|
| MSCI | n/a (récent) | 2–3 jours | 1 semaine ✓ |
| CDP | n/a | 1–2 semaines | 1 mois ✓ |
| Bloomberg (BBG) | n/a | 2–3 jours | 1 mois ✓ |

### Critères fonctionnels

| Critère | Priorité | Résultat |
|---|---|---|
| Connexion web UI SEP + query | H | ✓ |
| Connexion endpoint (PBI/Tableau) via ODBC | H | ✓ |
| Connexion PowerBI Analytics Consulting | H | ✓ |
| Test API connection (ODBC/JDBC) AppDev | H | ✓ |
| Data Masking par rôle | H | ✓ |
| Row Level Security par rôle | H | ✓ |
| Access management | H | ✓ |
| Data Families (EU Taxonomy, GHG Emissions) | H | ✓ |
| Déploiement via GitHub | L | ✓ |
| SSO authentication | H | Non résolu |
| Intégration DataCamp | H | Non résolu |

**Verdict : POC réussi sur la grande majorité des critères.**

---

## 6. Points ouverts post-POC

- **SSO** : non connecté à la plateforme ; faisable techniquement selon les échanges avec Starburst
- **DataCamp** : intégration non réalisée ; faisable selon Starburst
- **Sizing** : un exercice de sizing détaillé est requis avant tout achat (modèle à la vCPU, indépendant du temps d'usage)
- **IT CEP** : en discussion avec Starburst pour lancer un second POC sur leurs propres use cases (cluster AC disponible)
- **GB et 2S** : contacts initiaux pris, aucun POC engagé à juillet 2024

---

## 7. Charge de travail réelle vs estimée

| Stream | Estimé (pds) |
|---|---|
| Stream 1 — Use case | 3 |
| Stream 2 — Raw layer | 11 |
| Stream 3 — Infrastructure | 15 |
| Stream 4 — POC | non estimé |
| PM / Organisation | non estimé |
| **Total estimé** | **29** |

**Réel consommé (jan.–mai 2024) : ~65 pds (+36 pds / +124% vs estimé)**

Explication du dépassement :
- **~20 pds** : dépendances infra externes non planifiées (K8s config, S3 setup, blocage packages, faible disponibilité DevOps)
- **~16 pds** : présentations internes multiples + PM/organisation non estimés initialement

*Note : le deck ne fournit pas la ventilation des pds réels par stream, uniquement le total et les causes d'écart.*

---

## 8. REX Data Tour — Janvier 2025

Présenté par **Pascal Gasp (Starburst)** + **Thomas Gilles (Inetum — Director, Co-Head Data & AI practice)** dans le cadre d'un événement Data Tour.

### Bénéfices obtenus depuis le déploiement

- Data lake centralisé, data disponible pour les business functions
- Couche de fédération opérationnelle pour data analysts et data stewards
- Transformation de données mise en place pour répondre aux besoins de visualisation
- Ouverture de la donnée à un plus large périmètre d'utilisateurs, segmentés par data typology, pour l'AI modeling
- Transition des flux CFT vers des types multiples (S3, API…) gérée

### Challenges récents (à date jan. 2025)

- Complexité croissante liée à l'ajout de nouveaux providers ESG dans le stack opérationnel
- Gestion des coûts d'intégration des nouveaux providers
- Démocratisation de l'accès données au-delà des business domains spécifiques

### Prochaines étapes / Concerns exprimés

- Historisation et capacités de data pipeline à renforcer
- Data catalog à implémenter (gouvernance, transparence)
- Data mesh / data products : empowerment des équipes métier
- Réduction onboarding provider : 3–6 mois → 1–2 semaines (cible)
- Batch run : hours → minutes (déjà prouvé en POC)
- Simplification IAM via data products

---

## 9. Architecture Starburst dans l'écosystème CIB (cible)

```
External Providers          Raw Layer (S3)
(ESG: MSCI/CDP/BBG)   →    Iceberg + Hive    →   Starburst Enterprise
Group & CIB Referentials    CFT/SFTP/API           ├── Data Products
                                                   ├── Fine-grained security
                                                   └── Materialized views
                                                          ↓
                                               Consommateurs internes :
                                               GDO | CE | FRESH | 2S | CMCC
                                               + PBI / API / Web UI / ODBC
```

Sécurité transversale : Fine-grained access control, End-to-end encryption, Data Masking, Row-Level Security, Query Auditing, Event Logging.
