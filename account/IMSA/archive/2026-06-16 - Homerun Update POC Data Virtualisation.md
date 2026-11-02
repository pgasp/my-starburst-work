# IMSA (via Sopra Steria) — POC Data Virtualisation

*Update: June 16, 2026*

**Status: 🟢 POC Active — Technical kick-off completed, deployment underway, Starburst finalist vs Dremio**

---

## What's Happened

- **June 4** — Denodo officially eliminated: 2× Starburst pricing, hard veto from the data chief in front of the full team. POC stopped immediately. Starburst is now the preferred vendor vs Dremio. MSA team expressed unanimous preference for Starburst after Denodo's exit.
- **June 16** — Technical kick-off meeting held with IMSA (Nicolas Lesueur, Lionel) and Sopra (Clément). Full POC scope and success criteria defined. **Installation is led by Clément (Sopra); Starburst will step in for complex phases** (Kerberos, non-standard connectors, cluster debugging). **Pascal runs 2 sync checkpoints per week** with Clément to track progress.

---

## POC Scope (confirmed)

Priority use case: connect AIL applications (WinDev/ODBC) to Informix through Starburst — critical path for future InfoCentre decommissioning. Starburst must be transparent to the applications when sources are migrated to the new platform.

| Source | Priority |
|---|---|
| Informix 11.2 | **Must-have** |
| Oracle 19 (NAD) | Included |
| Cloudera / HDFS | Included |
| PostgreSQL 14 | Included |
| HFSQL (WinDev internal DB) | Bonus — ODBC connectivity challenge |

Client tools in scope: AIL WinDev, DigDash, SAS BI, SAS Enterprise Guide, Debiver, RStudio, Informatica Data Catalog (cloud).

Success criteria: multi-source connectivity, non-regression testing, cache vs pushdown guidance per use case, infrastructure sizing for production, Starburst ↔ Informatica Data Catalog integration.

---

## Why Starburst vs Dremio

- Fixed vCPU model vs Dremio usage-based pricing → budget visibility critical for MSA
- SAP acquisition of Dremio raises concerns (MSA has bad SAP history)
- Open source Apache Trino engine (Iceberg, Polaris) vs proprietary Dremio
- Superior resource management (validated at Lucine)

---

## Key Risks

| Risk | Level | Mitigation |
|---|---|---|
| Use case identification still in progress (team working on it) | Medium | Phase 1 (connectivity) is independent — can run in parallel |
| Production environment → iteration latency for network flows, driver changes | Medium | Accepted; anticipated from experience |
| Informix JDBC 64-bit driver availability (only 32-bit ODBC today) | Medium | Checking Artifactory + engineering fallback |
| K8s infra constrained (6 nodes / 12 vCPU / 64 GB shared with S3) | Medium | Sizing adapted in architecture doc |
| Timeline (end of July) ambitious given inertia | Low-Medium | License extension pre-agreed with Thierry |

---

## Open Items

| Item | Owner | Status |
|---|---|---|
| Send Starburst license to Clément | Thierry | 🔴 EOD today |
| Technical checkpoint Teams (×2/week) — first: Thu June 19, 14h | Pascal | 🔴 To schedule |
| Informix JDBC 64-bit driver (Artifactory or engineering) | Pascal + Clément | 🟡 In progress |
| Kerberos/Cloudera setup (Nicolas Radija to be involved) | Pascal | 🟡 To initiate |
| Keycloak client IDs (Starburst + S3) | IMSA | 🟡 Pending |
| Test scenarios & network flux openings | Nicolas (IMSA) | 🟡 In progress |
| License extension (before 4-week expiry) | Thierry | 🟡 Pre-committed |

---

## Next Steps

- Bi-weekly sync cadence (Pascal ↔ Clément) established for the duration of the POC
- Technical checkpoint Thursday June 19 — review deployment status, next milestones
- Kerberos configuration with Nicolas Radija (reuse DigDash Cloudera configs as baseline)
- IMSA team to finalize test scenarios in parallel with deployment
- Target: POC completion end of July 2026
