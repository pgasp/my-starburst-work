# Context Studio — couche de contexte certifiée pour agents IA (Starburst Galaxy)

**Date d'analyse :** 2026-10-15
**Sources :** 2 brouillons de la documentation interne de la private preview, partagés à Pascal en artifacts claude.ai :
- vue d'ensemble, setup, API et limites : https://claude.ai/artifact/4MiPCGA7NN2nWb9Wr8qkBR
- modèle conceptuel (fichiers, connexions, entités) : https://claude.ai/artifact/VyiwLqVb9fzoLKCwsbNGES

**Statut :** private preview **Galaxy**, documentation en brouillon, API en **BETA**. L'accès se demande à l'account team. Le périmètre peut changer avant la GA. **SEP** : la preview doit s'ouvrir à quelques clients Enterprise **après la LTS de novembre**. Aucune version ni date n'est donnée.
**Confidentialité :** interne Starburst, ne pas diffuser aux clients en l'état.

_Note préparée par l'agent sr-solution-architect à la demande de Pascal. Seul ce que disent les deux documents est repris ici. La section « Analyse SA » contient des hypothèses, à vérifier._

---

## En une phrase
Context Studio regroupe le sens métier (glossaire, métriques, règles, synonymes, jointures, data products) dans un **store unique, gouverné et certifié**. AIDA, Claude ou tout autre client MCP le lisent via **MCP**, ce qui permet aux agents de répondre de la même manière à la même question.

## Fonctionnement
1. **Connexions** : chaque connexion est un canal nommé qui apporte une source de contexte.
2. **Réconciliation** : tout le contexte est fusionné dans un seul store. L'origine de chaque champ (sa connexion source) est tracée.
3. **Revue et certification** : dans la preview, tout le contexte poussé est certifié d'office.
4. **Connexion des agents** au serveur MCP de Context Studio.
5. **Requête** : les agents génèrent du SQL avec les définitions certifiées. Les contrôles d'accès Galaxy restent appliqués à l'exécution.

### Sources de contexte
| Source | Statut |
|---|---|
| Harvester Galaxy : data products, historique des requêtes, catalogues. Propose des entités et des clés de jointure | Disponible |
| **Context Studio as Code** : API où l'on pousse du YAML depuis un repo ou une CI | Disponible |
| Harvesters « pull » : dbt, Atlan, Alation, Collibra | Prévu |
| Résolution des conflits dans l'UI | Prévu (API seulement dans la preview) |

## Modèle conceptuel
- Une connexion as-code contient **un seul fichier YAML**. Chaque push **remplace** ce fichier entièrement.
- Un fichier appartient à un domaine et à une connexion. Un domaine a plusieurs fichiers.
- Section **`semantics`** : *crée* et possède des entités (terms, metrics, dimensions, joins, constraints, rules, sampleQueries, businessContexts).
- Section **`catalogs`** : *annote* des objets SQL qui existent déjà (catalogue, schéma, table, vue, colonne) avec des descriptions, des synonymes et des liens. Elle ne crée rien.
- Liens entre entités : `REFERS`, `CONSTRAINED_BY`.
- Des entités venant de plusieurs connexions peuvent fusionner en une seule entité certifiée.

### Structure YAML
```yaml
apiVersion: v1
kind: SemanticModel
domain: Sales            # domaine Galaxy existant (jamais créé par le YAML)
catalogs:                # annotations d'objets existants
semantics:
  terms: []
  metrics: []            # sql + table obligatoires
  dimensions: []         # sql + table obligatoires
  joins: []              # from, to, cardinality (ONE_TO_ONE | MANY_TO_ONE | ONE_TO_MANY | MANY_TO_MANY)
  constraints: []        # predicate + table obligatoires
  rules: []
  sampleQueries: []
  businessContexts: []
```
- Les noms suivent `[a-z][a-z0-9_]*` et sont uniques par type d'entité.
- Le push rejette les champs inconnus, les clés en double et les éléments null.
- Exemple de la doc : une métrique `revenue` = `sum(extendedprice * (1 - discount))` sur `lineitem`, et une contrainte `open_orders` sur `orders` (TPC-H).

## Setup (API publique)
- **Prérequis** : être inscrit à la preview, être admin Galaxy, avoir un **data domain existant** et des tables visibles.
- **Créer une connexion** : `POST /public/api/v1/contextConnection` avec `{"connectionName": …}`. Il faut le privilège *Manage security*.
- **Pousser le YAML** : `POST /public/api/v1/context/<connection-name>` avec `Content-Type: application/yaml`. Une réponse 2xx veut dire OK.
- **Agents** : serveur MCP `https://<account>.mcp.galaxy.starburst.io`. **OAuth** recommandé, avec le scope `galaxy.mcp`. Les tokens de l'API publique sont refusés.

## Conflits
- La première connexion qui renseigne un champ en devient propriétaire. Si une autre connexion envoie une valeur différente, cela crée un **conflit** sans écraser la valeur en place.
- Lister : `GET /public/api/v1/contextConflict`. Résoudre : `POST /public/api/v1/contextConflict:resolve`, en mode `TakeStaged`, `KeepMain` ou `PerField`.
- Verrou optimiste : une décision prise sur une révision dépassée renvoie `Stale`.

## Skills agents livrés
- **Context-authoring** : convertit un dictionnaire de données, un wiki ou un projet dbt/LookML en YAML, vérifie les noms et lance des contrôles SQL.
- **Context-using** : l'agent cherche avec `search`, développe avec `getContext`, et **demande confirmation avant d'exécuter du SQL**.

## Limites de la preview
- Une relation dont la cible n'est pas dans le même fichier est **ignorée sans message**.
- Un push remplace tout le contenu de la connexion. Un push partiel efface donc des données. Limite de 1 000 éléments par document.
- La même entrée dans deux fichiers donne **deux entités** distinctes.
- Renommer une entrée revient à la supprimer puis la recréer, et **la certification est perdue**.
- Les erreurs de validation sont génériques (ex. `sql` manquant). Une faute de frappe dans un nom de table crée une table vide.
- Le YAML ne permet ni de définir ni d'enrichir des data products ou des domaines.
- Un push vers une connexion occupée échoue, avec une erreur qui peut être retentée.

---

## Analyse SA (hypothèses à valider)
- **Positionnement** : c'est la couche sémantique et de gouvernance du contexte pour l'IA, à côté du BIAC. Le BIAC contrôle ce qu'un agent *peut* lire. Context Studio dit ce que les données *signifient*. L'argument tient face aux semantic layers propriétaires et aux catalogues purement descriptifs.
- **Lien avec [[2026-07-07 - OSI - Open Semantic Interchange|OSI]]** : le format YAML (metrics, dimensions, joins) recoupe celui d'OSI. Un import ou export OSI n'est pas mentionné : à demander au PM.
- **CNAM** : le deck du comité d'architecture place DataGalaxy comme catalogue descriptif et Starburst comme couche d'exécution et de sécurisation, avec des profils hérités des tags DataGalaxy. Context Studio pourrait combler l'écart entre les deux pour les agents. Mais il n'y a **pas de harvester DataGalaxy** (seuls dbt, Atlan, Alation et Collibra sont prévus), et la CNAM est sur **SEP**, ce qui veut dire pas avant la preview SEP post-LTS novembre. → [[account/CNAM/poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data]]
- **BNPP CIB / AIDA** : les définitions certifiées (ex. « transaction suspecte », « alerte ») rendraient les réponses d'AIDA déterministes. C'est un argument d'avenir, à ne pas montrer en démo : la fonctionnalité est Galaxy-only et en preview.
- **Lab** : pas testable sur `fr-ai-workshop` (SEP). Il faudrait un compte Galaxy inscrit à la preview.

## Questions ouvertes
- [ ] Date et périmètre de la preview SEP après la LTS de novembre : quelles versions SEP, et faut-il Portal / Insights ?
- [ ] La certification, quand ce ne sera plus « tout certifié » : workflow, rôles des stewards.
- [ ] Harvester DataGalaxy ou import OSI prévu ?
- [ ] Interaction avec le BIAC : le contexte lui-même (descriptions de colonnes masquées, par exemple) est-il filtré selon les droits de l'agent ?
- [ ] Context Studio as Code et `dataproduct_as_code` peuvent-ils partager le même repo et la même CI ?
