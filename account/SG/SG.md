# Société Générale (SG)

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Statut** | 🟢 Client actif (SEP via GTS) |
| **vCPU groupe** | ~800 vCPU / ~64 clusters (géré par GTS COE) |

## ARR

| Période | ARR |
|---|---|
| Jan 2022 | $44 000 |
| Juil 2022 | $88 000 |
| Jan 2023 | $132 000 |
| Juin 2023 | $176 000 |
| Jan 2024 | $195 000 |
| Jan 2025 | $400 000 |
| Jan 2026 | $200 000 *(SFDC vérifié mai 2026)* |

## Opportunités SFDC

| Opportunité | Statut | SFDC |
|---|---|---|
| SG - Enterprise Data Architect | Perdu | [Lien](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000QQwHeYAL/view) |
| SG CIB - Replace Farms and Spark | Perdu | [Lien](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000001Rp7WYAS/view) |
| SG CIB - UQE | Disqualifié | [Lien](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000000vAVjYAM/view) |

## Contexte

SG est un client Starburst Enterprise depuis 2021. L'usage actuel est piloté par **GTS COE** (équipe infrastructure interne) qui expose Starburst via une API interne appelée **UQE** (Universal Query Engine). Les entités métiers consomment via cette API — usage indirect, peu visible, et sous-exploité par rapport aux capacités réelles de la plateforme. L'ARR double entre jan 2025 et jan 2026 ($400K → $800K).

**Architecture actuelle :**
- **Lucide** = datalake on-prem Cloudera (sources Oracle, S/400, HDFS, Scality object store)
- **UQE** = API interne SG pour déployer des clusters Trino/Starburst à la demande (POC Trino 2019, MVP 2020, bascule SEP 2021)
- **~800 vCPU** groupe, ~64 petits clusters
- Migration en cours vers **Snowflake** sur Azure (projet 2025–2026)

**SG Assurance (entité prioritaire en 2026) :**
- Client Starburst via GTS depuis 2023 — usage très limité (Kevin + Xavier via API UQE)
- Projet de migration Lucide → Snowflake : besoin de fédération + ingestion (~600 jobs/jour)
- POC envisagé mi-2026 avec équipes GTE (Mathieu Bolloré + Venkata)

## Organigramme

### GTS — Shared Services (infra Starburst)

| Rôle | Nom | Titre |
|---|---|---|
| Head | Pierre Haslee | Head of Cloud Services Platform, Database, Middleware, BigData Infrastructure |
| Deputy | Pascal Lamau | Deputy Head Cloud Services Platform |
| Direct Report | Vincent Haverlant | Global Head — Database Reliability Engineering & BigData Infrastructure |
| Deputy | **Marc Perrin** | Deputy Head — Databases, BigData & AI Infrastructure (**contact politique UQE**) |
| Direct Report | Andreea Chelan | Head of Quality and Production Support (SGCIB) |
| Deputy | **Venkata Bitra** | Global Deputy Head — BigData (**contact actif Best Practices**) |
| **Noureddine Mokhtari** | Enterprise Architect — Corporate Functions / DDS (data factories, multi-cloud, FIRST) |

### Data & AI SG

| Rôle | Nom | Titre |
|---|---|---|
| Head | Karim Perdreau | Directeur Data & IA / Head of Data & AI SG |
| CDO Retail | Morgane Calenca | Chief Data Officer — SG Retail Bank |
| Deputy | Patrice Cougé | Directeur adjoint Data & IA SG Retail France |
| Deputy CDO | Sandrine Dahan | Deputy CDO SGRF |

## Contacts par Entité

| Entité | Priorité | Contacts | Dernier contact | Usage Starburst | Use case | Next step |
|---|---|---|---|---|---|---|
| **SG Assurance** | B | Xavier Eleonore, Delphine Orrodetraz, Marc Juillard, Taki-Eddine Kadiri, Damien Petithory | Mai 2026 | Oui (POC via GTS) | Fédération Lucide + migration Snowflake | POC ingestion mi-2026 |
| DDS | — | Laurent Senemaud, Amit Dubey, Ghislain Mbaloula, Mouna Belaid | Mars 2024 | Oui | Access Lucide via PBI.com | Sizing cluster avec GTS |
| RH (CFT) | A | Bigot Yan, Horel Mathieu, Ingres Denis, Papy Alexandre, Tison Renaud | Juin 2023 | Oui (2 clusters) | PBI Connecteur | A relancer |
| ITIM (Retail) | A | Belkacem Taberkane | Mars 2024 | Oui | Access to Lucid, Data Products | User Group |
| SGCIB | A | Guillaume Pontus, Joël Raffin-Peyloz, Pierre Fisz, Stéphane Espitia | Jan 2024 | Non | Python/SQL over UQE, ELT Alteryx | PoC sans Starburst en cours — surveiller |
| SG Farms | — | Baron Sammy, Daher Toni | Déc 2023 | Non | Offloading Spark jobs vers UQE | A relancer |
| Security Services | A | Nicolas Esteve | Mars 2024 | Non | Fédération Oracle on-prem / Azure | User Group |
| ALD / Lease Plan | A | Rominiek Schoonen, Daniel Brun | Mars 2024 | Non | ALD Azure + Lease Plan Snowflake | Potentiel remplacement Denodo |
| Risk (CFT) | — | — | — | Oui | Lucide | — |

## Paysage Technologique Groupe (jan 2026)

| Domaine | Choix groupe | Notes |
|---|---|---|
| AI / Machine Learning | **Databricks** | Validé groupe — préférence pour lakehouse mais pas d'obligation |
| Data Warehouse / Lakehouse | **Databricks** (CF) / **Snowflake** (Retail) | Retail a choisi Snowflake pour migration Teradata plus simple |
| Data Lake on-prem | **Lucide / Cloudera** | Toutes entités — restera partiellement on-prem |
| Cloud | **Azure** (principal) + **AWS** (CF/FIRST, non officiel) | Multi-cloud = pain point majeur aujourd'hui |
| Query / Fédération | **Starburst via UQE** | Déjà déployé groupe — sous-exploité |
| Concurrence | **Databricks** préféré lakehouse groupe; Starburst positionné fédération/accès multi-source | |

> **Nouveau Chief Architect SG groupe** : intérêt pour la data virtualisation — potentiel allié stratégique.

## Programme FIRST (Corporate Functions)

- Finance Risk transformation : simplification reporting groupe, unification des pratiques des différentes directions
- AWS utilisé sur FIRST (pas encore officiellement cloud provider CF mais déjà en prod)
- CF utilise Starburst pour PBI connecteur sur Cloudera on-prem — Noureddine Mokhtari (Enterprise Architect DDS/CF) souhaite comprendre les autres usages possibles
- Pain point multi-cloud : données dispersées entre Azure, AWS, Cloudera on-prem, Databricks (Ayvens sur tenant séparé) — seule solution actuelle = copies

## Historique Relation

| Date | Événement |
|---|---|
| 2019 | POC Trino réussi (UQE) |
| Juillet 2020 | MVP UQE en production |
| 2021 | Bascule OS Trino → Starburst Enterprise |
| Novembre 2023 | Dernier contact SG Assurance (Xavier Eleonore, Delphine Orrodetraz, Marc Juillard) |
| 14 jan 2026 | Réunion Thierry + Noureddine Mokhtari (CF/DDS) — multi-cloud, FIRST, data virtualisation |
| 29 jan 2026 | Échange technique planifié (suite Noureddine) |
| Novembre 2024 | Dernier contact élargi SG |
| Janvier 2025 | Christophe Xavier rejoint Starburst, reprend le compte |
| Mars–Avril 2026 | Échanges reprennent avec Mathieu Bolloré (architecture groupe) |
| Mai 2026 | Réunion de relance SG Assurance — projet migration Snowflake |
