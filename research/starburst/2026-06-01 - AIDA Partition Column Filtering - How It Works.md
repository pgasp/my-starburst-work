# AIDA — Partition Column Filtering : Comportement et Recommandations
*Source : Will Morrison (Product), Slack #aida-internal — 1er juin 2026*

---

## Contexte

Question récurrente de clients : peut-on forcer AIDA à toujours filtrer sur une colonne de partition (ex. date, product_line) pour éviter les full table scans ?

---

## Réponse de Will Morrison (Product)

### Situation actuelle

**Il n'existe pas de mécanisme déterministe pour forcer un filtre.** La recommandation actuelle : mettre des instructions claires et impératives dans la **description du Data Product** sur la manière dont les questions doivent être qualifiées.

### Pourquoi forcer un filtre de partition n'est pas fiable

AIDA a deux composants :

- **Orchestrateur** : décompose la question de l'utilisateur en sous-questions. Son travail est d'opérer au niveau sémantique — il ne sait pas encore quelles colonnes SQL vont être utilisées.
- **NLA (natural_language_analytics)** : sous-agent qui identifie les colonnes nécessaires et compose le SQL. **Il ne peut pas insérer des filtres supplémentaires à ce stade.**

Pour qu'un filtre de partition soit inclus dans la requête, c'est **l'orchestrateur** qui doit le passer dans les instructions envoyées à NLA. Et pour ça, l'orchestrateur doit :

1. Reconnaître que la question de l'utilisateur ne contient pas les qualificateurs nécessaires
2. Expliquer à l'utilisateur que sa question doit être qualifiée, et éventuellement suggérer comment — ex : *"Ce data product requiert que toutes les questions soient restreintes à une plage de dates inférieure à un an OU à une seule ligne de produit. Voulez-vous vous concentrer sur la dernière année ?"*

### La clé : raisonner en sémantique, pas en technique

Un data engineer pense en termes de colonnes de partition. AIDA, non.

> *"Frame qualifiers in terms of semantics. The orchestrator is focused on semantics, it hasn't written any SQL yet, and doesn't have any reason to know how columns map to semantics."*

**Bonne approche :** décrire dans le Data Product que toute analyse doit porter sur une période ≤ 1 an, ou sur un seul produit — en langage métier.

**Mauvaise approche :** mentionner des colonnes de partition techniques dans la description. C'est distrayant et peu fiable.

> *"If there is not a clear semantic framing for your partition filters, then you probably have a poorly designed schema."*

---

## Implication pour les POVs et démos

| Situation | Recommandation |
|---|---|
| Data Product avec une colonne de partition date | Écrire dans la description : "Toute analyse doit être restreinte à une période précise (max 1 an). Si la question ne précise pas de période, demander à l'utilisateur de la spécifier." |
| Données volumineuses sans filtre sémantique naturel | Revoir le schéma — l'absence de framing sémantique est un signal de mauvaise conception |
| Client qui pose la question sur les perfs / partitions | Expliquer l'architecture orchestrateur/NLA et le rôle des descriptions de Data Product |

---

## Pertinence POV CAGIP

Mohamed a noté une variabilité de performance (mêmes requêtes, parfois rapide / parfois lent). Si les Data Products utilisent des tables partitionnées (ex. BALE 4 avec dates), cette guidance est directement applicable : enrichir les descriptions pour guider l'orchestrateur sémantiquement.
