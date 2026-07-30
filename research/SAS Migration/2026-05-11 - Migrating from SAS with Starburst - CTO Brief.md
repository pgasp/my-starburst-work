# Migrating from SAS with Starburst
## A Strategic Brief for CTOs

**Author:** Pascal Gasp, Sr. Solutions Architect, Starburst  
**Audience:** CTO, Head of Data Engineering, Enterprise Architects  
**Purpose:** Strategic framing for SAS modernization using Starburst as the migration backbone

---

## The Problem: SAS Is Holding Your Data Strategy Back

SAS has been the backbone of enterprise analytics for decades — particularly in financial services, insurance, healthcare, and public sector. But its architecture was designed for a different era.

Today, SAS creates three structural constraints that compound as your data ambitions grow:

**Tight coupling of compute and storage.** SAS programs are written against SAS datasets (.sas7bdat). Moving, scaling, or sharing data requires rewriting jobs and pipelines. There is no clean separation between where data lives and how it is processed.

**Business logic locked in proprietary code.** Joins, filters, calculations, and business rules are hard-coded inside SAS scripts — duplicated across teams, invisible to governance tools, and inaccessible to modern BI, Python, or AI workloads.

**Escalating cost and lock-in.** SAS licensing is one of the largest line items in an enterprise data budget. As data volumes grow and use cases multiply, the cost scales with the platform — not with actual business value delivered.

The result: data engineers spend more time maintaining SAS infrastructure than building new capabilities. Analytical teams wait for extracts. AI and BI projects stall because the data they need is locked inside SAS jobs that no one wants to touch.

---

## The Vision: Decouple, Federate, Modernize

The objective is to **progressively reduce your SAS footprint** — migrating the workloads where open formats and a decoupled compute model deliver better economics, and modernising the stack so new use cases no longer depend on SAS at all. SAS continues to run what it runs today. The scope of what it needs to run shrinks over time.

Starburst enables this by acting as the SQL federation and governance layer across your entire data estate — SAS files, data warehouses (Teradata, Oracle), data lakes, and cloud object storage — under a single access and governance plane. Each workload migrated to the semantic layer directly reduces SAS licensing scope. Teams are never blocked. Risk is managed at every step.

---

## The Migration Trajectory: Three Steps

### Step 1 — Decouple Compute and Storage

**What happens:** Starburst is introduced between SAS programs and their data sources. SAS programs access data by connecting to Starburst via the Starburst ODBC driver — a LIBNAME reconfiguration — and Starburst reads `.sas7bdat` files directly through the SAS connector. SAS program logic continues to run unchanged; only the data access endpoint is redirected. No data movement. No pipeline rewrites.

**What this unlocks:** All data access — SAS files, data warehouses (Teradata, Oracle), data lakes — is now brokered through Starburst. SAS programs and modern consumers (BI, Python, AI) query the same data under the same security and governance model.

**Value delivered immediately:**
- Single SQL entry point across all data sources — for SAS programs and new consumers alike
- Centralised access control and unified audit trail across all queries routed through Starburst
- No changes to SAS program logic — only the LIBNAME endpoint is redirected

> **Note on format catalogs:** SAS datasets store categorical variables as internal numeric codes. SAS normally decodes them via format libraries (`.sas7bcat`) at query time — Starburst returns raw codes. For pure data access or migration workloads, raw codes are sufficient. For any dataset that feeds production reporting or regulatory submissions, a format catalog alignment (mapping coded variables to their business labels) must be completed before that data is used in production. See the companion technical note.

---

### Step 2 — Build a Shared Semantic Layer

**What happens:** Business logic is extracted from SAS scripts and re-implemented as certified SQL views and Starburst Data Products — optionally versioned with dbt. Core business concepts — Revenue, Customer, Product Margin — are defined once, in one place, and made available to every tool and team.

Data consumers begin migrating incrementally from legacy SAS programs to modern interfaces: Power BI, Tableau, Jupyter, Python, Dataiku. SAS remains available in parallel, ensuring continuity for critical workloads while migration proceeds at the team's own pace.

**What this unlocks:** The semantic layer becomes the shared foundation of your analytics organization. Every tool — SAS, BI, notebooks, AI pipelines — queries the same definitions and gets the same answers.

**Value delivered:**
- Elimination of duplicated business logic across SAS jobs
- Consistent results across SAS, BI platforms, and AI workloads
- Incremental consumer migration with zero disruption to existing reports
- Foundation for self-service analytics at scale

---

### Step 3 — Migrate the Data Stack Without Impacting Consumers

**What happens:** The underlying data stack migrates from SAS files and legacy warehouses to open table formats (Apache Iceberg on cloud object storage — e.g., IBM Cloud Object Storage, AWS S3, Azure ADLS). Consumers continue to query the semantic layer without any change to their queries, dashboards, or workflows.

SAS files and legacy systems remain available during the transition, providing a validated parallel-run period before decommissioning.

**What this unlocks:** Full independence from SAS compute and storage. Data is now in open, performant, cloud-native formats that support any engine, any tool, any team — including AI and ML workloads.

**Value delivered:**
- Material reduction in SAS licensing and infrastructure costs
- Data in open formats (Iceberg): better performance, governance, and interoperability
- AI and ML teams gain direct access to production data without intermediary extracts
- Foundation for Data Products and agentic AI workflows

---

## Why This Approach Works

**No big-bang migration.** Each step delivers value independently. Organizations can pause, accelerate, or expand the scope at any point without reversing prior work.

**SAS as a first-class citizen throughout.** SAS tools and users are not disrupted. The migration is additive, not destructive.

**Open by design.** Starburst is built on Apache Trino, the leading open-source SQL engine. Data migrated to Iceberg is portable across any cloud or on-premise environment — no new lock-in.

**Governance from day one.** RBAC, ABAC, column masking, query auditing, and lineage are active from Step 1 — before any data moves. This provides the governance foundation required to begin addressing regulatory obligations under frameworks such as BCBS 239, Solvency II, and DORA.

**AI-ready foundation.** Once the semantic layer and Iceberg lakehouse are in place, AI agents and LLMs can access governed, certified data through Starburst's AIDA — without requiring new pipelines or data copies.

---

## Business Outcomes

| Dimension | Before | After |
|---|---|---|
| Data access | Siloed by SAS project | Unified SQL layer across all sources |
| Business logic | Duplicated in SAS scripts | Defined once in the semantic layer |
| Consumer migration | Big-bang, high risk | Incremental, zero disruption |
| Data formats | Proprietary .sas7bdat | Open Iceberg, portable and performant |
| AI readiness | Blocked by SAS extract model | Direct governed access for AI agents |
| Cost | SAS compute scales with volume | Compute/storage decoupled and optimized |

---

## Who Is This For

This migration trajectory is applicable to any organization where SAS is the primary analytics platform and where the following conditions apply:

- Growing data volumes that SAS infrastructure cannot cost-effectively absorb
- Multiple teams duplicating SAS logic without a shared semantic foundation
- AI or advanced analytics ambitions blocked by SAS data access patterns
- Regulatory or compliance requirements that demand centralized governance and auditability
- A desire to reduce vendor lock-in and move toward open data standards

Industries where we see this pattern most acutely: **financial services, insurance, healthcare, and public sector**.

---

## The Ask

The right starting point is a focused discovery: map your SAS estate, identify the highest-value datasets and the teams that consume them, and define a Step 1 scope that delivers immediate value with minimal disruption.

The right starting point is a focused discovery: an initial scoping session of two to three weeks maps your SAS estate, sizes the Step 1 perimeter, and produces a firm timeline and resource plan before any commitment is made.

---

*For a technical deep-dive on connector architecture, .sas7bdat parsing, and Iceberg migration tooling, see the companion technical note.*
