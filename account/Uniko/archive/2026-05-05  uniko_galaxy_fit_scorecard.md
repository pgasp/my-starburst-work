

# Starburst Galaxy — Fit Scorecard for Uniko RFP

**Prospect:** Uniko (digital real estate platform, Greece)
**Evaluated product:** Starburst Galaxy (managed)
**Document:**  [[Uniko Cloud Data Platform - Requirements & Statement of Work.pdf]]

---

## Summary

| Verdict                 | Count |
| ----------------------- | ----- |
| Strong fit              | 5     |
| Partial / with partners | 5     |
| Gap                     | 3     |

---

## Section 4 — Functional Requirements

### §4.1 Data platform capabilities
**Score: 6/10 — Partial**

SQL, JDBC/ODBC, structured + semi-structured (JSON, Parquet, Avro): native and strong.

**Gaps to address:**
- No native multidimensional modelling layer — position Galaxy as the query engine over an open lakehouse, let BI tools (Power BI) handle aggregation
- No native vector DB — propose pgvector or Weaviate via federation connector, frame as architecture flexibility rather than a gap

---

### §4.2 ETL and pipelines
**Score: 3/10 — Gap**

Galaxy has no native ETL orchestration, scheduling, or streaming ingestion.

**Proposed partner stack:**
- Airbyte or Fivetran for ingestion
- dbt for transformation logic
- Airflow or dbt Cloud for scheduling and failure reruns

Position Galaxy as the consumption and query layer, not the pipeline layer. Frame as best-of-breed composability vs. monolithic lock-in. Acknowledge the gap explicitly — Uniko will penalise vendors who don't.

---

### §4.3 Data source integration
**Score: 5/10 — Partial**

**Native connectors (strong):** Azure SQL Server, PostgreSQL — production-tested.

**Gaps (require ELT layer):**
- Azure Event Hubs (streaming)
- Microsoft Dynamics 365
- Jira, Confluence, Trello
- Google Analytics 4, Google Search Console
- Google Ads, Meta Ads, TikTok Ads
- Microsoft Clarity

Propose Airbyte (open-source, 300+ connectors) as the ingestion layer, landing data into Iceberg on Azure ADLS. Respond per-source as required by §4.3 — Uniko explicitly asks for this.

---

### §4.4 AI capabilities
**Score: 6/10 — Partial**

**Strong:**
- AIDA: natural language querying on federated data — genuine differentiator vs. warehouse-first platforms
- Programmatic AI agent access via SQL + REST API

**Gaps:**
- No native ML training workloads — Galaxy is a query engine, not an ML platform
- No semantic caching natively

Propose Azure ML or a dedicated ML platform alongside Galaxy for model training. Position AIDA as the analytics AI layer; keep ML workloads separate and outside Galaxy's scope.

---

### §4.5 Document management
**Score: 1/10 — Gap**

Hard gap — not a Galaxy use case. No native OCR, document ingestion, or AI document processing.

Propose Azure AI Document Intelligence for extraction and OCR, with processed metadata landing into the Iceberg lakehouse for downstream analytics. Frame Galaxy as the analytics layer downstream of document processing. Do not oversell — Uniko will see through it.

---

### §4.6 Reporting and BI
**Score: 8/10 — Strong**

Power BI via JDBC/ODBC: native, well-tested, sub-second latency with Warp Speed caching. Any standard BI tool works against Galaxy's SQL layer. Self-service for non-technical users via AIDA.

**Key positioning angle:** Galaxy as the federated semantic layer underneath Power BI — reports work across Azure and AWS sources without data movement or duplication. This is a genuine architectural win vs. warehouse-first approaches. Lead with this in the proposal.

---

### §4.7 API layer
**Score: 6/10 — Partial**

Galaxy exposes a managed REST API and JDBC/ODBC with OAuth support. Sub-second BI latency achievable with Warp Speed caching.

**Gap:** No purpose-built API gateway with explicit versioning policy, rate limits, or usage quotas as described in §4.7.

Propose pairing Galaxy with Azure API Management as the gateway layer. An honest, scoped answer here scores better than overclaiming.

---

## Section 5 — Non-Functional Requirements

### §5.1 Infrastructure, environments, EU data residency
**Score: 9/10 — Strong**

Galaxy natively supports multiple isolated virtual clusters mapped to dev / staging / production environments. EU region deployment is managed by Starburst — no customer-side residency configuration required. Multi-cloud (Azure today, AWS on roadmap) is a first-class Galaxy use case via Stargate. Data is never moved — queried in place, residency enforced at the cluster level.

This directly addresses Uniko's Azure → AWS transition trajectory. Strong differentiator vs. warehouse-first platforms that require data centralisation.

---

### §5.2 Monitoring, alerting, logging
**Score: 8/10 — Strong**

Starburst Insights included with Galaxy: query-level monitoring, cluster health dashboards, usage analytics, configurable alerting — all managed by Starburst, not the customer.

**Partial gap:** Pipeline job monitoring depends on the ETL stack (Airbyte and Airflow carry their own observability). Frame as complementary layers: each tool monitored in its own plane, Galaxy covering the query and data access layer.

---

### §5.3 Development toolset
**Score: 6/10 — Partial**

Galaxy includes a built-in SQL editor and data catalog / discovery UI. Agentic workflow delivery via AIDA and REST API.

**Gaps:**
- Data modelling: propose dbt (code-based) or Lightdash (visual)
- No native no-code/low-code pipeline builder — propose Airbyte's UI for non-engineering ingestion setup

Be clear in the proposal about what is Galaxy-native vs. what is the broader recommended stack.

---

### §5.4 Testing and data quality
**Score: 3/10 — Gap**

No native data quality framework or ETL testing in Galaxy. Time travel available via Apache Iceberg (not Galaxy-native).

**Proposed partner stack:**
- dbt tests for transformation assertions
- Great Expectations or Monte Carlo for data quality monitoring
- Iceberg time travel for point-in-time and historical testing

Acknowledge this gap directly. It is table-stakes for a DWH evaluation and Uniko will penalise vague or evasive answers.

---

### §5.6 Open standards and interoperability
**Score: 10/10 — Strong**

Galaxy's clearest win across the entire RFP.

- Apache Iceberg, Delta Lake, Apache Hudi, Hive: all supported
- Lakekeeper (Polaris-compatible open catalog): native
- Apache Parquet and Avro file formats
- No proprietary storage layer
- Data exportable to AWS S3 or Azure ADLS in open formats at any time

For a company actively transitioning to multi-cloud, this is the strongest lock-in avoidance story in the market. Make this the opening argument in the architecture section of the proposal.

---

### §5.7 / §5.8 Governance and GDPR
**Score: 9/10 — Strong**

- Fine-grained RBAC/ABAC: native
- Row-level security: native
- Column-level masking: native
- GDPR data residency: enforced via EU-region cluster deployment, managed by Starburst
- Right to erasure: Galaxy does not store data — erasure at source propagates automatically, which is architecturally cleaner than warehouse-based solutions
- Anonymisation and pseudonymisation: achievable via masking policies and views

Lead with the federation advantage on right to erasure — this is a differentiated answer that warehouse-first competitors cannot match cleanly.

---

## Evaluation Criteria Mapping (§8)

| Criterion | Galaxy position |
|---|---|
| 1. Requirements coverage | Partial — strong on query, governance, open standards; gaps on ETL, testing, doc processing |
| 2. Platform architecture | Strong — multi-cloud, EU residency, open lakehouse, Stargate federation |
| 3. Pricing | TBD — Galaxy is consumption-based; total cost includes partner stack |
| 4. Learning curve | Strong improvement vs. SEP — no K8s, no cluster tuning, managed infrastructure |
| 5. Support model | Strong — Starburst-managed SLAs, 24/7 platform support |

---

## Recommended Partner Stack

| Layer | Proposed tool | Purpose |
|---|---|---|
| Ingestion | Airbyte (OSS) or Fivetran | SaaS + streaming sources → Iceberg on ADLS |
| Transformation | dbt Core or dbt Cloud | SQL-based transformation, testing, documentation |
| Orchestration | Airflow or dbt Cloud | Scheduling, failure reruns, pipeline monitoring |
| Data quality | Great Expectations / Monte Carlo | DQ assertions, anomaly detection |
| Document AI | Azure AI Document Intelligence | OCR, contract extraction |
| ML workloads | Azure ML | Model training alongside BI workloads |
| API gateway | Azure API Management | Versioning, rate limits, usage quotas |
| BI | Power BI (existing) | Native JDBC/ODBC connection to Galaxy |

---

*Prepared for internal SA use — Pascal Gasp, Starburst Data, South EMEA*
