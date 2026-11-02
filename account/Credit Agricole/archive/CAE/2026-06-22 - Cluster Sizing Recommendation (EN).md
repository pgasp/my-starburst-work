# Cluster Sizing Recommendation — CA Egypt (CAE)
_Generated: 2026-06-22_

## Sources

- Client inputs: `CAE Sizing.docx`
- Previous sizing: [Google Doc](https://docs.google.com/document/d/1m9Ophid3S2iqgk15Ct6DAVSaNUPPkZVVaJQOG47NqjE)
- Methodology: GTM Sizing Playbook (Kobi Luz, Apr. 2026) + T-shirt grid (Thierry/Pascal, Mar. 2025) + Citi Methodology (Pat Bates, Aug. 2025)

---

## Workload Inputs

| Metric | Value | Status |
|---|---|---|
| Concurrent users | 10–15 business users (initial phase) | Confirmed |
| Total lake volume | 65–70 TB (Year 1: 70–90 TB) | Confirmed |
| Data scanned per query | 2–10 GB (Parquet + partitioning) | Assumption — to validate in POC |
| SLA — BI dashboards | 2–10s | Confirmed |
| SLA — Interactive queries | < 30s | Confirmed |
| SLA — Batch | Minutes (< 1h) | Confirmed |
| Data sources | FCUBS, PowerCard, EDW, Digital Channels → target Parquet/Iceberg | Confirmed |
| Deployment | SEP on Kubernetes (on-premises) | Confirmed |
| DR | HA ≥ 99.9% required — Active/Passive Warm recommended | To confirm |
| Data growth | 25%/year | Confirmed |

---

## T-Shirt Scoring (Year 1)

| Metric | Value | Score | Calibration |
|---|---|---|---|
| Concurrency | 10–15 users | S — 1 pt | LOW |
| Data volume/query | 2–10 GB | M — 2 pts | LOW-MID |
| SLA | 2–10s | M — 2 pts | MID |
| **Total** | | **5 pts → T-shirt M** | **LOW-MID profile → 5–6 workers** |

---

## 3-Year Sizing Projection

```
╔══════════════════════════════════════════════════════════════╗
║           CAE — 3-YEAR SIZING PROJECTION                     ║
╚══════════════════════════════════════════════════════════════╝
Node shape : 32 vCPU / 128 GB RAM (homogeneous)
Deployment : SEP on Kubernetes (on-premises)
Growth     : +25%/year data — progressive user adoption

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                          YEAR 1      YEAR 2      YEAR 3
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Concurrent users          10–20       20–40       40–60
Total lake volume         70–90 TB    ~110 TB     140–180 TB
T-shirt                   M LOW       M MID       M HIGH / L LOW

PRODUCTION
  Coordinator             1 × 32      1 × 32      1 × 32
  Workers                 5 × 32      7 × 32      10 × 32
  vCPUs PROD                192         256          352

DR (Active/Passive Warm)
  Steady-state            2 × 32      2 × 32       2 × 32
  vCPUs DR steady            96          96           96
  Failover (envelope)     5 × 32      7 × 32      10 × 32

UAT
  Workers                 3 × 32      3 × 32       3 × 32
  vCPUs UAT                 128         128          128

DEV
  vCPUs DEV                  32          32           32

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TOTAL LICENSED              448         512          608
TOTAL ENVELOPE              544         672          864
(DR fully scaled up)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Δ vs previous year           —          +64          +96
```

---

## Instance Descriptions

### Production (PROD) — 192 vCPUs (Year 1)
The production cluster is the live analytical environment serving business users, BI dashboards, and ad-hoc queries. It runs 1 coordinator and 5 workers in Year 1, scaling to 10 workers by Year 3 as data volumes and user adoption grow.

- **Coordinator (1 × 32 vCPU / 128 GB RAM):** Manages query parsing, planning, and scheduling. Sized generously to avoid becoming a bottleneck under concurrent load — the coordinator is the most common failure point under concurrency and its health metrics are not natively visible in the SEP UI.
- **Workers (5–10 × 32 vCPU / 128 GB RAM):** Execute the actual query processing in parallel (MPP). Each worker handles data reads from object storage, joins, aggregations, and intermediate results. Workers are scaled out horizontally as concurrency and data volumes increase.

---

### DR — Active/Passive Warm (96 vCPUs steady-state, Year 1)
The DR cluster is architecturally identical to PROD (same SEP version, same configuration, same node shape) but runs with a reduced worker count in steady-state to limit cost. On a DR event or DR test, Kubernetes automation scales it up to match PROD's full worker count.

- **Steady-state (1 coordinator + 2 workers — fixed):** The DR cluster remains "warm" — ready to accept traffic quickly, but not consuming full PROD compute 24/7. The steady-state footprint does not grow with PROD; only the failover envelope scales. This is standard Active/Passive Warm pattern for banking environments.
- **Failover envelope (= PROD worker count):** On activation, DR scales up to mirror PROD exactly. Traffic is redirected via load balancer or DNS failover. No architecture change required.
- **Note:** If CAE's regulatory requirements mandate Active/Active DR (traffic split permanently between PROD and DR), the DR vCPU count would equal PROD at all times — doubling the licensed footprint. This must be confirmed with the AE before finalizing the quote.

---

### UAT — 128 vCPUs (Year 1)
The UAT environment is used to validate new queries, data pipelines, and platform upgrades before promoting them to production. It is sized at approximately 30–40% of PROD to allow realistic performance testing of BI reports and batch jobs without requiring full PROD capacity.

- **Dedicated instance:** UAT has its own isolated Starburst cluster and its own Starburst Data Catalog instance. It shares the same Kubernetes platform as PROD and DR but has no resource contention with PROD thanks to Kubernetes namespace quotas.
- **Sizing rationale:** 3 workers (128 vCPUs total) allows UAT to run the same BI queries and batch workloads as PROD, at slightly reduced concurrency. This is sufficient to catch performance regressions before they reach production.

---

### DEV — 32 vCPUs (Year 1)
The DEV environment is used by data engineers and data scientists to develop and test new pipelines, queries, and ML models. It runs as a single-node instance (coordinator + worker combined) to minimize cost.

- **Single node (1 × 16 vCPU / 64 GB RAM):** Sufficient for iterative development, small-scale query testing, and feature development. Not intended for performance benchmarking or load testing — use UAT for that.
- **Dedicated instance:** DEV has its own isolated Starburst cluster and its own Starburst Data Catalog instance, ensuring development activity has no impact on UAT or PROD.

---

## Scale-Out Triggers

| Transition | Trigger | Action |
|---|---|---|
| Year 1 → Year 2 | > 20 concurrent users **or** query scan > 10 GB | +2 workers PROD |
| Year 2 → Year 3 | > 40 concurrent users **or** enterprise-wide rollout | +3 workers PROD |
| Any time | Batch jobs > 30 min contending with BI | Dedicated cluster or enable FTE mode |

---

## Open Flags

| Flag | Description |
|---|---|
| **[DATA/QUERY VOLUME]** | Not explicitly provided — assumption of 2–10 GB based on Parquet + partitioning. Must be validated on EDW queries during POC (35 TB dataset alone). |
| **[DR MODE]** | HA ≥ 99.9% implies DR — confirm Active/Passive Warm vs Active/Active with CAE. Active/Active would double the licensed vCPU footprint. Involve AE. |
| **[AI/ML]** | ML workloads can be memory-intensive and long-running. Evaluate a dedicated cluster or FTE mode for jobs exceeding 30 minutes to avoid contention with interactive BI. |
| **[BATCH]** | Batch jobs "< 1 hour" → enable FTE mode + resource groups to isolate from interactive BI traffic. |
| **[JDBC SOURCES]** | FCUBS, PowerCard, and EDW are RDBMS — the linear scalability model does not apply during the migration phase. Once data is landed on the lake (Parquet/Iceberg), the model applies fully. |

---

## Starburst Data Catalog — For Information Only

> ⚠ **Not included in the final quote.** Technically required — to be handled separately.

| Environment | vCPU | RAM | Instance | Purpose |
|---|---|---|---|---|
| Production | 2 vCPU | 8 GB | Dedicated | Serves as the central Iceberg catalog for PROD — used by both Starburst and Spark. Handles all metadata operations (table discovery, schema evolution, snapshot management) for the production lake. |
| UAT | 1 vCPU | 4 GB | Dedicated | Isolated Iceberg catalog for the UAT environment. Allows UAT pipelines and queries to operate independently from PROD metadata, preventing accidental schema changes from reaching production. |
| DEV | 1 vCPU | 4 GB | Dedicated | Isolated Iceberg catalog for the DEV environment. Gives data engineers and data scientists a safe sandbox to create, modify, and drop tables without any risk to UAT or PROD catalogs. |

**Key points:**
- SDC is deployed on the same Kubernetes platform as SEP — no additional infrastructure required.
- Compatible with the Iceberg REST API — shared transparently between Spark and Starburst.
- One dedicated instance per environment (PROD / UAT / DEV) — no sharing between environments.
- These resources are **outside the licensed Starburst vCPU quota** (448 → 608 vCPUs above).

---

## Pre-POC Checklist

- [ ] Run `ANALYZE` on all test tables (missing statistics cause the cluster to appear undersized)
- [ ] Raise QPS limit above 40 (SEP default — must be done before any load testing)
- [ ] Verify average file size: target 64–512 MB (small-file problem degrades performance)
- [ ] Prepare 5–10 representative queries (BI peak + batch + EDW ad-hoc)
- [ ] Confirm latency targets (P50 / P95 / P99)
- [ ] Set coordinator K8s pod to 32 vCPU / 128 GB RAM
- [ ] Confirm DR mode (Warm vs Active/Active) — involve AE before finalizing
