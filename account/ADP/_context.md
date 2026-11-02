# ADP — Context
_Consolidé : 2026-09-28 — 7 fichiers traités_

## Résumé Exécutif
ADP est un prospect actif Enterprise (~$250,000/an ARR cible) sur une migration Synapse → Starburst, sans POC ni licence actifs à date. Le 17/09/2026, une présentation solution + démo live a été tenue avec l'équipe Digital & Data d'ADP ; un questionnaire de sizing/coûts est en cours d'envoi et une session de suivi sur Data Products/IA (AIDA) est à caler. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : 🟡 Prospect actif — pas d'abonnement → [[ADP.md]]
- **ARR cible** : ~$250,000/an → [[ADP.md]]
- **Opportunité** : Migration Synapse → Starburst → [[ADP.md]]
- **Volume** : SPA 1 TB/jour, 2 000 utilisateurs Power BI → [[ADP.md]]

## Dernière interaction
- 2026-09-17 — [[2026-09-17 - Présentation Solution Starburst Hybridation Données.md]]
- "Thierry / Starburst à envoyer à ADP un questionnaire de sizing/coûts"

## Open Action Items
- _aucune donnée trouvée_ (pas de `- [ ]` dans les fichiers récents)

## Points de blocage
- Sizing Synapse migration livré le 4 mai 2026 — suivi en attente de Yann pour confirmation réception et next step → [[ADP.md]]
- Ali soulève un point d'attention : distinction usages transactionnels (postops) vs analytiques — Pascal confirme la possibilité de vues matérialisées en mode delta, avec une gouvernance à définir (fréquence de rafraîchissement selon criticité) pour ne pas risquer d'impacter la prod → [[2026-09-17 - Présentation Solution Starburst Hybridation Données.md]]

## Milestones
- Ali demande un exercice de chiffrage concret (types de données, volumes, coût estimé) avant d'aller plus loin — Thierry confirme l'envoi d'un questionnaire de sizing. Une session de suivi (~1h) est à caler la semaine prochaine avec Adrien, Alexandre, Ghislaine et Alice côté ADP → [[2026-09-17 - Présentation Solution Starburst Hybridation Données.md]]
- Qualifier le feedback CTO et définir le scope d'un éventuel POC → [[2026-05-15 - Homerun Update Migration Synapse.md]]

## Stack Technique
- Migration Synapse → Starburst — segment Enterprise ENT Named Subsidiary → [[ADP.md]]
- Sizing livré 4 mai 2026 — contact : Yann → [[ADP.md]]
- Pas de POC ni de licence actifs à date → [[ADP.md]]
- Sources de données ADP : mix Oracle, PostgreSQL, SQL Server, fichiers Excel/CSV, API → [[2026-09-17 - Présentation Solution Starburst Hybridation Données.md]]
- Pas de connecteur SAP ECC/BW natif chez Starburst — Pascal recommande, pour SAP spécifiquement, un pipeline intermédiaire vers le data lake plutôt qu'un connecteur dédié (documentation SAP fermée) ; un connecteur sur-mesure reste possible si le volume de données le justifie (référence : connecteur Informix développé en ~1,5 semaine) → [[2026-09-17 - Présentation Solution Starburst Hybridation Données.md]]
- Démo live Pascal : fédération Starburst sur un cluster unique interrogeant Oracle + SQL Server + S3 en une seule requête ; gestion de profils utilisateurs (BIAC — sécurité au niveau colonne/ligne, data masking, référence client CNAM) ; vues matérialisées (requête passée de 11s à <1s) ; format Iceberg (time travel, snapshotting, rétention par défaut 7 jours) → [[2026-09-17 - Présentation Solution Starburst Hybridation Données.md]]
- Modèle commercial : abonnement, contrats initiaux de 3 ans facturés annuellement, coût basé sur le nombre de vCPU (coordinateur + workers) par cluster (prod/préprod/dev) → [[2026-09-17 - Présentation Solution Starburst Hybridation Données.md]]
- Architecture hybride nécessite deux clusters Starburst (un on-prem, un cloud), ce qui augmente légèrement les coûts mais apporte des garanties de sécurité → [[2026-04-24 - Personnal note du meeting avec Yann.md]]
- Questionnaire détaillé pour identifier les workloads et dimensionner le cluster → [[2026-04-24 - Personnal note du meeting avec Yann.md]]
- Ce document récapitule le sizing proposé pour les trois environnements (DEV, UAT, PROD) → [[2026-05-04 adp_sizing_recap.md]]

## Matrice RACI locale
- Interlocuteur ADP (suivi sizing) : Yann → [[ADP.md]]
- AE Starburst : Thierry Salmon-Legagneur → [[ADP.md]]
- SA Starburst : Pascal Gasp → [[ADP.md]]
_(synthèse générée — à vérifier, si non vide)_

## Fichiers récents (30j)
[[2026-09-17 - Présentation Solution Starburst Hybridation Données.md]]
