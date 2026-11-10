# Caisse des Dépôts — Context
_Consolidé : 2026-11-10 — 4 fichiers traités_

## Résumé Exécutif
Caisse des Dépôts est un prospect en pipeline ouvert (stade M0 Meeting Set, opportunité « Cloudera takeout », close date 31 déc. 2026, ARR non renseigné). La dernière note datée est le questionnaire de discovery Cloudera du 10/07, sans compte rendu d'interaction ultérieur dans le dossier. Aucun point de blocage relevé dans les notes. _(synthèse générée — à vérifier)_

## Pipeline
- **Stage** : 🟡 Open Pipeline — M0 Meeting Set → [[Caisse des Dépôts.md]]
- **ARR** : — → [[Caisse des Dépôts.md]]
- **Close date** : 31 déc. 2026 → [[Caisse des Dépôts.md]]
- **Opportunité** : Caisse des Dépôts — Cloudera takeout — [Caisse Des Dépôts](https://starburstdata.lightning.force.com/lightning/r/Account/0011U00001c6sH6QAI/view) → [[Caisse des Dépôts.md]]

## Dernière interaction
- 2026-07-10 — [[2026-07-10 - Questionnaire Discovery Cloudera.md]]
- _aucune donnée trouvée_ (pas de section Action Items / Meeting Summary)

## Open Action Items
_aucune donnée trouvée_ (actions des notes du 07/07 et du 08/07 ignorées : sources de plus de 90 jours)

## Points de blocage
_aucune donnée trouvée_

## Milestones
_aucune donnée trouvée_

## Stack Technique
- 2 clusters Cloudera physiques avec **Impala** pour les requêtes interactives → [[2026-07-07 - Échange CDC Starburst.md]]
- Stack : Hadoop, Spark, MySQL, Tableau, Azure, Dremio → [[2026-07-07 - Échange CDC Starburst.md]]
- **Trino** comme moteur SQL open source avec optimisations enterprise (cost-based optimizer, attribute-based access control) → [[2026-07-07 - Échange CDC Starburst.md]]
- Data federation, cross-cloud analytics, data products, conversational AI avec propagation des droits → [[2026-07-07 - Échange CDC Starburst.md]]
- Exploration en cours côté CDC : Trino testing + adoption Iceberg comme prérequis à la modernisation → [[2026-07-07 - Échange CDC Starburst.md]]
- 6. Starburst a présenté : Trino open source enterprise, data federation, data products, conversational AI, migration non-disruptive sur HDFS existant → [[2026-07-08 - Research Brief.md]]
- **Action :** Préparer le dossier ROI/TCO pour septembre — case studies BNP ITG + Arkéa + CA, sizing Impala → Trino, coût cluster Cloudera vs SEP on Outscale → [[2026-07-08 - Research Brief.md]]
- **Accroche :** Migration non-disruptive sur HDFS existant + souveraineté (Outscale) + Dataiku natif sur Trino → [[2026-07-08 - Research Brief.md]]
- | 🔴 1 | Export Cloudera Manager CPU/RAM par service — 30 jours | Jafar + Thibaud | Source principale pour le sizing Trino — sans ça, tout est estimé | → [[2026-07-10 - Questionnaire Discovery Cloudera.md]]
- | 🔴 2 | Topologie des clusters (nb nœuds, vCPUs, RAM par rôle) | Djaffar Belaid + Jafar | Dimensionnement infrastructure SEP | → [[2026-07-10 - Questionnaire Discovery Cloudera.md]]
- | 🟡 4 | Métriques Impala (requêtes/jour, concurrence peak) | Djaffar Belaid | Sizing concurrence Trino | → [[2026-07-10 - Questionnaire Discovery Cloudera.md]]
- **Use case principal** : Cloudera takeout — 2 clusters Cloudera physiques avec Impala (requêtes interactives), upgrade 7.3.2 LTS en cours, décommissionnement potentiel à l'étude → [[Caisse des Dépôts.md]]
- **Stack data** : Cloudera + Impala + Hadoop + Spark · Dataiku (AI/ML sur Outscale souverain) · Tableau · Microsoft Azure · Dremio · MySQL → [[Caisse des Dépôts.md]]
- | **Produit évalué** | SEP (Trino / remplacement Impala) | → [[Caisse des Dépôts.md]]

## Matrice RACI locale
- Sponsor / interlocuteur principal : Guillaume Charrasse — Big Data Specialist : Djaffar Belaid → [[2026-07-07 - Échange CDC Starburst.md]]
- Ressources infra / coûts (métriques Cloudera, données de coûts) : Jafar, Thibaud → [[Caisse des Dépôts.md]]
- AE Starburst : Thierry Salmon-Legagneur — SDR Starburst : Sacha Bertrand — SA Starburst : Pascal Gasp → [[Caisse des Dépôts.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
_aucune donnée trouvée_
