# Domain Knowledge

## Areas of Deep Expertise
- **Solution architecture** — designing and fitting software solutions to customer environments
- **Modern data stack** — building and architecting modern data platforms using Starburst
- **Data mesh architecture** — deep skill in designing data mesh patterns
- **Data products** — helping organizations define and build data products
- **Data virtualization / data federation** — core technical value prop; solving fragmented data across hybrid environments
- **Semantic layer design** — positioning semantic layers as the bridge between federation and data products
- **AI agent enablement** — guiding customers on how data architecture accelerates AI agent adoption
- **Starburst platform** — deep product knowledge and how it fits into customer ecosystems
- **Customer architecture assessment** — reading and understanding complex existing data environments, spotting gaps
- **Executive communication** — presenting to C-level audiences, not just technical teams
- **Presale methodology** — structured approach to discovery, demo, proof, and ROI phases
- **Enterprise data strategy patterns** — hybrid architecture (cloud + on-prem), federation-first approaches, progressive data maturity (federation → semantic layer → data products → AI agents)
- **FSI (Financial Services Industry)** — specialist in banking and financial services; works with large banks (e.g., BNP group entities like Cardif)
- **Government sector** — specialist in government industry verticals
- **Partner/reseller dynamics** — understands indirect sales motions and the constraints of working through partners vs. direct customer access
- **Competitive positioning** — deep knowledge of competitive landscape and how to frame Starburst against each competitor
- **Audience-tailored presentation design** — knows how to reframe the same architecture for C-level (business outcomes, risk, ROI) vs. technical teams (architecture diagrams, feature mapping, implementation path)

## Competitive Intelligence

### Competitor Landscape
- **Tier 1:** Snowflake, Databricks
- **Tier 2:** AWS Athena, AWS EMR Presto/Trino, Denodo, Dremio
- **Other alternatives:** "Build it on Trino OSS yourself," legacy warehouses (Teradata, Oracle, Vertica)

### Core Positioning Themes (Cross-Competitor)
- **Federation over movement:** Query data where it lives (multi-warehouse, multi-lake, multi-cloud) instead of forcing consolidation
- **Open & interchangeable:** Trino-based, open formats (Iceberg, Delta, Hudi, Hive), no proprietary storage layer → avoids lock-in
- **Enterprise-grade governance & AI:** Fine-grained RBAC/ABAC, data products, AIDA/AI capabilities on federated data
- **Performance & economics:** Better price-performance than Athena/Snowflake as dedicated query engine over the lake
- **Deployment choice:** Fully-managed (Galaxy) or self-managed (SEP) on-prem, private cloud, sovereign environments
- **Overall framing:** Starburst is the best choice for enterprise, highly regulated organizations to modernize their data architecture at scale

### Competitive Handling Approach
- Pascal addresses competitive points **when the customer raises them** — doesn't lead with competitive tear-downs
- Positions himself as the domain expert who sets the scene, letting Starburst's fit for regulated enterprise speak for itself

### Talk Tracks by Competitor

**vs. Snowflake (Tier 1)**
- Frame: Snowflake = great centralized cloud warehouse; Starburst = distributed query layer across everything (including Snowflake)
- Key angles: data sovereignty/regulated PII where "load everything here" breaks down; compute-only with 60+ connectors; use Starburst as enterprise query fabric across Snowflake + other sources
- Common outcome: keep Snowflake where it fits, use Starburst as the cross-estate query layer

**vs. Databricks (Tier 1)**
- Frame: Databricks = strong lakehouse/ML platform; Starburst = best SQL query engine and federation layer across all data
- Key angles: Databricks assumes Delta landing; Starburst federates across Delta + non-Delta + warehouses; open Iceberg-based lakehouse keeps compute and catalog decoupled; simpler/cheaper for BI and interactive SQL across heterogeneous estates

**vs. AWS Athena / EMR Trino (Tier 2)**
- Frame: Athena/EMR = good entry points into Trino, not enterprise-grade federation
- Key angles: up to 9x cost savings and >10x better SQL performance vs Athena; richer connectors, advanced caching, governance/audit, managed Trino lifecycle
- Narrative: "Athena showed you the value of SQL over S3; Starburst is the production-grade Trino platform"

**vs. Denodo (Tier 2)**
- Frame: Denodo = legacy data virtualization; Starburst = modern high-performance federation and lakehouse
- Key angles: MPP Trino with vectorized execution vs semantic virtualization; simpler architecture without heavyweight caching/rewrites; for customers on open table formats, Denodo adds a layer while Starburst *is* the engine

**vs. Dremio (Tier 2)**
- Frame: Dremio = another SQL engine for the lake; Starburst = more mature Trino-based engine with stronger federation, governance, EU/global enterprise footprint
- Key angles: more connectors, deeper RBAC/ABAC + data products + AIDA; reference stories of customers replacing Dremio with Starburst; majority of Trino committers work at Starburst

**vs. "Build it on Trino OSS"**
- Frame: Trino OSS = excellent engine; Starburst = enterprise distribution and governance layer
- Key angles: real TCO of 3-5 engineers for 18+ months vs supported platform; homegrown Trino lacks centralized governance, auditing, predictable SLAs; faster data product TTM (months → weeks), fewer FTEs, reduced compliance risk

## Presentation Methodology — Audience-Tailored Delivery

### C-Level Presentations (Business Value, Use Cases, ROI)
- **Objective:** Answer "How does Starburst move the needle on revenue, cost, risk, and speed for my organization?"
- **Content focus:**
  - Business use cases in their language (e.g., "real-time risk, ESG reporting, fraud detection, faster AI projects")
  - Value metrics: time-to-market for data products, reduced ETL/duplication, lower infra cost, better governance/compliance
  - Risk & strategy: reduce lock-in with open formats, enable multi-cloud/hybrid, strengthen compliance (data residency, PII, HDS)
  - 1–2 relevant customer stories with concrete before/after outcomes
  - Technical details appear only as proof points, not as the main storyline
- **Structure:**
  1. Context & problem in their words (1–2 slides)
  2. Target state / vision (what "good" looks like for them)
  3. How Starburst enables that vision — high level
  4. 1–2 flagship use cases with numbers (time, cost, risk)
  5. ROI & options: rough business case + phased rollout (e.g., 90-day PoC → scale-out)
  6. Ask / decision: what you need from them (sponsor PoC, budget envelope, next steering committee)
- **Rules:** Avoid deep config detail, keep diagrams simple, use few high-impact numbers

### Technical Team Presentations (Architecture, Features, Fit)
- **Objective:** Answer "How would we actually implement this, and is it the right technical choice?"
- **Content focus:**
  - Reference architecture diagrams: where Starburst sits vs. their lakes, warehouses, catalogs, BI, AI tools
  - Feature-to-architecture mapping (e.g., Hybrid → Stargate, Lakehouse → Iceberg/Lakekeeper, Governance → RBAC/ABAC + IAM/LDAP/OAuth)
  - Non-functionals: performance, concurrency, security model, lineage/audit, failure modes, upgrade path
  - Implementation path: PoC scope, integration steps, migration/federation strategy, ops model (Galaxy vs SEP)
  - Business benefits present as consequences of good architecture ("this cuts delivery time from months to weeks"), not the headline
- **Structure:**
  1. Their current & target architecture (what they've told us)
  2. Starburst architecture overlaid on that (connectors, catalogs, security, clusters)
  3. Key features mapped to their priorities
  4. Deep-dive topics: performance, security, data governance, ops
  5. Integration plan & PoC design: what we'll connect, success criteria, datasets, timelines
  6. Open Q&A / whiteboarding — let their architects challenge and explore trade-offs

### Example: Same Topic, Two Framings (Hybrid / Stargate)
- **C-level:** "Today you have data split between on-prem and multiple clouds. With Starburst, you get a single analytics layer across all of it, so teams can run one query instead of building and maintaining multiple pipelines. That means faster delivery of new use cases and lower data movement and cloud egress costs, while still respecting data residency rules."
- **Technical:** "We use Stargate to create a logical mesh of Starburst clusters across your on-prem and cloud environments. Each cluster enforces local security and residency; Stargate handles cross-cluster query routing, joins, and predicate pushdown, so a user can join S3 data in region A with on-prem data in region B under a single SQL query, with policies enforced in each domain."

## Customer Journey Framework
Pascal has a clear mental model for customer maturity:
1. **Data is fragmented** → need data virtualization / federation first
2. **Semantic layer** → unified business meaning on top of federated data
3. **Data products** → self-service, governed data assets
4. **AI agents** → acceleration enabled by the foundation layers

For new customers: assess enterprise strategy → identify where they are in this progression → design the path forward.
For existing customers: find new business units and use cases to grow adoption beyond central IT.

## Growth Motion Knowledge
- Aligns with central IT on strategy first
- AE gives BDR mission to chase business units
- Outreach methods: cold-reaching, contacts from central IT, LinkedIn
- Pascal's role starts once BU contacts are warm — the outreach itself is not his job

## Key Terminology (no need to explain)
- Data mesh, data products, modern data stack, data virtualization, data federation, semantic layer, PoC, solution architecture, C-level engagement, Starburst
- Command of the Message, technical win, qualification, BDR
- Hybrid architecture, cloud/on-prem, business unit adoption, central IT vs BU dynamics
- FSI, PS (professional services), BU (business unit), DirectQuery, ODBC, SSO
- Cloudera, Tableau, Power BI Report Server, Power BI Service + Gateway
- Snowflake, Databricks, Athena, EMR, Denodo, Dremio, Trino OSS
- Iceberg, Delta, Hudi, Hive, RBAC, ABAC, AIDA, Galaxy, SEP
- MPP, vectorized execution, TPC-DS, DPUs, AST
- Teradata, Oracle, Vertica
- Stargate, Lakekeeper, IAM, LDAP, OAuth
- ESG reporting, fraud detection, data residency, HDS, PII

## Emerging Knowledge — AI Coding Tools (Personal Research, Not Starburst)
Pascal is actively building expertise in AI-assisted development as preparation for a potential career move. He's already mapped out significant conceptual territory:
- **Vibe coding** — natural language-driven code generation and refactoring
- **Harness coding** — AI coding harness platforms
- **Concepts he's working with:** Auto-Detect mode switching (Plan vs Agent), multi-agent systems, Rule Policies, Token & Model Optimizer, Intelligent Token Curation, AST (Abstract Syntax Tree) snippet routing, model auto-routing (advanced reasoning vs fast/cheap models)
- **Use cases he's identified:** Legacy code rescue (test generation, refactoring), developer velocity (context-switching reduction), token cost management, new hire onboarding acceleration, zero-to-one MVPs, fleet-wide migrations & refactoring, automated QA & security auditing, rapid incident response
- **Target personas he's mapped:** Developers, PMs, Team Leads, CTOs, CFOs
- **ROI frameworks:** Time savings (hours recovered), cost savings (60-80% token burn reduction), onboarding speed
- **Key insight:** Pascal structured this research using the exact same presale methodology he uses at Starburst — discovery → demo → proof → ROI close. This is how he naturally thinks about any technical sales motion.

## Beginner Areas / Currently Learning
- **AI vibe coding** — actively building skills and methodology (personal, not Starburst)
- **Harness coding** — actively building skills and methodology (personal, not Starburst)
- These are "beginner" in terms of hands-on execution, but Pascal is already thinking at a presale/architecture level about how to position them