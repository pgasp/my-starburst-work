## Résultats Clés

Réunion de lancement d'un POC de 5 semaines pour explorer les capacités d'intelligence artificielle de Starburst, incluant les fonctions IA, l'agent conversationnel Aida, et le protocole MCP (Model Context Protocol) 12. L'objectif principal est de démontrer la valeur ajoutée de Starburst AI pour la fédération de données et l'enrichissement de métadonnées, avec un accès complet à la plateforme en environnement Dev prévu dès la semaine prochaine 34. La trajectoire technique privilégie l'intégration via MCP pour exposer les capacités comme des ressources consommables par les agents de la plateforme Twin 56.

## Contexte et Participants

### Équipes Présentes

Équipe PR3004 (Data Intelligence Platform) 7:

- Hamza Chtioui : Responsable de l'équipe, pilotage du POC 78
- Toan Tran Khanh : Présentation du planning et coordination technique 34
- Encore, Sofiane, Adrien, Abdou, Alexis : Experts Starburst et Spark 78
- Frédéric Dhome : Chef de projet CTO, assistance au pilotage 8

Équipe Stability Resilience (STA) 9:

- Daniel Taing : Adjoint de Manu (absent), responsable Open Data, ServiceNow et IA pour la production 9
- Christophe Lariau-Labree : Responsable opérationnel Open Data 910
- Vinh-Thuy Tran : Interlocuteur commercial et architecture solution 10

Starburst 10:

- Pascal Gasp : Solution Architect, correspondant technique sur la partie Starburst pour BNP Paribas 1011
- Adrian Estales : CDO chez Starburst 10

## Objectifs du POC

### Objectifs Techniques Principaux

Découverte des capacités Starburst AI 212:

- Fonctions IA : Classification et traitement directement dans les requêtes SQL 11
- Agents orchestrés : Création d'agents personnalisés via MCP 11
- Enrichissement de métadonnées : Peuplement automatique des Data Products via modèles LLM 1113
- RAG (Retrieval-Augmented Generation) : Capacité de faire du RAG dans les fonctions IA 13

Validation d'exposition de données 12:

- Intégration avec les agents en construction par l'équipe Twin (département 28) 12
- Test de connectivité MCP vers différents agents 14
- Construction d'une couche sémantique (Semantic Layer) pour enrichir les capacités IA et améliorer les métadonnées 14

### Cas d'Usage Métier Identifiés

Fédération de Data Products 1516:

- Aider à fédérer différentes sources de données déconnectées via un point de pivot unique (Starburst) 15
- Permettre à Open Data de connecter et joindre ces sources de manière transparente 15
- Utiliser l'enrichissement de métadonnées pour faciliter cette fédération 15

Intégration avec la plateforme Agent Twin 1617:

- Agents tapant actuellement sur Open Data, Discovery et divers référentiels 16
- Futur potentiel : tous les agents se connectent via MCP à Starburst pour accéder aux référentiels 16
- Question stratégique : Starburst comme agrégateur fédérateur de tous les référentiels et potentiellement des données exposées par les agents (Knowledge Bases vectorielles, documentation, connaissances métiers) 1617

Gestion des connaissances et bases vectorielles 1718:

- Plateforme Twin développe un KMS (Knowledge Management System) avec des bases vectorielles (Vector DBs) 17
- Ces bases contiennent des connaissances techniques, applicatives, métiers et d'équipe 17
- Problématique de catalogage et juridiction sur ces données 17
- Starburst envisagé comme potentiel gestionnaire en input et output 17

Scénario d'incident applicatif 1819:

- Un APS signale une incidence sur une application 18
- Twin expose des agents avec orchestrateur Deep Agent pour router vers les bons agents 18
- Ces agents ont besoin de référentiels et de données, mais aussi de connaissances propres (techniques, applicatives) 19
- Exemple : connaissance que les applications de comptabilité sont gelées la première semaine de janvier pour le bilan annuel 19

## Architecture et Positionnement Technique

### Quatre Grandes Familles de Capacités Starburst AI

1. Fonctions IA dans SQL 11:

- Ajout de fonctions IA directement dans les requêtes SQL 11
- Exemple : classification en plein milieu d'une requête SQL 11

2. Agents orchestrés avec MCP 1113:

- Possibilité de créer ses propres agents orchestrés 11
- Utilisation du protocole MCP pour exposer les capacités 13

3. Enrichissement automatique de métadonnées 1113:

- Construction de Data Products avec peuplement automatique via LLM 1113
- Génération de documentation pour les datasets et Data Products 2021

4. Agent conversationnel Aida 2223:

- Interface conversationnelle rebrandable aux couleurs du client 22
- Capacité de Text-to-SQL avec analyse et génération de graphes 2223
- Possibilité d'ajouter des skills personnalisés 23

### Stratégie d'Intégration MCP

Approche technique privilégiée 56:

- Starburst cache ses capacités derrière le protocole MCP 5
- Les capacités deviennent des ressources consommables via MCP 5
- Pas de protocole complexe : simple intégration par chat des capabilities 5
- Framework agnostique : compatible avec LangGraph, LangChain utilisés par Twin 524

Deux stratégies possibles identifiées par Twin 524:

- Stratégie 1 : Consommer directement le MCP pour l'information 24
- Stratégie 2 : Utiliser les agents Starburst existants via un protocole Gateway pour échange entre agents (éviter de recréer la roue) 524

Terminologie commune 6:

- Ce que Twin appelle "Agent Tool" correspond à un agent derrière un MCP 6

### Technologies de Bases Vectorielles et Graphes

Stack actuel Twin 25:

- Base vectorielle : Elasticsearch 25
- Exploration de Graph RAG : version évoluée du RAG avec vision globale et fine simultanée 25
- Utilisation de bases graphes comme Memgraph (Neo4j compatible) 2526

Constat BNP Paribas 26:

- Pas encore de standard pour les Graph DB ou Vector DB à l'échelle BNP 26
- Solutions actuelles pour petits besoins et exploration/debug 26
- Demande de conseils à Starburst sur ce sujet 26

Cas d'usage Twin avec graphes 27:

- Injection de données relationnelles dans un graphe 27
- Agent avec capacités de navigation dans le graphe pour répondre aux besoins 27
- Objectif via Starburst : utiliser les référentiels non injectables dans le graphe (sinon inefficient) 27
- Agent utilisant MCP pour croiser données du graphe avec autres référentiels 27

## Planning et Organisation du POC

### Calendrier sur 5 Semaines

Semaine 1 (actuelle) : Kickoff et découverte 34

- Pascal (Starburst) fournit un quickstart pour configuration du service 3
- Début du "ramp-up" sur la plateforme dès la semaine prochaine 3
- Découverte des différents aspects des composants 3

Semaine 2 : Finalisation du scope 34

- Fin de semaine : finalisation du périmètre exact du POC 4
- Définition des scénarios de test 4
- Réunion restreinte pour accord sur le scope avec les pilotes de chaque équipe 28

Semaines 3-5 (semaine 22 à première semaine juillet) : Réalisation 4

- Trois semaines dédiées à la réalisation du POC 4
- Scénarios de test et implémentation 4

Dernière semaine (troisième semaine juillet, jusqu'au 10 juillet) : Clôture 4

- Documentation et synthèse 4
- Passage du "POC to Reality" 4

### Organisation et Responsabilités

Équipe PR3004 (Hamza/Toan) 2829:

- Construction et partie technique 29
- Gestion des accès et contrôles 29
- Tous les participants auront un accès admin sur la plateforme 429
- Jeux de données partagés visibles par tous (pas de cloisonnement interne au POC) 29
- Expertise Starburst disponible (expérience avec d'autres clients) 29

Équipe STA (Daniel/Christophe) 2830:

- Définition des besoins métier et cas d'usage 28
- Participation au pilotage 28
- Débrief interne pour répartition des sujets 30

Starburst (Pascal) 2829:

- Support technique et expertise produit 29
- Démonstrations et formation 2829
- Disponibilité tout au long du POC (pas de vacances prévues) 28

Livrables attendus 2830:

- Liste des personnes pour le pilotage (réunions hebdomadaires) 2830
- Liste des personnes travaillant techniquement sur la plateforme (pour accès) 30
- Définition du scope final par STA 31

### Points de Synchronisation

Réunions hebdomadaires 28:

- Suivi du déroulement du POC 28
- Réunion restreinte fin de semaine prochaine pour accord sur le scope 28
- Adaptation nécessaire en deuxième moitié de POC (période de vacances) 28

## Contraintes et Prérequis Techniques

### Infrastructure et Environnement

Environnement du POC 32:

- Déploiement en environnement Dev 32
- Reproduction d'un cluster avec mêmes labels que l'existant 32

Micro-segmentation et ouvertures de flux 2932:

- Nécessité de reprendre les labels existants pour éviter de refaire toutes les ouvertures de flux 32
- Si nouveaux labels : ouvertures complètes à prévoir 32
- Équipe PR3004 assurera les ouvertures de flux nécessaires 2932

### LLM et Modèles

Besoin exprimé par Twin 31:

- Compte LLM actuel (Sunblock) utilisé pour de nombreux services 31
- Constat : performances insuffisantes, latence importante affectant la qualité du POC 31
- Demande d'un compte plus performant pour le POC 31

Solution BNP Paribas 3133:

- GPUs propres disponibles pour partage de modèles 31
- LLM Service : service interne BNP avec modèles open-weight/open source 33
- Modèles disponibles : GPT OSS, Mistral, Llama 33
- Deux modes d'utilisation : directement avec Azure/autres, ou via LLM Service (solution recommandée pour données sensibles) 33

Guardrails et sécurité 3435:

- Deux types de guardrails : côté LLM Service (invisibles pour les équipes) et côté agent (via LangGraph) 35
- Middleware LangGraph pour installer des guardrails de sécurité sur les agents 35

Contraintes techniques identifiées 3536:

- Expérience passée sur autre banque : blocage sur l'utilisation de prompts de type "developer persona" 35
- Test minimum confirmé fonctionnel : création de fonction Fibonacci en Python 36
- Problème connu : scripts Python fonctionnant en direct mais bloqués via Starburst 36
- Nécessité d'agilité avec les équipes LLM pour débuguer rapidement 36
- Bonnes connexions disponibles dans les équipes présentes pour accélérer en cas de problème 37

### Agnosticité des Modèles

Flexibilité Starburst 21:

- Plateforme agnostique du modèle (bring your own model) 21
- Mécanisme pour ramener ses propres modèles LLM 21
- Possibilité de faire du fine-tuning après intégration 21

Gestion des modèles et utilisateurs 38:

- Modèle de gouvernance associant utilisateurs et LLM 38
- Attribution de droits d'accès par personne à des types de LLM spécifiques 38
- Pilotage et habilitations gérés via Starburst 38

## Démonstration de l'Agent Conversationnel Aida

### Contexte de la Démonstration

Scénario présenté 39:

- Cas d'usage bancaire : suivi de risques et conformité 39
- Données disparates dans PostgreSQL, MySQL, S3 39
- Création de profils utilisateurs avec accès différenciés 3940

### Architecture et Sécurité

Création de profils utilisateurs 3940:

- Superviseur Europe : accès à toutes les données européennes 40
- Analyste France : accès restreint aux données France uniquement 40
- Profils ne voient que les Data Products auxquels ils ont droit 41

Principe de sécurité par la plateforme 4042:

- Importance de circonscrire le scope pour des agents "trustables" et précis 4042
- Scope détaillé et complet évite les hallucinations 42
- Si pas de modèle défini, risque d'hallucination par l'agent 42

Row-Level Security (RLS) 4344:

- Politique de sécurité appliquée par Starburst, pas par l'agent 44
- Exemple : analyste France ne voit que les clients France dans les résultats 44
- Masquage de données sensibles (clients anonymisés dans les résultats) 45
- Les règles de sécurité sont transparentes pour l'agent 44

### Méthodologie Data Product

Approche recommandée 4246:

- Modéliser les données en Data Products avant de les exposer aux agents 42
- Chaque Data Product contient des datasets documentés 47
- Alternative possible : agents travaillant directement sur les tables, mais risque de liste trop riche et perte de pertinence 42

Analogie du magasin 46:

- Un magasin non rayonné rend les courses impossibles 46
- Un agent face à un "plat de spaghetti" de données sera incapable de travailler efficacement 46
- Importance de l'approche Data Product pour structurer l'accès 46

Composition des Data Products 4748:

- Description globale du Data Product 47
- Datasets documentés individuellement 47
- Datasets peuvent être des tables simples ou des jointures 48
- Notion de fédération intégrée dans les jointures 48

### Enrichissement Automatique de Métadonnées

Problématique 20:

- Data Products souvent non documentés 20
- Nécessité de peupler la documentation manuellement (fastidieux) 20

Solution automatisée 2021:

- Génération automatique de documentation via LLM 2021
- Choix du modèle LLM pour la génération 21
- Génération de la documentation des datasets et du Data Product global 21
- Automatisation complète du processus 21

### Fonctionnement de l'Agent Aida

Interface et contexte 3841:

- Interface conversationnelle intégrée dans Starburst ou utilisable indépendamment 41
- Rebrandable aux couleurs du client 41
- Utilisateurs métier n'ont pas besoin de savoir que Starburst est derrière 41
- Contexte d'habilitation Starburst automatiquement appliqué 41

Personnalisation des prompts 49:

- Choix de personas : Data Analyst, Data Engineer, Executive 49
- Prompts associés aux personas complètement customisables 49
- Choix du modèle LLM et configuration possible 49

Utilisation des exemples 4950:

- Possibilité de documenter les Data Products avec des exemples de questions 49
- Exemples deviennent des préférences pour le modèle 49
- Améliore l'accuracy des réponses 50

### Exemple de Requête et Analyse

Question posée 5051:

- "Afficher les top 5 clients ayant effectué des transferts internationaux depuis les dernières 48h" 5051

Processus de traitement 5152:

- Agent raisonne avec Claude (ou autre LLM) 51
- Construction de requêtes SQL à partir du Data Product 51
- Requêtes bornées au Data Product (pas d'accès non contrôlé) 51
- Transformation du langage naturel en SQL 51
- Affichage des requêtes SQL générées en temps réel 52

Résultats et analyse 52:

- Analyse des données sur toute la période, tous clients, toutes régions 52
- Réponse à la question initiale 52
- Analyse de la réponse par l'agent 52
- Proposition d'axes d'amélioration 52

Valeur ajoutée 4352:

- Non seulement réponse à la question, mais analyse et recommandations 52
- Bénéfice de la baseline de sécurité de la plateforme Starburst 43

### Démonstration de Row-Level Security

Changement de profil 43:

- Passage du profil "Superviseur Europe" à "Analyste France" 43
- Même Data Product, même question 43

Application des règles 4344:

- Requête SQL générée identique (select tous les clients) 44
- RLS appliqué par Starburst : filtre automatique sur France uniquement 44
- Masquage des données sensibles (clients anonymisés) 4445
- Agent ne gère pas la sécurité, c'est transparent pour lui 44

### Skills et Intégration MCP

Ajout de skills personnalisés 4553:

- Possibilité d'ajouter des skills à l'agent 45
- Exemple démontré : skill de routage d'emails 53

Scénario d'envoi d'email 5354:

- Demande à l'agent d'envoyer un rapport par email 53
- Agent identifie le skill de routage email 54
- Demande d'autorisation à l'utilisateur (pas d'autorisation automatique) 54
- Autorisation possible pour toute la session 54

Intégration MCP démontrée 5455:

- Agent prend le skill de routine d'email 54
- Se connecte à l'agent MCP configuré dans le contexte 54
- Utilise le MCP pour envoyer l'email 54
- Email envoyé avec analyse basée sur le profil utilisateur et datasets autorisés 55
- Mail contient les données protégées selon le profil 55

## Décisions et Accords

### Approche du POC

Méthodologie inversée assumée 5657:

- Pas de Blueprint ni d'étude préalable sur cette nouvelle licence/offre Starburst 56
- POC réalisé "à l'envers" pour découvrir les capacités 56
- Objectif : démontrer la valeur business avant d'aller plus loin 5657
- Si pas de valeur démontrée, pas de suite au projet 57

Consolidation des besoins 5657:

- Équipe PR3004 preneuse de tous les usages, idées et questions des clients 56
- Consolidation pour créer quelque chose de constructif 57
- Démonstration de la valeur comme critère de continuation 57

### Scope Initial Identifié

Trois axes principaux à tester 14:

1. Fonctions IA : Classification et traitement dans SQL
2. Agents et MCP : Connexion MCP vers agents, test de plusieurs capacités IA
3. Metadata et Semantic Layer : Construction d'une couche sémantique pour enrichir les capacités IA

Besoins Open Data 2758:

- Fédération de sources hétérogènes (plusieurs technologies) 58
- Data Products bâtis sur sources de nature différente 58
- Graphe de données relationnelles avec agent de navigation 27
- Utilisation de Starburst pour référentiels non injectables dans le graphe 27
- Croisement de données MCP avec données du graphe 27

### Démonstrations à Organiser

Démo MCP Server reportée 3759:

- Non prévue initialement pour ce kickoff 3759
- Nécessite préparation de Claude et du contexte 60
- Planification pour semaine prochaine (30 minutes) 60
- Participants intéressés uniquement 60

Stratégie de présentation 6061:

- Commencer par "casser les high expectations" avec l'agent conversationnel 60
- Montrer d'abord la partie argentique (Aida) 6061
- Ensuite aborder les fonctions IA 61
- Enfin le MCP (nécessite préparation spécifique) 61

Préparation de la démo MCP 6162:

- Besoin du contexte métier d'Open Data 62
- Possibilité de créer des données synthétiques basées sur le contexte réel 62
- Informations nécessaires : types de data sources, genres de données, agrégations souhaitées 62
- Démo custom possible selon le contexte fourni 62
- Liste des modèles LLM contraints à fournir 62

Clarification sur Claude et MCP 63:

- Claude est juste un "harness" d'orchestration pour MCP 63
- La démo avec Claude permet l'extrapolation à d'autres orchestrateurs 63
- Possibilité de retravailler sur d'autres orchestrations 63

## Points en Attente de Confirmation

### Questions Techniques Non Résolues

Définition précise du scope 34:

- Scope final à définir d'ici fin de semaine prochaine 4
- Réunion restreinte nécessaire pour accord 28
- Intégration des objectifs spécifiques de chaque équipe 31

Liste des participants 2830:

- Noms des personnes pour le pilotage (réunions hebdomadaires) 2830
- Noms des personnes pour le travail technique (accès plateforme) 30
- Répartition des sujets en interne STA à définir 30

### Décisions Commerciales et Licences

Timeline d'implémentation post-POC 64:

- Pas de dates définies par Open Data pour implémentation 64
- Décision attendue après vision du produit en démo 64
- Discussion interne nécessaire après le kickoff 64
- Question de timing à adresser avec Hamza et Daniel 64

Demande de licence 65:

- Vinh-Thuy (Twin) en charge de la demande de licence auprès du management 65
- Dépend des résultats du POC et de la valeur démontrée 65

### Architecture et Positionnement

Vision d'architecture globale 1516:

- Positionnement exact de Starburst dans l'écosystème Twin à clarifier 1516
- Question : tous les agents futurs se connecteront-ils via MCP à Starburst ? 16
- Rôle de Starburst comme agrégateur fédérateur de tous les référentiels à valider 16

Gestion des Knowledge Bases 17:

- Starburst comme conteneur/agrégateur des données exposées par les agents (KB vectorielles) à explorer 17
- Problématique de catalogage et juridiction sur ces données 17

## Actions à Venir

### Semaine Prochaine (Immédiat)

Livraison de la plateforme 34:

- Pascal (Starburst) fournit le quickstart de configuration 3
- Mise à disposition de la plateforme avec configuration complète 337
- Accès admin pour tous les participants du POC 429

Coordination LLM 3133:

- Équipe Twin contacte équipe PR3004 pour utilisation du LLM Service 3133
- Mise en place d'un compte LLM performant pour le POC 31

Démonstration MCP Server 6061:

- Organisation d'une session de 30 minutes semaine prochaine 60
- Préparation par Open Data : contexte métier, types de sources, agrégations souhaitées 62
- Fourniture de la liste des modèles LLM contraints 62

Réunion de cadrage du scope 28:

- Réunion restreinte fin de semaine prochaine 28
- Participants : pilotes de chaque équipe uniquement 28
- Objectif : accord final sur le périmètre du POC 28

### Actions Continues

Exploration et "ramp-up" 34:

- Début de la découverte des composants Starburst AI dès accès à la plateforme 3
- Test et exploration par les équipes techniques 4
- Accès complet en mode admin pour tous 429

Préparatifs techniques 4:

- Ouverture de flux si nécessaire 4
- Pas de contraintes techniques majeures anticipées 4

Réunions hebdomadaires 28:

- Point de suivi hebdomadaire du déroulement du POC 28
- Adaptation du planning en fonction des disponibilités (période de vacances) 28

### Fin de POC (Juillet)

Documentation et synthèse 4:

- Dernière semaine dédiée à la documentation 4
- Synthèse des résultats et recommandations 4
- Évaluation "POC to Reality" 4

## Risques et Points d'Attention

### Risques Techniques Identifiés

Compatibilité LLM et prompts 3536:

- Expérience passée : blocages sur certains types de prompts (developer persona) 35
- Scripts Python fonctionnant en direct mais bloqués via Starburst 36
- Nécessité d'agilité pour débuguer rapidement 36
- Risque de blocage prolongé si pas de bonnes connexions avec équipes LLM 36

Micro-segmentation et flux 32:

- Si labels non repris de l'existant : nécessité de refaire toutes les ouvertures de flux 32
- Potentiel retard si ouvertures nombreuses 32

Absence de standards 26:

- Pas de standard BNP pour Graph DB ou Vector DB à l'échelle 26
- Solutions actuelles limitées aux petits besoins 26
- Peut impacter les choix d'architecture à long terme 26

### Risques Organisationnels

Disponibilité des participants 2866:

- Manu (responsable STA) absent toute la semaine, retour semaine prochaine 66
- Période de vacances en deuxième moitié de POC 28
- Nécessité d'anticiper les disponibilités pour les réunions 28

Clarté du scope 5657:

- Approche "à l'envers" sans Blueprint préalable 56
- Risque de dispersion si scope pas clairement défini rapidement 56
- Importance de la démonstration de valeur pour continuation 57

### Points d'Attention Stratégiques

Critère de succès 57:

- Valeur business comme critère absolu de continuation 57
- Si pas de valeur démontrée, arrêt du projet 57
- Importance de bien définir les critères de succès dès le départ 57

**Intégration avec écos