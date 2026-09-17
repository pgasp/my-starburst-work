# Cluster Sizing Recommendation — CA Egypt (CAE) — Revised
_Generated: 2026-09-03_

## Sources

- Original sizing: [2026-06-22 - Cluster Sizing Recommendation (EN).md](2026-06-22%20-%20Cluster%20Sizing%20Recommendation%20(EN).md)
- Client questionnaire: `Questionnaire_Sizing_Starburst_-_CA_Egypt_Answered v1.2.docx` (received 2026-09-03, completed by Tamer Hanna / CAE technical team)
- Methodology: GTM Sizing Playbook (Kobi Luz, Apr. 2026) + T-shirt grid (Thierry/Pascal, Mar. 2025) + Citi Methodology (Pat Bates, Aug. 2025)

---

## Summary of Changes vs June 22 Proposal

| Environment | June 22 | Revised (Sept 3) | Change |
|---|---|---|---|
| PROD | 192 vCPU | **192 vCPU** | Unchanged |
| UAT | 128 vCPU | **96 vCPU** | -25% (50% of the confirmed 192 vCPU PROD baseline) |
| DEV | 32 vCPU | **32 vCPU** | Unchanged (see Open Flags — CAE input ambiguous) |
| DR | 96 vCPU steady / 192 failover envelope | **32 vCPU steady** (Cold) / up to 192 failover | -67% steady-state |
| **TOTAL (licensed, Year 1)** | **448 vCPU** | **352 vCPU** | **-21.4%** |

**Why PROD is held flat despite higher confirmed concurrency**: the client confirmed 15–20 concurrent users at peak (up from the initial 10–15 estimate), which stays within the same low-band calibration of the T-shirt M scoring already used in June. Rather than recalibrate upward, we are holding Production at its original 5-worker floor and relying on the existing scale-out trigger (unchanged, see below) to add capacity once measured load actually crosses the 20-user threshold — directly in line with the client's own stated preference for a phased ramp over upfront provisioning.

**Why UAT reduces**: client confirmed UAT does not need to match Production's node shape — functional/pipeline validation only, no full performance regression testing required. UAT is resized to ~50% of Production compute (same data volume as Production, for reconciliation purposes).

**Why DR reduces most**: client confirmed a Cold DR posture is acceptable (data replicated via storage-level site replication; compute provisioned on demand at failover) rather than the Warm always-on standby assumed in June. Steady-state Starburst footprint drops to a single coordinator; workers are deployed only when a failover event occurs.

---

## Workload Inputs (Updated)

| Metric | June 22 Estimate | Confirmed (Sept 3) | Status |
|---|---|---|---|
| Concurrent users (peak, Y1) | 10–15 | **15–20** (10–15 business + ~5 analysts/engineers) | Confirmed — slightly higher |
| Concurrent users (Y2 / Y3) | 20–40 / 40–60 | **~25–30 / ~40–50** | Confirmed |
| User split | Not specified | **70% business (BI) / 30% technical** (ad-hoc + pipelines) | Confirmed |
| Total lake volume | 65–70 TB | **~4.2 TB** (4 TB structured OFSDF/core banking + 200 GB semi-/unstructured) | Confirmed — but answers total lake size, not volume-scanned-per-query; the per-query driver (2–10 GB) remains unvalidated — see Open Flags |
| SLA — BI dashboards | 2–10s | 2–10s | Confirmed valid |
| SLA — Interactive/ad-hoc | < 30s | < 30s | Confirmed valid |
| SLA — Batch | < 1h | < 1h | Confirmed valid |
| Data growth | 25%/year | **20–25%/year** | Confirmed |
| Query pattern | Not specified | Both — BI mostly last 12–24 months; full history for regulatory reporting (IFRS 9, BCBS 239, CBE) and model training | Confirmed |
| Deployment | SEP on Kubernetes (on-prem) | **SEP on Red Hat OpenShift, on-prem, air-gapped, data residency required (CBE/PDPL)** | Confirmed, more specific |
| Environments | PROD, DR, UAT, DEV | **PROD, DR, UAT, DEV** (+ a storage-only Cyber Recovery vault, no Starburst compute) | Confirmed |
| Availability target | ≥99.9%, Active/Passive Warm | **Up to a few hours acceptable, manual intervention OK** — analytical platform, no transactional dependency; no strict regulatory obligation for this specific system (classified non-critical) | **Materially relaxed** |
| DR nature | Not confirmed | **Internal target, negotiable** — RTO 4–8h / RPO 24h (daily batch cycle) | Confirmed |
| DR mode | Assumed Warm | **Cold explicitly accepted** — storage-level replication; Starburst workers provisioned on demand at failover | **Confirmed — key change** |
| UAT sizing | Assumed = PROD shape | **~50% of PROD compute** — functional/pipeline validation only, same data volume as PROD for reconciliation | Confirmed |
| DEV sizing | 25% of PROD | CAE stated "~50% of PROD" | **Ambiguous — likely a copy/paste of the UAT answer; not applied.** See Open Flags |

---

## T-Shirt Scoring (Year 1, Revised)

| Metric | Value | Score | Calibration |
|---|---|---|---|
| Concurrency | 15–20 users | M — 2 pts | LOW band (within 11–50 range) |
| Data volume/query | 2–10 GB (unconfirmed, carried over) | M — 2 pts | MID |
| SLA | 5–10s | M — 2 pts | MID |
| **Total** | | **6 pts → T-shirt M** | **5–9 worker range — held at 5 (floor)** |

---

## Production Recommendation (Year 1)

**Held flat at the June baseline** — no change:

- Coordinator: 1 × 32 vCPU / 128 GB RAM
- Workers: 5 × 32 vCPU / 128 GB RAM
- **Total: 192 vCPU**

Scale-out trigger (unchanged from June — see table below): once measured concurrency exceeds 20 users, or scanned volume exceeds 10 GB per query, add 2 workers.

---

## UAT — Revised: 96 vCPUs (was 128)

- ~50% of Production compute (192 vCPU), per client confirmation (section 6c of the questionnaire)
- Same node shape as Production (32 vCPU / 128 GB): 1 coordinator + 2 workers
- Same data volume as Production, for reconciliation testing
- Functional/pipeline validation only — not intended for full performance regression testing

---

## DEV — Unchanged: 32 vCPUs (open question)

Client's questionnaire response mentions DEV alongside UAT at "~50% of Production compute," which would represent a significant increase from the original 25% assumption. This reads as a likely carry-over from the UAT answer rather than a deliberate DEV sizing decision — **not applied pending clarification.** DEV is held at its original single-node configuration (32 vCPU) until confirmed otherwise with the client.

---

## DR — Revised: Cold Active/Passive (was Warm)

The client explicitly confirmed a Cold DR posture is acceptable:
- **Steady-state**: 1 coordinator only (32 vCPU) — no standing worker compute
- **Failover envelope**: workers deployed on demand to mirror Production capacity (up to 192 vCPU) once a failover event is triggered
- **RTO**: 4–8 hours / **RPO**: 24 hours (daily batch cycle) — both confirmed by the client as internal, negotiable targets, not regulatory obligations
- **Mechanism**: storage-level site replication (client-managed) keeps data current; Starburst compute is not required to run continuously on the passive side

This is a change from the Warm Active/Passive assumption used in June (96 vCPU steady-state, automatic failover) — the client has since confirmed manual intervention over several hours is acceptable for this analytical (non-transactional) platform.

---

## Multi-Environment Summary (Year 1, Revised)

| Environment                                      | Workers           | vCPUs     | Notes                                   |
| ------------------------------------------------ | ----------------- | --------- | --------------------------------------- |
| **Production**                                   | 5                 | **192**   | Held flat — scale-out trigger unchanged |
| **DR (Cold, steady-state)**                      | 0 (1 coordinator) | **32**    | Workers on-demand at failover only      |
| **UAT**                                          | 2                 | **96**    | 50% of PROD (192), confirmed            |
| **DEV**                                          | 1 (combined)      | **32**    | Unchanged — DEV % ambiguity not applied |
| **TOTAL licensed (steady-state)**                |                   | **352**   | vs 448 in June — **-21.4%**             |
| DR failover envelope (not licensed continuously) | up to 5           | up to 192 | Only active during an actual DR event   |

---
	
## Scale-Out Triggers (unchanged from June)

| Transition | Trigger | Action |
|---|---|---|
| Year 1 → Year 2 | > 20 concurrent users **or** query scan > 10 GB | +2 workers PROD |
| Year 2 → Year 3 | > 40 concurrent users **or** enterprise-wide rollout | +3 workers PROD |
| Any time | Batch jobs > 30 min contending with BI | Dedicated cluster or enable FTE mode |

---

## Open Flags

| Flag | Description |
|---|---|
| **[DATA VOLUME/QUERY]** | Client confirmed total lake volume (~4.2 TB) but not the volume scanned per query — the sizing driver (2–10 GB assumption) remains unvalidated. Must be confirmed on representative queries during initial testing. |
| **[DEV SIZING]** | Client's "~50% of Production" answer appears to apply to both UAT and DEV — likely unintentional. Needs explicit re-confirmation before adjusting DEV away from its current 32 vCPU baseline. |
| **[BUDGET RAMP BASE]** | Client mentioned a phased ramp "starting at ~50% of the 448 vCPU PROD footprint" — ambiguous whether this refers to 50% of the total licensed footprint (448, i.e. ~224 vCPU) or of Production alone (192, i.e. ~96 vCPU — which would fall below the T-shirt M floor and the platform's 3-worker minimum). To be clarified before any commercial commitment referencing this framing. |
| **[DR STORAGE]** | Cold DR compute reduction does not necessarily reduce the underlying storage replication requirement — the client's own site-replication mechanism must still hold a current copy of the data to meet the 4–8h RTO. Storage sizing for DR is outside the scope of this Starburst-specific document. |
| **[JDBC]** | Client confirmed relational sources are federated for lookups and migration validation only — the lakehouse (Parquet/Iceberg) remains the primary query target. No change to linear scalability model. |

---

## Starburst Data Catalog — For Information Only

_Unchanged from June 22 proposal — see original document for details. Not included in the vCPU quote above._

---

## Pre-Deployment Checklist

- [ ] Run `ANALYZE` on all test tables (missing statistics cause the cluster to appear undersized)
- [ ] Raise QPS limit above 40 (SEP default — must be done before any load testing)
- [ ] Verify average file size: target 64–512 MB (small-file problem degrades performance)
- [ ] Prepare 5–10 representative queries (BI peak + batch + EDW ad-hoc) to validate the volume-scanned-per-query assumption
- [ ] Confirm latency targets (P50 / P95 / P99)
- [ ] Set coordinator K8s pod to 32 vCPU / 128 GB RAM
- [ ] Confirm DR failover procedure and measured RTO against the 4–8h target
