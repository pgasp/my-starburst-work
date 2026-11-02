# Harmonie Mutuelle — Context
_Consolidé : 2026-09-28 — 3 fichiers traités_

## Résumé Exécutif
Client Starburst actif (Galaxy). Dernier point le 01/07/2026 sur un use case OLAP (WarpSpeed vs Apache Pinot) : sizing cluster M à 320 vCPU présenté, POC convergé sans infrastructure supplémentaire. Contrat de 216 vCPU stable (~213.5 vCPU/j), renouvellement à préparer pour le 30 octobre 2026. Point de vigilance signalé sur la migration Business Objects → Superset (dette technique potentielle). _(synthèse générée — à vérifier)_

## Pipeline
- **Stage** : — → [[Harmonie Mutuelle.md]]
- **ARR** : — (à compléter) → [[Harmonie Mutuelle.md]]
- **Close date** : — → [[Harmonie Mutuelle.md]]
- **Opportunité** : — (lien SFDC) → [[Harmonie Mutuelle.md]]

## Dernière interaction
- 2026-07-01 — [[2026-07-01 - Harmonie Mutuelle - OLAP Use Case WarpSpeed Sizing.md]]
- "Pascal Gasp to envoyer les slides à El Bachir : deck OLAP use case WarpSpeed sizing + deck nouveautés v4.8.0"

## Open Action Items
- _aucune donnée trouvée_ (pas de `- [ ]` dans les fichiers)

## Points de blocage
- "Bachir alerte sur les risques du lift & shift BO → Super 7 : [...] Si la logique métier reste dans l'UI, elle doit être re-portée à chaque changement de front → dette technique" → [[2026-07-01 - Harmonie Mutuelle - OLAP Use Case WarpSpeed Sizing.md]]
- "Action : Renouveler à l'identique (216 vCPU) — aucun risque de saturation." → [[2026-06-25 - Analyse Consommation vCPU.md]]

## Milestones
- Renouvellement : 30 octobre 2026 — [Opportunité SFDC](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000ByqzwYAB/view) → [[2026-06-25 - Analyse Consommation vCPU.md]]
- "Critical decision from COSSI DataLab: Disconnect from legacy DataLab V1 by September (pre-prod) and October (prod), enabling Starburst version upgrades" → [[2026-06-19 Point Harmonie & Starburst - Intégration SuperSet.md]]

## Stack Technique
- Contrat : 216 vCPU — Licence L-3848 → [[2026-06-25 - Analyse Consommation vCPU.md]]
- Environnements : prd (128 vCPU fixe), int (36 moy.), hpd (26 moy.), rec (24 moy.) → [[2026-06-25 - Analyse Consommation vCPU.md]]
- Consommation stable ~213.5 vCPU/j — pas d'overage détecté → [[2026-06-25 - Analyse Consommation vCPU.md]]
- "Running Starburst version 435E5 on OpenShift bare metal infrastructure with PostgreSQL backends and Hive Metastore" → [[2026-06-19 Point Harmonie & Starburst - Intégration SuperSet.md]]
- "Architecture includes Iceberg framework on S3 storage for performance optimization, with replication between Tours and Nancy datacenters" → [[2026-06-19 Point Harmonie & Starburst - Intégration SuperSet.md]]
- Sizing WarpSpeed proposé : cluster M, 9 workers × 32 vCPU / 128 GB RAM = 320 vCPU → [[2026-07-01 - Harmonie Mutuelle - OLAP Use Case WarpSpeed Sizing.md]]
- Projet Superset ↔ Starburst : inbound Mathieu WINGEL, call technique Pascal à organiser → [[Harmonie Mutuelle.md]]

## Matrice RACI locale
_aucune donnée trouvée_

## Fichiers récents (30j)
_aucune donnée trouvée_ (dernier fichier daté : 2026-07-01, hors fenêtre 30j depuis le 2026-09-28)
