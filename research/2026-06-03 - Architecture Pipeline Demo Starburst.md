# Starburst Demo Pipeline — Architecture

_Documented: 2026-06-03_

## Overview

Multi-agent pipeline that transforms a business request into a complete Starburst demo (dataset + Data Product YAML) deployable on a cluster.

```
┌─────────────────────────────────────────────────────────────────────┐
│                    /starburst-demo (orchestrator)                   │
│                    .claude/commands/starburst-demo.md               │
│                                                                     │
│  1. Collects business context (vertical, use case, client)         │
│  2. Spawns agents in sequence                                      │
│  3. Displays results + final summary                               │
│  4. Offers cluster deployment                                      │
└──────────────┬──────────────────────────────────────────────────────┘
               │ foreground (blocking)
               ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Agent 1 — starburst-demo-consultant                                │
│  starburst-demo-consultant.md  (235 lines)                         │
│                                                                     │
│  INPUT  : business context (vertical, use case, audience)          │
│  OUTPUT : <dp-name>-spec.json                                      │
│                                                                     │
│  Role : Senior SE — translates a business request into a Schema    │
│         Spec JSON (tables, columns, types, volumes, AIDA           │
│         questions, RLS policies, seed data)                        │
└──────────────┬──────────────────────────────────────────────────────┘
               │ spec.json → two parallel agents
               ├─────────────────────────┐
               ▼                         ▼
┌──────────────────────────┐  ┌──────────────────────────────────────┐
│  Agent 2                 │  │  Agent 3                             │
│  starburst-demo-         │  │  starburst-demo-dp-builder           │
│  data-modeler            │  │  starburst-demo-dp-builder.md        │
│  (502 lines)             │  │  (378 lines)                         │
│                          │  │                                      │
│  INPUT  : spec.json      │  │  INPUT  : spec.json                  │
│  OUTPUT : data.py        │  │  OUTPUT : dp.yaml                    │
│                          │  │                                      │
│  DDL + realistic         │  │  Views, column docs,                 │
│  synthetic data          │  │  sample SQL queries,                 │
│  SQLAlchemy/Trino upload │  │  AIDA business context,              │
│  --teardown flag         │  │  catalogName placeholder             │
└──────────────┬───────────┘  └──────────────────┬───────────────────┘
               └──────────────┬──────────────────┘
                              │ data.py + dp.yaml
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Agent 4 — starburst-demo-coherence-checker                         │
│  starburst-demo-coherence-checker.md  (184 lines)                  │
│                                                                     │
│  INPUT  : spec.json + data.py + dp.yaml                            │
│  OUTPUT : report + in-place corrections                            │
│                                                                     │
│  10 checks : DDL↔spec, types, view columns↔DDL,                   │
│              sample queries↔views, dataDomainName,                 │
│              catalogName, FK relations, AIDA coverage              │
└──────────────┬──────────────────────────────────────────────────────┘
               │ validated artifacts
               ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Deployment (in /starburst-demo Step 6)                            │
│                                                                     │
│  python data.py --host --user --password --catalog --schema        │
│  GET  /api/v1/dataProduct/domains   → check/create domain          │
│  POST /api/v1/dataProduct/products/import  → deploy dp.yaml        │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Pipeline Files

| Skill | File | Size |
|---|---|---|
| Orchestrator | `starburst-demo.md` | 177 lines |
| Agent 1 — Consultant | `starburst-demo-consultant.md` | 235 lines |
| Agent 2 — Data Modeler | `starburst-demo-data-modeler.md` | 502 lines |
| Agent 3 — DP Builder | `starburst-demo-dp-builder.md` | 378 lines |
| Agent 4 — Coherence Checker | `starburst-demo-coherence-checker.md` | 184 lines |
| **Total** | | **1,476 lines** |

---

## Orchestration Rules

- **Agent 1 always foreground** — its spec is the contract; nothing starts without it
- **Agents 2 & 3 always parallel** — spawned in the same Claude tool call
- **Agent 4 waits for both** — coherence check is non-negotiable
- If an agent fails → re-run that agent only, do not restart the full pipeline
- Never skip Agent 4

---

## Artifacts Produced Per Run

```
dataproduct/<Client>/<Entity>/
  <dp-name>-spec.json    — Schema Spec JSON (inter-agent contract)
  <dp-name>-data.py      — Python script: DDL + data + upload + teardown
  <dp-name>-dp.yaml      — Data Product YAML deployable on SEP/Galaxy
```

---

## Example — DataNova Paris (2026-06-02)

| Artifact | Value |
|---|---|
| dp-name | `ultra-trail` |
| Folder | `dataproduct/Demo/DataNova/` |
| Vertical | Sport / Ultra Trail |
| Cluster | warpspeed2 |
| Raw schema | `iceberg.demo_datanova` |
| Data Product | `data_products.ultra_trail` |
| Domain | `DataNovaParis` |
| Volume | 2,001 runners, 15,000 results, 9,541 UTMB splits |
| Seed data | Pascal Gasp's real race history (27 results, 2016–2026) |

---

## Links

- Orchestrator skill: `.claude/commands/starburst-demo.md`
- Pipeline note: [[project_demo_pipeline]]
- DataNova demo: `dataproduct/Demo/DataNova/`
