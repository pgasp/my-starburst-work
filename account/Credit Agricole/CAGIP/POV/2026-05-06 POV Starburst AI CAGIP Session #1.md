## Résultats Clés

L'équipe a travaillé sur l'installation et la configuration de l'outil mobile AI sur la plateforme Starburst, en se concentrant sur l'intégration d'un modèle externe via l'API. Le processus a révélé plusieurs défis techniques liés à la configuration des secrets, aux proxies réseau et à la sélection du modèle approprié. La session a été interrompue pour reprendre après le déjeuner avec une configuration proxy spécifique à mettre en place. 12

## Décisions Prises

- Modèle sélectionné: Claude Opus (anthropic.claude-3-opus) choisi comme modèle de raisonnement pour l'intégration 34
- Nom du modèle: Configuration sous le nom "3.5-1.5" pour une utilisation simplifiée dans l'interface 4
- Approche proxy: Décision d'utiliser des propriétés HTTP client spécifiques plutôt que des variables d'environnement JVM globales pour éviter d'impacter toute la machine 56
- Architecture étendue: Accord pour ne pas se limiter à Starburst mais préparer une offre extensible incluant d'autres solutions 7
- Gestion du temps: Blocage de sessions de travail complètes dans l'agenda, y compris les pauses déjeuner, pour assurer une disponibilité continue et un suivi du temps passé 89

## Problèmes Techniques Rencontrés

### Configuration des Secrets

- La variable d'environnement pour la clé API n'était pas reconnue initialement dans le pod coordinateur 1011
- Tentative infructueuse avec une nouvelle variable, nécessitant un retour à une variable existante pour validation 1112
- Le secret a finalement été détecté après vérification dans les fichiers de configuration Starburst 1012

### Connectivité et Proxy

- Erreur 504 lors du test de connexion au modèle, indiquant un problème de timeout 1314
- Nécessité confirmée d'utiliser un proxy pour accéder aux modèles externes 1415
- Préoccupation que la configuration proxy globale force toutes les requêtes à passer par le proxy, pas seulement celles vers les modèles AI 614

### Architecture API

- Structure inhabituelle de l'API avec un endpoint par modèle déployé plutôt qu'une gateway unique 1617
- Confusion sur la structure de l'URL et l'utilisation du préfixe "mistral" dans l'endpoint de base 15
- Vérification réussie que tous les modèles sont hébergés sous la même URL racine via un appel curl 1518

## Configuration Technique Détaillée

### Paramètres du Modèle

- Type de connexion: OpenAPI 19
- Endpoint: URL de base sans le suffixe "/v1/models" 2021
- Modèle ID: anthropic.claude-3-opus sélectionné parmi la liste des modèles disponibles 3
- Température: Configuration par défaut maintenue pour les tests initiaux 3

### Gestion des Secrets

- Création d'un secret Kubernetes nécessaire pour stocker la clé API de manière sécurisée 22
- Référence au secret via une variable d'environnement dans la configuration du coordinateur Starburst 10
- Vérification de l'existence du secret avec la commande: `kubectl get secret -n starburst` 10

### Configuration Proxy Proposée

Deux approches discutées:

1. Variables JVM globales (première approche, abandonnée):
    
    - `-Dhttp.proxyHost` et `-Dhttp.proxyPort=8080` dans jvm.config 5
    - Risque d'impact sur toutes les connexions HTTP de la machine 56
2. Propriétés HTTP client spécifiques (approche retenue):
    
    - Configuration au niveau du protocole générique HTTP client 56
    - Ajout de propriétés proxy similaires à celles utilisées ailleurs dans la configuration 523

## Modèles AI Disponibles

Liste des modèles découverts via l'API:

- Mistral (mistral-8-instruct) 24
- Claude Opus (anthropic.claude-3-opus) - sélectionné 3
- Autres modèles non spécifiés dans le transcript 18

Le choix s'est porté sur Claude Opus car il s'agit d'un modèle de raisonnement ("reasoning model"), considéré comme offrant la meilleure qualité pour les cas d'usage prévus. 324

## En Attente de Confirmation

- Configuration proxy finale: Validation que la configuration HTTP client spécifique fonctionne sans impacter les autres connexions 6
- Test de connexion au modèle: Vérification que le modèle Claude Opus répond correctement après la configuration proxy 1314
- Coût du modèle: Claude Opus n'est probablement pas le moins cher, mais priorité donnée à la qualité pour les tests 3
- Demande de modèle spécifique: Possibilité de demander l'intégration d'un modèle de raisonnement spécifique si nécessaire 22

## Planification et Disponibilité

### Sessions de Travail Programmées

- Aujourd'hui: Session interrompue vers 14h30 pour reprendre après le déjeuner 2
- Demain: Disponibilité de Pascal Gasp de 11h à 16h pour continuer le travail d'intégration 825

### Protocole de Gestion du Temps

Pascal Gasp a demandé à BIANE Mohamed de:

- Bloquer des créneaux complets dans l'agenda, incluant les pauses déjeuner 9
- Envoyer un SMS en cas de modification de réunion plutôt que de simplement déplacer dans l'agenda 8
- Maintenir les créneaux bloqués même en cas de déconnexion/reconnexion pour assurer le suivi du temps passé 89

Cette approche permet à Pascal Gasp de suivre précisément son temps de travail et de justifier sa disponibilité auprès de sa hiérarchie. 8

## Contexte Organisationnel

### Restructuration de l'Offre

Une restructuration est en cours avec GCP pour définir comment gérer les demandes et créer une offre extensible qui ne se limite pas à Starburst mais inclut d'autres solutions comme Satané. 7

### Événement à Venir

BIANE Mohamed a reçu une invitation pour un événement le 9 juin et a confirmé sa participation. 26

## Actions à Réaliser

- BIANE Mohamed: Implémenter la configuration proxy HTTP client spécifique dans les fichiers de configuration Starburst (14h30) 26
- BIANE Mohamed: Tester la connexion au modèle Claude Opus après configuration proxy (14h30) 2
- BIANE Mohamed: Bloquer le créneau de demain 11h-16h dans l'agenda pour la session de travail avec Pascal Gasp 89
- BIANE Mohamed: Poser la question à l'équipe sur la nécessité du proxy et son impact sur les autres connexions 1415
- BIANE Mohamed: Vérifier la disponibilité d'un modèle de raisonnement spécifique si Claude Opus ne convient pas 1922

## Prochaine Session

Reprise prévue aujourd'hui vers 14h30 après confirmation par SMS de BIANE Mohamed, puis session complète demain de 11h à 16h (avec interruption pour réunion d'équipe de 11h à 11h30).