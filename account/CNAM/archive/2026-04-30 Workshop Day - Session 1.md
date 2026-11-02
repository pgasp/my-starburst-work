## Résultats clés

Starburst a été présenté comme une plateforme de virtualisation de données permettant un accès unifié en SQL à multiples sources hétérogènes (Oracle, SQL Server, fichiers, data lakes), avec des capacités avancées de sécurité (RBAC, masquage de données, Row-Level Security) et une architecture découplée favorisant l'agilité métier 123. La session a mis en évidence les problématiques de performance existantes sur la plateforme actuelle, causées par une configuration sous-optimale et l'absence de partitionnement approprié, avec un engagement de Starburst à accompagner l'optimisation 456. L'approche Data Products a été introduite comme méthode d'urbanisation des données, avec une gouvernance nécessaire pour éviter la prolifération anarchique de vues matérialisées 789.

## Présentation de Starburst

### Origines et positionnement

- Historique : Créé à partir du projet open source Presto développé chez Facebook pour pallier la lenteur d'Hive, puis migration vers Trino (licence Apache) il y a environ 15 ans 210
- Version entreprise : Starburst est la version commerciale au-dessus du moteur open source Trino, garantissant la réversibilité et l'indépendance technologique 1011
- Adoption : Présent dans quasiment toutes les banques françaises et de nombreuses entreprises industrielles (exemple : Géodis au niveau international) 312

### Cas d'usage principaux

- Data federation/virtualisation : Point d'accès unique en SQL masquant la complexité des systèmes sous-jacents, éliminant les processus ETL et les recopies de données 13
- Optimisation des coûts : Gestion de la donnée chaude vs froide, permettant de décharger les data warehouses historiques vers du stockage objet moins coûteux tout en maintenant l'accès unifié 141516
- Découplage compute/stockage : Moteur de calcul pur sans stockage, évitant la croissance linéaire des coûts avec le volume de données (contrairement aux architectures monolithiques) 1718
- Vision holistique : Approche "Data first" permettant de consolider les données de silos applicatifs pour créer de nouveaux usages métier 1920

## Architecture et fonctionnement technique

### Architecture distribuée

- Modèle maître-esclave : Un coordinateur reçoit les requêtes, les optimise, les découpe et les distribue aux workers qui interrogent les systèmes backend 2122
- Scalabilité dynamique : Possibilité d'augmenter à la volée le nombre de workers en fonction de la charge de travail 22
- Configuration actuelle : Cluster de 64 vCPU (2×32), avec des optimisations nécessaires identifiées (mémoire passée de 96 à 128 Go) 2324

### Optimisations de performance

- Cost-based optimizer : Analyse automatique des requêtes pour minimiser la quantité de données traitées 25
- Dynamic filtering : Scan sélectif des données pertinentes plutôt que des tables complètes 2526
- Partitionnement : Essentiel pour les performances, avec migration vers le format Apache Iceberg permettant de modifier les partitions sans retraiter toutes les données 62728
- Mécanismes de caching :
    
    - Vues matérialisées : Pré-calcul périodique des agrégats métier 293031
    - Warp Speed : Indexation sur S3 pour accélérer l'accès aux données du data lake 32
    - Cache de résultats : Évite de re-exécuter les mêmes requêtes 32
    - Table redirection : Mécanisme moins recommandé de copie complète vers S3 2633

### Résultats de performance démontrés

- Requête 1 : 24 millions de lignes (22M fichiers + 1,5M SQL Server + 30 Oracle) traitées en 4 secondes 34
- Requête 2 : 1,51 milliard de lignes (commandes et lignes de commande) agrégées en 11 secondes sur système de fichiers Parquet 2335

## Sécurité et gouvernance

### Authentification et autorisation

- Méthodes d'authentification : Support LDAP, SSO, tokens Kerberos avec propagation pour les environnements réglementés 3637
- Communications sécurisées : Chiffrement SSL entre tous les composants (sources de données ↔ Starburst ↔ clients) 36
- Plateforme userless : Ne stocke pas les utilisateurs, interroge l'annuaire à chaque connexion pour récupérer les groupes et rôles applicables 383940

### Contrôle d'accès granulaire (RBAC)

- Hiérarchie de rôles : Définition de rôles avec héritage et granularité jusqu'au niveau colonne (catalogue → schéma → table → colonne) 414243
- Gestion multi-database cohérente : Avantage majeur de centraliser la sécurité plutôt que de la gérer point à point sur chaque système 4244
- Politique du moins-disant : Les restrictions des systèmes sous-jacents restent applicables même si Starburst autorise l'accès 44
- Sélection de rôle : L'utilisateur choisit le rôle actif lors de la connexion parmi ses rôles disponibles 454647

### Fonctionnalités avancées de sécurité

- Data masking : Masquage de colonnes sensibles en fonction du profil utilisateur, avec exécution au moment du rendu (permettant les jointures sur données masquées) 484950
- Row-Level Security : Filtres automatiques appliqués selon le profil (ex: un conseiller région PACA ne voit que les données PACA) 4851
- Audit complet : Traçabilité de toutes les requêtes avec identification de l'utilisateur et des rôles utilisés 4751

### Limitations identifiées

- Anonymisation : Starburst ne propose pas d'anonymisation complète pour créer des bases de recette désensibilisées (nécessite des outils externes spécialisés) 495253
- Révocation en session : Les droits révoqués dans l'annuaire ne sont appliqués qu'à la prochaine connexion, pas pendant la session active 4045

## Couches sémantiques et découplage

### Découplage technique

- Abstraction technologique : Les utilisateurs n'interagissent qu'avec du SQL standard, indépendamment des technologies sous-jacentes (NoSQL, streaming, etc.) 5455
- Accès unifié : Une seule "grosse base de données" du point de vue utilisateur, masquant la complexité de multiples silos 5657
- Intégration flexible : Consommation possible via l'UI Starburst, Power BI, Tableau, Jupyter, DBT, Python (PyStarburst), ou tout client SQL 585960

### Couches sémantiques (vues métier)

- Définition : Composée de trois éléments : description fonctionnelle, définition technique (code), et exécution dans Starburst 5461
- Découplage du stockage : Les objets métier (ex: "Personne") deviennent indépendants de leur implémentation physique (tables, schémas, technologies) 6162
- Agilité de migration : Possibilité de changer le backend (data warehouse → data lake) sans impacter les consommateurs qui utilisent l'objet métier 6263
- Contrat utilisateur : Signature stable (nom, prénom, adresse, formats) permettant à l'IT d'optimiser l'implémentation (vue simple → vue matérialisée) de manière transparente 2930

### PyStarburst pour Python

- Problématique des DataFrames : En Python standard, les DataFrames sont chargés en mémoire locale, causant des problèmes avec de gros volumes 5960
- Solution PyStarburst : Exécution du calcul côté serveur, seul le résultat final est transmis au client 60

## Data Products et urbanisation

### Concept et gouvernance

- Définition : Tenant logique contenant plusieurs datasets documentés, habilités et gouvernés, représentant un domaine métier 646566
- Ownership : Changement de paradigme avec désignation d'un responsable (Data Product Owner) par domaine métier 8967
- Nécessité de gouvernance : Risque de prolifération anarchique de vues matérialisées si absence d'organisation (comparaison avec les rayonnages d'un magasin) 789

### Approche Bottom-Up vs Top-Down

- Bottom-Up (exploration) : Commencer par des vues exploratoires avant de structurer en Data Products 868
- Top-Down (production) : Urbanisation par domaines métiers avec définition des contrats métier et implémentation IT 6970
- Équilibre nécessaire : Ne pas attendre la perfection pour démarrer, mais avoir une vision stratégique de destination 7172

### Marketplace et exposition

- Marketplace locale : Starburst propose un tenant pour cataloguer les Data Products (pas un catalogue d'entreprise complet) 66
- Endpoint dédié : Possibilité d'exposer uniquement les Data Products via un point d'accès spécifique (utile pour l'Open Data externe) 6773
- Métriques de tracking : Capacité de suivre l'utilisation des Data Products pour identifier ceux qui ne sont pas consommés et nettoyer 73
- Accès simplifié : Les utilisateurs voient un catalogue de Data Products plutôt que la complexité des sources de données sous-jacentes 74

## Intégration avec le Data Catalogue

### Rôle de Starburst

- Source de vérité : Starburst peut être la source de vérité absolue pour le catalogue si toutes les sources de données y sont connectées 7576
- Non-substitut : Starburst n'est pas un outil de data catalogue complet, il fournit les métadonnées aux catalogues externes 75
- Remontée automatique : Nouvelle source connectée → remontée automatique vers le catalogue (ex: Data Galaxy) via connecteur 76

### Flux bidirectionnel en développement

- Actuel (unidirectionnel) : Starburst remonte les métadonnées vers le catalogue 7778
- Futur (bidirectionnel) : Définition des Data Products dans le catalogue (ex: Data Galaxy, DBT) puis push vers Starburst pour exécution 787980
- Séparation des responsabilités :
    
    - Métier : Expression des besoins et définition des concepts dans le catalogue 8182
    - IT : Implémentation technique dans Starburst en s'appuyant sur le patrimoine de données documenté 8283

### Open Lineage

- Changement de paradigme : Passage de la rétro-ingénierie (suppositions) à l'émission d'événements en temps réel 8485
- Format ouvert : Standard Open Lineage adopté par Starburst, Spark, DBT, permettant une vue holistique réelle de la lineage 8586
- Collecte : Data Galaxy peut collecter les événements Open Lineage via Marquez 86

## Problématiques de performance identifiées

### Diagnostic de la plateforme actuelle

- Configuration initiale insuffisante : Plateforme construite sans expertise approfondie, manque de partitionnement approprié 5
- Analogie de Pascal : "C'est bien d'avoir une Rolls Royce, mais si on met du super au lieu du kérosène, ça ne vole pas bien" 5
- Frustration utilisateurs : Promesses de dates non tenues, utilisateurs entre le marteau et l'enclume 8788

### Actions correctives en cours

- Prestation planifiée : Vérification de l'architecture et optimisation des performances sous peu 4
- Migration Iceberg : Basculement vers le format Apache Iceberg pour permettre des modifications de partitionnement sans retraitement complet 272889
- Ateliers métier : Nécessaires pour définir les bonnes stratégies de partitionnement en fonction des cas d'usage 5
- Support disponible : Proposition d'assistance pendant la période de transition 90

### Facteurs de performance

- Taille des workers : Augmentation de 96 Go à 128 Go de mémoire 91
- Partitionnement : Recherche du "plus petit dénominateur commun" pour les partitions en fonction des requêtes fréquentes 92
- Indexation Warp Speed : Disponible si optimisations standard insuffisantes (pas encore déployée) 90
- Gestion des ressources : Possibilité de définir des quotas de calcul par utilisateur pour éviter la cannibalisation du cluster 93

## Intelligence Artificielle et modèles conversationnels

### Vision et prérequis

- Objectif : Permettre aux utilisateurs finaux d'interroger les données en langage naturel via des agents conversationnels 9495
- Prérequis fondamental : Urbanisation et documentation des données indispensables pour éviter les hallucinations des LLM 959697
- Approche structurée : Découpage en domaines → Documentation → Consommation avec plaisir 97

### Architecture recommandée

- Pas de LLM sur données brutes : Ne jamais poser un modèle conversationnel directement sur les données de bas niveau 95
- Métaphore du magasin : Les Data Products sont comme des rayonnages organisés (conserves, laitages, œufs) permettant au LLM de se contextualiser 9895
- Composition d'éléments : Le modèle peut composer les Data Products pour répondre aux questions (comme une recette de cuisine) 9895
- Démo prévue : Démonstration en fin de journée d'un agent conversationnel s'appuyant sur la documentation des Data Products 94

### Taxonomie et vocabulaire

- Problématique soulevée : Comment faire communiquer des vocabulaires métier différents entre domaines 99
- Rôle des modèles d'IA : Facilitation de l'accès mais nécessité d'une taxonomie, dictionnaires et compréhension des données en amont 96
- Pas de magie : Les problèmes actuels de silos non résolus se retrouveront avec les LLM si l'urbanisation n'est pas faite 97

## Expérience utilisateur et interfaces

### Interfaces multiples

- Console Starburst : Interface web pour exploration, requêtage SQL, gestion des rôles et visualisation des Data Products 100101102
- Outils BI : Intégration transparente avec Power BI, Tableau (Starburst vu comme une source de données SQL standard) 58
- Notebooks Jupyter : Connexion via scripts Python pour les data scientists 103
- Clients SQL traditionnels : Support de clients comme Toad, DBeaver 104

### Simplicité pour l'utilisateur final

- Philosophie : L'utilisateur final ne devrait idéalement pas avoir besoin d'accéder directement à Starburst 105
- Consommation via outils métier : Utilisation des outils habituels (BI, notebooks) avec Starburst en backend transparent 105
- Couche sémantique : Si bien construite, les utilisateurs consomment des objets métier sans savoir qu'il y a des bases de données derrière 105

### Sélection de rôle et visibilité

- Choix du rôle actif : Dropdown en haut de l'interface pour sélectionner le rôle à utiliser parmi ceux disponibles 102106
- Restriction automatique : Le périmètre de données visibles s'adapte automatiquement au rôle sélectionné 106
- Refus d'accès : Tentative d'accès à des données non autorisées = message d'erreur explicite 106

## Connecteurs et sources de données

### Connecteurs natifs

- Non-intrusifs : Pas besoin d'installer de composants sur les systèmes sources (Exadata, Teradata, Oracle, SQL Server, etc.) 60107
- Pluggables à la volée : Ajout d'une nouvelle source en quelques minutes (en théorie, gouvernance nécessaire en pratique) 107
- Large éventail : Support des data lakes (S3, ADLS), data warehouses, bases relationnelles, systèmes NoSQL, streaming 3

### Démonstrations effectuées

- Jointure multi-sources : Oracle + SQL Server + système de fichiers dans une seule requête 55108
- Formats Big Data : Traitement de fichiers Parquet sur stockage S3 2389
- Glue catalog : Accès aux métadonnées AWS Glue pour les tables du data lake 102

## Multi-cloud et multi-zones

### Capacités mentionnées

- Multi-cloud : Support de plusieurs clouds simultanément (AWS, Azure, GCP) 102
- Multi-availability zones : Déploiement sur plusieurs zones de disponibilité 102
- Fédération de clusters : Possibilité de relier plusieurs clusters Starburst entre eux (détails prévus en après-midi) 109

## Questions en suspens et sujets à approfondir

### Sécurité avancée

- Pseudonymisation et chiffrement : Discussion sur la gestion de données en clair vs pseudonymisées, comment croiser ces données via Starburst 110111112
- Propagation de tokens : Mécanismes de propagation de tokens Kerberos pour environnements hautement réglementés 37

### Gestion des ressources

- Cost-based Query Analyzer : Outil à venir pour analyser automatiquement les requêtes et suggérer des optimisations (pas encore disponible) 113
- Quotas utilisateurs : Mécanisme de pénalisation (ralentissement) plutôt que d'arrêt des requêtes dépassant les quotas 93

### Processus et formation

- Formation utilisateurs : Plateforme gratuite de formation disponible (anglophone uniquement) 92
- Automatisation : Tout ce qui a été montré en clics peut être automatisé via API (création de vues, Data Products, etc.) 64
- Orchestration : Recommandation d'utiliser un orchestrateur externe (type Airflow) pour synchroniser les vues matérialisées plutôt que la planification interne Starburst 77109

## Actions à prévoir

- Optimisation de la plateforme actuelle : Finaliser la configuration du cluster, le partitionnement des données et la migration Iceberg 288990
- Ateliers de partitionnement : Sessions avec les équipes métier pour définir les stratégies de partitionnement optimales 5
- Définition de la stratégie Data Products : Travail avec le CDO pour identifier les premiers domaines métier à structurer en Data Products 71114
- Intégration catalogue : Configuration de la synchronisation bidirectionnelle avec Data Galaxy une fois les API disponibles 7778
- Support continu : Assistance de Pascal pendant la période de montée en compétence et d'optimisation 90

## Événement à venir

- Club utilisateurs Starburst : 9 juin à Paris (après-midi), avec présentations de retours d'expérience clients, roadmap produit et présentations techniques 1115