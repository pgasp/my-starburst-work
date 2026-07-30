# Uniko

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Statut** | 🟡 Open Pipeline — S2 Evaluation |
| **Opportunité** | Uniko - Galaxy - Lakehouse |
| **ARR cible** | ~$50,000 |
| **Abonnement actif** | Non |
| **Produit évalué** | Starburst Galaxy (SaaS) |
| **Close date estimée** | 27 sept. 2026 |
| **SFDC** | [Uniko - Galaxy - Lakehouse](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000UbZryYAF/view) |

## Contexte

- **Nouvelle inbound** via Vincent Beaudet (Mid-Market AE) — reçue fin avril 2026
- Startup grecque — plateforme immobilière digitale (Grèce), ~50 personnes, architecture Azure + AWS (migration en cours)
- Volume modeste : ~150 GB → 1 TB, pas de data lake existant
- Interlocuteur : **Vassilis Papageorgiou** (Data Scientist, stratégie data avec le CTO)
- Évaluation d'une couche analytics + AI dédiée — pas de remplacement d'un système opérationnel existant
- RFP reçu (Statement of Work complet : connecteurs, AI/ML, RGPD, sizing, 5 critères d'évaluation)
- Vincent a envoyé un fit/gap analysis détaillé le 5 mai — Vassilis a posé 5 questions précises le 15 mai
- **Réponses écrites demandées par Vassilis avant ~22-25 mai 2026**

## Questions ouvertes de Vassilis (15 mai 2026)

1. **Architecture** : peut-on connecter Galaxy directement à Azure SQL + PostgreSQL sans couche Iceberg/ADLS ? (federated queries sans ETL)
2. **Pricing** : les ~$30k/~$50k sont-ils compute only ? Détail des hypothèses (workers, uptime, concurrence) + coût indicatif du stack ETL partenaire
3. **Support** : tiers, SLA par sévérité, couverture EU incluse par défaut, gestion de compte post-signature
4. **Partenaires EU/Grèce** : existe-t-il un écosystème partenaire local ?
5. **PoC** : scope d'un PoC adapté à leur cas d'usage + accès à un trial avant engagement commercial

## Fit / Gap Summary (analyse Vincent + Pascal, 5 mai)

**Points forts Galaxy**
- Multi-cloud Azure → AWS natif — données restent en place
- Open standards : Iceberg, Parquet, Avro, Apache Polaris
- Power BI : JDBC/ODBC + DirectQuery natif
- RGPD : data plane EU uniquement, control plane US (metadata seulement, couvert SCCs/DPA)
- AIDA : requêtes en langage naturel pour les non-techniques
- Connecteurs Azure SQL Server + PostgreSQL natifs, sans mouvement de données

**Lacunes / recommandations**
- ETL/pipeline (SaaS sources : Jira, Google Analytics, Meta Ads…) → **Airbyte** (OSS) + **dbt**
- Vector DB (RAG/semantic search) → **pgvector** ou Azure AI Search, fédéré via Galaxy
- API gateway → **Azure API Management**
- Traitement de documents (OCR) → **Azure AI Document Intelligence**

## Contacts clés

| Nom | Rôle | Contact |
|---|---|---|
| Vassilis Papageorgiou | Data Scientist / Stratégie Data Uniko | vpapageorgiou@uniko.gr — +30 693 715 2342 |
| Vincent Beaudet | AE Mid-Market Starburst | vincent.beaudet@starburstdata.com — +33 6 30 27 41 71 |
| Pascal Gasp | SA Starburst | — |

## Analyse interne (Pascal, 18 mai)

- Architecture Vassilis (SQL Server + PostgreSQL + SaaS sources) ressemble fortement à ce que font Snowflake/Databricks — Galaxy n'est pas le fit naturel "out of the box"
- **Recommandation technique Pascal** : fédération directe possible à court terme, mais la bonne architecture est un **lakehouse médaillon** (Iceberg sur ADLS) pour isoler l'analytique de l'opérationnel et tenir en charge
- La réponse de Vincent sur la fédération est correcte dans le principe mais ne met pas assez en avant l'architecture cible
- **Risque deal** : tant qu'il n'y a pas de meeting cranté avec l'équipe Uniko (Vassilis + CTO), Starburst reste un challenger "sur la liste" — pas un interlocuteur sérieux

## Prochaines étapes

- [ ] Vincent répond par écrit aux 5 questions de Vassilis (deadline ~22-25 mai)
- [ ] Valider le draft technique de Vincent sur la fédération avant envoi
- [ ] Intégrer la recommandation architecture médaillon dans la réponse
- [ ] **Priorité** : bloquer un meeting avec Vassilis + CTO (sortir du mode "vendor list")
