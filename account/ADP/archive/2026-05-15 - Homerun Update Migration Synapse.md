# ADP — Migration Synapse → Starburst

*Update: May 15, 2026*

**Status: 🟡 Prospect actif — Sizing livré, en attente retour CTO**

---

## Context

**Groupe ADP** (Aéroports de Paris) is a French airport operator managing CDG, Orly, and Le Bourget. Entry point is **Yann Glineur**, an independent data consultant on mission at ADP since April 2026, temporarily leading the Data Factory while a permanent director is sought. Yann has prior Trino/Starburst experience (deployed at DGFIP) and is a strong internal advocate.

**Business driver**: ADP spends ~€250k/year on Azure Synapse for batch processing + Power BI feed. A BO→Power BI migration executed by Capgemini is causing severe issues (no DirectQuery, oversized datasets, platform crashes). In parallel, ADP has decided to repatriate workloads on-prem (CAPEX model) and is purchasing S3-compatible on-prem storage. Starburst addresses all three pain points simultaneously: eliminate Synapse costs, enable DirectQuery for Power BI, and federate hybrid cloud/on-prem transparently during migration.

**Architecture target**: Replace Synapse with Starburst as the SQL execution layer. Power BI switches from Import to DirectQuery via Starburst. Unified semantic layer shared by Power BI and Databricks. Hybrid cluster setup (cloud + on-prem) for progressive, non-disruptive migration.

---

## What's Happened

- **April 24** — First meeting. Identified 3 use cases, requested sizing + ROI documentation from Starburst. Yann preparing CTO presentation for May 5.
- **May 4** — Sizing delivered: **192 vCPU total** (80 PROD / 64 UAT / 48 DEV, 12 nodes × 16 vCPU). Yann presented to CTO same day.

---

## Open Items

| Item | Owner | Status |
|---|---|---|
| Confirmation post-présentation CTO | Yann | 🔴 En attente |
| Envoyer questionnaire workloads + analyse ROI | Pascal | 🟡 À faire |
| Qualifier feedback CTO + définir scope POC | Pascal + Thierry | 🟡 Après confirmation Yann |

---

## Next Steps

- Relancer Yann pour confirmation réception sizing et retour CTO
- Envoyer questionnaire workloads détaillé + ROI analysis (cas client Synapse → Starburst)
- Qualifier le feedback CTO et définir le scope d'un éventuel POC
