## Résultats Clés

Pascal Gasp a présenté deux solutions principales à BNP Paribas : l'utilisation de Power BI Gateway pour contourner les limitations de connexion directe à Power BI Report Server, et la nouvelle plateforme conversationnelle Aida permettant d'interroger les données via LLM avec traçabilité complète 12. Microsoft refuse de développer un connecteur natif pour Report Server, obligeant à explorer des alternatives 3. La migration SAS est également à l'étude avec une approche progressive basée sur les Data Products 45.

## Décisions et Accords

- Power BI Gateway : Solution technique validée fonctionnant en rebond via un service on-premise avec connecteur Starburst natif et support SSO 167
- Contrainte de sécurité : Les données transiteront par Azure, nécessitant une évaluation des risques pour les données sensibles transverses 89
- Approche migration SAS : Adoption d'une trajectoire progressive en 4 étapes plutôt qu'un Big Bang, utilisant les connecteurs Starburst 51011
- Data Products : Prérequis confirmé pour l'implémentation d'Aida, permettant la contextualisation métier des données 21213

## Points Clés Techniques

### Power BI Gateway

- Architecture en rebond : Power BI → Gateway → Starburst, avec authentification utilisateur préservée 16
- Utilise le connecteur ODBC sous-jacent, fonctionne comme Power BI Desktop en Direct Query 7
- SSO désormais intégré suite à révision récente (1-2 mois) 67

### Aida - Agent Conversationnel

- Interface conversationnelle en marque blanche remplaçant l'interface Starburst standard 141516
- Traçabilité complète : affiche le schéma utilisé, les requêtes SQL générées, les Data Products interrogés et le raisonnement étape par étape 141718
- Gestion des profils utilisateurs avec habilitations et périmètres de données respectés 1516
- Support multi-agents avec possibilité d'ajouter des skills et connexions MCP (CRM, Internet) 1920
- Capacité d'analyse graphique (fonctionnalité en cours de stabilisation) 202122

### Data Products et Enterprise Context Layer

- Architecture en 3 composants : Description (Data Catalog), Définition technique (vues/tables), Implémentation (Starburst) 2324
- Synchronisation bidirectionnelle via API entre Starburst et outils externes (DBT, Data Catalog) 252627
- Documentation enrichie automatiquement par LLM à partir des colonnes et descriptions 2829
- Permet la traçabilité de consommation des Data Products 30

### Intégration LLM

- Déclaration des LLM comme data sources avec gestion des habilitations par rôle 133132
- Choix du modèle LLM par Data Product pour spécialisation métier 2829
- Exécution avec les droits de l'utilisateur connecté, visible dans Query Overview 17

## Architecture Actuelle BNP Paribas

- Tableau : Connecteur installé et fonctionnel malgré quelques problèmes de connexion sporadiques 3334
- Données : Tables construites via Spark sur Hive, stockées en HDFS et interrogées via Starburst 935
- Catalogue : Pas de catalogue central unique, étude en cours entre Starburst et Ataccama 25
- Power BI : Pas encore de Report Server déployé ni d'utilisateurs actifs 36
- LLM : Connexion LLM déjà en cours de déploiement sur Ataccama 37

## En Attente de Confirmation

- Aida : Disponibilité dans l'offre managée BNP Paribas - tests prévus à partir du 11 mai sur plateforme sandbox 383940
- Risque données sensibles : Évaluation nécessaire pour le transit via Azure tenant BNP avec Power BI Gateway 89
- Connecteur SAS : Statut exact du connecteur SAS-Starburst (développé par Mage en open source, intégration en cours) 4
- Connecteur ODBC : Optimisations en cours avec les équipes Starburst suite aux retours d'Olivier Bénard sur connexion SAS-Oracle 4142

## Cas d'Usage Migration SAS

### Trajectoire Progressive en 4 Étapes

1. Phase 1 : Connecter Starburst entre SAS et fichiers SAS via connecteur Starburst, éliminer le moteur SAS Compute 43
2. Phase 2 : Créer une couche d'abstraction (vues/Data Products) au-dessus des fichiers SAS pour découpler consommation et stockage 5
3. Phase 3 : Migration progressive des fichiers SAS vers S3 via moteur LLM ou bulk select 10
4. Phase 4 : Élimination progressive des programmes SAS réglementaires restants 11

### Cas Cardiff (Olivier Bénard)

- Migration Oracle obsolète → S3 avec Starburst comme couche intermédiaire 4144
- Travail en cours avec équipes Starburst sur optimisation connecteur ODBC 42
- Gains de coûts sur licences Oracle et capacité de stockage 41

## Contexte Projet Migration BNP Paribas

- Périmètre : Métiers Risque principalement 4546
- Complexité : Migration technique, fonctionnelle et organisationnelle - au-delà du seul SAS 4547
- Usages actuels : Python sur postes, VBA, pas uniquement SAS 47
- Timeline : 3 ans, actuellement en phase d'étude 4548
- Précédent : Migration SAS 9.6 vers Prométhée réussie il y a quelques années, plus cadrée 46
- Présentation prévue : Radu présente Starburst aux métiers demain (contexte intégration écosystème) 4950

## Actions à Suivre

- Pascal Gasp : Envoyer les slides sur la trajectoire migration SAS à Radu 115051
- Radu : Transférer le lien du Club Utilisateur sur PC personnel pour inscription 52
- Radu : Présenter Starburst aux métiers demain (intégration écosystème, Data Products) 4950
- Radu : Discuter avec Jean-Philippe et Laurent Raimbourg sur opportunité démonstration migration SAS 4553
- Radu : Se renseigner sur Power BI Gateway et évaluation des risques données sensibles 89
- Équipe BNP : Étudier l'utilisation des Data Products et leur gestion via API 3054

## Prochaines Étapes

- 11 mai : Début des tests Aida sur plateforme sandbox BNP Paribas 3839
- Semaine prochaine : Démonstration Laurent Raimbourg potentielle sur migration SAS 53
- Point de suivi possible avec Pascal et Thierry si intérêt confirmé des métiers sur migration SAS 50
- Club Utilisateur Starburst : invitation envoyée, inscription en attente 4052