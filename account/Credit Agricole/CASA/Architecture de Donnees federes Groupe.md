

# **Plateforme de Données Fédérées du Groupe** 

# **Crédit Agricole**


Pascal Gasp \-  *Starburst Senior Solution Architect*   
Thierry Salmon-Legagneur \- *Starburst Enterprise Account Executive*

# 

[1\. Résumé	3](#heading=)

[2\. Contexte et Problématique	4](#heading=)

[2.1. Analyse de l'Existant	4](#heading=)

[2.2. Objectifs Stratégiques de la Cible	4](#heading=)

[3\. Principes d'Architecture	5](#heading=)

[4\. Architecture Logique et Technique	6](#heading=)

[4.1. Vue Macro (High-Level Architecture)	6](#heading=)

[4.2. Vue Détaillée : Composition des Data Products	7](#heading=)

[5\. Fonctionnement Opérationnel et Cycle de Vie	9](#5.-fonctionnement-opérationnel-et-cycle-de-vie)

[6\. Conclusion et Bénéfices Attendus	11](#heading=)

## **1\. Résumé** 

Ce document est une proposition d'architecture cible pour la refonte majeure des échanges de données au sein du Groupe Crédit Agricole. Cette initiative stratégique ne se limite pas à une mise à niveau technique ; elle ambitionne de transformer radicalement le modèle opérationnel historique, centralisé et siloté, en une architecture fédérée de type **Data Mesh**. Cette évolution est indispensable pour aligner le SI du Groupe avec ses ambitions digitales, notamment le déploiement de l'IA à l'échelle et la personnalisation de l'expérience client.

Cette transformation répond à un double impératif critique pour la compétitivité du Groupe :

1. **Souveraineté et Responsabilité :** Garantir aux différentes entités (Banque de Détail, Assurances, Banque de Financement et d'Investissement, Crédit à la Consommation, etc.) la maîtrise totale et la responsabilité de leurs données, de leur cycle de vie et de leur conformité réglementaire.  
2. **Fluidité et Agilité :** Accélérer la création de valeur métier en décloisonnant les patrimoines de données via une **Marketplace unifiée** et un moteur de virtualisation haute performance (**Starburst**). Cette approche permet de construire une vision client 360° transversale sans nécessiter de projets de recopie massive de données, réduisant ainsi les coûts et les délais.

## **2\. Contexte et Problématique**

### **2.1. Analyse de l'Existant**

Le paysage actuel des données, hérité de décennies de construction en silos, souffre de limitations structurelles qui freinent l'innovation et alourdissent la maintenance :

* **Fragmentation et Silos Métiers Hermétiques :** Les données clients sont éparpillées entre plusieurs systèmes d'information étanches et hétérogènes. Il est aujourd'hui extrêmement complexe, voire impossible, d'obtenir une vue unifiée d'un client "Groupe" (par exemple, un client bancarisé détenant également des produits d'assurance et de crédit). Cette fragmentation limite les capacités de vente croisée (cross-selling) et d'analyse globale des risques.  
* **Flux "Spaghetti" et Dette Technique Croissante :** Les échanges inter-entités reposent majoritairement sur des flux point-à-point (fichiers plats via SFTP, ETLs ad-hoc) développés au fil de l'eau sans vision d'ensemble. Ce maillage complexe crée une dépendance forte entre les systèmes : la moindre modification d'un schéma de données source peut casser une chaîne de traitement en aval, rendant la maintenance coûteuse et risquée.  
* **Redondance, Coûts et Risques de Qualité :** Pour croiser des données, les entités sont souvent contraintes de les recopier physiquement et intégralement dans leurs propres silos de données ("Data Swamps"). Cela génère non seulement des coûts de stockage et de transfert inutiles, mais aussi des risques majeurs de désynchronisation : plusieurs versions de la "vérité" coexistent, sapant la confiance dans les rapports analytiques.  
* **Time-to-Insight Critique :** Le délai moyen pour obtenir l'accès à une nouvelle source de données se compte en semaines, voire en mois. Chaque demande est traitée comme un projet informatique spécifique nécessitant des ouvertures de flux réseau, des développements d'ingestion et des validations de sécurité manuelles, ce qui est incompatible avec le rythme des besoins métiers actuels.

### **2.2. Objectifs Stratégiques de la Cible**

* **Accélération Drastique (Time-to-Market) :** Permettre aux Data Scientists, analystes et applications métiers d'accéder aux données pertinentes en quelques heures ou jours, via un portail libre-service, sans attendre des cycles de développement IT longs.  
* **Vision 360° Fédérée et Temps Réel :** Offrir la capacité d'interroger des données réparties (ex: *Compte Bancaire* chez Entité A \+ *Contrat Assurance* chez Entité B) comme s'il s'agissait d'une base de données unique et logique. L'accès se fait à la source, garantissant la fraîcheur de l'information sans duplication persistante.  
* **Conformité et Sécurité "By Design" :** Assurer que chaque accès respecte scrupuleusement les politiques de sécurité (GDPR, Secret Bancaire, règles internes) de l'entité propriétaire. La sécurité doit être appliquée dynamiquement au moment de la requête, quel que soit le consommateur, garantissant une traçabilité et une auditabilité complètes.

## **3\. Principes d'Architecture** 

L'architecture s'appuie sur les quatre piliers du paradigme **Data Mesh**, adaptés aux spécificités organisationnelles et technologiques du Groupe Crédit Agricole :

1. **Domaine Oriented Ownership (Souveraineté des Domaines) :**  
   * Chaque entité juridique ou métier est considérée comme un "Domaine" autonome.  
   * Elle reste pleinement propriétaire de ses données et responsable de leur qualité, de leur cycle de vie (rétention, archivage) et de leur infrastructure de stockage (S3, HDFS, SGBD Oracle/Postgre, etc.).  
   * Elle conserve la liberté de choisir ses outils de catalogage interne (Nectarine avec Ab Initio, Collibra, Data Galaxy,  des solutions maison…) pour gérer son dictionnaire de données, tant que ces outils sont capables d'exposer des métadonnées via des standards d'interopérabilité définis par le Groupe.  
2. **Data as a Product (La Donnée comme Produit) :**  
   * Changement de paradigme : les entités ne partagent plus des tables techniques brutes, mal nommées et non documentées.  
   * Elles exposent des **"Data Products"** : des ensembles de données nettoyés, modélisés, richement documentés.  
   * **Le Data Contract :** Chaque produit est régi par un **Data Contract** (Contrat de Données). Ce contrat explicite l'engagement de service entre le producteur et le consommateur. Il formalise trois dimensions :  
     * **Sémantique :** La garantie de stabilité du schéma de données.  
     * **Service (SLA) :** Les engagements de fraîcheur, de disponibilité et de qualité.  
     * **Politique (Policy) :** Les règles de sécurité et d'usage spécifiques appliquées au consommateur (filtrage, masquage).

   

3. **Self-Serve Data Infrastructure (Infrastructure en Libre-Service) :**  
   * La complexité technique sous-jacente (connexions réseaux, formats de fichiers, drivers) est masquée par la plateforme.  
   * Les équipes data disposent d'un moteur de requête distribué (Starburst) et d'outils de création de produits qui leur permettent de publier et consommer des données de manière autonome, sans avoir à gérer la complexité de l'infrastructure basse.  
4. **Federated Computational Governance (Gouvernance Fédérée) :**  
   * Un équilibre est trouvé entre global et local. Les règles globales (interopérabilité des métadonnées, standards de sécurité, taxonomies communes) sont définies par le Groupe.  
   * L'application et l'exécution de ces règles sont automatisées et décentralisées au sein de chaque entité. Cela évite le goulot d'étranglement typique des équipes de gouvernance centrales, tout en assurant une cohérence d'ensemble.

   

## **4\. Architecture Logique et Technique**

### **4.1. Vue Macro (High-Level Architecture)**

Le schéma ci-dessous illustre la séparation claire des responsabilités entre le plan de contrôle et le plan de données . La zone centrale (Marketplace) est enrichie d'un composant clé : le **Contract Manager**, véritable tiers de confiance numérique qui gère le cycle de vie des accès

**Flux Principaux et Interactions :**

1. **Publication (Push Metadata) :** Les Catalogues Locaux poussent les métadonnées vers la Marketplace Groupe .  
2. **Découverte & Initialisation de Contrat (Marketplace) :** Un utilisateur cherche un produit et initie une demande. Cette action crée un "Data Contract" à l'état de brouillon, définissant l'usage prévu et la durée .  
3. **Contractualisation (Habilitation Workflow) :** Le Workflow management central orchestre la validation de ce contrat par le Data Owner. Une fois le contrat "signé" (validé), il est traduit automatiquement en une Politique d'Accès Technique (*Policy*) .  
4. **Déploiement (Push Policy) :** Cette politique technique est poussée vers le moteur Starburst local de l'entité concernée .  
5. **Consommation (Contract Enforcement) :** Lors de la requête, Starburst consulte sa base de politiques qui lui a été poussée **pour exécuter le contrat en temps réel** (ex: masquer une colonne sensible définie dans les clauses du contrat), garantissant une conformité totale "By Design" .  
   ![][image1]

### **4.2. Vue Détaillée : Composition des Data Products**

Cette vue plonge au cœur de l'infrastructure de données d'une entité. Starburst n'est pas utilisé ici comme un simple connecteur SQL, mais comme une véritable **plateforme de création et de service de produits de données**.

**Description détaillée des composants clés :**

* **Cluster Starburst & Query Engine :** Il assure la fédération de requêtes massivement parallèles. Grâce à ses connecteurs natifs, il se connecte aux sources hétérogènes (Oracle, Hadoop, PostgreSQL, S3, NoSQL) sans déplacer la donnée ("Compute to Data"). Il optimise les plans d'exécution pour minimiser les transferts réseaux et intègre des mécanismes de mise en cache intelligente (Warp Speed) pour offrir des performances proches du natif.  
* **Couches Sémantiques (Semantic Layers) :** Ce sont des vues logiques définies dans Starburst qui abstraient la complexité technique et le modèle physique. Elles transforment des noms de colonnes cryptiques (TBL\_01\_COL\_X) en concepts métier clairs et partagés (Montant\_Transaction\_EUR). C'est ici que s'opère la normalisation des données.  
* **Data Products :** Ce sont des vues exposées, sécurisées et optimisées, composées à partir des couches sémantiques. Un Data Product peut être une agrégation complexe de plusieurs tables, présentée comme une table simple et performante pour le consommateur final.  
* **Interopérabilité et Standardisation (Couche d'Accès Unifiée) :** Starburst agit comme un "traducteur universel" qui uniformise l'accès aux données. Quelle que soit la technologie de stockage sous-jacente (fichiers Parquet sur S3, documents JSON dans Mongo, tables Oracle), Starburst expose la donnée via un standard unique : le **SQL ANSI**.  
  * **Découplage Consommateur/Producteur :** Cette abstraction permet de découpler les usages (BI, IA, App) des choix techniques de stockage. Si une entité migre d'Hadoop vers le Cloud, le Data Product exposé en SQL reste inchangé pour le consommateur.  
  * **Compatibilité Universelle :** Cela garantit que tout outil du marché (Tableau, PowerBI, Excel) ou langage de Data Science (Python/Pandas, R) compatible JDBC/ODBC peut consommer les Data Products instantanément, sans développement de connecteurs spécifiques.  
* **Stargate (Liaison Inter-Cluster) :** Cette fonctionnalité avancée de Starburst permet de créer un "tunnel" sécurisé entre les clusters d'entités (ex: Entité A et Entité B). La liaison s'établit directement entre **deux couches sémantiques exposées**. Cela garantit que le **calcul est exécuté localement** sur le cluster source (ex: Entité B), assurant ainsi l'**application locale des règles de sécurité** (filtrage, masquage) avant tout transit. Cela permet à l'Entité A d'enrichir ses données avec celles de l'Entité B selon une approche **Zero-Copy"**, où seuls les résultats sécurisés transitent via le réseau.  
* **Sécurité ABAC/RBAC Intégrée :** Le moteur de politique intercepte chaque requête SQL avant son exécution. Il applique des politiques de contrôle d'accès granulaires à la volée :  
  * **Row-Level Filtering :** Restreindre les lignes visibles (ex: *Un conseiller ne voit que les clients de son agence*).  
  * **Column Masking** : Masquer ou hacher des colonnes sensibles (ex: Masquer les 10 premiers chiffres du PAN carte bleue ou Remplacer le nom par un pseudonyme).  
    Cela assure une protection dynamique des données sensibles sans avoir à créer de multiples vues physiques pour chaque profil utilisateur.

### **5\. Fonctionnement Opérationnel et Cycle de Vie** {#5.-fonctionnement-opérationnel-et-cycle-de-vie}

Le cycle de vie complet d'un partage de données dans cette architecture est standardisé et structuré autour de l'objet central qu'est le **Data Contract** (Contrat de Données). Ce processus se déroule en 5 étapes clés, transformant une simple demande d'accès en un accord formel, sécurisé et exécutable techniquement.

**1\. Conception et Création (Local)**

* **Identification :** L'équipe Data de l'Entité A identifie un besoin métier ou une opportunité de valorisation (ex : un produit "Customer 360").  
* **Modélisation :** Via l'interface Starburst, les Data Engineers créent les vues sémantiques sur leurs données locales, masquant la complexité physique.  
* **Enrichissement (Optionnel) :** Si nécessaire, ils établissent une connexion via *Stargate* pour enrichir ces données avec des informations détenues par une autre entité (ex : encours de crédit de l'Entité B), sans ingestion physique ("Zero-Copy").

**2\. Publication et Référencement (Local vers Central)**

* **Publication :** Une fois le produit testé, il est publié. Le Catalogue Local scanne automatiquement l'environnement Starburst pour récupérer les métadonnées techniques (schéma, lignage).  
* **Définition du Contrat :** Le Data Owner associe à son produit des métadonnées de service (SLA, fraîcheur) et définit les **Templates de Contrat** disponibles (ex : "Accès Standard", "Accès Restreint RGPD", "Accès VIP").  
* **Push :** Ces informations sont poussées vers la Marketplace Groupe, rendant le produit et ses conditions d'accès visibles au niveau Groupe.

**3\. Découverte et Initialisation du Contrat (Central)**

* **Recherche :** Un Data Scientist de l'Entité C (le Consommateur) se connecte à la Marketplace Groupe et identifie le produit "Vision Client 360".  
* **Demande (Draft) :** Il initie une demande d'accès. Cette action crée un **Data Contract à l'état de brouillon (Draft)**.  
* **Contextualisation :** Le consommateur doit préciser les termes de sa demande dans le contrat :  
  * **Intention d'usage :** (ex : "Entraînement de modèle IA Risque").  
  * **Durée souhaitée :** (ex : 30 jours).

**4\. Habilitation et Gouvernance : La Contractualisation (Workflow)**

* **Négociation :** Le Workflow central notifie le Data Owner de l'Entité A. Celui-ci analyse le contrat brouillon. Il ne se contente pas de valider ; il peut amender les clauses de sécurité en fonction du profil du demandeur.  
  * *Exemple :* "Accord pour l'usage IA, mais ajout d'une clause de **Pseudonymisation** (Column Masking) obligatoire sur les noms des clients."  
* **Signature & Traduction :** Une fois le Data Owner satisfait, il valide le contrat qui passe au statut **"Actif"**. Le Workflow traduit alors automatiquement les clauses métier (règles d'accès, masquages, validité temporelle) en une **Politique d'Accès Technique (Policy)** (format JSON/YAML).  
* **Déploiement (Push Policy) :** Cette politique technique est déployée instantanément et automatiquement sur le cluster Starburst de l'Entité A.

**5\. Consommation : Exécution du Contrat (Fédérée)**

* **Accès :** L'utilisateur C connecte son outil d'analyse (Tableau, Python, etc.) au point d'entrée Starburst et exécute sa requête SQL.  
* **Contract Enforcement (Mise en application) :** Le moteur Starburst intercepte la demande en temps réel. Il consulte le moteur de politique local pour appliquer strictement les termes du contrat actif :  
  * Il vérifie que la date courante est bien incluse dans la période de validité du contrat.  
  * Il applique dynamiquement les filtres et masquages (le Data Scientist reçoit les données, mais avec les noms hachés comme stipulé).  
* **Auditabilité :** La requête est exécutée, les résultats sont renvoyés, et l'opération est loguée en lien avec l'identifiant unique du Data Contract, assurant une traçabilité totale pour les audits.  
  


## **6\. Conclusion et Bénéfices Attendus**

Cette architecture marque une rupture avec les modèles traditionnels et permet au Crédit Agricole de résoudre le dilemme historique entre **agilité locale** et **cohérence globale**.

* **Efficacité Opérationnelle et Réduction des Coûts :** Suppression drastique des projets d'intégration point-à-point et réduction des coûts de stockage liés à la redondance des données (suppression des "Data Swamps").  
* **Sécurité Renforcée et Auditabilité :** Les règles de sécurité ne sont plus disséminées et dupliquées dans le code de multiples applications consommatrices, mais centralisées dans des politiques claires, auditables et appliquées uniformément par la plateforme.  
* **Valorisation du Patrimoine de Données :** La Marketplace transforme un patrimoine technique dormant et opaque en un catalogue de produits actifs, documentés et faciles d'accès, accélérant ainsi les initiatives d'IA et de Business Intelligence à travers tout le Groupe.  
* **Transformation Culturelle :** Au-delà de la technologie, cette architecture incarne un changement de culture : les équipes ne sont plus de simples 'gestionnaires de stocks' de données, mais de véritables 'fournisseurs de produits', responsables de la satisfaction de leurs clients internes.

Bonsoir Arnaud,

Merci pour votre retour. Je prends le temps d'analyser les questions que vous avez listées et je reviendrai vers vous avec des réponses précises en début de semaine prochaine.

En parallèle, j'ai finalisé la note d'architecture comme convenu. J'en ai profité pour soumettre le scénario basé sur les "connecteurs" à notre Architecture Board. Après plusieurs itérations, ce modèle soulève des réserves importantes :

* **Intrusivité :** Le fait de forcer tous les flux à passer par les connecteurs risque d'impacter la performance du réseau.  
* **Interopérabilité :** Le connecteur devrait supporter une grande variété de modes d'accès (ODBC, JDBC, API REST, Python, PowerBI Connector...) et de clients (PowerBi, Tableau, Cognos, Qlik Sense...).  
* **Performance :** En agissant comme un proxy sur Starburst, le connecteur devrait être capable de supporter les optimisations natives de l'outil (ex: *Spooling Protocol*).

C'est pourquoi vous trouverez dans la note d'architecture ci-jointe une **solution alternative**.

Cette approche permet d'assurer la gestion de contrat et l'application temps réel des politiques d'usage (ou révocation), tout en étant plus légère. Elle s'appuie sur des standards du marché et ne nécessite pas de développement spécifique, évitant ainsi les écueils cités plus haut.

Comme convenu, je vous propose d’approfondir notre réflexion commune lors d’une réunion à positionner début janvier. Je reste, néanmoins, disponible la semaine prochaine pour en discuter.  
