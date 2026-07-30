# SG — Context
_Consolidé : 2026-07-02 — 4 fichiers traités_

## Pipeline
- **Statut** : 🟢 Client actif SEP via GTS COE (~800 vCPU, ~64 clusters) → [[SG.md]]
- **ARR** : $200,000 (jan. 2026 vérifié SFDC mai 2026) → [[SG.md]]
- **Pipeline expansion** : POC SG Assurance ingestion Snowflake mi-2026 → [[SG.md]]

## Dernière interaction
- 2026-05-18 — [[2026-05-18 - Echange SG Assurances.md]]
- "Réunion relance SG Assurances — projet migration Lucide → Snowflake. Follow-up technique semaine du 2 juin avec Mathieu Bolloré + Venkata."

## Open Action Items
- [ ] Damien Petithory — Préparer description détaillée des flux d'ingestion (600 jobs/jour) + périmètre POC → [[2026-05-18 - Echange SG Assurances.md]]
- [ ] Damien Petithory — Informer Mathieu Bolloré + Venkata (GTE) lors du point mercredi → planifier réunion cadrage semaine 2 juin → [[2026-05-18 - Echange SG Assurances.md]]
- [ ] Christophe Xavier — Vérifier utilisation vCPU actuelle via télémétrie → [[2026-05-18 - Echange SG Assurances.md]]
- [ ] Pascal + Christophe — Préparer proposition accompagnement basée sur sizing fourni par Damien → [[2026-05-18 - Echange SG Assurances.md]]

## Contexte technique
- Architecture : Lucide (datalake Cloudera on-prem) + UQE (API interne Starburst/Trino à la demande) → [[SG.md]]
- Migration Snowflake en cours (Retail) — SG Assurance : 600 jobs/jour à migrer → [[SG.md]]
- Technologie groupe : Databricks (AI/ML), Snowflake (Retail DWH), Cloudera Lucide (on-prem) → [[SG.md]]
- SG Assurance déjà client Starburst via GTS (usage limité : Kevin + Xavier via API UQE) → [[SG.md]]
- ⚠️ Opportunités CIB et Enterprise Architect : Perdu/Disqualifié → [[SG.md]]
- Entité prioritaire 2026 : SG Assurance (POC ingestion Lucide → Snowflake via Starburst) → [[SG.md]]

## Fichiers récents (30j)
_aucune donnée trouvée_ (fichiers > 30j)
