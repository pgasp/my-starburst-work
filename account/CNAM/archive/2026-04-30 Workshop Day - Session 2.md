## Résultats Clés

Starburst permet de fédérer des clusters décentralisés avec une couche d'interopérabilité uniforme, où chaque domaine métier reste propriétaire de ses données et contrôle sa sécurité 12. La démo finale a montré Aida, l'agent conversationnel IA, capable d'analyser des données de fraude de transporteurs en temps réel, d'exécuter des requêtes SQL automatiquement, de générer des analyses graphiques et de proposer des investigations supplémentaires 345. L'implémentation complète des Data Products pour cette démo a été réalisée en 20 minutes 6.

## Décisions Prises

- Architecture décentralisée obligatoire : Ne pas créer un cluster Starburst centralisé unique, mais déployer plusieurs clusters fédérés par domaine métier ou entité réglementaire 278
- Partage au niveau Data Product uniquement : Ne jamais partager directement des tables entre clusters pour éviter les dépendances techniques ; seules les couches métier (vues ou Data Products) doivent être exposées 91011
- Qualité des données préalable : Identifier et travailler d'abord sur des use cases avec des données de qualité maîtrisée avant de déployer l'IA conversationnelle 121314
- Approche itérative : Commencer par des projets limités et pertinents plutôt que de transformer l'ensemble de l'infrastructure d'un coup 15

## Architecture et Capacités Techniques

### Fédération de Clusters

- Principe de souveraineté : Chaque cluster est maître de ses données et définit ses propres politiques de sécurité 1617
- Couche d'interopérabilité : Tous les clusters parlent le même langage (SQL standard) avec le même connecteur, éliminant la complexité multi-connecteurs 1819
- Compute de proximité : Les calculs s'exécutent localement sur chaque cluster, seuls les résultats filtrés transitent sur le réseau 202122
- Propagation de l'identité : Support de Kerberos, LDAP, OpenID Connect avec propagation des tokens d'authentification entre clusters 232425

### Gestion de la Sécurité

- Contrôle granulaire par cluster : Chaque propriétaire de domaine crée ses rôles spécifiques et les mappe avec les groupes AD/LDAP 2627
- Héritage des droits source : Starburst ne peut jamais donner plus de droits que ceux définis dans le système source 2728
- Sécurité multi-niveaux : Filtrage au niveau du Data Product avant transfert, garantissant que seules les données autorisées sortent du périmètre 2029
- Traçabilité complète : Chaque requête est tracée avec l'identité de l'utilisateur jusqu'au système source (ou jusqu'à Starburst selon la configuration Kerberos) 30

### Data Products et Catalogue Sémantique

- Trois composantes : Documentation (métadonnées enrichies), définition (logique métier), implémentation (exécution runtime par Starburst) 31
- Génération automatique de documentation : Utilisation de LLM pour analyser les tables et générer automatiquement les descriptions des datasets et colonnes 323334
- Technologie agnostique : Les Data Products peuvent être définis via DBT, Python, pipelines externes, puis exécutés par Starburst 31
- Catalogue décentralisé : Chaque entité maintient son propre catalogue local, avec un catalogue d'entreprise fédéré pour le partage cross-domaines 3536

## IA Conversationnelle : Aida

### Capacités Démontrées

- Interrogation en langage naturel : Transformation automatique de questions métier en requêtes SQL optimisées 434
- Analyse contextuelle : Identification automatique des Data Products pertinents, exécution des requêtes, analyse des résultats avec observations et impacts financiers 4
- Visualisations automatiques : Génération de graphiques avec analyse de conformité sans configuration préalable 37
- Suggestions d'investigation : Proposition automatique de pistes d'analyse complémentaires basées sur les résultats obtenus 5

### Architecture et Sécurité

- Respect des droits utilisateur : L'agent IA hérite des permissions de l'utilisateur connecté ; si un utilisateur marketing n'a pas accès aux noms de clients, le LLM ne les voit pas non plus 3839
- Modèles LLM configurables : Support de modèles propriétaires ou open-source via OpenAI API, avec système d'habilitation granulaire par rôle 404142
- Contexte personnalisable : Prompts système configurables par LLM, par groupe de travail et par requête 4041
- Garde-fous programmables : Possibilité de définir des contraintes (ex: minimum 5 résultats pour éviter la réidentification) et des règles métier dans le contexte 4344

### Interface Utilisateur

- Marque blanche : Interface conversationnelle customisable, déployable sans logo Starburst 45
- Profils utilisateur : Contexte automatiquement réduit aux Data Products accessibles selon le profil 4546
- Studio de configuration : Outil de pré-configuration des chats par rôle métier (CFO, marketing, etc.) avec périmètres et modèles LLM spécifiques 47
- Protocole MCP : Exposition des Data Products via Model Context Protocol pour intégration dans des agents IA externes 484950

### Extensions Fonctionnelles

- Actions personnalisées : Génération de rapports PDF, exports, intégrations avec systèmes tiers 4951
- Enrichissement externe : Moteurs MCP pour recherche Internet, consultation de catalogues, scoring de risque, etc. 49
- Skills métier : Possibilité d'ajouter des compétences spécialisées (forecast, corrélation, détection d'anomalies) appliquées automatiquement après analyse 51
- Upload de fichiers : Support CSV pour enrichissement ou mapping de données ad-hoc 49

## Cas d'Usage : Détection de Fraude Transporteurs

### Données Utilisées

- Trois tables sources : Traces GPS des transporteurs, prescriptions médicales scannées, remboursements sur clé USB 5253
- Data Products créés : Domaine CNAM avec deux datasets (soins médicaux/justificatifs et situation GPS) 5354
- Temps de mise en œuvre : 20 minutes pour créer l'ensemble des Data Products à partir des données brutes 6

### Résultats de la Démo

- Identification des fraudeurs : Requête "Donne-moi les cinq facteurs les plus numéros de facture et la distance" avec analyse automatique des transporteurs suspects 434
- Investigation approfondie : Audit automatique des cinq transporteurs suspects avec détection des incohérences 5556
- Qualité des résultats : Taux de détection de 100% sur les fraudeurs dans le jeu de données test 6

## Passage à l'Échelle

### Modèle d'Architecture Entreprise

- Clusters par entité : Chaque département/filiale/domaine métier opère son propre cluster avec cycle de vie autonome 3557
- Catalogue fédéré : Catalogue d'entreprise central pour la découverte et la contractualisation des Data Products cross-domaines 3536
- Contract Manager : Workflow de publication/consommation avec gestion des habilitations et propagation automatique des politiques de sécurité 3658
- Stargate : Composant permettant de composer des Data Products à partir de sources multiples sans copie de données 58

### Exemples Clients

- BNP Paribas : ~20 filiales utilisant Starburst avec architecture fédérée 59
- Cardiff : Déploiement complet en 18 mois avec Data Products et premiers use cases IA en 5-6 mois 59
- CCF : Installation Starburst en 3 mois, Data Products en 2 mois supplémentaires, puis IA opérationnelle 59
- Crédit Agricole : Projet de marketplace cross-entités avec modèle décentralisé 3557

## Questions en Suspens

- Gestion des quotas tokens : Interface de pilotage de consommation prévue, mais mécanisme de seuils/limites à confirmer 42
- Documentation automatique sur tables : Actuellement limité aux vues/Data Products, extension aux tables en cours de réflexion 33
- Intégration Data Galaxy : Arbitrage entre pilotage complet par Starburst vs intégration hybride à définir selon contexte client 34
- Garde-fous avancés : Fonctionnalités de sécurité additionnelles (contraintes de résultats minimum, filtres contextuels) en développement 4445

## Actions à Suivre

- Identification use cases prioritaires : Sélectionner des cas d'usage avec données de qualité maîtrisée et forte valeur métier 121460
- POC détection fraude : Mise en place d'un proof of concept sur la plateforme Big Data avec données structurées existantes 61
- Présentation management : Démonstration "effet waouh" aux directions avec données qualifiées pour obtenir le sponsoring 6263
- Architecture technique : Définir le plan d'installation sur plateforme SDF standard avec gestion des multiples authentifications (Kerberos, LDAP, OpenID) 64
- Modélisation Data Products : Travailler sur la couche sémantique et la création des premiers Data Products avant déploiement IA 1314

## Prochaines Étapes

- Sortie Aida marque blanche : Version conversationnelle customisable prévue fin mai 65
- Studio de configuration : Outil de pré-configuration des contextes IA par rôle en développement 47
- Agrégation automatique : Élimination du choix manuel des Data Products, sélection automatique par contexte utilisateur 4647
- Envoi documentation : Transmission des slides de présentation à tous les participants invités 66