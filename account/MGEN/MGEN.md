# MGEN

> [!warning] Compte transféré
> Compte repris par **Philippe Boukaka** (Solution Architect) — KT livré le 2026-07-07 (voir [[KT - Account Transfer MGEN]]). Pascal ne suit plus ce compte ; note conservée pour historique.

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Statut** | 🟡 Open Pipeline — Stage 1 Discovery |
| **Opportunité** | MGEN - Head of Data |
| **ACV cible** | ~$185,000 |
| **Abonnement actif** | Non |
| **Produit évalué** | SEP |
| **Close date** | 2026-12-31 (FY27 Q4) |
| **AE** | Christophe Xavier |
| **SDR** | Sacha Bertrand |
| **SFDC** | [MGEN - Head of Data](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000VvQP2YAN/view) |

## Contexte

- **MGEN (Mutuelle Générale de l'Éducation Nationale)** — mutuelle santé, membre du **Groupe VYV** (même groupe qu'Harmonie Mutuelle, client Starburst actif).
- **Driver principal** : fin du contrat Greenplum (Broadcom) en 2028 → refonte du socle data en cours, cadrage piloté par Adrien Blind.
- **Stratégie cloud** : SecNumCloud (Google Sense) — obligation contractuelle Éducation nationale. Stack en prod : GCS + Cloud SQL (PostgreSQL) + Couchbase SaaS. Hadoop remplacé.
- **BigQuery** envisagé comme moteur SQL sur data lake (Iceberg), mais pas encore arbitré — le DSI a recadré l'architecture pour avoir conclu trop vite. Fenêtre ouverte pour challenger.
- Adrien Blind connaît Starburst via Harmonie Mutuelle (même Groupe VYV) — référence à mettre en avant.
- **Angles Starburst** : coût vs BigQuery, réversibilité Trino/Iceberg, hybridation BigQuery via external tables, AI/NL→SQL.

## Contacts clés

| Nom | Rôle | Email |
|---|---|---|
| Adrien Blind | Head of Data and AI IS | ablind@mgen.fr |
| Yann Leglaud | Architecture MGEN | — |
| Philippe Caron | Directeur Architecture & Labs | — |
| Cédric Romero | CCOE (Cloud Center of Excellence) | — |
| Mathieu Goulin | CCOE | — |
| Christophe Xavier | AE Starburst | christophe.xavier@starburstdata.com |
| Sacha Bertrand | SDR Starburst | sacha.bertrand@starburstdata.com |
| Pascal Gasp | SA Starburst | pascal.gasp@starburstdata.com |

## Prochaines étapes

- **Jeudi 10 juillet 2026 à 16h30** — Premier call Adrien Blind (30 min, focus : contexte data, référence HM, réversibilité)
- **Après le 10/07** — Réunion groupée : Adrien Blind + Architecture (Yann, Philippe Caron) + CCOE (Cédric Romero, Mathieu Goulin)

## Dernières interactions

- [[2026-07-04 - MGEN - Échange Yann Leglaud.md]] — Contexte data, drivers projet, angles Starburst, contacts CCOE
