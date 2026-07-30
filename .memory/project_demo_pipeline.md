---
name: project-demo-pipeline
description: "Architecture du pipeline multi-agent /starburst-demo — 4 agents Claude Code qui génèrent un dataset + Data Product Starburst complet depuis une demande business. Fichiers, conventions, bugs connus."
metadata: 
  node_type: memory
  type: project
  originSessionId: acc531eb-1b5a-41a1-9904-ff20fe41be27
---

Pipeline multi-agent qui prend une demande business et produit 3 artifacts cohérents : spec JSON + script Python + YAML Data Product.

**Why:** Avant ce pipeline, préparer un demo Starburst prenait 2-3h avec des erreurs de cohérence fréquentes (type mismatch DDL ↔ YAML découvert le jour du demo).

**How to apply:** Quand l'utilisateur demande un demo Starburst, invoquer `/starburst-demo`. Connaître cette architecture permet de diagnostiquer les erreurs et d'améliorer les skills individuellement.

---

## Fichiers

Skills dans `.claude/commands/` :
- `starburst-demo.md` — orchestrateur, point d'entrée `/starburst-demo`
- `starburst-demo-consultant.md` — Agent 1, produit le Schema Spec JSON
- `starburst-demo-data-modeler.md` — Agent 2, produit `<dp-name>-data.py`
- `starburst-demo-dp-builder.md` — Agent 3, produit `<dp-name>-dp.yaml`
- `starburst-demo-coherence-checker.md` — Agent 4, valide et corrige les 3 artifacts

Artifacts sauvegardés dans `dataproduct/<Client>/<Entity>/` — ex: `dataproduct/Santexpo/Demo/`.

Docs dans `research/` :
- `2026-05-19 - Multi-Agent Demo Pipeline Architecture.md` — article de blog sur l'architecture
- `2026-05-19 - Demo Pipeline Prompt Recap.md` — contenu complet des 5 prompts

---

## Séquence d'exécution

```
/starburst-demo "demande business"
        ↓
Agent 1 (foreground, bloquant)
  → Schema Spec JSON   dataproduct/<Client>/<Entity>/<dp-name>-spec.json
        ↓
Agent 2 ‖ Agent 3  (parallèles)
  → <dp-name>-data.py  (DDL + données synthétiques + upload)
  → <dp-name>-dp.yaml  (vues, column docs, AIDA questions)
        ↓
Agent 4 (foreground, bloquant)
  → rapport cohérence + corrections auto
```

---

## Contrat central : Schema Spec JSON

Le Schema Spec JSON produit par Agent 1 est consommé simultanément par Agents 2 et 3. C'est le single source of truth qui rend la cohérence possible structurellement.

Champs clés :
- `dp_name` — kebab-case, sans nom client (`pmsi-activite-hospitaliere`)
- `data_domain_name` — doit exister sur le cluster cible (voir [[reference-warpspeed2-domains]])
- `tables[].columns[].trino_type` — types Trino exacts (`VARCHAR`, `INTEGER`, `DOUBLE`, `BOOLEAN`, `DATE`, `TIMESTAMP`, `DECIMAL(10,2)`)
- `relationships` — FK entre tables, format `table_a.col → table_b.col`
- `aida_questions` — 5-6 questions métier répondables par le schéma

---

## Conventions de nommage

| Artifact | Nom de fichier | Exemple |
|---|---|---|
| Spec JSON | `<dp-name>-spec.json` | `pmsi-activite-hospitaliere-spec.json` |
| Script données | `<dp-name>-data.py` | `pmsi-activite-hospitaliere-data.py` |
| Data Product YAML | `<dp-name>-dp.yaml` | `pmsi-activite-hospitaliere-dp.yaml` |
| schemaName (YAML) | `dp_name` hyphens→underscores | `pmsi_activite_hospitaliere` |
| raw_schema (tables) | `schemaName + "_raw"` | `pmsi_activite_hospitaliere_raw` |

---

## Règles critiques des scripts Python générés (Agent 2)

- `engine.begin()` partout — jamais `engine.connect()` (incompatible SQLAlchemy 1.4)
- Jamais `conn.commit()` — `engine.begin()` commit auto à la sortie du bloc
- `_val(v)` : ordre des isinstance CRITIQUE — `bool` avant `int`, `datetime` avant `date`
- Batch size 200 rows par INSERT (pas de pystarburst — segfault macOS Python 3.11)
- Engine créé DANS `_upload_one()` pour être picklable par ProcessPoolExecutor
- `--teardown` présent sur chaque script généré
- Deps : `pip install pandas faker trino sqlalchemy numpy` (rien d'autre)

---

## Règles critiques du YAML Data Product (Agent 3)

- `catalogName: data_product` — toujours, jamais autre chose
- `dataDomainName` — doit exister sur le cluster (jamais inventer)
- Pas de lignes vides entre les champs (SnakeYAML BLANK_LINE error)
- `metadata.description` utilise `>-` (pas `|`)
- Tous les noms ≤ 40 caractères (limite Starburst)
- Types des colonnes en lowercase dans le YAML (`varchar`, `integer`, etc.)
- `definitionQuery` : jamais `SELECT *`, toujours lister explicitement
- Tags : plain strings (`- "healthcare"`), pas d'objets

---

## Règle Agent 4 (Coherence Checker)

DDL du script Python = source de vérité absolue. Le YAML s'aligne sur le DDL, jamais l'inverse.

---

## Déploiement sur warpspeed2

Cluster : `sbe-official-demo-warp-speed2.fieldeng.starburstdata.net`
User : `starburst_service`
Catalog : `iceberg`
Location base : `s3://officialdemowarpspeed2/emea/FactoryControl/DataProducts/`

API Data Product : `POST /api/v1/dataProduct/products/import` avec `Content-Type: application/yaml`
- Endpoint n'accepte que `GET` et `PUT` — pas de DELETE via API, suppression uniquement depuis l'UI
- `catalogName` est immutable après création — pour corriger, supprimer depuis l'UI puis re-importer
- **`catalogName` correct sur warpspeed2 : `data_products` (pluriel)** — pas `data_product`
- `dataDomainName: Healthcare` n'existe pas → utiliser `Hôpital Universitaire` pour les demos santé (voir [[reference-warpspeed2-domains]])
- Domaines peuvent être créés via `POST /api/v1/dataProduct/domains` avec `name`, `description`, `schemaLocation`
