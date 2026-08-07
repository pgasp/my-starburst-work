**Attendees:**
- Nicolas Lesueur — IMSA, chef de projet / sponsor technique POC
- Pascal Gasp — Starburst, Solutions Engineer
- Autres participants IMSA (non identifiés : 4 speakers supplémentaires)

**Action Items:**
- Pascal to formaliser par mail l'extension d'accès au cluster IMSA pendant les vacances (Nicolas veut continuer à explorer) → avant le 27 août
- Pascal to investiguer pourquoi le modèle Qwen/Llama 2.5 n'a pas été accepté comme LLM AIDA (format model ID ?)
- Nicolas to explorer l'interface AIDA conversationnelle avec le Data Product retail TPC-H déployé

**Meeting Summary:**
- Dernier atelier POC avant la coupure d'été — session centrée sur 3 axes : perf Oracle+Iceberg, configuration LLM local, Data Products + AIDA
- Tests de jointure multi-source validés : la fédération Oracle/Iceberg fonctionne, avec sensibilité à l'ordre des tables dans les jointures
- LLM local configuré sur le cluster IMSA (certificat TLS importé en K8s secret `llm-local`, Claude 3.5 Sonnet connecté comme modèle externe)
- Data Product TPC-H retail déployé et publié (4 vues dans `data_product.retail`) — couche sémantique opérationnelle
- AIDA non visible dans l'interface au moment de la clôture — point de config restant à investiguer (vraisemblablement lié à l'ordre des étapes d'activation)
- Prochain RDV : 27 août

*(Pas d'enregistrement Chorus — session Teams directe)*

---

# Dernier Atelier POC IMSA — Couche Sémantique, Data Products & AIDA

Jeudi, 07 Aug 26

## Tests de performance Data Fédération Oracle + Iceberg

Reprise des tests de jointure multi-source avec 3 tables dont une à 74 millions d'enregistrements. Résultats selon l'ordre des tables dans la requête :

| Configuration | Temps |
|---|---|
| Oracle (2 tables) + Iceberg (74M en dernier) | 5m 47s |
| Oracle (2 tables) + Iceberg (petit en dernier) | 7m 14s |
| Oracle + Iceberg (petit au milieu) | 9m 33s |

Analyse : l'absence de statistiques sur Oracle empêche le join pushdown automatique — l'optimizer ne peut pas choisir le bon ordre. Sujet d'optimisation identifié (partitionnement, `UPDATE STATISTICS HIGH`) mais non prioritaire pour l'instant. À traiter en prod si le contrat est signé.

## Configuration LLM local pour AIDA

Objectif : connecter un modèle LLM local au cluster IMSA pour activer AIDA.

**Étapes réalisées :**
- Export du certificat TLS depuis le browser (URL du serveur LLM) → sauvegarde en `.crt` sur la VM Linux
- Encodage base64 du certificat → création Kubernetes secret `llm-local` (type `Opaque`) dans le namespace Starburst
- Modification `sep-poc-values.yaml` : ajout de l'import du certificat dans l'`initFile` + référence au secret K8s dans les volumes
- Commit & push GitLab (branche master) — message : "Ajout du certificat du Llm local"
- Helm upgrade déployé

**Modèles testés :**
- Claude 3.5 Sonnet (API compatible, model ID `claude-3-5-sonnet`) → connexion OK
- Qwen 2.5 / Llama ("le 2.5") → connexion KO — raison non identifiée (format model ID ?)

## Data Products et Couche Sémantique

### Préparation des données TPC-H en Iceberg

Création d'un schéma Iceberg `tpch` par `CREATE TABLE AS SELECT` depuis `tpch.sf100` pour toutes les tables TPC-H (customer, orders, lineitem, part, supplier, partsupp, nation, region). La table `lineitem` à ~1 milliard de lignes est la plus longue à copier.

### Activation Data Products

- Ajout de 2 lignes de config dans `sep-poc-values.yaml` (section coordinateur, sans majuscule sur le mot-clé `enable`)
- Catalog `data_product` créé (underscore, pas tiret)
- Helm upgrade pour prise en compte

### Gouvernance et rôles Data Products

Architecture expliquée : le `dp_user_service` est un compte de service interne au coordinateur (loopback, pas de mot de passe) qui impersonne l'utilisateur appelant — il n'a pas de droits propres mais hérite des droits de l'utilisateur courant.

Étapes :
1. Création rôle (ex : `dp_product_role`) + assignation du `dp_user_service` à ce rôle
2. Grant privilèges sur `data_product.*` (tous schémas, toutes tables)
3. Grant privilèges sur `iceberg.*` (accès aux sources)
4. Assignation de l'utilisateur (Nicolas) au rôle

### Import et publication du Data Product

- Fichier YAML `retail-tpch-data-product.yaml` généré par Claude Code (skill `/starburst-data-product`) en amont de la session
- Domaine créé : `Retail` (via l'interface Data Products)
- Import du YAML → 4 datasets (vues) créés : `customer_profile`, `order_summary`, `sales_lineitem`, `supplier_inventory`
- Publication → vues disponibles dans `data_product.retail` — catalogue requêtable depuis l'Editor

Note : Pour publier, il faut être connecté avec un user ayant les droits sur le catalog `data_product`, pas avec sysadmin directement.

### AIDA — État en fin de session

L'interface AIDA (bouton conversationnel) n'apparaissait pas dans le profil utilisateur au moment de la clôture. Probablement un ordre d'activation manquant ou un droit supplémentaire (privilege `Domain` ?). À investiguer avec le support Starburst.

Le modèle Claude 3.5 Sonnet est bien connecté comme LLM externe (test connexion OK). Dès qu'AIDA sera visible, Nicolas pourra interroger le Data Product TPC-H en langage naturel.

## Clôture et suite

- Prochain atelier : **27 août** (dernière semaine d'août)
- Nicolas souhaite garder l'accès à la plateforme pendant les vacances pour explorer et tester — Pascal à formaliser par mail pour valider l'extension
- Sujet session du 27/08 : connecteur Informatica (Lionel Naessens + Nicolas Lesueur)
