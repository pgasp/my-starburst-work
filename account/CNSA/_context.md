# CNSA — Context
_Consolidé : 2026-09-28 — 3 fichiers traités_

## Résumé Exécutif
CNSA est en pipeline ouvert (opportunité "CNSA - Head of Data", pas d'abonnement actif). Le projet POC s'oriente vers un cas d'usage statistique (traitement de fichiers XML MDPH), mais la dernière réunion (26/03) a révélé un besoin de recadrage stratégique côté client après une réunion de lancement POC élargie à 30 participants au lieu de 3-4 prévus. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : 🟡 Open Pipeline → [[CNSA.md]]
- **Opportunité** : CNSA - Head of Data → [[CNSA.md]]
- **Abonnement actif** : Non → [[CNSA.md]]
- **SFDC** : [CNSA - Head of Data](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000S7Zc1YAF/view) → [[CNSA.md]]

## Dernière interaction
- 2026-03-26 — [[2026-03-26 Point sur POC projet Statistiques.md]]
- "CNSA's previous POC launch meeting with statistics director was unexpectedly large with 30 attendees instead of planned 3-4, requiring strategy reassessment."

## Open Action Items
- [ ] Mehdi Gabbas to coordinate with the statistics director on project strategy and use case definition → [[2026-03-26 Point sur POC projet Statistiques.md]]
- [ ] Mehdi Gabbas to prepare a clear use case and value proposition demonstration for next meeting → [[2026-03-26 Point sur POC projet Statistiques.md]]
- [ ] Thierry Salmon-Legagneur and Pascal to prepare demonstration with XML-to-JSON conversion and use case example → [[2026-03-26 Point sur POC projet Statistiques.md]]
- [ ] Thierry Salmon-Legagneur to send calendar invitation for April 15 meeting at 10:30-11:30 AM → [[2026-03-26 Point sur POC projet Statistiques.md]]

## Points de blocage
_aucune donnée trouvée_

## Milestones
- Follow-up Meeting: March 25th at 2 PM to review POC decision and technical integration requirements → [[2026-03-10 Échange technique CNSA <> Starburst.md]]
- Team to schedule follow-up meeting for April 15th at 10:30 AM (extended to 1 hour for potential demo) → [[2026-03-26 Point sur POC projet Statistiques.md]]

## Stack Technique
- Sources : PostgreSQL (actuel) + nouvelle plateforme OVH avec S3 → [[2026-03-26 Point sur POC projet Statistiques.md]]
- Pipeline actuel : XML (MDPH) → ODS → DataWarehouse → DataMart → [[2026-03-26 Point sur POC projet Statistiques.md]]
- Starburst nécessite JSON/Parquet — XML MDPH doit être converti en préprocessing → [[2026-03-26 Point sur POC projet Statistiques.md]]
- Use case : couche SQL + predictive modeling pour utilisateurs non-techniques → [[2026-03-26 Point sur POC projet Statistiques.md]]
- Minimum 2 environments (prod/pre-prod) requiring 128 vCPUs total → [[2026-03-10 Échange technique CNSA <> Starburst.md]]
- Currently deployed at CNAM for big data platform and SNDES data extraction (DEMEX) → [[2026-03-10 Échange technique CNSA <> Starburst.md]]

## Matrice RACI locale
- Contact CNSA / Responsable Données : Mehdi Gabbas → [[CNSA.md]]
- AE Starburst : Thierry Salmon-Legagneur → [[CNSA.md]]
- SA Starburst : Pascal Gasp → [[CNSA.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (fichiers > 30j)
