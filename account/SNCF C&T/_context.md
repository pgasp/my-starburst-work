# SNCF C&T — Context
_Consolidé : 2026-09-28 — 4 fichiers traités_

## Résumé Exécutif
SNCF Connect & Tech est client Starburst actif (abonnement SEP, ARR $176,889, contrat jusqu'au 19 jan. 2027, renouvellement à préparer). La dernière interaction (04/06/2026) porte sur la phase 2 de productisation (embarquement des analystes métiers, gouvernance, produit "Pilotage de vente") et l'intérêt pour AIDA. Points de vigilance : sous-consommation vCPU importante (~6% du contrat) et accès non gouvernés (bypass IAM via DataIQ/Iceberg). _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[SNCF C&T.md]]
- **Type de licence** : Starburst Enterprise (SEP) → [[SNCF C&T.md]]
- **ARR** : $176,889 — **TCV** : $389,579 → [[SNCF C&T.md]]
- **Durée** : 24 mois — **Début** : 20 jan. 2025 — **Fin** : 19 jan. 2027 — **Renouvellement** : Jan. 2027 → [[SNCF C&T.md]]
- **SFDC** : [SNCF Connect & Tech by SFEIR/WEnvision](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000002sEZWYA2/view) → [[SNCF C&T.md]]

## Dernière interaction
- 2026-06-04 — [[2026-06-04 - Point Produit Data Andrea Gomes.md]]
- "Christophe Xavier to attend User Group Starburst mardi 9 juin — La Maison des Centraliens, à partir de 16h30 (Andrea envoie l'invitation)"

## Open Action Items
_aucune donnée trouvée_ (fichiers sources > 90j — dernier fichier daté : 2026-06-04)

## Points de blocage
- "risque de sous-consommation majeur à horizon jan. 2027" (~350K vCPU-heures consommées sur 5,8M contractuelles, ~6%) → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- "Risque : connexion bypass les droits Starburst via IAM directement" (DataIQ / montée de version Iceberg) → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- "Lake Formation : infrastructure prête pour pousser les droits AWS → Starburst — en attente d'un produit pilote volontaire pour valider" → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- "Problème en cours : Mathieu Roi (BI) dispose d'accès directs non encadrés → risque de requêtes non optimisées en production" → [[2026-06-04 - Point Produit Data Andrea Gomes.md]]

## Milestones
- "Contrat actuel : modèle consommation vCPU-heure, fin 19 jan. 2027, $176,889 ARR" → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- "AIDA (agent conversationnel) : non incluse dans la licence actuelle. Christophe suggère de l'envisager pour le renouvellement 2027" → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- "Phase 2 (H2 2026 / Q3) : embarquer les analystes métiers sur la même stack (DBT + Starburst)" → [[2026-06-04 - Point Produit Data Andrea Gomes.md]]
- "Produit en cours : Pilotage de vente — premiers utilisateurs prévus mi/fin Q3" → [[2026-06-04 - Point Produit Data Andrea Gomes.md]]
- "Nouveau poste prévu Q3 : Connaissance Client — agrégat complexe" → [[2026-06-04 - Point Produit Data Andrea Gomes.md]]

## Stack Technique
- Déploiement Cloud-only (AWS EKS, VPC SNCF-Connect), via partenaire SFEIR/WEnvision → [[SNCF C&T.md]]
- Deal AWS Private Offer : Y1 $130,500 / Y2 $223,280 + Onboarding $35,800 → [[SNCF C&T.md]]
- Phase 1 terminée : alimentation dashboards Clic via DBT + Starburst → [[2026-06-04 - Point Produit Data Andrea Gomes.md]]
- Phase 2 (H2 2026 / Q3) : embarquer analystes métiers sur DBT + Starburst, cadre gouvernance → [[2026-06-04 - Point Produit Data Andrea Gomes.md]]
- Produit "Pilotage de vente" en finalisation — premiers utilisateurs attendus mi-Q3 → [[2026-06-04 - Point Produit Data Andrea Gomes.md]]
- AIDA intérêt identifié par Andrea — recommandé de commencer par catalogage natif Starburst → [[2026-06-04 - Point Produit Data Andrea Gomes.md]]
- Contact : Lamia BELOUAER + Andrea Gomes (Data Services) + Emmanuel Guidès (Data Plateforme) → [[SNCF C&T.md]]
- Usage identifié : dashboards Qlik/ClickData branchés sur Starburst (Mathieu Roy/Mathieu Biss) → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- DBT pour transformations data (équipe Business Data / Kylian) — remplace Spark → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- Migration tactique IDT : données Postgres/RDS migrées vers S3/Lakehouse (bronze/gold), sans data products formels → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- Équipe DataIQ en test de migration Athena → Starburst → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- DataIQ — montée de version Iceberg : nouvelle version inclut une connexion native Iceberg → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- Vues en mode DEFINER : migration en cours depuis INVOKER → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- Resource Groups : actuellement un groupe global — à décliner par équipe (FinOps) → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]

## Matrice RACI locale
- Contact principal SNCF C&T : Lamia BELOUAER → [[SNCF C&T.md]]
- Account Executive Starburst (depuis janvier 2026, remplace Thierry) : Christophe Xavier → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- SA Starburst dédié : Pascal Gasp → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- Professional Services Starburst (ex-OneVision, migration tactique) : Ravidhu Dissanayake → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- PM Tech Data Platform (SNCF) : Emmanuel GUIDEZ → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
- Data Services Lead (SNCF) : Andrea Gomes → [[2026-06-04 - Point Produit Data Andrea Gomes.md]]
- Ops Data Platform / Infrastructure (SNCF) : Bertrand MOUTEL → [[2026-05-20 - Point de Synchronisation SNCF Connect & Tech.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (fichiers > 30j)
