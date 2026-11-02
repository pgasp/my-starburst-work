# SG — Context
_Consolidé : 2026-09-28 — 4 fichiers traités_

## Résumé Exécutif
SG est client Starburst actif via GTS COE (SEP/UQE, ~800 vCPU / ~64 clusters) avec un ARR de $200,000 (jan. 2026). L'entité prioritaire 2026, SG Assurance, prépare un POC d'ingestion Lucide → Snowflake (600 jobs/jour) suite à la réunion de relance du 18 mai 2026, avec une réunion de cadrage prévue début juin. Risques identifiés : dépendances cross-use-case cachées et risque de sous-estimation budgétaire faute de détails architecturaux. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : 🟢 Client actif (SEP via GTS) → [[SG.md]]
- **vCPU groupe** : ~800 vCPU / ~64 clusters (géré par GTS COE) → [[SG.md]]
- **ARR** : $200 000 *(SFDC vérifié mai 2026)* → [[SG.md]]
- **Opportunités** : SG - Enterprise Data Architect (Perdu), SG CIB - Replace Farms and Spark (Perdu), SG CIB - UQE (Disqualifié) → [[SG.md]]

## Dernière interaction
- 2026-05-18 — [[2026-05-18 - Echange SG Assurances.md]]
- "Damien Petithory : Préparer description détaillée des flux d'ingestion (600 jobs/jour) + périmètre POC pour sizing"

## Open Action Items
- [ ] Damien Petithory : Préparer description détaillée des flux d'ingestion (600 jobs/jour) + périmètre POC pour sizing → [[2026-05-18 - Echange SG Assurances.md]]
- [ ] Damien Petithory : Informer Mathieu Bolloré + Venkata (GTE) lors du point mercredi prochain → planifier réunion de cadrage semaine 2 juin → [[2026-05-18 - Echange SG Assurances.md]]
- [ ] Christophe Xavier : Vérifier utilisation vCPU actuelle via télémétrie (marge disponible dans le contrat) → [[2026-05-18 - Echange SG Assurances.md]]
- [ ] Pascal Gasp + Christophe Xavier : Préparer proposition d'accompagnement basée sur sizing fourni par Damien → [[2026-05-18 - Echange SG Assurances.md]]
- [ ] Équipe élargie : Clarifier prérequis techniques (ouvertures réseau, paramétrages, autorisations) pour lancement POC → [[2026-05-18 - Echange SG Assurances.md]]

## Points de blocage
- "risque de découvrir tardivement des dépendances cross-use-case" → [[2026-05-18 - Echange SG Assurances.md]]
- "Risque de rigidité si le POC nécessite des configurations non standard" → [[2026-05-18 - Echange SG Assurances.md]]
- "Budget migration : estimation en cours pour fin juillet — risque de sous-estimation si détails architecturaux manquants" → [[2026-05-18 - Echange SG Assurances.md]]

## Milestones
- Début juin — Réunion de cadrage (Taki Kadiri, Damien Petithory, Pascal, Christophe Xavier, Mathieu Bolloré, Venkata) → [[2026-05-18 - Echange SG Assurances.md]]
- Mi-juin — Lancement potentiel du POC (après réception proposition Starburst) → [[2026-05-18 - Echange SG Assurances.md]]
- Juillet 2026 — Finalisation chiffrage pour budgétisation migration Snowflake → [[2026-05-18 - Echange SG Assurances.md]]
- Sept–Nov 2026 — Clarification détails architecture technique (gouvernance, droits, flux réseau) → [[2026-05-18 - Echange SG Assurances.md]]

## Stack Technique
- Architecture : Lucide (datalake Cloudera on-prem) + UQE (API interne Starburst/Trino à la demande) → [[SG.md]]
- Migration Snowflake en cours (Retail) — SG Assurance : 600 jobs/jour à migrer → [[SG.md]]
- Technologie groupe : Databricks (AI/ML), Snowflake (Retail DWH), Cloudera Lucide (on-prem) → [[SG.md]]
- SG Assurance déjà client Starburst via GTS (usage limité : Kevin + Xavier via API UQE) → [[SG.md]]
- Opportunités CIB et Enterprise Architect : Perdu/Disqualifié → [[SG.md]]
- Entité prioritaire 2026 : SG Assurance (POC ingestion Lucide → Snowflake via Starburst) → [[SG.md]]

## Matrice RACI locale
- Contact politique UQE/GTS : Marc Perrin → [[SG.md]]
- Contact actif Best Practices (GTS) : Venkata Bitra → [[SG.md]]
- Product Owner squad technique Lucide & DWH (SG Assurance) : Damien Petithory → [[2026-05-18 - Echange SG Assurances.md]]
- Chef de tribu Data (SG Assurance, depuis fin 2024) : Taki-Eddine Kadiri → [[2026-05-18 - Echange SG Assurances.md]]
- Account Executive Starburst (SG, depuis jan. 2025) : Christophe Xavier → [[2026-05-18 - Echange SG Assurances.md]]
- SE Starburst (SG) : Pascal Gasp → [[2026-05-18 - Echange SG Assurances.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (fichiers > 30j)
