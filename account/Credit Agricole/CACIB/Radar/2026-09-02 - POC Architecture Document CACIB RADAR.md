# Starburst Enterprise — POC Architecture Document
## CACIB / Project RADAR
*Version 1.0 — 2026-09-02*

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Architecture Overview](#2-architecture-overview)
3. [Infrastructure Requirements](#3-infrastructure-requirements)
4. [Air Gap — Artifactory Repository](#4-air-gap--artifactory-repository)
5. [Service Database Requirements](#5-service-database-requirements)
6. [Communications and Security](#6-communications-and-security)
7. [Network Flows](#7-network-flows)
8. [Data Source Connectors — Phase 1 Scope](#8-data-source-connectors--phase-1-scope)
9. [BI Client Connectivity](#9-bi-client-connectivity)
10. [POC Phases](#10-poc-phases)
11. [Test Scenarios and Success Criteria](#11-test-scenarios-and-success-criteria)
12. [Open Items & Client-Requested Scope](#12-open-items--client-requested-scope)
13. [Prerequisites Checklist — CACIB](#13-prerequisites-checklist--cacib)
14. [Contacts](#14-contacts)

---

## 1. Executive Summary

RADAR is CACIB's central credit risk platform (Risk Analytics & Data Reporting), serving 3,000+ users across risk, finance, business lines and general inspection. It runs on a monolithic SQL Server database that has grown to ~44 TB and continues to expand 2-3% per month; a recent short-term split into four databases improved recovery time but does not address the underlying structural growth (RADAR DB alone is projected to reach ~30 TB by end 2028, accelerated by CRRv4.5 and new sources such as CAESAR, FRESH and SMAC). On July 29, 2026, Starburst demonstrated a hot/cold federation pattern to CACIB ISAP architects in Singapore, which was very well received; Christophe Jourdan (Enterprise Data Architect, CACIB) subsequently requested a formal Proof of Value, targeted for Q4 2026. This PoV validates a Unified Data Access Layer in which Starburst federates hot data on the existing SQL Server (recent ASOF dates) with cold/archived data migrated to Apache Iceberg on object storage (MinIO, CAGIP FLH), exposed through a single unified view that is fully transparent to PRISM, SAP BI and other RADAR consumers. The central objective is to prove the viability, performance and transparency of this tiering pattern (Test T04) ahead of a Go/No-Go decision on broader RADAR migration.

---

## 2. Architecture Overview

RADAR is CACIB's central credit risk platform (Risk Analytics & Data Reporting), serving 3,000+ users across risk, finance, business lines and general inspection. It runs on a monolithic SQL Server database that has grown to ~44 TB and continues to expand 2-3% per month; a recent short-term split into four databases improved recovery time but does not address the underlying structural growth (RADAR DB alone is projected to reach ~30 TB by end 2028, accelerated by CRRv4.5 and new sources such as CAESAR, FRESH and SMAC). On July 29, 2026, Starburst demonstrated a hot/cold federation pattern to CACIB ISAP architects in Singapore, which was very well received; Christophe Jourdan (Enterprise Data Architect, CACIB) subsequently requested a formal Proof of Value, targeted for Q4 2026. This PoV validates a Unified Data Access Layer in which Starburst federates hot data on the existing SQL Server (recent ASOF dates) with cold/archived data migrated to Apache Iceberg on object storage (MinIO, CAGIP FLH), exposed through a single unified view that is fully transparent to PRISM, SAP BI and other RADAR consumers. The central objective is to prove the viability, performance and transparency of this tiering pattern (Test T04) ahead of a Go/No-Go decision on broader RADAR migration.

### Current State vs. Future State

| Current State (Challenges) | Future State (Value) |
|---|---|
| Monolithic SQL Server platform (~44 TB), growing 2-3% per month with no structural ceiling - ingestion (~80M records/month) already outpaces archiving (~10-20M/month) | Hot data (recent ASOF) stays on SQL Server for transactional performance; cold/archived data moves to Iceberg on object storage at a fraction of RDBMS storage cost |
| Recovery time remains high even after the short-term database split (~19 hours for the 16 TB HOT core alone) | A single unified ASOF-partitioned view gives PRISM, SAP BI, APL, PB3 and MAIA consumers full transparency - no application rework, no schema migration |
| Storage cost scales linearly with the RDBMS as data volume grows - no cost-efficient tier for historical/cold data | Decoupled compute and storage - Starburst scales query capacity independently of data volume growth, addressing the structural growth problem directly |
| Upcoming regulatory and data changes (CRRv4.5, 106 new fields, new sources CAESAR/FRESH/SMAC) will further accelerate growth on the same monolithic architecture | Reversible, incremental migration path - data can be moved to Iceberg partition by partition, table by table, with the view acting as a safety net if a rollback is needed |

### Current Architecture

```
CONSUMERS (direct SQL access, no abstraction layer)
  [ETL]   [PRISM]   [SAP BI]   [APL/LIB]   [PB3]   [MAIA]
     \        |          |          |         |       /
      \_______|__________|__________|_________|______/
                          |
                          v
     +--------------------------------------------------+
     |         SQL SERVER MONOLITH (single tier)         |
     |  RADAR DB (dbo) ~31 TB   |  ing ~13 TB             |
     |  pb3 ~12 GB  |  esg ~1 GB  |  TEC ~5 GB             |
     |  Total: ~44 TB, growing 2-3%/month                |
     |  Physical server: ~1.5 TB RAM, ~100 physical cores |
     |  Hosted at CACIB DC - Clichy Markosic (CliMar)     |
     +--------------------------------------------------+

No tiering, no cost-efficient storage for historical data.
Every consumer query - regardless of data age - hits the same RDBMS tier.
```

### Future Architecture

```
CONSUMERS (unchanged - same SQL interface)
  [ETL]   [PRISM]   [SAP BI]   [APL/LIB]   [PB3]   [MAIA]
     \________|__________|__________|_________|______/
                          |
                          v  (single unified SQL view, ASOF-partitioned)
     +--------------------------------------------------+
     |           UNIFIED DATA ACCESS LAYER               |
     |     STARBURST / TRINO (federated reads)           |
     |  Data Abstraction - Data Contracts - Catalog - Gov |
     |     (hosted on CAGIP Flexible Lake House)          |
     +--------------------------------------------------+
              |                          |
              v                          v
  +----------------------+   +--------------------------+
  |   HOT TIER (RDBMS)    |   |  WARM/COLD TIER           |
  |   SQL Server          |   |  Apache Iceberg on MinIO  |
  |   ASOF >= today - 2y  |   |  (S3-compatible, CAGIP)   |
  |   RADAR DB, APL DB,   |   |  ASOF < today - 2y        |
  |   PB3, MAIA           |   |  ~1/10th storage cost      |
  +----------------------+   +--------------------------+

Goal: hot stays transactional on SQL Server, cold offloaded to
Iceberg/S3 at a fraction of the cost - decoupled compute/storage,
zero impact on consumers via the ASOF-partitioned unified view.
```

---

## 3. Infrastructure Requirements

### Sizing

| Node type | vCPU | RAM (GB) | Count |
|---|---|---|---|
| Coordinator | 12 | 64 | 1 |
| Worker | 12 | 64 | 3 |
| SDC (Starburst Data Connector) | 2 | 8 | TBD |

SEP version (recommended default): **480-e.1**

### Storage

- Object storage: **MinIO (CAGIP Flexible Lake House)**

### Kubernetes

| Item | Value |
|---|---|
| K8s version | TBD |
| Namespace | TBD - likely dedicated CACIB namespace on CAGIP FLH, or existing sandbox namespace (TBD) |
| Container registry | TBD |
| Air-gapped | TBD |

---

## 4. Air Gap — Artifactory Repository

Air-gapped deployment status: **TBD**. Not yet confirmed by CACIB/CAGIP as of this spec.

---

## 5. Service Database Requirements

**TBD** — not specified by CACIB/CAGIP as of this spec.

---

## 6. Communications and Security

| Component | Enabled | Configuration |
|---|---|---|
| TLS | TBD | Not specified |
| LDAP | TBD - no LDAP requirement stated by CACIB as of this spec | URL: TBD / Bind DN: TBD / User bind pattern: TBD / Group base DN: TBD |
| Kerberos | TBD - not assumed required; SQL Server source is typically SQL/Windows auth, not Kerberos to HDFS | Realm: TBD / KDC: TBD |

**Notes (from spec):** No explicit LDAP/Kerberos requirement provided yet by CACIB. Standard CAGIP FLH platform security assumed - to be confirmed with Christophe Jourdan.

---

## 7. Network Flows

### Inbound (BI clients → Starburst/SEP)

| Client | Protocol | Driver |
|---|---|---|
| PRISM (ActivePivot) | TBD/JDBC | Starburst JDBC |
| SAP BI | JDBC | Starburst JDBC |

### Outbound (Starburst/SEP → data sources)

| Source | Engine | Port |
|---|---|---|
| RADAR SQL Server (HOT tier), hosted at CACIB DC Clichy Markosic (CliMar) | SQL Server | TBD |
| RADAR Iceberg on MinIO (COLD/WARM tier), CAGIP Flexible Lake House | Iceberg | TBD - object storage endpoint TBD (MinIO on CAGIP FLH) |

**Cross-DC flow (open item):** Christophe Jourdan (Sept 1, 2026 email) explicitly listed, as a prerequisite, the opening of the data flow between CliMar (CACIB DC, SQL Server source) and DiDal/Denver (CAGIP DC, Starburst target). Cross-DC latency is a known risk — see Section 12 for full detail, including Gilles Barthe's (CAGIP) recommendation to co-locate Starburst in the CACIB DC instead.

---

## 8. Data Source Connectors — Phase 1 Scope

| Source | Engine | Version | Connector | Auth |
|---|---|---|---|---|
| RADAR SQL Server (HOT tier) | SQL Server | TBD | `sqlserver` | TBD - likely SQL/Windows auth, not Kerberos |
| RADAR Iceberg on MinIO (COLD/WARM tier) | Iceberg | TBD | `iceberg` | TBD |

---

## 9. BI Client Connectivity

| Client | Protocol | Driver |
|---|---|---|
| PRISM (ActivePivot) | TBD/JDBC | Starburst JDBC |
| SAP BI | JDBC | Starburst JDBC |

Both clients connect to the unified ASOF-partitioned view produced in Test T04, with no application-level rework expected (see T06/T07 for validation).

---

## 10. POC Phases

- **Start date:** 2026-10-05 *(indicative only — see Section 12, open item)*
- **Duration:** 5 weeks
- **End date:** 2026-11-09

| Phase | Description |
|---|---|
| Week 0 | Kick-off; Artifactory access; confirmation of K8s namespace / existing CAGIP sandbox readiness |
| Week 1 | POV Kick-off & Installation with Starburst SA - validate sandbox access, configure SQL Server (HOT) and Iceberg/MinIO (COLD) catalogs (T01-T03) |
| Weeks 2-N | Running Tests - build and validate the unified ASOF federation view, cross-tier performance test, PRISM and SAP BI connectivity (T04-T07); daily sync (no external integrator - direct CACIB/CAGIP team) |
| End (Week 5) | Go/No-Go review + Phase 2 scoping (production rollout plan) |

---

## 11. Test Scenarios and Success Criteria

### T01 — Cluster Health Check
**Domain:** Installation

**Description:** Verify access and connectivity to the pre-provisioned CAGIP sandbox Starburst instance.
1. Confirm access credentials and network reachability to the existing CAGIP Starburst sandbox (delivered August 2026, pending written confirmation from Gilles Barthe).
2. Verify coordinator and worker nodes are healthy via the Starburst UI/CLI.
3. Run a basic SELECT 1 query to confirm the query engine responds.
4. Confirm namespace/K8s access for CACIB PoV team members.

**Value:** Establishes a working, accessible Starburst environment as the foundation for all subsequent tests, avoiding time lost to infrastructure setup during the PoV window.

**Success Criteria:**
- Starburst UI/CLI reachable by all designated CACIB/CAGIP PoV participants
- Coordinator and worker nodes report healthy status
- A basic query executes successfully and returns a result

### T02 — SQL Server Connectivity (RADAR HOT)
**Domain:** Connectivity

**Description:** Validate the SQL Server connector against the RADAR HOT database.
1. Configure the sqlserver catalog pointing to the RADAR SQL Server instance (HOT tier, hosted at CACIB DC Clichy Markosic).
2. Run SHOW SCHEMAS to confirm visibility of the RADAR database schemas.
3. Run SHOW TABLES on a representative schema.
4. Run a SELECT on a representative RADAR table subset (recent ASOF dates) and confirm row counts and sample data match the source.

**Value:** Confirms Starburst can transparently expose live RADAR HOT data without requiring changes to the source SQL Server system, addressing the requirement for ease of integration with existing data.

**Success Criteria:**
- sqlserver catalog configured and connected
- SHOW SCHEMAS / SHOW TABLES return expected RADAR objects
- SELECT on representative table subset returns correct row counts and data matching the source

### T03 — Iceberg Catalog on MinIO (RADAR COLD)
**Domain:** Catalog

**Description:** Migrate a representative slice of cold RADAR data into Iceberg on MinIO and validate integrity.
1. Configure the iceberg catalog against MinIO object storage on CAGIP FLH (S3 endpoint TBD).
2. Run CREATE TABLE AS SELECT to migrate a representative slice of cold data (e.g. ASOF < today minus 2 years) from the SQL Server source into an Iceberg table, partitioned by ASOF.
3. Verify Parquet files are visible in the underlying MinIO bucket/path.
4. Run SELECT COUNT(*) on the Iceberg table and compare against the equivalent source row count.

**Value:** Demonstrates that historical/cold RADAR data can be offloaded to a cost-efficient object storage tier in an open format (Iceberg/Parquet) while remaining fully queryable through Starburst, directly supporting the data tiering use case and the "ease of adding new data" success criterion.

**Success Criteria:**
- iceberg catalog configured against MinIO
- CTAS completes successfully and Parquet files are visible in MinIO
- Row counts in Iceberg table match the source slice exactly

### T04 — Unified ASOF View - Hot/Cold Federation (Central Test)
**Domain:** Federation

**Description:** Create and validate the ASOF-partitioned unified view spanning SQL Server (hot) and Iceberg (cold), transparent to consumers.
1. Create a Starburst view performing a UNION ALL between the SQL Server (hot) table (ASOF >= today minus 2 years) and the Iceberg (cold) table (ASOF < today minus 2 years), using the ASOF field as the tiering boundary.
2. Run the same representative query against the unified view for date ranges that fall entirely in the hot tier, entirely in the cold tier, and spanning both tiers - confirm results are identical to querying the tiers directly and correct regardless of which tier(s) hold the data.
3. Run EXPLAIN on a query with a WHERE clause restricted to hot-tier-only ASOF dates and confirm only the SQL Server source is scanned (cold/Iceberg pruned).
4. Run EXPLAIN on a query restricted to cold-tier-only ASOF dates and confirm only Iceberg is scanned (hot/SQL Server pruned).
5. Document the view definition for reuse across other RADAR tables (RADAR_APL, PB3, MAIA).

**Value:** This is the core validation of the target architecture: a single unified view gives PRISM, SAP BI, APL and PB3/MAIA consumers full transparency over the hot/cold data split, directly addressing "compliance with the functional requirement" and the requirement to provide unified view(s) over tiered data without disrupting existing consumers.

**Success Criteria:**
- Unified ASOF view created and queryable
- Identical query results whether data resides in hot, cold, or both tiers
- EXPLAIN confirms partition pruning: only the relevant tier is scanned for tier-specific WHERE clauses

### T05 — Cross-Tier Query Performance
**Domain:** Federation

**Description:** Validate response time of multi-year queries spanning both hot and cold tiers is compatible with reporting/dashboard usage.
1. Run a representative analytical query spanning 5 to 7 years of ASOF history through the unified view (crossing both hot and cold tiers).
2. Measure end-to-end response time.
3. Compare against a target compatible with reporting/dashboard usage (order of seconds, not sub-millisecond, per the July 29, 2026 demo benchmark).
4. Repeat with varying levels of concurrency representative of PRISM/SAP BI usage, if time and sandbox capacity allow.
5. Record results against the volume of data used to confirm the test is representative (per Christophe Jourdan's requirement on data volume sufficiency).

**Value:** Confirms the tiered architecture does not degrade query performance for cross-year risk reporting use cases, directly addressing the "Performance" success criterion explicitly requested by Christophe Jourdan.

**Success Criteria:**
- Multi-year (5-7 year) cross-tier query completes within a reporting-compatible response time (target: seconds)
- Data volume used for the test is representative of production scale
- Results are reproducible across repeated runs

### T06 — PRISM Connectivity via Unified View
**Domain:** BI Client

**Description:** Connect PRISM (ActivePivot) to the unified RADAR view through Starburst JDBC and validate a representative dashboard.
1. Configure PRISM's ActivePivot data source to connect to Starburst via JDBC.
2. Point PRISM at the unified ASOF view created in T04.
3. Load or refresh a representative multidimensional dashboard/report in PRISM.
4. Verify data renders correctly and matches expected values from the source.

**Value:** Confirms the existing PRISM consumer layer requires no significant rework to consume the new tiered architecture, supporting the "ease of integration" success criterion and protecting the 3,000+ existing RADAR users' experience.

**Success Criteria:**
- PRISM connects successfully to Starburst via JDBC
- Representative dashboard/report renders with correct data
- No functional regression versus current PRISM behavior on SQL Server directly

### T07 — SAP BI Connectivity via Unified View
**Domain:** BI Client

**Description:** Connect the SAP BI universe to the unified RADAR view through Starburst JDBC and validate a representative report.
1. Configure the SAP BI universe/connection to Starburst via JDBC.
2. Point the universe at the unified ASOF view created in T04.
3. Run a representative analytical report used by finance/business lines.
4. Verify data renders correctly and matches expected values from the source.

**Value:** Confirms SAP BI reporting continuity on top of the unified view, supporting the "ease of integration" success criterion for the second major BI consumer of RADAR data.

**Success Criteria:**
- SAP BI universe connects successfully to Starburst via JDBC
- Representative report renders with correct data
- No functional regression versus current SAP BI behavior on SQL Server directly

---

## 12. Open Items & Client-Requested Scope

### Open Items / Risks

- Sandbox already provisioned by CAGIP (August 2026) - PoV will likely run on this existing instance rather than a net-new install, but not yet confirmed in writing by Gilles Barthe.
- Prerequisite explicitly listed by Christophe Jourdan (Sept 1, 2026 email): opening of data flow between CliMar (CACIB DC, SQL Server source) and DiDal/Denver (CAGIP DC, Starburst target) - cross-DC latency is a known risk.
- Gilles Barthe (CAGIP) recommends co-locating Starburst in the CACIB DC to minimize latency - not yet decided.
- Security requirements (LDAP/Kerberos) not yet specified - to be confirmed with Christophe Jourdan.
- start_date is indicative only - Christophe stated the PoV is expected in Q4 2026 without a firm date; to be confirmed with client.

### Success Criteria Requested by CACIB

- Compliance with the functional requirement
- Performance
- Ease of: integration, adding new data, analyzing the requests log

### PoV Scope Elements Requested by CACIB

- Data tiering use case to be tested
- Unified view(s) to be provided
- Challenges with the current state/approach
- Expected added value for the future state
- Volume of data, sufficient to be representative
- Pre-prod environments to be used
- Databases, datasets and tools involved

### Effort Estimation — Stakeholder Teams

- CAGIP Data IT Product team (ex DEC Data Factory)
- CSI teams: RIT Paris (SAP BI, PRISM & LIB team) and ISAP
- CSI/APM
- Infrastructure team

---

## 13. Prerequisites Checklist — CACIB

- [ ] Written confirmation from Gilles Barthe (CAGIP) that the sandbox provisioned in August 2026 will be used for the PoV
- [ ] Opening of the data flow between CliMar (CACIB DC) and DiDal/Denver (CAGIP DC) — required per Christophe Jourdan's Sept 1, 2026 email
- [ ] Decision on Starburst co-location (CACIB DC vs. CAGIP DC) — CAGIP (Gilles Barthe) recommends co-locating in CACIB DC to minimize cross-DC latency
- [ ] Confirmation of LDAP/Kerberos security requirements with Christophe Jourdan
- [ ] Confirmation of a firm PoV start date (currently indicative: 2026-10-05, target quarter Q4 2026)
- [ ] K8s version, namespace, and container registry details
- [ ] Air-gapped deployment status
- [ ] SQL Server (HOT) connection details: version, port, auth mechanism
- [ ] Iceberg/MinIO (COLD) object storage endpoint details

---

## 14. Contacts

| Name | Role | Company | Email |
|---|---|---|---|
| Pascal Gasp | Starburst Solutions Architect | Starburst | pascal.gasp@starburstdata.com |
| Thierry Salmon-Legagneur | Starburst Account Executive | Starburst | thierry.salmonlegagneur@starburstdata.com |
| Christophe Jourdan | Enterprise Data Architect, CACIB Paris | CACIB | christophe.jourdan@ca-cib.com |
| Sivakumar Sivaprakasam | Tech Lead RADAR, CACIB ISAP Singapore | CACIB | Sivakumar.SIVAPRAKASAM@ca-cib.com |
| Gilles Barthe | Product Owner FLH, CAGIP | CAGIP | gilles.barthe@ca-gip.fr |
| Jean-Philippe Dallaire | Data Factory, CAGIP | CACIB | jean-philippe.dallaire@ca-cib.com |
| Mohammed Abdul Kareem Shakir | CACIB | CACIB | MohammedAbdulKareem.SHAKIR@ca-cib.com |
| Yuvaraja Chennakrishnan | Data Factory Manager, ISAP | CACIB/ISAP | TBD |
| Paras Gupta | ISAP | CACIB/ISAP | TBD |

*Integrator: N/A — internal PoC, no external integrator.*
