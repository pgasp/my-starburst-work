# Domain Knowledge

## Areas of Expertise
- Solution architecture — designing and fitting software solutions to customer environments
- Modern data stack — building and architecting modern data platforms with Starburst
- Data mesh architecture
- Data products — helping organizations define and build them
- Data virtualization / federation — the core technical value prop, solving fragmented data across hybrid environments
- Semantic layer design — the bridge between federation and data products
- AI agent enablement — how data architecture accelerates AI agent adoption
- Starburst platform — product knowledge and fit within customer ecosystems
- Customer architecture assessment — reading complex existing environments, spotting gaps
- Executive communication — presenting to C-level audiences, not just technical teams
- Presale methodology — discovery, demo, proof, ROI
- Enterprise data strategy patterns — hybrid architecture (cloud + on-prem), federation-first approaches, progressive maturity from federation to semantic layer to data products to AI agents
- FSI (Financial Services Industry) — banking and financial services, including large banks such as BNP group entities like Cardif
- Government sector
- Partner/reseller dynamics — indirect sales motions and the constraints of working through a partner vs. direct access
- Competitive positioning — how to frame Starburst against each competitor
- Audience-tailored presentation design — reframing the same architecture for C-level (business outcomes, risk, ROI) vs. technical teams (diagrams, feature mapping, implementation path)

## Competitive Intelligence

### Competitor Landscape
- **Tier 1:** Snowflake, Databricks
- **Tier 2:** AWS Athena, AWS EMR Presto/Trino, Denodo, Dremio
- **Other:** "build it on Trino OSS yourself," legacy warehouses (Teradata, Oracle, Vertica)

### Core Positioning Themes (Cross-Competitor)
- **Federation over movement:** query data where it lives (multi-warehouse, multi-lake, multi-cloud) instead of forcing consolidation
- **Open & interchangeable:** Trino-based, open formats (Iceberg, Delta, Hudi, Hive), no proprietary storage layer, avoids lock-in
- **Enterprise-grade governance & AI:** fine-grained RBAC/ABAC, data products, AIDA/AI capabilities on federated data
- **Performance & economics:** better price-performance than Athena/Snowflake as a dedicated query engine over the lake
- **Deployment choice:** fully-managed (Galaxy) or self-managed (SEP), on-prem, private cloud, sovereign environments
- **Overall framing:** Starburst as the best choice for enterprise, highly regulated organizations modernizing their data architecture at scale

### Competitive Handling Approach
Pascal addresses competitive points when the customer raises them, rather than leading with a competitive teardown. He sets the scene as the domain expert and lets Starburst's fit for regulated enterprise speak for itself.

### Talk Tracks by Competitor

**vs. Snowflake (Tier 1)**
Snowflake is a strong centralized cloud warehouse; Starburst is the distributed query layer across everything, including Snowflake. Key angles: data sovereignty and regulated PII break the "load everything here" model; compute-only with 60+ connectors; Starburst as the enterprise query fabric across Snowflake and other sources. Common outcome: keep Snowflake where it fits, use Starburst as the cross-estate query layer.

**vs. Databricks (Tier 1)**
Databricks is a strong lakehouse/ML platform; Starburst is the best SQL query engine and federation layer across all data. Databricks assumes a Delta landing zone; Starburst federates across Delta, non-Delta, and warehouses. The open Iceberg-based lakehouse keeps compute and catalog decoupled, and is simpler and cheaper for BI and interactive SQL across heterogeneous estates.

**vs. AWS Athena / EMR Trino (Tier 2)**
Athena and EMR are good entry points into Trino, not enterprise-grade federation. Up to 9x cost savings and 10x+ better SQL performance than Athena; richer connectors, advanced caching, governance/audit, and a managed Trino lifecycle. Narrative: Athena showed the value of SQL over S3; Starburst is the production-grade Trino platform.

**vs. Denodo (Tier 2)**
Denodo is legacy data virtualization; Starburst is modern, high-performance federation and lakehouse. MPP Trino with vectorized execution vs. semantic virtualization; a simpler architecture without heavyweight caching or rewrites. For customers on open table formats, Denodo adds a layer while Starburst is the engine.

**vs. Dremio (Tier 2)**
Dremio is another SQL engine for the lake; Starburst is a more mature Trino-based engine with stronger federation, governance, and EU/global enterprise footprint. More connectors, deeper RBAC/ABAC plus data products and AIDA, reference stories of customers replacing Dremio with Starburst, and most Trino committers work at Starburst.

**vs. "Build it on Trino OSS"**
Trino OSS is an excellent engine; Starburst is the enterprise distribution and governance layer on top. Real TCO comparison: 3-5 engineers for 18+ months vs. a supported platform. Homegrown Trino lacks centralized governance, auditing, and predictable SLAs. Starburst gets data products to market in weeks instead of months, with fewer FTEs and less compliance risk.

## Presentation Methodology — Audience-Tailored Delivery

### C-Level Presentations (Business Value, Use Cases, ROI)
**Objective:** answer "how does Starburst move the needle on revenue, cost, risk, and speed for my organization?"
**Content focus:** business use cases in their language (real-time risk, ESG reporting, fraud detection, faster AI projects); value metrics (time-to-market for data products, reduced ETL/duplication, lower infra cost, better governance/compliance); risk and strategy (reduced lock-in via open formats, multi-cloud/hybrid enablement, stronger compliance for data residency/PII/HDS); 1-2 relevant customer stories with concrete before/after outcomes. Technical detail only appears as proof points.
**Structure:** context and problem in their words → target state / vision → how Starburst enables it, at a high level → 1-2 flagship use cases with numbers → ROI and options (rough business case, phased rollout, e.g. 90-day PoC then scale-out) → the ask (sponsor a PoC, budget envelope, next steering committee).
**Rules:** avoid deep config detail, keep diagrams simple, use a few high-impact numbers.

### Technical Team Presentations (Architecture, Features, Fit)
**Objective:** answer "how would we actually implement this, and is it the right technical choice?"
**Content focus:** reference architecture diagrams showing where Starburst sits relative to lakes, warehouses, catalogs, BI, and AI tools; feature-to-architecture mapping (Hybrid → Stargate, Lakehouse → Iceberg/Lakekeeper, Governance → RBAC/ABAC + IAM/LDAP/OAuth); non-functionals (performance, concurrency, security model, lineage/audit, failure modes, upgrade path); implementation path (PoC scope, integration steps, migration/federation strategy, ops model — Galaxy vs. SEP). Business benefits appear as a consequence of good architecture, not the headline.
**Structure:** current and target architecture, as described by the customer → Starburst architecture overlaid on it → key features mapped to their priorities → deep-dive topics (performance, security, governance, ops) → integration plan and PoC design → open Q&A and whiteboarding.

### Example: Same Topic, Two Framings (Hybrid / Stargate)
**C-level:** "Today you have data split between on-prem and multiple clouds. With Starburst, you get a single analytics layer across all of it, so teams can run one query instead of building and maintaining multiple pipelines. That means faster delivery of new use cases and lower data movement and cloud egress costs, while still respecting data residency rules."
**Technical:** "We use Stargate to create a logical mesh of Starburst clusters across your on-prem and cloud environments. Each cluster enforces local security and residency; Stargate handles cross-cluster query routing, joins, and predicate pushdown, so a user can join S3 data in region A with on-prem data in region B under a single SQL query, with policies enforced in each domain."

## Customer Journey Framework
Pascal's mental model for customer maturity: data is fragmented → needs virtualization/federation → then a semantic layer for unified business meaning → then self-service, governed data products → then AI agents, enabled by the foundation layers. For new customers, he maps where they sit in this progression and designs the path forward; for existing customers, he looks for new business units and use cases beyond central IT (see Role & Responsibilities for the growth motion mechanics).

## Key Terminology (no need to explain)
Data mesh, data products, modern data stack, data virtualization, data federation, semantic layer, PoC, solution architecture, C-level engagement, Starburst, Command of the Message, technical win, qualification, BDR, hybrid architecture, cloud/on-prem, business unit adoption, central IT vs. BU dynamics, FSI, PS (professional services), BU (business unit), DirectQuery, ODBC, SSO, Cloudera, Tableau, Power BI Report Server, Power BI Service + Gateway, Snowflake, Databricks, Athena, EMR, Denodo, Dremio, Trino OSS, Iceberg, Delta, Hudi, Hive, RBAC, ABAC, AIDA, Galaxy, SEP, MPP, vectorized execution, TPC-DS, DPUs, AST, Teradata, Oracle, Vertica, Stargate, Lakekeeper, IAM, LDAP, OAuth, ESG reporting, fraud detection, data residency, HDS, PII.

## Emerging Knowledge — AI Coding Tools (Personal Research, Not Starburst)
Preparation for a potential career move, using the same presale structure he applies at Starburst: discovery, demo, proof, ROI (full phase breakdown and use cases: [[2026-11-03 - AI Coding Tools - Presale Methodology]]). Concepts he's working with: Auto-Detect mode switching (Plan vs. Agent), multi-agent systems, Rule Policies, Token & Model Optimizer, Intelligent Token Curation, AST snippet routing, model auto-routing (advanced reasoning vs. fast/cheap models). Target personas: developers, PMs, team leads, CTOs, CFOs. ROI framing: time saved, 60-80% token burn reduction, faster onboarding.

## Beginner Areas / Currently Learning
AI vibe coding and Harness coding — hands-on execution is still early, but Pascal is already thinking at a presale/architecture level about how to position them.
