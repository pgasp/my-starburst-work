---
name: account-credit-agricole
description: "Crédit Agricole Groupe — CAGIP, EDFG, CAE, CACIB, Assurance — deal status, champions, risques, jalons"
metadata: 
  node_type: memory
  type: project
  last_updated: 2026-08-31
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
Phase : négociation coûts — stack technique actée (Starburst mandatory), sizing contesté par le client.
Champion technique : **Tamer Hanna** (CTO — nom correct, pas "Tamer Anna"). Contact projet : Ahmed Talaat (ahmed.talaat@ca-egypt.com). Chef de projet CAE : Mohamed Hassan. Partenaire intégrateur retenu : InfaTech (vs IDC/groupe Basma, toujours en lice sans nouvelles récentes).
Sizing juin 2026 (proposition Starburst) : 448 vCPU Y1 → 608 vCPU Y3 (PROD+DR+UAT+DEV, DR Active/Passive Warm). Négociation InfaTech en cours : 1er round ~$2.2M vs budget CAE estimé ~$1.4-1.5M (non confirmé) — comité CZ 27/07 pour clôturer partenaire, PO attendu mi-août (non confirmé depuis, aucune trace de signature).
**2026-08-31 — meeting revue sizing** : CAE (Tamer Hanna, CTO) juge le sizing Starburst excessif par rapport à un projet qu'ils décrivent comme démarrant petit. Malentendu clarifié : la liste des systèmes sources (CBS complet inclus) représentait les systèmes fédérables accessibles, pas un périmètre de migration complète — gonflait leur perception du volume. Confirmé conjointement : Starburst = licence + infra couplées au vCPU (Thierry/Tamer Hanna) → réduire le sizing réduit les deux lignes de coût. CAE confirme (sans chiffres) que Starburst est la composante dominante du coût total projet (vs Informatica/Kafka/InfaTech). ROI CAE fragilisé par l'incertitude de sizing → recalcul en cours, calendrier de décision déjà glissé vs plan initial.
Levier identifié : DR Active/Passive Warm (96 vCPU steady-state, 192 en failover) — le sizing ne licencie que le steady-state, mais l'infra K8s doit provisionner le plein failover envelope → un DR Cold réduirait l'infra plus que le license. Autres leviers : UAT dimensionné au node shape PROD (128 vCPU, à challenger), licensing de la courbe Y2/Y3 en ramp contractuel plutôt qu'engagement upfront.
Action ouverte : questionnaire de sizing révisé préparé (avec section TCO dédiée : DR, UAT, phasage licensing) — à envoyer à Thierry pour transmission à CAE. Deadline réception CAE confirmée par Ahmed Talaat : 07/09/2026.
Contexte : org structure Egypt non clarifiée (sous CASA, BPI ou autre ?) — impact contrat et licences. Egypt récemment acquis, expertise Informatica legacy, besoin adoption technologies modernes.

**2026-09-02 — Analyse `DataLake_Hardware_Sizing.xlsx`** (préparé par Ahmed Talaat/CAE, 07/08/2026, stack complet Dev/UAT/PROD/DR — Kafka, Starburst, Spark, MinIO, Informatica) :
- Répartition vCPU totale (1332 vCPU) : Starburst 544 (40,8%) — plus gros poste isolé mais 59% du vCPU appartient au reste du stack (MinIO 24,6%, Kafka 17,0%, Spark 11,0%, Informatica 6,6%). Argument contre le narratif "Starburst domine l'infra".
- Levier concret UAT : Starburst UAT = 128 vCPU = 67% du Starburst PROD (192), alors que le facteur UAT général de CAE est 50% de PROD → UAT Starburst dépasse sa propre règle de dimensionnement, preuve chiffrée pour challenger le node shape UAT=PROD (section 6c questionnaire).
- Dev déjà sobre : Starburst Dev = 16,7% du PROD Starburst, sous le facteur Dev CAE de 25% — pas un levier.
- **DR parité 100% (192=192) n'est PAS une incohérence** : c'est le comportement normal d'une architecture Warm Active/Passive — l'infra hardware doit être provisionnée à 100% de PROD pour TOUS les composants (confirmé : Kafka/MinIO/Spark/Informatica ont aussi 100% parité DR dans ce fichier), indépendant du vendeur. Ce qui NE double PAS : la licence Starburst, glissante entre actif/passif, facturée uniquement sur l'instance active à un instant T (confirmé par Pascal 2026-09-02). Piste à creuser : si Informatica PowerCenter n'a pas de modèle de licence flottant équivalent, Starburst serait en réalité plus optimisé en coût DR que ce composant — non confirmé, à vérifier avant de l'avancer à CAE.
- Total Starburst toutes envs (544 vCPU) cohérent avec la proposition de juin (448 Y1 → 608 Y3) — pas d'inflation du côté Starburst.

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
