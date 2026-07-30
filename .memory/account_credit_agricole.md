---
name: account-credit-agricole
description: "Crédit Agricole Groupe — CAGIP, EDFG, CAE, CACIB, Assurance — deal status, champions, risques, jalons"
metadata: 
  node_type: memory
  type: project
  last_updated: 2026-07-08
  originSessionId: cbcf4ea3-85d2-49a5-92ac-31b42b9c3771
---

## Vue groupe
ARR actif : $147,168 (CAGIP base, 36 mois, déc. 2025 → nov. 2028).
Pipeline : $185k EDFG + $23,998 PS. AE : Thierry Salmon-Legagneur.
**PO Professional Services signé** (confirmé 2026-07-08).
Amendement contrat en cours (mai 2026) — migration vers tier Agentic (procurement).

## CAGIP — Architecture plateforme FLH (source : transcript 31 mars, Gilles Barthe)

### État actuel
- **30 clusters Kubernetes** au total : 24 FLH (dont 4 internes CA-GIP, 20 métier) + 5-6 MinIO séparés
- **Starburst embarqué dans FLH** — pas encore de cluster Starburst dédié. Il partage les ressources Kubernetes avec Spark et MinIO
- Clusters existants : majoritairement Trino. Migration progressive vers Starburst business par business, en commençant par les nouveaux clusters
- SI CA réparti sur **3 zones** : AWS, GCP, OnPrem — réalité multi-cloud contrainte

### Cible stratégique (exprimée par Gilles)
- **Stargate en 3 points de présence** : 1 AWS + 1 GCP + 1 OnPrem — socle de la fédération cross-cluster pour EDFG et les entités
- **Cluster Starburst dédié** par entité majeure (ex. CASA) une fois les usages Stargate et fédération montés en charge — séparation des ressources Kubernetes pour éviter la compétition Spark/Starburst
- Objectif : éviter la triplication de la donnée entre les 3 zones (fédération = no data movement)
- Migration MinIO → Wazuh/IStore obligatoire (MinIO open source abandonné, plus de support)

### Implications commerciales
- **Chaque nouveau cluster livré = Starburst embarqué** dès maintenant
- **Cluster Starburst dédié = nouvelle licence** à anticiper au moment où Stargate décolle
- Gilles : *"À un moment ou à un autre il va falloir acheter des licences... il faut qu'on répète ce contrat, il est limite"*
- Rush build prévu **juin → décembre 2026** — c'est là que les licences seront nécessaires

## CAGIP (plateforme — engagement actuel)
Phase : Data Products + AIDA (v4.8.0 en sandbox).
Champion confirmé : Gilles Barthe (lead FLH). Relais technique opérationnel : Mohamed Biyan (full-time Starburst). Tarek arrivé le 11 mai — nouveau renfort.
Risque critique : démo AI 29 mai (100-200 stakeholders) — accès GCP + licence LLM non sécurisés à ce jour. Betania Rogerio non encore contactée (dependency LLM developer mode).
Prochain jalon : [2026-05-29] démo AIDA text-to-SQL interne CAGIP.
Contexte : Mohamed répond bien à la profondeur technique. Gilles est le décideur mais Mohamed est le vrai accélérateur opérationnel.

## EDFG / CASA (data marketplace)
Phase : Architecture + workshops hebdomadaires depuis avril 2026.
Champion : Arnaud de Valois (Data Marketplace, CASA).
Risque : Denodo évalué par Fortis sur un projet similaire — signal marché à surveiller.
Prochain jalon : [2026-06-09] User Club — Maison des Centraliens, Paris.
Contexte : Stargate cross-cluster est la pierre angulaire du marketplace — différenciateur clé vs Denodo.

## CA Egypt (CAE)
Phase : RFP actif — data lake plateforme 8 ans (IFRS 9, gouvernance, décommissionnement legacy).
Champion : Tamer Anna (CTO). Partenaire intégrateur favori : Infatechs (Eslam, Mostafa) — très bonne impression architectes CA sur stack moderne (Kafka, MinIO, Starburst, OpenShift, Informatica).
Compétiteurs RFP : Boussma (Denodo + Informatica, ETL classique, pas de streaming — toujours en lice, RFP exige min. 2 vendeurs). Cloudera éliminé (contrat en fin de vie).
Sizing : 3 workers (réduit depuis 5-6). T-shirt sizing + scénarios budget 3 ans à produire.
Prochain jalon : [2026-06-08] revue conjointe CA Egypt pour finaliser recommandations. Décision procurement juin-juillet 2026.
Actions ouvertes : Gilles annote docs présentation avant fin mai. Thierry envoie contacts Jean Louis Deville + Guillaume Patou (User Club 9 juin).
Contexte : org structure Egypt non clarifiée (sous CASA, BPI ou autre ?) — impact contrat et licences. Egypt récemment acquis, expertise Informatica legacy, besoin adoption technologies modernes.

## CA Assurance
Phase : Implémentation — 50 domaines identifiés, deadline go-live fin 2026.
Risque : Accenture mène l'implémentation et pousse BigQuery/GCP — risque de dérive.
Bloquant actuel : accès GCP + licence LLM (partagé avec démo CAGIP).
10-20 jours PS Starburst demandés par Gilles (à Gauthier) — phases mai-juin + sept.

## CACIB (ESG)
Phase : Early stage — ESG data fédération cross-sources.
Contact : François Painlong (Responsable Programme ESG IT).
Prochain jalon : synchronisation avec Gilles/EDFG → User Club juin 9.

**Why:** Synthèse des signaux non formalisés entre sessions — complète les notes vault.
**How to apply:** Charger avant toute interaction CA. Vérifier last_updated vs dernière note vault. Le bloquant GCP/LLM est transverse à CAGIP + Assurance. La cible Stargate 3 points de présence + clusters Starburst dédiés est le vrai driver commercial H2 2026 — ne jamais confondre clusters Kubernetes et clusters Starburst.
