# Carrefour Brazil

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Statut** | 🟡 Open Pipeline — S2 Scope |
| **Opportunité** | Carrefour Brazil Renewal FY27 Q4 |
| **ARR** | $22,869 |
| **TCV** | $22,869 |
| **Renouvellement** | 20 décembre 2026 |
| **Forecast** | Pipeline |
| **Risk Level** | 🟡 Yellow — churn risk élevé (faible usage) |
| **AE** | Nathan Kearns (Mid Market AE) — reprise après le départ de Vanessa Issartel Penel |
| **SFDC** | [Carrefour Brazil Renewal FY27 Q4](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000PgGq0YAF/view) |

## Contexte

- Retail multinational — filiale brésilienne du Groupe Carrefour (France), 324 750 employés, coté en bourse
- Relation Starburst depuis 3-4 ans — démarrée avec un sponsor interne Trino enthousiaste
- **Usage actuel quasi nul** : quelques use cases résiduels d'accès sécurisé à Oracle — pas de workloads critiques liés à Starburst
- Renouvellements passés via le partenaire **Digiage** (reseller) — Wesley Forti est l'interlocuteur principal côté partner
- **Risque de churn élevé** : Gustavo (Digiage Sales) a explicitement mentionné que la faible adoption représente un risque fort
- $50K minimum contractuel waivé pour cette année par Vanessa — applicable l'an prochain
- **Deux opportunités d'expansion identifiées :**
  - Remplacement BigQuery + DBT (sandbox BigQuery d'un département = 7M BRL/an, coûts élevés, insatisfaction exprimée)
  - AI use cases — intérêt pour la fédération data pour accélérer l'accès aux données pour l'IA (introduits à Leonardo)
- Starburst positionné comme alternative plus économique à BigQuery pour la transformation data
- Compétition : BigQuery + DBT stack

## Stack technique

- **Cloud** : Amazon AWS (S3, Redshift), Google Cloud Platform (BigQuery)
- **Transform** : DBT, Spark, SAS
- **BI** : Tableau, Power BI, Looker
- **Sources** : Oracle, SAP
- **Intégration** : MuleSoft

## Contacts clés

| Nom | Rôle | Notes |
|---|---|---|
| Wesley Forti | Partner — Digiage | Contact technique principal, interface avec Carrefour |
| Gustavo Aranzana Fernandes | Sales — Digiage | Gère la relation commerciale côté partner |
| Nathan Kearns | AE Starburst (repreneur) | nathan.kearns@starburstdata.com |
| Vanessa Issartel Penel | Ex-AE Starburst (partie) | — |
| Pascal Gasp | SA Starburst | — |

## Historique clé

| Date | Événement |
|---|---|
| 2021 | Premier contact — sponsor Trino interne chez Carrefour |
| Déc 2024 | Renouvellement FY25 Q4 — OF signé via Digiage |
| Août 2025 | Call Digiage (Wesley + Gustavo) — état des lieux : usage quasi nul, 3 opportunités identifiées (Oracle, BigQuery/DBT, AI) |
| Oct 2025 | Renouvellement FY26 Q4 engagé — quote envoyée, approval procurement obtenu |
| Juin 2026 | Vanessa envoie 2 quotes : standard +10% + AI Agentic Layer (tarif exceptionnel) |

## Actions ouvertes

- Organiser un **AI Workshop** avec Pascal + audience Carrefour élargie (demandé par le client)
- Construire un **plan de déploiement + expansion use cases** avec Digiage
- Qualifier l'opportunité **BigQuery + DBT replacement** (7M BRL/an sandbox → ROI à démontrer)
