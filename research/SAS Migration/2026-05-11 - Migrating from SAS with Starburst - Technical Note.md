# Migrating from SAS with Starburst — Technical Note
## SAS Connector Architecture, Integration Patterns & Migration Playbook

**Author:** Pascal Gasp, Sr. Solutions Architect, Starburst  
**Connector:** Yohann Gentilhomme, Independent Data Architect  
**Audience:** Data Engineers, Platform Architects, Data Platform Teams  
**Companion to:** *Migrating from SAS with Starburst — CTO Brief*

---

## 1. Technical Problem Statement

SAS stores data in a proprietary binary format (`.sas7bdat`). While SAS can query Starburst via JDBC/ODBC to access external sources, the inverse is not natively possible: once data is stored in `.sas7bdat` files, Starburst cannot access it.

This creates a critical asymmetry:

```
SAS ──ODBC──► Starburst ──► All external sources  ✅
Starburst ──X──► SAS Files (.sas7bdat)            ❌ (before connector)
```

The consequence: years of historical SAS datasets — often representing the most critical business data in regulated enterprises — are invisible to modern analytics engines, BI platforms, and AI/ML pipelines. Any team that wants to use this data must go through SAS, request an extract, or maintain duplicate pipelines.

---

## 2. The Starburst SAS Connector

### 2.1 Architecture Overview

The connector is a **read-only Java plugin** for Starburst Enterprise Platform (SEP), built on the Trino plugin toolkit. It does not require a running SAS installation — it reads `.sas7bdat` files directly from the filesystem.

```
┌─────────────────────────────────────────┐
│             Starburst (Trino)           │
│                                         │
│  ┌─────────────┐   ┌─────────────────┐  │
│  │ SAS Catalog │   │  Other Catalogs │  │
│  │  (this      │   │  (Iceberg,      │  │
│  │  connector) │   │   Teradata,     │  │
│  └──────┬──────┘   │   Oracle…)      │  │
│         │          └─────────────────┘  │
└─────────┼───────────────────────────────┘
          │ mount point
          ▼
┌─────────────────────┐
│   SAS File System   │
│  /data/sas/         │
│    ├── finance/     │
│    │   ├── gl.sas7bdat
│    │   └── ar.sas7bdat
│    └── risk/        │
│        └── basel.sas7bdat
└─────────────────────┘
```

**Key design principle:** The connector accesses the SAS filesystem via a mount point — either the live SAS production filesystem or a replica. No SAS engine, no SAS license required on the Starburst side.

### 2.2 Core Capabilities

| Capability | Detail |
|---|---|
| **Access mode** | Read-only (no write, no INSERT, no UPDATE) |
| **File format** | `.sas7bdat` (SAS dataset format) |
| **Schema exposure** | Automatic (based on directory tree) or via mapping file |
| **Parallelism** | Configurable — files are paginated and split for parallel processing |
| **Security** | Full Starburst RBAC/ABAC, query auditing, column masking |
| **SAS dependency** | None — no SAS engine or license required |
| **Data returned** | Raw/primary data only — SAS format/label transcodification not applied |

### 2.3 Schema Mapping

**Mode 1 — Automatic (directory-based):**
The connector scans the mounted directory tree and maps `.sas7bdat` files to Trino schemas and tables automatically.

```
/data/sas/finance/gl.sas7bdat     → catalog.finance.gl
/data/sas/finance/ar.sas7bdat     → catalog.finance.ar
/data/sas/risk/basel.sas7bdat     → catalog.risk.basel
```

**Mode 2 — Mapping file:**
For complex or technical directory structures that are not business-readable, a mapping configuration file defines the schema/table representation explicitly. This is the recommended approach for large legacy SAS estates where directory names are internal codes.

### 2.4 Parallelization

SAS files are single-threaded by design (1 file = 1 table in SAS). The connector breaks this constraint by paginating files and processing splits in parallel across Trino workers.

**Configuration levels:**
- **Catalog-level default:** Set default parallelism in the connector configuration
- **Query-level override:** Append `$N` to the table name to force N-way parallelism on a specific query

```sql
-- Default parallelism from catalog config
SELECT * FROM sas.finance.gl WHERE year = 2023;

-- Force 8-way parallelism for a large file
SELECT * FROM sas.finance."gl.sas7bdat$8" WHERE year = 2023;
```

### 2.5 Limitation: SAS Transcodification

`.sas7bdat` files store raw numeric codes for categorical variables. SAS applies format libraries (`.sas7bcat`) to display human-readable labels at query time. The connector returns raw values — not the decoded labels.

**Impact and mitigation:**

For pure data access or migration workloads, raw codes are the correct source of truth — no mapping needed at this stage. The issue arises when SAS-sourced data feeds production reporting or regulatory submissions: an unresolved categorical code in a risk or compliance report is a silent error with direct audit implications.

For datasets used in production reporting, the following steps are required before production use:

- Inventory `.sas7bcat` format libraries covering the target datasets
- Build a label mapping table (sourced from `.sas7bcat` exports or provided by the SAS team) and deploy it in Starburst or Iceberg
- Expose decoded values through semantic layer views — consumers query the decoded view, not the raw connector table
- For Step 3 (Iceberg migration): apply label resolution during the CTAS — do not carry raw codes into Iceberg as the canonical analytical representation

No production reporting or regulatory submission should be based on raw SAS-sourced Starburst data before this mapping is complete and validated by data owners.

---

## 3. Migration Playbook: Three Steps

### Step 1 — Decouple Compute and Storage

**Objective:** Introduce Starburst as the SQL intermediary between SAS programs and their data sources. SAS program logic is unchanged — LIBNAME statements are reconfigured to point to the Starburst ODBC data source. No data movement.

**Actions:**
1. Complete IT security review and network access provisioning — prerequisite for deployment
2. Deploy Starburst SEP on-premise (or approved cloud environment)
3. Mount the SAS filesystem (or a replica) to Starburst worker nodes (NFS, CIFS, or equivalent)
4. Run a compatibility scan on target `.sas7bdat` files — identify encrypted or non-standard compressed datasets that require pre-conversion
5. Configure the SAS connector catalog — define schema mapping mode and default parallelism
6. Configure existing warehouse connectors (Teradata, Oracle, etc.)
7. Reconfigure SAS LIBNAME statements to point to the Starburst ODBC data source — SAS program logic unchanged, only the LIBNAME endpoint is redirected
8. Validate read access: run exploratory queries on SAS tables through Starburst
9. Produce the format catalog alignment: inventory all `.sas7bcat` format libraries and build the label mapping table for all datasets used in production or regulatory reporting

**Validation queries:**
```sql
-- Verify connector sees SAS files
SHOW SCHEMAS FROM sas_catalog;
SHOW TABLES FROM sas_catalog.finance;

-- Sample data from a SAS file
SELECT * FROM sas_catalog.finance.general_ledger LIMIT 100;

-- Cross-source join: SAS file + Teradata
SELECT g.account_id, g.amount, t.customer_name
FROM sas_catalog.finance.general_ledger g
JOIN teradata.crm.customers t ON g.customer_id = t.id
WHERE g.year = 2023;
```

**Definition of Done:**
- All target SAS catalogs accessible via Starburst SQL
- SAS LIBNAME statements reconfigured — SAS programs routing data access through Starburst
- Cross-source joins validated between SAS files and at least one external system
- RBAC policies in place: role-based access mirroring existing SAS access profiles
- Query audit log active
- Format catalog alignment complete: label mapping table deployed and validated for all production and regulatory datasets

---

### Step 2 — Build the Shared Semantic Layer

**Objective:** Externalize SAS business logic into Starburst semantic views. Define canonical business concepts once. Migrate data consumers incrementally.

**Actions:**
1. Inventory recurring SAS transformations — identify the top 10-20 most-consumed SAS datasets and the business rules they embed
2. Re-implement as Starburst views or Data Products — SQL-based, versioned, documented
3. Define core business concepts (Revenue, Customer, Product Margin, etc.) as named views
4. Publish as Data Products with descriptions, column-level documentation, and AIDA sample questions
5. Migrate consumers incrementally: Power BI → Starburst JDBC, Jupyter/Python → Starburst REST, Dataiku → Starburst connector

**Example: Externalizing a SAS transformation**
```sql
-- SAS logic (before): PROC SQL inside a SAS script
-- SELECT customer_id, SUM(amount) AS net_revenue
-- FROM work.transactions
-- WHERE status = 1 AND year = 2023

-- Starburst semantic view (after)
CREATE OR REPLACE VIEW semantic.finance.net_revenue AS
SELECT
    customer_id,
    SUM(amount) AS net_revenue,
    YEAR(transaction_date) AS year
FROM sas_catalog.finance.transactions
WHERE status = 1
GROUP BY customer_id, YEAR(transaction_date);
```

**Consumer migration approach (incremental, zero disruption):**

| Consumer | Before | After |
|---|---|---|
| SAS programs | Read local .sas7bdat directly | Query Starburst via ODBC (unchanged SQL) |
| Power BI reports | SAS extract → CSV → Power BI | Power BI → Starburst JDBC (live query) |
| Python / Jupyter | SAS extract → pandas | trino-python-client → semantic view |
| Dataiku | SAS dataset | Starburst connector → semantic view |

**Definition of Done:**
- Top business concepts defined as certified Starburst views
- At least one consumer team migrated from SAS extract to Starburst semantic view
- Results validated: identical output between SAS and Starburst semantic layer

---

### Step 3 — Migrate the Data Stack

**Objective:** Convert `.sas7bdat` files to open table formats (Iceberg) stored in cloud object storage (IBM Cloud Object Storage, AWS S3, Azure ADLS). Consumers are not impacted — they continue querying the semantic layer.

**Migration command pattern:**

```sql
-- Single-statement migration: SAS file → Iceberg table
-- Note: in automatic schema mapping mode, the source table name includes the file extension
--   e.g. sas_catalog.finance."general_ledger.sas7bdat"
--   Use a mapping file for clean schema names.
-- Note: SAS dates are integers (days since 1960-01-01) — cast explicitly per date column:
--   date_add('day', cast(date_column AS bigint), DATE '1960-01-01')
CREATE TABLE iceberg.finance.general_ledger
WITH (
    table_type = 'ICEBERG',
    format = 'PARQUET',
    location = 's3://data-lake/finance/general_ledger/'
)
AS SELECT * FROM sas_catalog.finance."general_ledger.sas7bdat";

-- Validate row counts
SELECT
    (SELECT COUNT(*) FROM sas_catalog.finance."general_ledger.sas7bdat") AS sas_count,
    (SELECT COUNT(*) FROM iceberg.finance.general_ledger) AS iceberg_count;
```

**Migration factory approach for large SAS estates:**
```sql
-- Parameterized migration for each table in a domain
CREATE TABLE iceberg.finance.{table_name}
WITH (format = 'PARQUET', location = 's3://lake/finance/{table_name}/')
AS SELECT * FROM sas_catalog.finance.{table_name};
```

**Cutover strategy:**
1. Run SAS file and Iceberg table in parallel — validate result parity
2. Update semantic views to point to Iceberg (transparent to consumers)
3. Monitor for 2-4 weeks: no consumer impact = confirm cutover
4. Decommission SAS file reference in the connector

```sql
-- Semantic view update (transparent to consumers)
CREATE OR REPLACE VIEW semantic.finance.net_revenue AS
SELECT ...
-- FROM sas_catalog.finance.transactions  ← before
FROM iceberg.finance.transactions          -- ← after cutover
WHERE ...
```

**Definition of Done:**
- All target SAS files migrated to Iceberg with validated parity
- Semantic layer updated to read from Iceberg
- SAS connector catalog can be progressively decommissioned domain by domain
- Consumer queries, dashboards, and reports unchanged

---

## 4. Performance Reference

Performance benchmarks from connector validation (copy to Iceberg/S3):

| Table        | Rows | Fields | Size   | Duration |
| ------------ | ---- | ------ | ------ | -------- |
| Medium table | 700K | 150    | 430 MB | ~33s     |
| Large table  | 330M | 12     | 23 GB  | ~2 min   |

**Factors affecting performance:**
- Number of rows and fields
- Field types (numeric vs. character, compressed vs. uncompressed)
- SAS file compression settings
- Starburst cluster resources (workers, memory)
- Parallelism configuration (`$N` split factor)
- Network bandwidth between Starburst workers and SAS filesystem

**Recommendation:** Run a sizing exercise on the 5-10 largest SAS files during Step 1 to calibrate parallelism settings before committing to migration timelines.

**Note on SAS ODBC connections:** Starburst parallelises the `.sas7bdat` read internally across worker nodes. However, SAS receives results through a single ODBC connection — the result set is returned serially to the SAS client. For SAS programs that pull large result sets into DATA steps, this serial pipe can be a bottleneck. Mitigate by pushing aggregation and filtering logic into Starburst semantic views, so SAS only receives the reduced result set.

---

## 5. Security & Governance

The SAS connector inherits the full Starburst security model:

| Control | Implementation |
|---|---|
| **Authentication** | SSO/LDAP/OAuth via Starburst — no separate SAS auth |
| **Authorization** | RBAC/ABAC — role-based access to SAS catalogs, schemas, tables |
| **Column masking** | Apply masking policies on sensitive SAS columns (e.g., customer identifiers) |
| **Row filtering** | Restrict row visibility per role (e.g., regional data segregation) |
| **Audit** | All SAS program queries and consumer queries are logged: user, timestamp, tables accessed, rows returned. Complete audit coverage is achieved from Step 1 — SAS programs are routed through Starburst via LIBNAME reconfiguration, not directly to the filesystem. |
| **Lineage** | Query lineage from SAS file → semantic view → consumer tool |

This means SAS data, once exposed through Starburst, immediately benefits from enterprise-grade governance — without requiring any changes to the SAS filesystem or access model.

---

## 6. Prerequisites & Deployment Checklist

- [ ] IT security review and network access to Starburst cluster completed
- [ ] Starburst Enterprise Platform (SEP) deployed on-premise or approved cloud
- [ ] SAS filesystem accessible from Starburst worker nodes via mount point (NFS, CIFS, or equivalent)
- [ ] Compatibility scan run on target `.sas7bdat` files (encrypted or compressed datasets identified and pre-converted if needed)
- [ ] SAS connector plugin installed on SEP cluster
- [ ] Schema mapping mode selected (automatic or mapping file)
- [ ] Default parallelism configured at catalog level
- [ ] Starburst ODBC driver installed and DSN configured on all SAS server nodes
- [ ] SAS LIBNAME statements reconfigured to point to the Starburst ODBC data source
- [ ] SAS programs with write LIBNAME operations identified — write targets redirected to Iceberg, not Starburst SAS connector
- [ ] RBAC roles defined for SAS catalog access
- [ ] Audit logging enabled
- [ ] Validation queries executed and results reviewed with data owners
- [ ] Format catalog alignment complete: `.sas7bcat` library inventory done, label mapping table deployed and validated for all production and regulatory datasets

---

## 7. Key Limitations to Communicate

| Limitation | Detail | Mitigation |
|---|---|---|
| Read-only | No INSERT, UPDATE, DELETE on SAS files | By design — use Iceberg for write targets |
| LIBNAME write operations | SAS programs that write output datasets via LIBNAME (`DATA mylib.out; RUN;`) will fail if that LIBNAME is reconfigured to point to the Starburst SAS connector (read-only) | Audit all LIBNAME write operations before reconfiguration — redirect write targets to an Iceberg LIBNAME, not the SAS connector |
| No transcodification | Raw numeric codes returned, not decoded labels | Required Step 1 deliverable: build and deploy a label mapping table; expose decoded values through semantic layer views |
| Encrypted / compressed files | `.sas7bdat` files with SAS-level encryption or non-standard compression may not be readable by the connector | Run a compatibility scan during Step 1; affected files require pre-conversion before ingestion |
| SAS date encoding | SAS stores dates as integers (days since 1960-01-01) — CTAS without explicit CAST will produce integers in Iceberg | Apply explicit cast during Step 3 migration: `date_add('day', cast(date_col AS bigint), DATE '1960-01-01')` |
| No SAS macro execution | Simple PROC SQL logic externalises to SQL views; statistical PROCs (PROC REG, PROC MIXED, actuarial models) have no direct SQL equivalent | Inventory and classify SAS code before Step 2: SQL-migratable vs. requires Python or Spark rewrite |
| Performance variability | No SLA on performance — depends on file characteristics and cluster resources | Benchmark during Step 1; tune parallelism per file |
| Live vs. replica filesystem | Accessing live SAS production filesystem may impact SAS batch performance during peak windows | Prefer replica/snapshot for heavy analytical workloads |

---

## 8. Reference Architecture

```
┌──────────────────────────────────────────────────────────┐
│                   Consumers                              │
│  Process Explorer │ Power BI/Tableau │ Jupyter │ Dataiku │
└──────────────────────────────┬───────────────────────────┘
                               │ SQL / JDBC / REST
┌──────────────────────────────▼───────────────────────────┐
│              Starburst — Semantic Layer                  │
│         Revenue │ Customer │ Product Margin              │
│              (SQL Views / Data Products)                 │
├──────────┬───────────────────┬───────────────────────────┤
│ SAS      │    Data           │   Cloud Object            │
│ Catalog  │    Warehouse      │   Storage (Iceberg)       │
│ (this    │    Connector      │   ← migration target      │
│ connector│                   │                           │
└────┬─────┴───────────────────┴───────────────────────────┘
     │ mount point
     ▼
SAS Filesystem (.sas7bdat files)
```

---

*This note is a living document. Update performance benchmarks and limitations as the connector matures toward general availability.*
