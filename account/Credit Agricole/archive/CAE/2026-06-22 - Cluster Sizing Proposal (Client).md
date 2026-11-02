# Starburst Enterprise — Cluster Sizing Proposal
**CA Egypt (CAE) — Modern Data Lakehouse**
_June 22, 2026_

> **Sizing basis:** This proposal is an indicative sizing based on the assumptions and requirements described in CAE's Data Volume Brief and Business Case. All figures are estimates derived from the workload profile, data volumes, and performance targets provided. Actual production sizing may be refined as workloads are better characterized.

---

## Executive Summary

Based on the workload characteristics and data volumes provided in CAE's requirements documentation, Starburst proposes a **right-sized initial deployment of 448 vCPUs** across Production, Disaster Recovery, UAT, and DEV environments, with a clear and predictable scale-out path to **608 vCPUs by Year 3** as data volumes and user adoption grow.

The architecture is built on a homogeneous 32 vCPU node shape for PROD, DR, and UAT, deployed on CAE's existing Kubernetes platform. All environments can scale horizontally by adding worker nodes — no architectural redesign is required.

---

## Workload Profile

| Parameter | Value |
|---|---|
| Concurrent users (initial) | 10–15 business users |
| Total data lake volume | 65–70 TB |
| Expected data growth | ~25% per year |
| Target query response — BI dashboards | 2–10 seconds |
| Target query response — Interactive queries | < 30 seconds |
| Target query response — Batch jobs | Minutes (< 1 hour) |
| Primary use cases | Customer analytics, segmentation, BI reporting, AI/ML |
| Data sources | FCUBS, PowerCard, EDW, Digital Channels |
| Target storage format | Parquet / Iceberg (columnar, optimized for analytics) |
| High availability requirement | ≥ 99.9% |

---

## Node Configuration

Production, DR, and UAT use a homogeneous 32 vCPU / 128 GB node shape to ensure consistent behaviour across environments and enable reliable pre-production performance validation. The DEV environment uses smaller 16 vCPU / 64 GB nodes to reduce cost.

| Environment | Component | vCPU | RAM |
|---|---|---|---|
| PROD / DR / UAT | Coordinator node | 32 vCPU | 128 GB |
| PROD / DR / UAT | Worker node | 32 vCPU | 128 GB |
| DEV | Coordinator node | 16 vCPU | 64 GB |
| DEV | Worker node | 16 vCPU | 64 GB |

---

## Environment Sizing

### Production

| Component | Count | vCPUs | Description |
|---|---|---|---|
| Coordinator | 1 | 32 vCPU | Manages query parsing, planning, and scheduling. Handles all incoming connections from BI tools and SQL clients. |
| Workers | 5 | 160 vCPU | Execute queries in parallel across the data lake. Each worker reads data from object storage, performs joins, aggregations, and intermediate computations. Workers are added as concurrency and data volumes grow. |
| **Total PROD** | | **192 vCPUs** | |

### Disaster Recovery (Active/Passive Warm)

The DR cluster is architecturally identical to Production — same Starburst version, same configuration, same node shape — but runs with a reduced worker count in steady-state to optimize cost. In the event of a DR activation or DR test, the cluster scales up automatically to match Production capacity.

| Component | Count (steady-state) | vCPUs | Description |
|---|---|---|---|
| Coordinator | 1 | 32 vCPU | Always-on, mirrors PROD configuration. Ready to accept traffic immediately on failover. |
| Workers | 2 | 64 vCPU | Running in warm standby. Scale up to PROD worker count on DR activation via Kubernetes automation. No manual intervention required. |
| **Total DR (steady-state)** | | **96 vCPUs** | |
| **Total DR (failover envelope)** | | **192 vCPUs** | Matches PROD at full scale — no architecture change required. |

> **Note on DR mode:** The above sizing assumes an **Active/Passive Warm** configuration, where the DR cluster runs at reduced capacity in steady-state and is only fully activated during a DR event or scheduled test. If CAE's regulatory requirements mandate an **Active/Active** configuration (traffic distributed permanently between PROD and DR), the DR cluster would need to match PROD capacity at all times. This impacts the total licensed vCPU footprint and should be confirmed before finalizing the commercial proposal.

### UAT (User Acceptance Testing)

| Component | Count | vCPUs | RAM | Description |
|---|---|---|---|---|
| Coordinator | 1 | 32 vCPU | 128 GB | Dedicated UAT coordinator, fully isolated from PROD. Same node shape as PROD for consistent behaviour. |
| Workers | 3 | 96 vCPU | 384 GB | Sufficient capacity to run representative BI queries and batch workloads for pre-production validation. Same node shape as PROD ensures performance regressions are detected before promotion. |
| **Total UAT** | | **128 vCPUs** | **512 GB** | |

The UAT environment is used to validate new queries, data pipelines, and platform upgrades before promoting them to Production. It is isolated from PROD at the Kubernetes level — no resource contention is possible between environments.

### DEV (Development)

| Component | Count | vCPUs | RAM | Description |
|---|---|---|---|---|
| Coordinator | 1 | 16 vCPU | 64 GB | Manages query planning and scheduling for development workloads. Smaller footprint appropriate for low-concurrency development activity. |
| Worker | 1 | 16 vCPU | 64 GB | Executes development queries against the DEV lake. Single worker is sufficient for iterative development and testing at small scale. Performance benchmarking should be conducted in UAT. |
| **Total DEV** | | **32 vCPUs** | **128 GB** | |

The DEV environment gives data engineers and data scientists a safe, isolated sandbox to develop and test without any risk to UAT or Production data or metadata.

---

## 3-Year vCPU Summary

| Environment | Component | Year 1 | Year 2 | Year 3 |
|---|---|---|---|---|
| *Context* | Concurrent users | 10–20 | 20–40 | 40–60 |
| *Context* | Total lake volume | 70–90 TB | ~110 TB | 140–180 TB |
| PROD | Coordinator | 1 × 32 | 1 × 32 | 1 × 32 |
| PROD | Workers | 5 × 32 | 7 × 32 | 10 × 32 |
| **PROD** | **vCPUs** | **192** | **256** | **352** |
| DR (Warm) | Coordinator | 1 × 32 | 1 × 32 | 1 × 32 |
| DR (Warm) | Workers (steady-state) | 2 × 32 | 2 × 32 | 2 × 32 |
| **DR (Warm)** | **vCPUs (steady-state)** | **96** | **96** | **96** |
| DR (Warm) | vCPUs (failover envelope) | 192 | 256 | 352 |
| UAT | Coordinator | 1 × 32 | 1 × 32 | 1 × 32 |
| UAT | Workers | 3 × 32 | 3 × 32 | 3 × 32 |
| **UAT** | **vCPUs** | **128** | **128** | **128** |
| DEV | Coordinator | 1 × 16 | 1 × 16 | 1 × 16 |
| DEV | Worker | 1 × 16 | 1 × 16 | 1 × 16 |
| **DEV** | **vCPUs** | **32** | **32** | **32** |
| **TOTAL LICENSED** | **vCPUs** | **448** | **512** | **608** |
| **TOTAL ENVELOPE** | **vCPUs (DR at failover)** | **544** | **672** | **864** |
| | Year-over-year increase | — | +64 | +96 |

Scaling is achieved purely by **adding worker nodes** to existing clusters. No redeployment, no downtime, and no changes to connected applications or BI tools are required.

---

## Scale-Out Roadmap

| Transition | Condition | Action |
|---|---|---|
| Year 1 → Year 2 | Concurrent users exceed 20, or query scan volumes exceed 10 GB per query | Add 2 workers to PROD |
| Year 2 → Year 3 | Concurrent users exceed 40, or enterprise-wide rollout | Add 3 workers to PROD |
| At any time | Batch jobs consistently over 30 minutes contending with BI dashboards | Enable Fault-Tolerant Execution (FTE) mode and configure resource groups to isolate workloads |

---

## Starburst Data Catalog — For Information Only

> **The Starburst Data Catalog is not a separately licensed component.** It is included as part of the Starburst Enterprise subscription at no additional license cost.

SDC acts as the central **Iceberg catalog** for the data lakehouse — shared transparently between Starburst and Spark via the standard Iceberg REST API. It manages table metadata, schema evolution, and snapshot lifecycle for all Iceberg tables on the object store.

One dedicated SDC instance is proposed per environment to ensure full isolation between Production, UAT, and DEV metadata.

| Environment | vCPU   | RAM   | Purpose                                                                                                                                                                                            |
| ----------- | ------ | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Production  | 4 vCPU | 16 GB | Central Iceberg catalog for the production lake. Serves both Starburst and Spark. Handles all production metadata operations including table discovery, schema evolution, and snapshot management. |
| UAT         | 2 vCPU | 8 GB  | Dedicated Iceberg catalog for UAT. Fully isolated from PROD metadata — pipeline and schema changes in UAT cannot affect production tables.                                                         |
| DEV         | 1 vCPU | 4 GB  | Dedicated Iceberg catalog for DEV. Provides a safe sandbox for data engineers and data scientists to create, modify, and drop tables without any risk to UAT or PROD.                              |

SDC is deployed on the same Kubernetes platform as Starburst Enterprise — no additional infrastructure is required. These resources sit outside the licensed Starburst vCPU quota shown above.

