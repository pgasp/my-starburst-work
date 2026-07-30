# Draft Email — Vincent → Vassilis (Uniko)

*Ready to send / adapt before or after the May 6 call*

---

**To:** Vassilis  
**From:** Vincent Beaudet  
**Cc:** Pascal Gasp  
**Subject:** Starburst Galaxy — Response to your platform requirements

---

Hi Vassilis,

Thank you for sharing your requirements document — it gives us a very clear picture of what you're building and what you need from a platform partner.

Pascal and I have gone through it in detail. Rather than a formal proposal at this stage, I wanted to share an honest, structured response so you can assess our fit quickly before we speak.

---

**Where Starburst Galaxy is a strong fit**

The core of your architecture — Azure SQL Server, PostgreSQL, Power BI, multi-cloud migration to AWS — maps directly to what Galaxy does best.

- **Multi-cloud (Azure → AWS):** Galaxy is purpose-built for exactly this transition. Your data stays in place on Azure today and extends to AWS without re-architecting anything. This is a genuine differentiator versus warehouse-first platforms that would require you to centralise your data on their infrastructure.
- **Open standards, zero lock-in:** Galaxy runs on Apache Iceberg, supports Parquet and Avro natively, and integrates with any open catalog (including Apache Polaris). You can export your data to Azure ADLS or AWS S3 in open formats at any time. For a company mid-migration, this matters.
- **Power BI:** Native JDBC/ODBC connectivity with DirectQuery support. Sub-second latency on your data volumes is straightforward.
- **Governance and GDPR:** Fine-grained role-based access control at the table and column level, row filtering, and data masking — all native. On GDPR specifically: your data is processed entirely within EU infrastructure. I want to address the control plane question proactively (see below).
- **AI / conversational querying:** Our AIDA interface allows non-technical users to query data in natural language — directly addressing your §4.4 requirement without additional tooling.
- **Azure SQL Server and PostgreSQL:** Native connectors, production-tested, no data movement required.

---

**Where we are a partial fit — and what we recommend**

I'd rather tell you this upfront than have you discover it later.

- **ETL and pipeline orchestration (§4.2):** Galaxy is a query and analytics engine — it does not include a native pipeline scheduler or ingestion tool. For your SaaS sources (Jira, Confluence, Google Analytics, Meta Ads, etc.), you would need an ingestion layer. We recommend **Airbyte** (open-source, 300+ connectors including all of yours) landing data into Iceberg on Azure ADLS, with **dbt** for transformation logic. This is the standard modern data stack — Galaxy sits at the consumption layer. We can walk you through the reference architecture on the call.
- **Vector database (§4.1):** Galaxy does not provide native vector storage. For your RAG and semantic search use cases, we recommend pairing Galaxy with **pgvector** (already on your PostgreSQL) or Azure AI Search. Galaxy can federate queries across both.
- **API gateway (§4.7):** Galaxy exposes a REST API with OAuth, but does not include a purpose-built gateway with versioning and rate limits. Pairing with **Azure API Management** covers this cleanly.
- **Document processing (§4.5):** Not a Galaxy capability. **Azure AI Document Intelligence** for OCR and extraction, with processed output landing into the lakehouse for analytics. Galaxy is the downstream query layer.

---

**On GDPR and the control plane**

Galaxy uses a two-plane architecture:

- **Data plane — EU only.** All query execution and data processing runs in EU-based Azure infrastructure. Your data never leaves the EU.
- **Control plane — US-hosted, metadata only.** Cluster management and platform operations run in the US. This plane never processes or stores your business data.

The transfer of operational metadata is covered by Standard Contractual Clauses (SCCs) under GDPR Article 46, documented in Starburst's Data Processing Agreement. We can share the DPA ahead of your legal review. This is the same architecture used by Snowflake, Databricks, and Confluent — the difference is that we tell you upfront and the boundary is contractually defined.

---

**In summary**

Galaxy covers your query, governance, AI, and multi-cloud requirements natively. The gaps — ETL orchestration, SaaS connectors, vector DB, document processing — are addressable with a standard open-source partner stack that we can architect together.

Happy to go through this in detail on our call tomorrow. If there are specific sections of the requirements document you'd like us to focus on, let us know in advance.

Best regards,  
Vincent Beaudet  
Mid-Market Account Executive, Starburst Data  
+33 6 30 27 41 71

---
*Internal note: Pascal to join the call — draft reviewed and validated by Pascal Gasp (SE, South EMEA)*
