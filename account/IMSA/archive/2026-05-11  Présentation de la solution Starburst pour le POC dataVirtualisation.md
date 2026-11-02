## Résultats clés

MSA explore Starburst comme solution de virtualisation de données pour moderniser sa plateforme décisionnelle vers une architecture Lakehouse, centraliser la gouvernance et faciliter le décommissionnement de l'ancienne plateforme Info Centre basée sur Oracle 12. Starburst propose une approche de data fédération basée sur Trino avec des fonctionnalités entreprise incluant la sécurité granulaire, les data products, l'optimisation de requêtes et une interface conversationnelle IA 345.

## Contexte et objectifs MSA

### Architecture cible

- Plateforme moderne: Migration vers un Lakehouse avec format Iceberg et stockage S3 6
- Centralisation: Unification de l'accès et de la gouvernance sur différentes sources (nouveau Lakehouse, plateformes décisionnelles anciennes) 1
- Décommissionnement: Remplacement progressif d'Info Centre (solution Oracle avec Open Text) utilisée par des applications locales (AIL) 16

### Stratégie de migration

- Transparence applicative: Utiliser la virtualisation pour que les applications continuent d'accéder aux données sans modification pendant la migration 2
- Périmètre initial: Focus sur les applications cadrées et maîtrisées avant d'étendre aux applications shadow IT 2
- Bascule progressive: Migrer les pipelines d'alimentation vers la nouvelle plateforme tout en maintenant l'accès via la couche de virtualisation 26

## Présentation Starburst

### Origines et positionnement

- Historique: Créé par 4 personnes issues de Facebook (créateurs de Presto) et Teradata 7
- Fork Trino: Après la création de Starburst, Presto a été forké en Trino, devenu le moteur dominant 8
- Adoption massive: Utilisé par AWS, Microsoft, Google, Netflix, Facebook sur des volumes de données très importants 38
- Secteur public français: Déployé à la CNAM avec des projets d'extension importants, en cours d'implantation chez d'autres organismes de santé 49

### Relation Trino-Starburst

Architecture de base:

- Starburst n'est pas un fork mais une distribution de Trino avec releases synchronisées 5
- Le cœur du moteur reste Trino open source 5
- Starburst fournit des releases LTS (Long Term Support) de meilleure qualité avec tests et certifications 5

Différenciation Starburst:

- Sécurité industrialisée: RBAC, ABAC (prévu fin 2024), masquage de données, row-level security, audit trails 101112
- Optimisation avancée: Cost-based optimizer différent de Trino, mécanismes de caching et matérialisation de vues 1314
- Data products: Couche sémantique et urbanisation des datasets (non disponible dans Trino) 151617
- Gestion Iceberg: Compaction automatique, maintenance des tables, gestion de l'espace 181920
- Interface IA: Plateforme conversationnelle pour interrogation en langage naturel 2122
- Support professionnel: Support entreprise versus communauté open source uniquement pour Trino 23

## Cas d'usage couverts

### Modernisation et migration

- Stack Hadoop: Remplacement des architectures Hadoop par des architectures modernes 4
- Offloading: Déchargement des dataware saturés vers le data lake avec virtualisation frontale 24
- Dérisquage migration: Sécurisation des migrations entre technologies avec couche d'abstraction 2425

### Hybridation et fédération

- Multi-cloud/on-premise: Fédération de clusters entre environnements cloud et on-premise 26
- Pas de tirage distant: Fédération entre clusters plutôt que requêtes cross-infrastructure 26
- Data fédération: Jointures entre sources hétérogènes (data lake, dataware, NoSQL, Kafka) 827

### Exploration et analyse

- Datation: Facilitation de l'exploration grâce à l'accès unifié et sécurisé 26
- Accès simplifié: Point d'entrée unique SQL pour toutes les sources 28
- Investigation IA: Analyse conversationnelle pour exploration guidée 2129

## Architecture technique

### Composants principaux

Moteur de compute:

- Architecture massivement parallèle (MPP) 30
- Découplage compute/storage pour scalabilité élastique 3132
- Déploiement Kubernetes recommandé pour auto-scaling 30
- Pas de stockage intégré, uniquement du compute pur 33

Coordinateur et workers:

- Coordinateur: répartition des requêtes sur les workers 34
- Dimensionnement basé sur le nombre de vCPU total 34
- Exemple MSA: estimation à 192 vCPU 34

### Connecteurs natifs

Sources supportées:

- Data lake: Iceberg (prioritaire), Delta, Hudi sur S3/HDFS 2735
- Dataware: Oracle, SQL Server, Db2, Teradata 27
- NoSQL: MongoDB, Cassandra 27
- Streaming: Kafka 27
- Applications: Connexion directe aux systèmes applicatifs 27

Caractéristiques:

- Connexions natives sans composants à installer côté source 30
- Support de tous les formats même si optimisations spécifiques pour Iceberg 35
- Pas d'intrusion dans les systèmes sources 30

### Optimisations de performance

Indexation:

- Moteur d'indexation automatique sur data lake 3637
- Index sur chunks de requêtes plutôt que B-tree classique 37
- Exemple: requête sur 1,9 milliard de lignes optimisée automatiquement 3738
- Stockage des index sur disque local et S3 du cluster 39

Caching et matérialisation:

- Caching: Synchronisation de tables depuis sources vers le lake pour redirection automatique des requêtes 14
- Vues matérialisées: Pré-agrégation planifiée pour réduire la sollicitation des backends 1440
- Exemple: temps de réponse réduit de 15s à moins de 1s après matérialisation 4142
- Stockage dans le data lake client (S3), pas dans Starburst 42

Cost-based optimizer:

- Optimiseur différent de celui de Trino pour meilleures performances 13
- Analyse et optimisation automatique des plans d'exécution 43
- Analyseur de requêtes en développement pour identification des points de contention 43

## Sécurité et gouvernance

### Modèle de sécurité

Gestion des identités:

- Architecture userless: pas de stockage d'utilisateurs dans Starburst 44
- Mapping de rôles entre annuaire d'entreprise et profils Starburst 44
- SSO avec révocation automatique 2044
- Propagation automatique des changements de rôles 44

Contrôles d'accès:

- RBAC: Contrôle d'accès basé sur les rôles actuel 10
- ABAC: Contrôle basé sur les attributs/tags prévu fin 2024 (version private preview) 1011
- Granularité: Sécurité jusqu'au niveau colonne (colonne, ligne, table, schéma) 11
- Row-level security: Filtrage des lignes selon le profil utilisateur 12

### Fonctionnalités avancées

Masquage et chiffrement:

- Data masking post-exécution: jointures possibles sur champs sensibles avec sortie masquée 11
- Garantie de chiffrement/masquage à la restitution 11

Audit et traçabilité:

- Pistes d'audit complètes de tous les accès 12
- Historique des requêtes avec détails d'exécution 4546
- Traçabilité même pour les requêtes générées par agents IA 4647

Propagation de sécurité:

- Coexistence avec sécurité des systèmes sources (ex: Kerberos) 13
- Sécurité centralisée cohérente sans supprimer les sécurités sous-jacentes 1213
- Important pour organismes avec systèmes certifiés 13

## Couche sémantique et data products

### Définition de la couche sémantique

Trois niveaux:

- Description fonctionnelle: Documentation métier de l'objet 15
- Description technique: Définition SQL (CREATE VIEW) 15
- Implémentation: Exécution et stockage 15

Flexibilité d'implémentation:

- Les trois niveaux peuvent être dans Starburst 1548
- Ou répartis: documentation dans data catalogue, définition dans DBT, implémentation dans Starburst 48
- Stack très ouverte avec synchronisations bidirectionnelles 48

### Architecture data products

Concept:

- Urbanisation des couches sémantiques en zones métier cohérentes 16
- Analogie du supermarché: rayonnage des objets pour faciliter la navigation 1649
- Regroupement de datasets avec ownership défini 50

Création et gestion:

- Création via interface graphique avec documentation intégrée 5152
- Automatisation complète via API pour création programmatique 5253
- Possibilité de piloter depuis le data catalogue via API 52

Documentation assistée par IA:

- Génération automatique de descriptions via LLM 5054
- Enrichissement des descriptions de colonnes et datasets 50
- Utilisation de modèles LLM propriétaires intégrés à la plateforme 54

### Exemple CNAM

Cas d'usage détection de fraude:

- Data product créé pour identifier les incohérences de facturation transporteurs 53
- Datasets documentés avec descriptions métier 5354
- Comparaison factures vs données GPS pour détecter les anomalies 2129

## Intégration data catalogue

### Informatica

État de l'intégration:

- Clients existants sur Informatica en cours d'intégration 1648
- Starburst comme source de vérité pour les métadonnées 55
- Synchronisation simple via connecteur classique 55

Bidirectionnalité:

- API en développement pour flux bidirectionnel 55
- Actuellement: API pour relation sur data products 55
- Prévu: API pour toutes les données avec redescente dans Starburst 55

### Lineage

Open Lineage:

- Support du standard Open Lineage pour traçabilité bout-en-bout 5657
- Événements envoyés vers systèmes externes 56
- Compatibilité avec DBT, Spark pour vision 360° 57

Flexibilité:

- Possibilité d'appenders personnalisés pour formats non-standard 56
- Traçage de tous les événements dans Starburst 56

## Interface conversationnelle IA

### Fonctionnalités

Interrogation en langage naturel:

- Questions en français supportées 58
- Génération automatique de requêtes SQL 2158
- Analyse et interprétation des résultats 29
- Suggestions d'investigations complémentaires 29

Transparence et contrôle:

- Affichage de la requête SQL générée 4559
- Détail du mode de réflexion du modèle 45
- Historique complet des requêtes dans l'audit 4546
- Traçabilité même pour requêtes via agent 47

### Architecture IA

Gestion des modèles LLM:

- Support de modèles propriétaires clients (pas d'imposition de modèle Starburst) 5460
- Protocole Open AI standard pour connexion (endpoint + token) 60
- Possibilité de multiple modèles avec habilitations par profil 4761
- Gestion future des quotas de tokens pour éviter les abus 61

Protocole MCP:

- Serveur MCP installé avec Starburst pour exposition des données 2960
- Permet orchestration par agents externes 60

### Plateforme utilisateur final

Interface simplifiée:

- Nouvelle plateforme annoncée il y a un mois pour utilisateurs métier 22
- Contexte utilisateur avec accès limité aux data products autorisés 2262
- Trois niveaux de profils utilisateurs (dont Executive) 6263
- Pas d'accès direct à la plateforme technique 22

Philosophie d'usage:

- Changement de paradigme: exploration directe des données plutôt que création de dashboards 6364
- Investigation guidée par IA avec suggestions 2958
- Génération de visualisations graphiques en développement 64
- Approche plus agile pour définition de nouveaux KPI 64

### Efficacité et limites

Réduction du scope:

- Performance optimale avec périmètre data products défini 5965
- Risque d'hallucination réduit par limitation du scope de travail 5965
- Descriptions précises des datasets essentielles 59
- Préférence pour data products vs accès direct au catalogue complet 59

## Maintenance et gestion Lakehouse

### Compaction Iceberg

Problématique:

- Tables Iceberg nécessitent compaction régulière pour éviter fragmentation 19
- Analogie: défragmentation de disque dur 19
- Risque d'explosion du stockage sans maintenance 19

Solution Starburst:

- Outil de data maintenance intégré 20
- Jobs automatiques de compaction récurrente 20
- Configuration par catalogue Iceberg 20
- Fonctionnalité exclusive à Iceberg (pas Delta/Hudi) 35

Note importante:

- Fonctionnalités Lakehouse sortent du périmètre data virtualisation pure 1931
- Starburst positionné aussi comme moteur Lakehouse complet 31

## Modèle de licensing

### Structure tarifaire

Deux niveaux:

1. Starburst Enterprise Platform: Moteur, optimisations, connecteurs, couches sémantiques, data products 6667
2. Starburst AI: Inclut niveau 1 + interface conversationnelle IA 6667

Calcul du coût:

- Licensing basé sur le nombre de vCPU (coordinateur + workers) 34
- Exemple MSA: 192 vCPU estimés 34
- Coût annuel global sur le total de vCPU 34

### Réversibilité

- Avantage majeur: basé sur Trino open source 17
- Possibilité de revenir à Trino communautaire 17
- Starburst ajoute sécurité, data products, IA et support professionnel 1723

## Modalités de test

### Options proposées

Workshop (2-3 jours):

- Intervention Pascal avec son matériel ou à distance 68
- Connexion sur matériel client possible 68
- Guidance et mise en place de data product spécifique MSA 6869
- Très interactif et adapté aux besoins spécifiques 69

POC (1 mois maximum):

- Installation complète chez le client 69
- Accès aux différents connecteurs et systèmes 69
- Tests en conditions réelles 69

### Prérequis commun

Cas d'usage métier obligatoire:

- Exigence Starburst: définir un cas d'usage client avec métiers 6970
- Mise en contact directe avec les métiers pour comprendre besoins et problématiques 6970
- Essentiel pour bonne valorisation de l'apport Starburst 70
- Tests techniques seuls insuffisants selon Starburst 7172

## Contexte décisionnel MSA

### Planning et concurrence

Timeline:

- Début des installations: dans 1-2 semaines (semaine courte de 3 jours en cours) 73
- Phase préambule: accès plateformes pour équipes de déploiement 73
- Test de deux solutions parmi trois présentations reçues 73
- Décision finale des deux solutions à tester: dans les jours à venir 73

Concurrents identifiés:

- Denodo, Dremio, Starburst évalués 73
- Inquiétude MSA sur le rachat récent de Dremio 7374

### Environnement technique actuel

Infrastructure existante:

- Data lake actuel sur Cloudera 7071
- Autres référentiels décisionnels sur Oracle 71
- Info Centre (plateforme mixte à décommissionner) 71

Périmètre de tests:

- Focus initial sur interconnexion avec existants 70
- Test des AIL (applications locales) et autres systèmes décisionnels 70
- Validation technique prioritaire avant cas d'usage métier 7071

## Actions et prochaines étapes

### Documentation à fournir

- Pascal: Envoi de la présentation détaillée sur différences Trino/Starburst (1h de contenu) 1767
- Thierry: Vérification et envoi des explications licensing du tableur initial 75
- Thierry: Envoi invitation club utilisateur du 9 juin après-midi à Paris 7476

### Points de suivi

- Paul & Thierry: Appel dédié pour définir le cas d'usage métier du POC 75
- MSA: Décision finale sur les deux solutions à tester (dans les jours à venir) 73
- MSA: Confirmation participation club utilisateur selon disponibilités (Paul en tournoi, Lionel sur île) 7677

### Club utilisateur 9 juin

Contenu:

- Présentations de clients réels avec cas d'usage concrets 74
- Présentation de la roadmap produit 74
- Mise en relation directe avec utilisateurs ayant problématiques similaires 7476
- Discussions hors présence commerciale pour retours terrain 76