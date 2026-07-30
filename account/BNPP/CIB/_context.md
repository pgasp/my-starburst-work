# BNP Paribas CIB — Context
_Consolidé : 2026-07-07 — source : réunions 2026-06-30 + 2026-07-06_

## Pipeline
- **Statut** : En évaluation stratégique — projet pausé en attente de décision architecture AI
- **Historique** : POC ESG/Impact complété juin 2024 → procurement légal → réorientation AI platform
- **Utilisation actuelle** : Instance Starburst active (licences empruntées au groupe BNP) pour use case ESG/Impact
- **Compétiteurs** : Databricks, Snowflake, Starburst — évaluation en cours par CIB Architecture

## Contacts clés

| Nom | Rôle | Email |
|---|---|---|
| Patrick CHABLE | Responsable AI Platform CIB | patrick.chable@bnpparibas.com |
| Ludovic MAURILLON | Chef Enterprise Architecture CIB | ludovic.maurillon@bnpparibas.com |
| Peter MEEHAN | Enterprise Architect CIB | peter.meehan@bnpparibas.com |
| Goulven CHARLES | CDO CIB | goulven.charles@bnpparibas.com |
| Joao Manuel ALVES | Directeur d'Agence | joaomanuel.alves@bnpparibas.com |

> L'équipe Data Sharing a migré d'Analytics Consulting (Sylvain Brod) vers AI Platform (Patrick CHABLE).

## Contexte stratégique CIB

- **Objectif** : Construire une plateforme data pour agents IA à l'échelle CIB (data mesh + AI agentique)
- **Contrainte critique** : Toutes les données restent on-premises — pas de LLM externes
- **Use cases prioritaires** : KYC (Know Your Customer) et Détection de fraude
- **MCP existants** : CIB connecte déjà Jira et Confluence pour ses workflows agents
- **Préférence architecture** : ~80% de probabilité que CIB veuille garder le contrôle total des agents — Starburst positionné comme data provider

## Positionnement Starburst présenté (07/07/2026)

**Démarche en 3 phases :**
1. Single Point of Access — couche d'accès unifiée, query in place
2. Découplage technique — Enterprise Semantic Layer
3. Découplage fonctionnel — Data Product Layer + vues matérialisées → urbanisation SI Data

**Couche agentique :**
- Impersonation : les utilisateurs gardent leurs droits même via un agent
- BYOLLM : interface avec les LLM on-prem du client, sans appel externe

**Data Contract — position Starburst :**
- Pas de Data Contract natif dans le produit aujourd'hui
- Réponse actuelle : **Data Product as Code** (YAML) couvre ce besoin
- Starburst contributeur **OSI (Open Semantic Inter-Exchange)** — version alpha sur GitHub, stabilisation attendue avant intégration roadmap

## Open Action Items
- [ ] **CIB** — Revenir vers Starburst : questions complémentaires + prochaines étapes
- [ ] **Pascal/Thierry** — Relance si pas de retour CIB avant fin juillet 2026

## Dernières interactions
- [[2026-07-06 - BNPP CIB Starburst Presentation.md]] — Présentation + démo au Grand Moulin de Pantin
- [[2026-06-30 BNP CIB - Starburst Preparation meeting.md]] — Préparation réunion avec Manuel Alves
