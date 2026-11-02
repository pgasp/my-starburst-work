# BNP Paribas CIB — Context
_Consolidé : 2026-10-13 — source : réunions 2026-06-30 + 2026-07-06 + 2026-10-12, mail Joao du 2026-10-08_

## Pipeline
- **Statut** : Relancé par l'Architecture CIB — session « Starburst Data Products » le **ven. 16/10/2026, 11h30–12h30** (Teams, organisée par Thierry). Enjeu : démontrer que Starburst peut être **la plateforme stratégique de CIB** pour construire des Data Products et les exposer aux agents IA → [[2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- **Historique** : POC ESG/Impact complété juin 2024 → procurement légal → réorientation AI platform → pause (juin 2026) → présentation 07/07 → relance Architecture CIB (08/10)
- **Utilisation actuelle** : Instance Starburst active (licences empruntées au groupe BNP) pour use case ESG/Impact — toujours actif, porte d'entrée mais plus le sujet
- **Compétiteurs** : Databricks, Snowflake, Starburst — évaluation par CIB Architecture (data mesh de bout en bout, apport de chaque éditeur par étape)
- **SFDC** : [BNP CIB Portugal Data Products](https://starburstdata.lightning.force.com/lightning/r/Opportunity/0064w000017mZU3AAM/view)

## Contacts clés

| Nom | Rôle | Email |
|---|---|---|
| Patrick CHABLE | Responsable AI Platform CIB | patrick.chable@bnpparibas.com |
| Ludovic MAURILLON | Chef Enterprise Architecture CIB | ludovic.maurillon@bnpparibas.com |
| Wassila RABIHA | CIB Architecture (technique, comité de validation IT) | wassila.rabiha@bnpparibas.com |
| Marie ORHATEGARAY | CIB Architecture depuis 2 ans (ex-BNPP Securities Services), comité de validation IT | marie.orhategaray@bnpparibas.com |
| Peter MEEHAN | Enterprise Architect CIB | peter.meehan@bnpparibas.com |
| Goulven CHARLES | CDO CIB | goulven.charles@bnpparibas.com |
| Joao Manuel ALVES | Directeur d'Agence — **champion** Starburst | joaomanuel.alves@bnpparibas.com |

> L'équipe Data Sharing a migré d'Analytics Consulting (Sylvain Brod) vers AI Platform (Patrick CHABLE).
> Ludovic Maurillon a délégué l'évaluation technique à Wassila Rabiha et Marie Orhategaray.

## Contexte stratégique CIB

- **Objectif** : Construire une plateforme data pour agents IA à l'échelle CIB (data mesh + AI agentique) ; CIB peu mature sur le data mesh
- **Contrainte critique** : Toutes les données restent on-premises — pas de LLM externes
- **Use cases prioritaires** : KYC (Know Your Customer) et Détection de fraude ; AML cité par Joao
- **MCP existants** : CIB connecte déjà Jira et Confluence pour ses workflows agents
- **Préférence architecture** : ~80% de probabilité que CIB veuille garder le contrôle total des agents — Starburst positionné comme data provider
- **Cloud** : initiative cloud provider côté CIB non confirmée — à citer sans insister

## Demande pour le 16/10 (mail Joao, 08/10)
- Exemple **end-to-end** : domaine/finalité → datasets → ownership → définitions sémantiques → data contracts / lineage → interfaces de consommation
- **Split natif vs intégré** : ce que Starburst fait nativement vs ce qui requiert un outil tiers de gouvernance / catalogue
- Mettre en avant les **nouveautés** depuis le POC
- Démo : cas bancaire (fraude / AML), sources multiples (S3 + PostgreSQL ; Kafka non indispensable), virtualisation + vues matérialisées → Data Product ; gouvernance externe (Collibra) traitée conceptuellement → [[2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]

## Positionnement Starburst

**Démarche en 3 phases (07/07) :**
1. Single Point of Access — couche d'accès unifiée, query in place
2. Découplage technique — Enterprise Semantic Layer
3. Découplage fonctionnel — Data Product Layer + vues matérialisées → urbanisation SI Data

**Message natif vs intégré (validé par Joao le 12/10) :**
- Bottom-up : Starburst le fait nativement (fédération, vues/MV, Data Products, ownership, sécurité BIAC, consommation SQL/AIDA/MCP)
- Top-down : catalogue d'entreprise, contrats, glossaire complétés par un outil interne ou tiers — « pas un killer » ; montrer comment Starburst **facilite** (métadonnées exposées, contrat qui vit ailleurs, politiques propagées)
- **Catalogue de Data Products** (Starburst) ≠ **catalogue de données d'entreprise** (un niveau au-dessus)
- Deux patterns d'intégration catalogue : (1) Starburst va chercher dans le catalogue via MCP ; (2) l'agent du client agrège catalogue + Starburst MCP (référence **BNPP ITSM**, citation validée)
- Vision à l'échelle : DP par domaine → marketplace d'entreprise, contrat = politique propagée, une seule techno de consommation ; référence « autre grande banque » non nommée

**Couche agentique :**
- Impersonation : les utilisateurs gardent leurs droits même via un agent
- BYOLLM : interface avec les LLM on-prem du client, sans appel externe
- MCP server SEP : query, recherche et détail des Data Products

**Data Contract — position Starburst :**
- Pas de Data Contract natif dans le produit aujourd'hui ; position Pascal : le contrat est porté par le catalogue de données (validé par Joao)
- Ce qui le couvre côté Starburst : **Data Products as Code** (YAML) + politiques BIAC
- Starburst contributeur **OSI / OSSIE** — export OSSIE annoncé sur la roadmap, date à confirmer avant d'en parler

## Open Action Items
- [ ] **Pascal** — Préparer la démo end-to-end fraude corporate CIB (Iceberg + PostgreSQL → vue fédérée → MV → Data Product → AIDA / MCP) pour le 16/10 → [[2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- [ ] **Pascal** — Slides : matrice natif vs intégré, 2 patterns d'intégration catalogue, cas BNPP ITSM, vision à l'échelle → [[2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- [ ] **Pascal** — Vérifier avant le 16/10 : UI de lineage dans SEP (capture OpenLineage confirmée), support Trino du harvester lineage Collibra, disponibilité export OSSIE / Context Studio sur SEP
- [x] ~~**CIB** — Revenir vers Starburst : questions complémentaires + prochaines étapes~~ → fait le 08/10 (mail Joao)

## Dernières interactions
- [[2026-10-12 - BNPP CIB Preparation DP avec Joao.md]] — Préparation de la session du 16/10 avec Joao (Teams)
- [[2026-07-06 - BNPP CIB Starburst Presentation.md]] — Présentation + démo au Grand Moulin de Pantin
- [[2026-06-30 BNP CIB - Starburst Preparation meeting.md]] — Préparation réunion avec Manuel Alves
