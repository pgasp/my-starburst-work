# CNAM — POC Status for Homerun

> **Internal CNAM POC — No trial license required.**
> CNAM is an active Starburst Enterprise customer (SEP, $89,280 ARR, contract Feb 2026 – Jan 2029).
> This POC runs on their existing licensed environment.

---

## Account

| Field | Value |
|---|---|
| Account | CNAM (Caisse Nationale de l'Assurance Maladie) |
| Segment | Enterprise |
| ARR | $100,000 |
| Contract | SEP — 36 months (Feb 2026 – Jan 2029) |
| SFDC Opportunity | CNAM - Matis project |
| Stage | S2 - Scope |
| Close Date | Nov 26, 2026 |
| Forecast Category | Best Case |
| Fiscal Period | FY2027 Q4 |
| SE | Pascal Gasp |
| PS | Ravidhu (handover Aug 7, 2026) |
| AE | Thierry Salmon-Legagneur |

---

## POC Overview

**Type:** Internal customer POC — existing license, no loan required

**Audience:** Business line (DIDD team) — this POC is designed to demonstrate data federation capability to business users, not to validate a production architecture.

**Objective:** Prove to the business that Starburst can federate data across two geographically distributed Oracle silos (Évreux and Dijon datacenters) and return cross-silo query results interactively — without any data movement or ETL pipeline.

The functional outcome is secondary for this first phase — the primary goal is to confirm that cross-silo joins work and to give business users a tangible experience of the platform.

**Target production architecture:** Stargate (distributed Starburst nodes, one per datacenter, with local pushdown). This POC does not implement Stargate — it uses the existing centralized SEP deployment to demonstrate the federation concept first.

---

## Business Value

**Current state — today's process for business users:**
1. Submit an extraction request to the Évreux silo team
2. Submit a separate extraction request to the Dijon silo team
3. Wait for both batch extractions to complete
4. Submit a batch cross-processing job to join the two datasets
5. Wait for results

This process takes **days to weeks** per business question.

**With Starburst:**
A business user (DataScientist profile) connects to the Starburst portal, writes or runs a pre-built query that joins both Oracle instances live — **time to value: minutes**.

No extraction, no movement of data, no waiting for batch pipelines. The data stays in each silo; only the query result travels.

---

## Technical Environment

| Component | Details |
|---|---|
| Platform | Starburst Enterprise (SEP) — existing deployment |
| Source 1 | Oracle — SNIIRAM — Évreux site — Instance `I4XVR1` |
| Source 2 | Oracle — Erasme Régional SIAM — Dijon site — Instance `IDMM42ZP` (validation) |
| Authentication | Service accounts (user/password) — one per site — no Kerberos for POC |
| Network | DDS open: Big Data → Évreux ✅ / Big Data → Dijon ❌ pending |
| Dijon infra | No OpenShift — bare metal Starburst node if local deployment needed |

**Architecture note:** The two Oracle instances are on distant sites with limited inter-site bandwidth. This POC will expose network constraints rather than Starburst's intrinsic performance. The target production architecture (Starburst node per site + local pushdown) is documented but not in scope for this POC.

---

## Use Cases / Test Queries

4 SQL queries crossing SNIIRAM (Évreux) and Erasme Régional (Dijon):

| # | SNIIRAM table (Évreux) | Erasme view (Dijon) | Business question |
|---|---|---|---|
| 1 | `DA_PRA_R` | `VACT` | Acts billed per practitioner — GP & pediatrics (Jan 2017) |
| 2 | `RF_PFS_R` | `VPRN_BDO` | Rest prescriptions — avg duration per RPPS number |
| 3 | `RF_PFS_R` | `VPRA` | Practitioner age bracket by RPPS + main office |
| 4 | `RF_PSC_R` | `VPIJ` | IJ reimbursement amount by RPPS (principal + collaborator) |

---

## Test Plan (from CNAM test notebook DIDD-DATA-084-NT-V0.2)

**User profiles:** DataScientist (DS) and DataEngineer (DI)

### Phase 1 — Without materialized views (baseline)

| Test ID | Module | Description |
|---|---|---|
| CTTECH-001 | Access | DS: login to Starburst, see both DBs and table lists |
| CTTECH-002 | Access | DI: login to Starburst, see both DBs and table lists |
| CTTECH-003 | Access | DS: simple SELECT on 3 tables from each DB |
| CTTECH-004 | Performance | DS: measure table access time |
| CTTECH-005 | Access | DI: simple SELECT on 3 tables from each DB |
| CTTECH-006 | Cross-DB | DS: run 3 cross-DB queries — validate results + capture execution time |
| CTTECH-007 | Performance | DS: intra-DB join (simple + complex query) — capture execution time |
| CTTECH-008 | Cross-DB | DI: run 3 cross-DB queries — validate results |

### Phase 2 — With materialized views

| Test ID | Module | Description |
|---|---|---|
| CTTECH-009 | Performance | Measure MV creation time on 2 largest Erasme + 2 largest SNIIRAM tables |
| CTTECH-010 | Access | DS: simple SELECT on 2 Erasme MVs + 2 SNIIRAM MVs |
| CTTECH-007b | Performance | DS: intra-DB join with MVs (simple + complex) — compare with Phase 1 |
| CTTECH-011 | Access | DI: simple SELECT on 2 Erasme MVs + 2 SNIIRAM MVs |
| CTTECH-012 | Cross-DB | DS: cross-DB queries with MVs — validate results + execution time |
| CTTECH-013 | Cross-DB | DI: cross-DB queries with MVs — validate results |

---

## Success Criteria

- Users (DS and DI profiles) can connect to Starburst and browse both Oracle catalogs
- Cross-silo JOIN queries execute and return results
- Execution times are captured and documented for Phase 1 vs Phase 2 comparison
- Materialized views are created successfully on the largest tables

---

## Current Status & Blockers

| Item | Status | Owner |
|---|---|---|
| Évreux service account | ✅ Created | CNAM |
| Dijon Connect String (`IDMM42ZP`) confirmed | ⏳ Pending (request to Greta Caron) | CNAM Dijon |
| Network flux Big Data → Évreux | ✅ DDS open | CNAM |
| Network flux Big Data → Dijon | ❌ DDS to open — Emmanuel Chevassu, RSS Dijon | CNAM |
| Starburst role & access configuration | ⏳ Blocked on above | Joyce Lambert |
| POC perimeter doc shared by Laurence | ✅ Received (Aug 4) | Laurence Auvray |
| Test queries SQL | ✅ Available | Laurence Auvray |

---

## Timeline

| Date         | Milestone                                                |
| ------------ | -------------------------------------------------------- |
| Jul 29, 2026 | POC kickoff / architecture framing                       |
| Aug 4, 2026  | First sync — infra & access review (this call)           |
| Aug 4, 2026  | POC perimeter & test queries received from Laurence      |
| Aug 6, 2026  | Ravidhu (PS) returns from leave                          |
| Aug 7, 2026  | SE handover Pascal → Ravidhu                             |
| TBD          | Infrastructure prérequis complete → POC execution starts |

---

## Key Contacts (CNAM)

| Name | Role |
|---|---|
| Stéphane Monlibert | Infrastructure coordination |
| Joyce Lambert | Starburst access & role configuration |
| Laurence Auvray | Functional scope, test queries |
| Cédric Closier | Évreux technical |
| Stéphane Henry | Évreux |
| Clément Grisel | POC coordination (on leave) |
