## Sujet

Yann, consultant indépendant en mission chez Groupe ADP depuis quatre jours, sollicite Thierry et Pascal (Starburst) pour évaluer l'adoption de Starburst afin de résoudre plusieurs problématiques critiques : coûts Synapse élevés (300-400k€/an), migration BO vers Power BI mal pensée, absence de Direct Query, et besoin d'hybridation cloud/on-prem dans le cadre d'un rapatriement partiel des workloads 123. Yann doit présenter une estimation financière et une trajectoire technique le 5 mai lors du passage en production forcé de Power BI 456.

## Ce qui a été discuté

### Contexte et parcours des participants

- Thierry : Commercial Starburst, secteur public/ADP, présent en début de réunion avant de partir à 30 minutes pour un autre meeting 478
- Pascal Gasp : Solution Architect chez Starburst depuis environ quatre ans, expert technique, en vacances à Madère pour un ultra-trail mais disponible pour préparer les livrables 8910
- Yann : Consultant indépendant, anciennement chez Atos, en mission chez Groupe ADP depuis lundi (quatre jours au moment de la réunion), avec 25 ans d'expérience data 5811. Il a déjà travaillé avec Trino à la DGFIP, son équipe ayant participé à la mise en place de Trino sur les données d'amendes, et il a poussé Starburst dans plusieurs environnements. Il connaît aussi bien Athena sur AWS 411

### Situation actuelle chez Groupe ADP

Migration cloud et retour on-prem

- ADP a fait un choix Azure il y a quelques années, migration encore en cours 4
- Migration de BO vers Power BI en cours, mais réalisée "dans la douleur" car mal pensée : transposition directe sans prendre en compte les particularités de Power BI 56
- Passage en production forcé le 5 mai malgré des utilisateurs réticents ("pas chauds") 56
- Actuellement environ deux tiers d'usage sur Power BI, un peu plus d'un tiers encore sur BO 2
- Entre 5.000 et 6.000 refresh de données par mois cumulés sur BO et Power BI, dont environ 2.000 refresh de reports encore sur BO en mars 12
- Programme de rapatriement du cloud vers on-prem déjà décidé : ADP est une société orientée Capex (investissement) et les coûts Opex cloud sont trop élevés 2313
- Achat de stockage S3 on-prem en cours, rapatriement partiel prévu (pas tout), notamment les workloads Synapse les plus coûteux 3
- La partie stockage est quasi actée pour repasser en on-prem, la partie Power BI n'est pas encore décidée 13

Problématiques techniques identifiées

- Aucun Direct Query actuellement : tout est chargé dans Power BI, ce qui consomme énormément 16
- Coûts Synapse très élevés : entre 300.000 et 400.000 € par an juste pour l'utilisation de Synapse (calcul du data warehouse et extraction vers Power BI) 12
- Volumes de données importants sur bagage, flux passagers, etc. Les utilisateurs avaient l'habitude d'un univers BO réactif avec critères précis 6
- Synapse utilisé uniquement en mode technique : données entrantes, processing, puis extraction vers Power BI. Aucun accès direct utilisateur à Synapse 1415
- Certains datasets Power BI sont énormes alors que les utilisateurs n'utilisent probablement que 5 à 10% maximum du contenu 15
- Modélisation inadaptée : schémas en flocons transposés de BO alors que Power BI déteste cela 16. Optimisations avec clés numériques dynamiques créant des galères d'exploitation (impact et rechargement complet nécessaires) 16
- Aucune approche de productivisation de la donnée : pas de couche sémantique, pas de pré-agrégation, pas de réutilisabilité 17
- Pas d'analyse d'usage ni d'impact avant migration : environ 50-60% de "trucs qui servent à rien" ont été migrés 1618

Architecture actuelle

- BO connecté à Oracle on-prem 2
- Synapse dans Azure pour le processing et l'alimentation de Power BI 114
- Databricks utilisé par des data scientists qui consomment les mêmes données sources préparées pour Synapse 19
- Trois environnements identifiés : Dev, Recette, Prod (pas de Préprod, ce qui a surpris Yann) 20

### Rôle et missions de Yann chez ADP

- Direction de projet sur un très gros programme appelé CRE (indicateurs de disponibilité des infrastructures aéroportuaires) 2122
- Programme sur 10 ans avec impact de 24 millions €/an de plus ou moins-values selon les indicateurs, pilotant 800 millions € d'investissement 22
- Yann s'occupe de la partie data du sujet 22
- Le directeur digital (Ali) lui a confié la gestion temporaire de la Data Factory car le responsable est parti fin 2023 (T3 ou T4) 2223
- Une personne en interne (non data) arrive en juin pour prendre la direction, Yann devra la seconder et la former 22
- Le CTO est l'ancien responsable de la Data Factory, donc il a une bonne connaissance du contexte 23

### Constats de Yann sur les choix passés

- Choix souvent mal éclairés, intégrateur (Capgemini sur le projet SPA Power BI) pas assez challengé 1823
- Capgemini s'est contenté de transposer sans changer ce qui devait l'être 18
- Le "B.A.-BA de la migration BO" n'a pas été fait 18
- Yann doit jouer "l'oiseau de mauvais augure" en arrivant avec ces constats, mais c'est nécessaire 2425

### Intérêts identifiés pour Starburst

1. Résoudre le problème du Direct Query

- Power BI charge tout actuellement, ce qui coûte très cher avec Synapse 16
- Starburst permettrait du Direct Query performant sans les coûts prohibitifs de Synapse en Direct Query 6

2. Réduire drastiquement les coûts Synapse

- Sortir de Synapse pourrait faire économiser jusqu'à 400.000 €/an 25
- Même en investissant 100-150-200k€ dans Starburst + coûts de calcul, le gain serait significatif 25

3. Hybridation cloud/on-prem

- Besoin critique pour le rapatriement progressif des workloads 31321
- Starburst peut fédérer de façon transparente du cloud et du on-prem 21
- Permet de sortir de Synapse tout en gérant l'hybridation 21

4. Utilisation future full on-prem

- Si tout le stockage doit être rapatrié on-prem à terme, Starburst peut suivre cette trajectoire 21

### Architecture et avantages techniques proposés par Pascal

Éviter la copie de données

- Starburst permet de créer des vues matérialisées pour remplacer les mécanismes d'extraction actuels 26
- Les données restent dans l'Object Storage (S3), pas de copie hors plateforme 26
- Gain de performance équivalent aux copies Synapse mais sans sortir de la plateforme 26

Capacité de Direct Query

- Starburst peut simuler l'architecture actuelle (vues agrégées) tout en ajoutant le Direct Query 2728
- Amélioration de certains use cases avec des millions d'enregistrements en Direct Query 28

Couche sémantique unifiée et sécurité rationalisée

- Starburst permet de créer une couche sémantique intermédiaire qui expose les données à tous les consommateurs (Power BI, Databricks, etc.) 2930
- Gestion de la sécurité centralisée sur cette couche, évitant de dupliquer la sécurité dans Synapse, Power BI et Databricks 2931
- Actuellement : sécurité gérée uniquement dans Power BI, Synapse n'est accessible qu'aux services techniques 1931
- Avec Starburst : sécurité posée une seule fois sur la couche backend, tous les consommateurs en bénéficient automatiquement 29

Hybridation sécurisée cloud/on-prem

- Architecture hybride nécessite deux clusters Starburst (un on-prem, un cloud), ce qui augmente légèrement les coûts mais apporte des garanties de sécurité 3233
- L'interconnexion de clusters gère la sécurité en direct 32
- Le cluster on-prem filtre toutes les données qui ne doivent pas sortir, garantissant qu'elles restent on-prem 32
- Les données sont computées localement, réduisant les transferts 32

Migration progressive et sans rupture

- Starburst permet une migration progressive, pas en Big Bang comme la bascule BO/Power BI actuelle 303334
- Les consommateurs (Power BI, Databricks) continuent à consommer les mêmes vues 33
- En arrière-plan, on peut déplacer progressivement les données du cloud vers on-prem de façon transparente 33
- Exemple : une vue consomme d'abord des données cloud, puis on débranche et on la rebranche sur l'on-prem sans que les utilisateurs ne voient la différence 33
- Cela sécurise la migration sans mettre à risque le business actuel 33

Découplage consommation/stockage

- Starburst agit comme une couche d'intermédiation qui "cache toute la misère derrière" 3035
- Découple la consommation de la donnée du mode de stockage 35
- Prépare l'architecture cible sans nécessiter de tout refaire 35

Réutilisabilité et nouveaux use cases

- Une couche sémantique permet de créer de nouveaux use cases au-delà du dashboarding 17
- Les data scientists Databricks pourraient consommer les données préparées pour Power BI via Starburst 1930

### Éléments nécessaires pour le chiffrage

Informations demandées par Thierry et Pascal

- Volume de données brassées (pas seulement stockées) 2036
- SLA attendus 20
- Nombre de queries parallèles 20
- Nombre d'environnements (estimé à 3-4 par Yann) 20
- Nombre d'utilisateurs concurrents 36
- Répartition des workloads : ad hoc / batch / temps réel 28
- Nombre d'utilisateurs Power BI 37
- Types d'utilisateurs Synapse (uniquement technique actuellement) 1437

Estimation initiale de Yann sur la répartition

- Si on part du principe que les refresh BO (qui ne marchent pas bien sur Power BI) doivent être remplacés par du Direct Query : environ 70% batch / 30% ad hoc 28

Approche de Pascal

- Envoi d'un questionnaire détaillé à Yann pour collecter les informations 3638
- Deux approches possibles : 3738
    
    1. Approche précise : collecter les workloads détaillés et dimensionner le cluster en conséquence
    2. Approche budget : partir d'un niveau d'investissement et définir quel type de workload peut atterrir dessus, puis voir comment grossir

### Livrables et prochaines étapes

Ce que Pascal va préparer

- Questionnaire détaillé pour identifier les workloads et dimensionner le cluster 3539
- Argumentaire béton sur les avantages de Starburst dans le contexte ADP 3940
- Use case d'un client ayant migré de Synapse vers Starburst avec les bénéfices obtenus (Pascal a trouvé un exemple où le client a divisé par deux ses coûts et gagné en TCO) 936
- Liste des avantages de la bascule (éviter copie de données, couche sémantique, hybridation, sécurité rationalisée, migration progressive, etc.) 940

Planning

- Pascal prévoit d'envoyer les documents lundi soir ou mardi matin/dans la journée (il est en vacances à Madère pour un ultra-trail) 941
- Yann et Pascal feront des allers-retours pour affiner l'argumentaire et s'assurer qu'il colle au contexte ADP 39
- Toute la semaine prochaine disponible pour avancer avant la présentation du 5 mai 9

## Compréhension / Synthèse

Yann arrive chez ADP dans un contexte complexe : migration BO/Power BI mal exécutée, coûts Synapse explosifs (300-400k€/an), et stratégie de rapatriement cloud vers on-prem déjà actée. Il identifie Starburst comme solution potentielle pour trois enjeux critiques : (1) sortir de Synapse et réduire drastiquement les coûts, (2) permettre du Direct Query performant pour Power BI, et (3) gérer l'hybridation cloud/on-prem de façon transparente pendant la migration progressive. Pascal confirme la pertinence de Starburst pour ces cas d'usage et souligne des avantages supplémentaires : couche sémantique unifiée, sécurité rationalisée, découplage consommation/stockage, et migration sans rupture. L'objectif est de fournir à Yann un argumentaire solide et une estimation financière pour sa présentation du 5 mai, en s'appuyant sur un cas client similaire et un dimensionnement adapté aux workloads ADP.

## Actions

- Pascal : Envoyer à Yann un questionnaire détaillé pour identifier les workloads (volume de données brassées, SLA, nombre de queries parallèles, répartition ad hoc/batch/temps réel, nombre d'utilisateurs concurrents, etc.) afin de dimensionner le cluster Starburst 353639
- Pascal : Préparer un argumentaire structuré sur les avantages de Starburst dans le contexte ADP (éviter copie de données, couche sémantique, hybridation cloud/on-prem, sécurité rationalisée, migration progressive sans rupture, découplage consommation/stockage) 93940
- Pascal : Fournir un use case client ayant migré de Synapse vers Starburst avec les bénéfices obtenus (division par deux des coûts, gain en TCO) 936
- Pascal : Livrer l'ensemble des documents (questionnaire, argumentaire, use case) d'ici lundi soir ou mardi dans la journée malgré ses vacances à Madère 941
- Yann : Collecter les informations demandées dans le questionnaire (volumes de données, nombre d'environnements, utilisateurs, workloads, etc.) 353638
- Yann : Vérifier le nombre exact d'environnements chez ADP (estimation initiale : 3 à 4) 20
- Yann : Questionner l'équipe ADP sur le volume de données brassées dans Synapse 36
- Yann et Pascal : Faire des allers-retours sur l'argumentaire pour l'affiner et le renforcer en fonction du contexte ADP 39
- Yann : Préparer la présentation du 5 mai avec l'estimation financière et la trajectoire technique Starburst 442