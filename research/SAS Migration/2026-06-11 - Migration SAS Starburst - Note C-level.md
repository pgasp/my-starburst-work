# Modernising Your SAS Analytics Estate with Starburst
## Executive Note — C-Level

**Author:** Pascal Gasp, Sr. Solutions Architect, Starburst
**Audience:** CEO, CFO, COO, CDO, CIO
**Purpose:** Strategic framing for a low-risk, progressive migration off SAS

---

## The Strategic Issue

SAS has served enterprise analytics well for decades — in financial services, insurance, healthcare, and public sector it remains the system of record for critical analytical processes. That track record, however, comes with a structural cost that compounds every year.

Three dynamics are now converging to make the status quo increasingly expensive:

**1. SAS locks data and logic together.** Business rules — revenue calculations, risk models, compliance aggregates — are embedded inside SAS scripts. They cannot be shared, audited centrally, or consumed by modern tools without going through SAS itself. Every new reporting initiative, AI project, or regulatory request requires a custom SAS extract, maintained by a team that is already stretched.

**2. AI and modern analytics are blocked.** Python, cloud-based machine learning platforms, and BI tools cannot read SAS data directly. Every project that wants to use historical SAS datasets must wait for a manual export — a bottleneck that slows down the entire organisation's ability to act on data.

**3. The cost curve is going the wrong way.** SAS licensing scales with data volume and usage. As regulatory demands grow, as AI ambitions increase, and as more teams need access to data, the bill goes up — regardless of whether SAS remains the right tool for those new use cases.

The result: data teams spend more time maintaining infrastructure than building value. Strategic initiatives are delayed. Competitors who have modernised their data estates are moving faster.

---

## The Opportunity

The objective is to **progressively reduce your SAS footprint** — migrating the workloads where open formats and a decoupled compute model deliver better economics, and modernising the stack so new use cases no longer depend on SAS at all. SAS continues to run what it runs today. The scope of what it needs to run shrinks over time.

Starburst acts as the intermediary and federation layer across your entire data estate — SAS files, existing warehouses (Teradata, Oracle), data lakes, and cloud storage — under a single governance plane. Each workload that migrates to the semantic layer reduces SAS licensing scope. No team is disrupted in the process.

---

## The Approach: Three Steps, Each Delivering Value

![Migration architecture — three-step trajectory from SAS to Starburst](Migration_architecture.png)

### Step 1 — Connect

Starburst is connected to your SAS filesystem and existing data sources. SAS files become queryable alongside all other systems via standard SQL — without moving a single byte of data. No SAS runtime license is required on the Starburst side: Starburst reads `.sas7bdat` files directly via an open-format connector. A compatibility scan of your SAS file inventory — identifying any datasets that require a pre-conversion step due to encryption or non-standard compression — is a standard deliverable of this phase.

This delivers immediate value:

- A unified SQL entry point across all your data sources, from day one
- Centralised access control and complete audit trail — all SAS program access is routed through Starburst from Step 1
- No changes to SAS program logic — only the LIBNAME endpoint is redirected

**Format catalog alignment:** SAS datasets store categorical variables as internal numeric codes. SAS normally applies format libraries (`.sas7bcat`) at query time to display human-readable labels — country names, product categories, risk classifications. The Starburst connector returns raw codes. For pure data access or migration workloads, this is not an issue — raw codes are the correct source of truth. It becomes critical the moment SAS-sourced data feeds production reporting or regulatory submissions: an unresolved code in a risk or compliance report is a silent error with direct audit implications. Format catalog alignment must be completed and validated before any SAS-sourced dataset is used in production reporting.

**A note on production workloads:** For organisations running heavy analytical queries against the SAS filesystem, a read replica is recommended. Querying the live SAS production system directly may affect SAS batch performance during peak windows.

### Step 2 — Centralise (ongoing, team by team)

The recurring business logic buried in SAS scripts is externalised into a shared semantic layer — implemented as certified SQL views and Starburst Data Products, optionally versioned with dbt. Core business concepts — Revenue, Customer, Product Margin — are defined once and made available to every tool and team. Power BI, Python, Tableau, Jupyter, and Dataiku connect directly to Starburst instead of waiting for SAS extracts.

- Elimination of duplicated logic and inconsistent definitions across SAS jobs
- BI, AI, and analytics teams gain direct, governed access to data — no extract bottleneck
- Migration happens incrementally, team by team, with zero disruption to existing reports

### Step 3 — Migrate (at your pace)

Underlying SAS files are converted to open formats (Apache Iceberg on cloud object storage). Consumers notice nothing — they continue querying the same semantic layer. SAS infrastructure can be decommissioned domain by domain.

- Material reduction in SAS licensing scope and infrastructure costs
- Data in open, portable formats: no new vendor lock-in
- Full readiness for AI agents and advanced analytics workloads — including direct access via Starburst AIDA, which enables business users and AI copilots to query governed data without writing SQL or building new pipelines

Migration throughput has been validated on large-scale SAS estates. Detailed performance benchmarks by dataset size, compression type, and storage tier are available in the companion technical note.


---

## Business Outcomes

| Dimension | Today | After Modernisation |
|---|---|---|
| Data access | Siloed by SAS project | Unified SQL across all sources |
| Business logic | Duplicated in SAS scripts | Defined once, shared by all teams |
| AI/ML readiness | Blocked by SAS extract model | Direct, governed access for AI pipelines and AIDA |
| Consumer migration | High-risk, big-bang | Incremental, zero disruption |
| Cost trajectory | Scales with SAS usage | Decoupled — compute/storage optimised |
| Vendor dependency | SAS proprietary formats | Open Iceberg, portable across any cloud |

---

## Why This Approach Manages Risk

- **No big-bang migration.** Each step delivers independent value. You can pause, accelerate, or expand scope without reversing prior work.
- **SAS remains operational throughout.** The migration is additive — SAS users and programs continue to run unchanged.
- **Governance from day one.** Role-based access, column masking, query auditing, and data lineage are active from Step 1 — before any data moves.
- **Open by design.** Starburst is built on Apache Trino, a leading open-source engine. Data migrated to Iceberg is portable across any cloud or on-premise environment. No new lock-in is introduced.

---

## Compliance Considerations

For organisations in regulated industries, the following points apply:

**Data residency and sovereignty.** Starburst Enterprise Platform is available for fully on-premise deployment. Data never leaves your infrastructure unless explicitly migrated to a cloud storage tier of your choosing. This satisfies GDPR data residency requirements and national data sovereignty mandates (e.g. French *doctrine cloud de confiance*).

**Regulatory lineage.** Query lineage is captured from source SAS file through semantic view to the consuming tool. This supports audit requirements under BCBS 239, Solvency II, and DORA — provided lineage tooling is activated from Step 1.

**SAS as system of record — reconciliation methodology.** In many regulated organisations, SAS is the audited system of record for regulatory calculations. Migrating reporting onto Starburst requires a formal reconciliation phase: Starburst outputs must be validated against SAS reference outputs before any regulatory submission is based on the new platform. This reconciliation — row counts, aggregated totals, categorical breakdowns — is a defined milestone within Step 2 and must be signed off by the relevant data owners and compliance function before consumer migration is declared complete.

**Change management for validated processes.** Any change to a regulatory calculation pipeline requires formal validation in FSI and healthcare. The progressive migration approach is designed to support this: consumers migrate one at a time, with parallel-run periods and documented sign-off at each step.

---

## The Ask

The right starting point is a focused discovery: map your SAS estate, identify the highest-value datasets and the teams that consume them, and scope a Step 1 engagement that delivers immediate value with minimal disruption.

The right starting point is a focused discovery: an initial scoping session of two to three weeks maps your SAS estate, sizes the Step 1 perimeter, identifies compatibility constraints, and produces a firm timeline and resource plan before any commitment is made.

---

*For the technical architecture, connector specifications, and migration SQL patterns, see the companion document: "Migrating from SAS with Starburst — Technical Note".*
