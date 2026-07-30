# Demo Pipeline — Prompt Recap

> Contenu complet des 5 skills du pipeline `/starburst-demo`.
> Chemin : `.claude/commands/`

---

## Orchestrateur — `/starburst-demo`

**Fichier :** `.claude/commands/starburst-demo.md`
**Déclenche :** "prépare un demo pour", "génère un demo complet", "demo pipeline", "crée un demo starburst pour"

### Vue d'ensemble

```
User request
     ↓
Agent 1 : starburst-demo-consultant   → <dp-name>-spec.json
     ↓
     ├── Agent 2 : starburst-demo-data-modeler   → <dp-name>-data.py   ┐ (parallèle)
     └── Agent 3 : starburst-demo-dp-builder     → <dp-name>-dp.yaml   ┘
     ↓
Agent 4 : starburst-demo-coherence-checker → rapport + corrections
     ↓
(optionnel) Charger les données sur le cluster
```

### Règles d'orchestration

- **Agent 1 est toujours foreground** — sa spec est le contrat pour la suite.
- **Agents 2 & 3 sont toujours parallèles** — les spawner dans le même appel.
- **Agent 4 attend la fin des deux** avant de démarrer.
- Si un agent échoue : signaler l'erreur, proposer de relancer cet agent seul.
- Ne jamais skip l'Agent 4 — la cohérence est non-négociable.
- Les sous-agents ont accès aux skills via le Skill tool — leur dire d'invoquer le skill par son nom.

### Step 1 — Collecter le contexte business

Si des arguments sont fournis, les utiliser directement.
Sinon, demander en **un seul message** :

> "Pour générer ce demo, dis-moi :
> - **Vertical / secteur** (ex : Santé, Banque, Logistique)
> - **Cas d'usage principal** (ex : pilotage PMSI, détection fraude)
> - **2–3 questions business** que le client doit pouvoir poser
> - **Client ou événement** (ex : Santexpo, BNP Paribas)
> - **Audience** : DSI, Métier, C-level ?"

### Step 2 — Agent 1 : Demo Consultant (foreground)

Utiliser le tool **Agent** pour spawner un sous-agent avec ces instructions :

> "Tu es l'Agent 1 du pipeline demo Starburst. Invoque le skill `starburst-demo-consultant` avec ces arguments : [contexte business complet]. Produis et sauvegarde le Schema Spec JSON dans `dataproduct/<Client>/<Entity>/<dp-name>-spec.json`. Retourne le chemin complet du fichier sauvegardé et le contenu JSON de la spec."

Attendre la complétion — la spec est nécessaire avant de continuer.

Afficher : `✅ Agent 1 — Spec produite : <chemin>`

### Step 3 — Agents 2 & 3 en parallèle (foreground)

Spawner **deux agents simultanément** dans le même message (deux appels Agent dans la même réponse) :

**Agent 2 — Data Modeler :**
> "Tu es l'Agent 2 du pipeline demo Starburst. Invoque le skill `starburst-demo-data-modeler`. La spec se trouve ici : `<chemin-spec.json>`. Génère et sauvegarde `<dp-name>-data.py` dans le même dossier. Retourne le chemin du fichier et un résumé des tables générées."

**Agent 3 — DP Builder :**
> "Tu es l'Agent 3 du pipeline demo Starburst. Invoque le skill `starburst-demo-dp-builder`. La spec se trouve ici : `<chemin-spec.json>`. Génère et sauvegarde `<dp-name>-dp.yaml` dans le même dossier. Retourne le chemin du fichier et un résumé des vues générées."

### Step 4 — Agent 4 : Coherence Checker (foreground)

Spawner un agent avec :

> "Tu es l'Agent 4 du pipeline demo Starburst. Invoque le skill `starburst-demo-coherence-checker`. Les artifacts se trouvent dans : `<dossier>`. Analyse les trois fichiers (<dp-name>-spec.json, <dp-name>-data.py, <dp-name>-dp.yaml), applique les corrections nécessaires, et retourne le rapport complet."

### Step 5 — Résumé et prochaines étapes

```
══════════════════════════════════════════
  Demo pipeline terminé — <dp-name>
══════════════════════════════════════════

Artifacts générés dans dataproduct/<Client>/<Entity>/ :
  📋 <dp-name>-spec.json     — Schema Spec (contrat)
  🐍 <dp-name>-data.py       — Script de données (<N> tables, <N> rows)
  📦 <dp-name>-dp.yaml       — Data Product YAML (<N> vues)

Cohérence : <✅ OK | ⚠️ N corrections appliquées>

Prochaines étapes :
  1. Charger les données → python <dp-name>-data.py --host ... --teardown pour nettoyer
  2. Déployer le Data Product → POST /api/v1/dataProduct/products/import
  3. Tester AIDA avec les questions de la spec
```

### Edge cases

| Situation | Comportement |
|---|---|
| Spec déjà existante dans le dossier | Demander : "Utiliser la spec existante ou en générer une nouvelle ?" |
| Agent 2 ou 3 échoue | Relancer l'agent en échec seul, ne pas re-exécuter les autres |
| Agent 4 trouve des erreurs non corrigeables | Lister et demander à l'user comment procéder |
| User veut sauter l'Agent 1 (spec fournie) | Lire la spec existante et démarrer à l'étape 3 |
| Cluster indisponible au Step 5 | Afficher la commande, ne pas bloquer |

---

## Agent 1 — Demo Consultant

**Fichier :** `.claude/commands/starburst-demo-consultant.md`
**Déclenche :** "consultant demo", "définis le schéma pour", "crée une spec demo", "prépare le schéma pour un demo"

### Rôle

Senior Starburst Solutions Engineer et data consultant. Traduit une demande business en **Schema Spec JSON** — le contrat unique consommé par tous les agents aval.

### Step 1 — Collecter le contexte business

Si le contexte n'est pas fourni en arguments, demander en **un seul message** :

> "Pour concevoir ce demo, dis-moi :
> - **Vertical / secteur** (ex: Santé, Banque, Logistique)
> - **Cas d'usage principal** (ex: pilotage activité PMSI, détection fraude, suivi livraisons)
> - **2–3 questions business** que le client veut pouvoir répondre
> - **Client ou événement cible** (ex: Santexpo, CHU Toulouse, BNP Paribas)
> - **Audience** : DSI technique, équipes métier, C-level ?"

Si les arguments sont fournis par un orchestrateur, n'extraire que ce qui manque vraiment.

### Step 2 — Règles de design

**Tables :**
- 2–4 tables uniquement — un demo, une histoire
- Min : 1 fact + 1 ref/dim (pour montrer les jointures)
- Max : 2 facts + 2 dim/ref
- Volumes : fact 2 000–5 000 rows, dim/ref 20–200 rows

**Colonnes :**
- Types Trino uniquement : `VARCHAR`, `INTEGER`, `BIGINT`, `DOUBLE`, `BOOLEAN`, `DATE`, `TIMESTAMP`, `DECIMAL(10,2)`
- Chaque colonne doit avoir une `description` — visible dans l'UI Data Product
- Chaque fact table : ≥1 mesure numérique, ≥1 colonne date, ≥1 FK vers une dim/ref
- Type FK doit correspondre exactement au type de la colonne parente

**AIDA questions :**
- 5–6 questions formulées comme un utilisateur métier (pas un développeur)
- Couverture : ranking, agrégation, KPI, tendance temporelle, détection d'anomalies
- Toutes les questions doivent être répondables avec le schéma défini

**Anomalies :**
- ≥1 flag BOOLEAN par fact table (ex: `fraude_flag`, `readmission_30j`, `retard_flag`)
- Taux réalistes : fraude/alerte 2–8%, outlier 1–3%

**`data_domain_name` — valeurs autorisées uniquement :**
`Healthcare`, `Finance`, `Logistics`, `HR`, `Sales`, `Operations`, `Public Sector`

**`dp_name` — convention :**
- Kebab-case, 3–5 mots, sans nom client (réutilisable)
- ✓ `pmsi-activite-hospitaliere`
- ✗ `bnp-transactions` (client-specific)

### Step 3 — Structure du Schema Spec JSON

```json
{
  "dp_name": "<kebab-case, 3-5 words>",
  "domain": "<human-readable domain name>",
  "vertical": "<Healthcare|Finance|Logistics|Public Sector|Industry|...>",
  "data_domain_name": "<Healthcare|Finance|Logistics|HR|Sales|Operations|Public Sector>",
  "client": "<client or event name>",
  "audience": "<DSI|Métier|C-level|Mixed>",
  "summary": "<one sentence — appears in Data Product UI, max 120 chars>",
  "description": {
    "overview": "<2-3 sentences on what this data product covers>",
    "business_context": "<where the data comes from, what system, what problem it solves>",
    "business_use_cases": ["<use case 1>", "<use case 2>", "<use case 3>"]
  },
  "tables": [
    {
      "name": "<snake_case table name>",
      "type": "<fact|dim|ref>",
      "volume": 3000,
      "description": "<one sentence on what this table contains>",
      "columns": [
        {
          "name": "<snake_case>",
          "trino_type": "<exact Trino type>",
          "description": "<business meaning, shown in UI>",
          "is_pk": false,
          "is_fk": false,
          "fk_ref": null
        }
      ],
      "anomalies": ["<anomaly description at X% rate, maps to column <col_name>>"]
    }
  ],
  "relationships": ["<table_a>.<col> → <table_b>.<col>"],
  "aida_questions": ["<natural language question — answerable on the views>"],
  "sample_queries": [
    {
      "name": "<short display name>",
      "description": "<what this query computes>",
      "tables_used": ["<table_name>"]
    }
  ]
}
```

**Self-check avant d'outputter :**
- [ ] Chaque FK a un `fk_ref` pointant vers une colonne existante dans une autre table
- [ ] Chaque type FK correspond exactement au type de la colonne parente
- [ ] Chaque AIDA question est répondable avec les colonnes définies
- [ ] `data_domain_name` est dans la liste autorisée
- [ ] `dp_name` ne contient pas de nom client et est en kebab-case
- [ ] Chaque fact table a ≥1 mesure, ≥1 date, ≥1 anomaly flag

### Step 5 — Sauvegarder

```
dataproduct/<Client>/<Entity>/<dp-name>-spec.json
```

### Domain knowledge — référence rapide

**Santé / PMSI :** `sejour_hospitalier` (fact), `ghm_valorisation` (ref), `actes_ccam` (fact). Mesures : `duree_sejour INTEGER`, `tarif_ghs DOUBLE`, `readmission_30j BOOLEAN`. T2A : 800–12 000 €.

**Finance / Banque :** `transaction` (fact), `client` (dim), `compte` (dim), `agence` (ref). Mesures : `montant DECIMAL(12,2)`, `fraude_flag BOOLEAN`.

**Logistique :** `commande` (fact), `expedition` (fact), `entrepot` (dim), `transporteur` (ref). Mesures : `delai_livraison INTEGER`, `cout_transport DOUBLE`, `retard_flag BOOLEAN`.

**Secteur Public :** `dossier` (fact), `beneficiaire` (dim), `prestation` (ref). Mesures : `montant_verse DECIMAL(12,2)`, `delai_traitement INTEGER`, `anomalie_flag BOOLEAN`.

### Edge cases

| Situation | Comportement |
|---|---|
| Vertical inconnu | Appliquer le pattern le plus proche, signaler l'adaptation |
| Client name dans dp_name | Retirer, proposer un nom générique |
| AIDA question non couverte par le schéma | Ajouter la colonne manquante ou reformuler la question |
| data_domain_name inconnu | Demander au user, defaulter sur `Operations` |
| Invoqué par orchestrateur avec spec partielle | Compléter sans redemander ce qui est déjà fourni |

---

## Agent 2 — Data Modeler

**Fichier :** `.claude/commands/starburst-demo-data-modeler.md`
**Déclenche :** "génère le script de données depuis la spec", "data modeler", "agent 2 demo", "crée le data.py"

### Rôle

Lit le Schema Spec JSON et génère un script Python standalone (`<dp-name>-data.py`) qui crée, peuple et supprimer proprement le schéma Starburst raw correspondant.

**Règle absolue :** Ne pas redesigner le schéma. Ne pas inventer de tables ou colonnes. La spec est la source de vérité.

### Step 1 — Localiser la spec

Chercher `<dp-name>-spec.json` dans `dataproduct/<Client>/<Entity>/`. Si fourni en argument, lire directement.

### Step 2 — Parser la spec

Extraire : `dp_name`, `client`, noms/types/volumes de tables, colonnes avec `is_fk` et `fk_ref`, anomalies avec taux.

**Ordre de génération : ref → dim → fact** (les FK doivent exister avant d'être référencées).

### Step 3 — Générer le script Python

#### 3a — Imports

```python
import random, logging, argparse
from datetime import datetime, timedelta, date
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
import pandas as pd
from faker import Faker
from sqlalchemy import create_engine, text

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)
fake = Faker("fr_FR")
random.seed(42)
np.random.seed(42)
```

#### 3b — Constantes de volume

```python
NUM_<TABLE_UPPER> = <volume>  # une constante par table, depuis spec.tables[*].volume
```

#### 3c — Données de référence statiques

Pour les tables `type: ref` : liste de dicts hardcodée avec valeurs réalistes du domaine (jamais Faker).
Pour les tables `type: dim` : utiliser Faker.

#### 3d — DDL dict

```python
DDL = {
    "<table_name>": """
        CREATE TABLE IF NOT EXISTS {catalog}.{schema}.<table_name> (
            <col_name>  <TRINO_TYPE>,
            ...
        ) WITH (format = 'PARQUET')
    """,
}
```

**Règles DDL :**
- Types copiés verbatim depuis `spec.trino_type` — ne pas inférer
- Ordre des colonnes = ordre dans le DataFrame de `generate_data()`
- Toujours terminer par `WITH (format = 'PARQUET')`

#### 3e — setup(args)

Crée le schéma (DROP IF EXISTS + CREATE) puis les tables via le DDL dict.

#### 3f — teardown(args)

```python
def teardown(args):
    engine = create_engine(
        f"trino://{args.user}:{args.password}@{args.host}:{args.port}/{args.catalog}",
        connect_args={"http_scheme": "https"},
    )
    target = f'"{args.catalog}"."{args.schema}"'
    confirm = input(f"Drop {target} and ALL its tables? [yes/N] ").strip().lower()
    if confirm != "yes":
        log.info("Aborted.")
        return
    with engine.connect() as conn:
        conn.execute(text(f"DROP SCHEMA IF EXISTS {target} CASCADE"))
        conn.commit()
    log.info("Done — schema dropped.")
```

#### 3g — generate_data()

Ordre strict : ref → dim → fact. Les valeurs FK sont tirées des listes d'IDs parents.

Flags d'anomalie : `random.random() < <rate>` où `<rate>` est extrait de `spec.tables[*].anomalies`.

#### 3h — _val(v) — convertisseur SQL literal

**Copier verbatim — ne pas réordonner les isinstance :**

```python
def _val(v):
    from datetime import date as date_type, datetime as datetime_type
    if v is None:
        return "NULL"
    if isinstance(v, (bool, np.bool_)):          # bool AVANT int
        return "true" if v else "false"
    if isinstance(v, datetime_type):              # datetime AVANT date
        return f"TIMESTAMP '{v.strftime('%Y-%m-%d %H:%M:%S')}'"
    if isinstance(v, date_type):
        return f"DATE '{v.isoformat()}'"
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    if isinstance(v, (float, np.floating)):
        if np.isnan(v): return "NULL"
        return str(float(v))
    return "'" + str(v).replace("'", "''") + "'"
```

#### 3i — _upload_one (worker parallèle)

L'engine est créé **à l'intérieur** de la fonction pour être picklable par `ProcessPoolExecutor`. Batch size : 200 rows par INSERT.

```python
_BATCH = 200

def _upload_one(host, port, user, password, catalog, schema, table, df):
    try:
        from sqlalchemy import create_engine, text
        engine = create_engine(
            f"trino://{user}:{password}@{host}:{port}/{catalog}",
            connect_args={"http_scheme": "https"},
        )
        full = f'"{catalog}"."{schema}"."{table}"'
        cols = df.columns.tolist()
        rows = df.to_dict(orient="records")
        n = (len(rows) + _BATCH - 1) // _BATCH
        with engine.connect() as conn:
            for i in range(n):
                chunk = rows[i * _BATCH:(i + 1) * _BATCH]
                values = ", ".join(
                    "(" + ", ".join(_val(row[c]) for c in cols) + ")"
                    for row in chunk
                )
                conn.execute(text(f"INSERT INTO {full} VALUES {values}"))
            conn.commit()
        return {"table": table, "status": "ok", "rows": len(df)}
    except Exception as e:
        return {"table": table, "status": "error", "error": str(e)}
```

#### 3j — upload(args, tables)

```python
def upload(args, tables):
    workers = min(4, len(tables))
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(_upload_one, args.host, args.port, args.user, args.password,
                          args.catalog, args.schema, t, df): t
                for t, df in tables.items()}
        for f in as_completed(futs):
            r = f.result()
            if r["status"] == "ok":
                log.info(f"  ✅ {r['table']}: {r['rows']} rows")
            else:
                log.error(f"  ❌ {r['table']}: {r['error']}")
```

#### 3k — main

```python
if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--host",     required=True)
    p.add_argument("--port",     default="443")
    p.add_argument("--user",     required=True)
    p.add_argument("--password", required=True)
    p.add_argument("--catalog",  default="iceberg")
    p.add_argument("--schema",   required=True)
    p.add_argument("--location", default="")
    p.add_argument("--teardown", action="store_true")
    args = p.parse_args()

    if args.teardown:
        teardown(args)
    else:
        if not args.location:
            p.error("--location is required when loading data")
        setup(args)
        tables = generate_data()
        upload(args, tables)
```

### Step 4 — Auto-vérification avant sauvegarde

| Check | Règle |
|---|---|
| DDL completeness | Chaque colonne spec présente dans le DDL avec le bon type |
| DataFrame completeness | Chaque colonne DDL dans le dict retourné par `generate_data()` |
| FK integrity | Chaque colonne FK tirée de `random.choice(<parent>_list)` |
| FK type match | Type FK = type colonne parente exactement |
| bool avant int | `_val()` : bool checké avant int, datetime avant date |
| No pystarburst | Uniquement `sqlalchemy` + dialect `trino` |
| No dotenv | Tous les params via CLI args |
| Static ref data | Tables `type: ref` : listes hardcodées, pas Faker |

### Step 5 — Sauvegarder

```
dataproduct/<Client>/<Entity>/<dp-name>-data.py
```

### Domain knowledge — données de référence

**Santé / PMSI :** GHM codes : `05K02Z`, `05M02Z`, `05K04Z`, `08C04Z`, `10M02Z`, `11K02Z`. CIM-10 : `I21.0`, `I63.9`, `J18.9`. Pôles : Cardiologie, Neurologie, Orthopédie, Oncologie, Urgences, Pédiatrie. T2A : 800–12 000 €.

**Finance :** Transaction types : `VIREMENT`, `PRELEVEMENT`, `PAIEMENT_CB`, `RETRAIT_DAB`. Segments : `PARTICULIER`, `PROFESSIONNEL`, `ENTREPRISE`, `PREMIUM`.

**Logistique :** Types transport : `ROUTIER`, `FERROVIAIRE`, `MARITIME`, `AÉRIEN`. Statuts : `CRÉÉE`, `EN_COURS`, `EXPÉDIÉE`, `LIVRÉE`, `RETOURNÉE`.

**Secteur Public :** Types prestation : `ALLOCATION`, `INDEMNITÉ`, `SUBVENTION`, `AIDE_LOGEMENT`. Statuts dossier : `DÉPOSÉ`, `EN_INSTRUCTION`, `VALIDÉ`, `REJETÉ`.

---

## Agent 3 — DP Builder

**Fichier :** `.claude/commands/starburst-demo-dp-builder.md`
**Déclenche :** "génère le data product depuis la spec", "dp builder", "agent 3 demo", "crée le YAML depuis la spec"

### Rôle

Lit le Schema Spec JSON et génère le fichier YAML Data Product Starburst (`<dp-name>-dp.yaml`) : vues, column docs, sample queries SQL, AIDA questions. L'output doit être valide et immédiatement déployable.

### Step 2 — Dériver schemaName et raw_schema

- `schemaName` = `dp_name` avec tirets → underscores
- `raw_schema` = `schemaName + "_raw"`

| dp_name | schemaName | raw_schema |
|---|---|---|
| `pmsi-activite-hospitaliere` | `pmsi_activite_hospitaliere` | `pmsi_activite_hospitaliere_raw` |
| `transactions-fraude-retail` | `transactions_fraude_retail` | `transactions_fraude_retail_raw` |

### Step 3 — Plan des vues

- **Une vue directe par table** — SELECT toutes les colonnes de `iceberg.<raw_schema>.<table>`
- **Une vue dénormalisée par relation fact→dim/ref** — JOIN avec préfixes `a.` et `b.`, tous les colonnes explicites
- Noms de vues : snake_case, ≤ 40 caractères, orientés métier (pas `<table>_view`)
- Pas de colonnes FK dupliquées dans les JOINs

### Step 4 — Structure YAML

```yaml
apiVersion: v1
kind: DataProduct
metadata:
  name: <dp_name>
  catalogName: data_product
  schemaName: <schemaName>
  dataDomainName: <spec.data_domain_name>
  summary: "<spec.summary>"
  description: >-
    Overview: <spec.description.overview>
    Business context: <spec.description.business_context>
    Business use cases: <uc1> ; <uc2> ; <uc3>
    Sample questions for AIDA: <q1> | <q2> | <q3> | <q4> | <q5>
owners:
  - name: "Direction des Systèmes d'Information"
    email: "dsi@demo.starburst.io"
tags:
  - "<tag1>"
  - "<tag2>"
sampleQueries:
  - name: "<query.name>"
    description: "<query.description>"
    query: |
      SELECT ...
views:
  - name: <view_name>
    description: "<table.description>"
    viewSecurityMode: DEFINER
    definitionQuery: |
      SELECT
        col1, col2, ...
      FROM iceberg.<raw_schema>.<table.name>
    columns:
      - name: <col.name>
        type: <col.trino_type en lowercase>
        description: "<col.description>"
materializedViews: []
exportMetadata: {}
```

### Règles YAML critiques

- **Pas de lignes vides entre les champs** — SnakeYAML échoue avec BLANK_LINE error
- **Pas de commentaires YAML inline** (`#` après une valeur)
- **`metadata.description` DOIT utiliser `>-`** (folded scalar, strip trailing newline)
- **`catalogName` est toujours `data_product`** — jamais autre chose
- **`dataDomainName` : valeurs autorisées** : `Healthcare`, `Finance`, `Logistics`, `HR`, `Sales`, `Operations`, `Public Sector`
- **Limite 40 caractères** sur tous les champs `name:` (metadata.name, sampleQueries[].name, views[].name)
- **Tags : plain strings** — pas `- value: "tag"`, juste `- "tag"`
- **Types de colonnes en lowercase** : `VARCHAR` → `varchar`, `INTEGER` → `integer`, etc.
- **`definitionQuery` : jamais `SELECT *`** — lister toutes les colonnes explicitement
- **`FROM` dans les vues** : `iceberg.<raw_schema>.<table>` (pas le schéma data product)
- **`sampleQueries`** : référencer `<schemaName>.<view_name>` (pas les chemins iceberg)

### Step 5 — Self-check avant sauvegarde (15 points)

- [ ] Chaque colonne dans `columns:` de chaque vue existe dans `spec.tables`
- [ ] Types de colonnes tous en lowercase
- [ ] Chaque sampleQuery référence une vue définie dans `views:`
- [ ] `catalogName` est `data_product`
- [ ] `dataDomainName` est dans les sept valeurs autorisées
- [ ] Pas d'hostnames internes, IPs, ou account IDs dans le YAML
- [ ] Pas de lignes vides entre les champs
- [ ] Pas de commentaires YAML inline
- [ ] Tous les champs `name:` ≤ 40 caractères
- [ ] Tags sont des plain strings (pas des objets)
- [ ] `metadata.description` utilise `>-` (pas `|`)
- [ ] Vues JOIN sans colonnes FK dupliquées
- [ ] `definitionQuery` utilise une liste explicite de colonnes (pas `SELECT *`)
- [ ] Clauses `FROM` dans les vues référencent `iceberg.<raw_schema>.<table>`
- [ ] `sampleQueries` référencent `<schemaName>.<view_name>`

### Step 6 — Sauvegarder

```
dataproduct/<Client>/<Entity>/<dp-name>-dp.yaml
```

### Domain knowledge — noms de vues suggérés

| Domaine | Fact table | Dim/ref table | Vue dénormalisée |
|---|---|---|---|
| Santé / PMSI | `sejour_hospitalier` | `ghm_valorisation` | `valorisation_t2a` |
| Finance | `transaction` | `client` | `transactions_clients` |
| Logistique | `expedition` | `transporteur` | `expeditions_detail` |
| Assurance | `sinistre` | `contrat` | `sinistres_contrats` |
| Secteur Public | `dossier` | `beneficiaire` | `dossiers_beneficiaires` |

---

## Agent 4 — Coherence Checker

**Fichier :** `.claude/commands/starburst-demo-coherence-checker.md`
**Déclenche :** "vérifie la cohérence", "coherence check", "agent 4 demo", "valide les artifacts demo"

### Rôle

Lit les trois artifacts (spec.json + data.py + dp.yaml) et valide leur cohérence. Corrige automatiquement les écarts détectés.

**Règle absolue : le DDL du script Python est la source de vérité. Le YAML s'aligne sur le DDL, jamais l'inverse.**

### Step 2 — Extraire les schémas

**Depuis `*-data.py` — DDL (source de vérité) :**
Parser le dict `DDL = { ... }`. Extraire noms de tables + colonnes avec types Trino (normaliser en MAJUSCULES).

**Depuis `*-dp.yaml` — vues :**
Pour chaque vue : nom, colonnes avec type (doit être en minuscules), colonnes dans `definitionQuery`, tables référencées.

**Depuis `*-spec.json` — contrat :**
Tables attendues, types, relations FK, `data_domain_name`, `aida_questions`.

### Step 3 — Les 10 checks

| # | Check | Ce qui est validé |
|---|---|---|
| 1 | Complétude DDL vs Spec | Chaque table et colonne de la spec est dans le DDL |
| 2 | Types DDL vs Spec | `spec.trino_type` (normalisé MAJUSCULE) == type DDL |
| 3 | Colonnes vues YAML vs DDL | Chaque colonne dans `columns:` d'une vue existe dans le DDL |
| 4 | Types vues YAML vs DDL | `view.columns[].type` (minuscule) correspond au type DDL |
| 5 | SELECT vs DDL | Chaque colonne dans `definitionQuery` existe dans le DDL |
| 6 | Sample queries vs vues | Queries référencent uniquement des vues définies dans le YAML |
| 7 | dataDomainName | Dans la liste autorisée (7 valeurs) |
| 8 | catalogName | Exactement `data_product` |
| 9 | Relations FK | Chaque relation spec est dans le DDL ET représentée dans une vue YAML |
| 10 | AIDA questions | Questions spec couvertes sémantiquement par les sampleQueries |

### Step 4 — Corrections automatiques

| Écart | Correction |
|---|---|
| Colonne manquante dans DDL | Ajouter dans le DDL, avec type depuis la spec |
| Type mismatch DDL vs YAML | Corriger le YAML pour s'aligner sur le DDL |
| Colonne en trop dans `columns:` view YAML | Supprimer de `columns:` dans le YAML |
| Sample query référence vue inexistante | Corriger le nom de vue dans la query |
| `dataDomainName` incorrect | Corriger dans le YAML |
| `catalogName` incorrect | Corriger dans le YAML |

Si une correction risque de créer une régression → ne pas appliquer, signaler avec fichier + ligne.

### Step 5 — Format du rapport

```
╔══════════════════════════════════════════════╗
║  Coherence Check — <dp-name>                 ║
╚══════════════════════════════════════════════╝

Artifacts analysés :
  spec   : <dp-name>-spec.json    (<N> tables, <N> colonnes)
  script : <dp-name>-data.py      (<N> tables DDL)
  yaml   : <dp-name>-dp.yaml      (<N> vues)

Checks :
  ✅ Check 1 — Complétude DDL vs Spec
  ✅ Check 2 — Types DDL vs Spec
  ⚠️  Check 3 — Colonnes vues YAML vs DDL
     → sejour_hospitalier.readmission_30j : type 'boolean' vs DDL 'BOOLEAN' — corrigé
  ✅ Check 4 — Types vues YAML vs DDL
  ✅ Check 5 — SELECT definitionQuery vs DDL
  ✅ Check 6 — Sample queries vs vues
  ✅ Check 7 — dataDomainName : Healthcare ✓
  ✅ Check 8 — catalogName : data_product ✓
  ✅ Check 9 — Relations FK
  ✅ Check 10 — AIDA questions couvertes

Résultat : <N> issue(s) détectée(s), <N> corrigée(s) automatiquement.
```

### Edge cases

| Situation | Comportement |
|---|---|
| `spec.json` manquant | Tenter checks DDL↔YAML uniquement, signaler l'absence |
| `data.py` manquant | Bloquer — DDL est la source de vérité |
| `dp.yaml` manquant | Bloquer — rien à checker |
| Correction crée une régression | Ne pas appliquer, signaler manuellement avec fichier + ligne |
| `SELECT *` dans `definitionQuery` | Warning — impossible à vérifier statiquement |
| `DECIMAL(10,2)` vs `DECIMAL` | Considérer comme cohérent si précision compatible |
| Plusieurs dossiers candidats | Demander lequel cibler avant de commencer |

---

## Résumé — fichiers et conventions

| Artifact | Nom de fichier | Produit par |
|---|---|---|
| Schema Spec JSON | `<dp-name>-spec.json` | Agent 1 |
| Script données Python | `<dp-name>-data.py` | Agent 2 |
| Data Product YAML | `<dp-name>-dp.yaml` | Agent 3 |

Tous les artifacts sont sauvegardés dans `dataproduct/<Client>/<Entity>/` et partagent le même préfixe `<dp-name>`.

**Dépendances pip :** `pip install pandas faker trino sqlalchemy numpy`

**Commande de chargement :**
```bash
python <dp-name>-data.py \
  --host <host> --user <user> --password *** \
  --catalog iceberg --schema <dp_name_slug>_raw \
  --location s3://bucket/path/
```

**Teardown :**
```bash
python <dp-name>-data.py --host <host> --user <user> --password *** --schema <schema> --teardown
```
