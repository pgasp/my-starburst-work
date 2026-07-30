# OSI — Open Semantic Interchange

**Date d'analyse :** 2026-07-07  
**Source :** https://github.com/open-semantic-interchange/OSI  
**Licence :** Apache 2.0  
**Statut :** Actif — v0.1.1 publiée (déc. 2025), v0.2.0.dev0 en cours  
**Popularité :** 591 ⭐ · 100 forks (juillet 2026)

---

## Résumé

OSI est une spécification ouverte de format d'échange pour les **modèles sémantiques** (semantic layers). Son objectif : permettre à n'importe quel outil BI/data/AI d'importer et exporter des définitions de datasets, relations, métriques et contexte IA dans un format JSON/YAML standardisé et vendor-agnostique.

En une phrase : **"le ONNX du semantic layer"** — un format pivot entre dbt MetricFlow, GoodData, Polaris, Salesforce, Snowflake, Databricks, etc.

---

## Problème adressé

Les semantic layers sont fragmentés :
- dbt MetricFlow a son propre `semantic_manifest.json`
- GoodData, Cube, Atscale, LookML ont chacun leur format propriétaire
- Apache Polaris (Iceberg REST) stocke des métadonnées de tables mais pas de modèles sémantiques

Migrer ou synchroniser un modèle sémantique entre outils requiert aujourd'hui du développement custom. OSI vise à normaliser ce transit.

---

## Structure du spec (v0.2.0.dev0)

### Top-level : `semantic_model`

| Champ | Requis | Description |
|---|---|---|
| `name` | Oui | Identifiant unique du modèle |
| `description` | Non | Description lisible |
| `ai_context` | Non | Instructions / synonymes pour agents AI |
| `datasets` | Oui | Datasets logiques (faits + dimensions) |
| `relationships` | Non | Jointures entre datasets |
| `metrics` | Non | Mesures calculées (agrégats) |
| `custom_extensions` | Non | Extensions vendor-spécifiques |

### Datasets

- `source` : référence physique (`catalog.schema.table` ou SQL query)
- `primary_key` / `unique_keys` : simples ou composites
- `fields` : colonnes + expressions multi-dialectes
- `ai_context` : synonymes, exemples de questions

### Fields (colonnes)

Les expressions sont multi-dialectes :

```yaml
fields:
  - name: order_date
    expression:
      dialects:
        - dialect: ANSI_SQL
          expression: order_date
        - dialect: SNOWFLAKE
          expression: CAST(order_date AS DATE)
    dimension:
      is_time: true
```

Dialectes supportés : `ANSI_SQL`, `SNOWFLAKE`, `MDX`, `TABLEAU`, `DATABRICKS`, `MAQL`

### Relationships

Jointures déclaratives (many → one) avec support clés composites :

```yaml
relationships:
  - name: orders_to_customers
    from: orders         # côté "many"
    to: customers        # côté "one"
    from_columns: [customer_id]
    to_columns: [id]
```

### Metrics

Mesures agrégées, avec expressions multi-dialectes et `ai_context` (synonymes, exemples) :

```yaml
metrics:
  - name: total_revenue
    expression:
      dialects:
        - dialect: ANSI_SQL
          expression: SUM(orders.amount)
    ai_context:
      synonyms: ["total sales", "revenue"]
```

### `ai_context`

Champ structuré disponible sur chaque niveau (modèle, dataset, field, metric) :

```yaml
ai_context:
  instructions: "Use this model for sales analysis"
  synonyms: ["orders", "purchases"]
  examples:
    - "Show total sales last month"
    - "What's the revenue by region?"
```

---

## Converters disponibles

| Converter | Langage | Bidirectionnel | Notes |
|---|---|---|---|
| **dbt MetricFlow** | Python | Oui | `semantic_manifest.json` ↔ OSI YAML |
| **GoodData** | Python | Oui | API GoodData ↔ OSI |
| **Apache Polaris** | Java (Maven) | Oui | Iceberg REST Catalog API ↔ OSI — namespaces → semantic_models, tables → datasets |
| **Salesforce** | — | ? | Présent dans le repo, détails non publiés |
| **Snowflake** | — | ? | Présent dans le repo |

### Mapping Polaris ↔ OSI (important pour Starburst)

| Apache Polaris | OSI |
|---|---|
| Namespace | `semantic_model` |
| Table | `dataset` |
| Schema fields | `field` (ANSI_SQL expression) |
| `identifier-field-ids` | `dataset.primary_key` |
| Table property `comment` | `dataset.description` |

Le converter Polaris communique via l'**Iceberg REST Catalog API** — donc potentiellement compatible avec tout catalogue implémentant ce protocole (SDC en private preview, Nessie, Unity Catalog...).

---

## Exemple TPC-DS (extrait)

Le repo contient un modèle sémantique complet sur le benchmark TPC-DS (retail analytics) :

```yaml
version: "0.2.0.dev0"
semantic_model:
  - name: tpcds_retail_model
    description: TPC-DS retail semantic model for sales and customer analytics
    ai_context:
      instructions: "Use this semantic model for retail analytics..."
    datasets:
      - name: store_sales
        source: tpcds.public.store_sales
        primary_key: [ss_item_sk, ss_ticket_number]
        ...
```

---

## Pertinence Starburst / évaluation SE

### Points positifs

1. **Format pivot pour migrations** — un client quittant dbt pour une autre couche sémantique peut passer par OSI plutôt que de tout réécrire
2. **Connector Polaris bidirectionnel** — pertinent si SDC (Starburst Data Catalog) implémente un jour un converter, ou si un client utilise Polaris comme catalog Iceberg à côté de SEP
3. **`ai_context` natif** — le spec inclut des champs dédiés aux agents AI (instructions, synonymes, exemples) — bien aligné avec AIDA et les use cases NL→SQL
4. **Apache 2.0 + communauté active** — 591 stars, 100 forks, contribution multivendor (dbt Labs, GoodData, Polaris committers)
5. **Extensibilité** — `custom_extensions` permettent d'enrichir sans casser la compatibilité cross-vendor

### Limites / risques

1. **Draft instable** — v0.2.0.dev0 = schema mutable, ne pas utiliser en production sur cette version
2. **Pas de support Starburst natif** — aucun converter SEP/AIDA dans le repo ; si pertinent, il faudrait le développer
3. **Modèle sémantique ≠ gouvernance** — OSI transporte la structure logique (métriques, relations), pas les règles d'accès (RLS, CLS, row filters) — celles-ci restent dans SEP
4. **Pas de support Galaxy/AIDA direct** — les Data Products YAML Starburst ont un format différent (catalogName, dataDomainName, etc.) ; la conversion n'est pas triviale

### Scénarios d'usage potentiels

| Scénario | Faisabilité |
|---|---|
| Migration client dbt MetricFlow → couche sémantique Starburst | Possible via OSI → custom SEP converter |
| Synchronisation Polaris catalog → AIDA semantic model | Possible via Polaris converter + adaptation AIDA |
| Partage cross-équipe de définitions de métriques | Oui, nativement (format portable) |
| Remplacement des Data Products YAML SEP | Non — formats incompatibles, objectifs différents |

---

## Ressources

- Spec complète : https://github.com/open-semantic-interchange/OSI/blob/main/core-spec/spec.md
- Converter Polaris : https://github.com/open-semantic-interchange/OSI/tree/main/converters/polaris
- Converter dbt : https://github.com/open-semantic-interchange/OSI/tree/main/converters/dbt
- Exemple TPC-DS : https://github.com/open-semantic-interchange/OSI/blob/main/examples/tpcds_semantic_model.yaml
- Slack communauté : https://join.slack.com/t/open-semantic-interchange/shared_invite/...
