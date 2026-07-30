# Knowledge Transfer — MGEN Account

**Prepared by:** Pascal Gasp  
**Date:** July 7, 2026  
**For:** Philippe Boukaka (philippe.boukaka@starburstdata.com)  

---

## 1. Account Overview

**MGEN (Mutuelle Générale de l'Éducation Nationale)** is a French health insurance mutual, subsidiary of **Groupe VYV** — the same group as **Harmonie Mutuelle**, an active Starburst customer. This is the natural entry point and the strongest credibility argument to lead with.

| Field | Value |
|---|---|
| **SFDC Status** | 🟡 Stage 1 — Pipeline |
| **Target ACV** | ~$185,000 |
| **Close date** | 2026-12-31 (FY27 Q4) |
| **AE** | Christophe Xavier |
| **SDR** | Sacha Bertrand |
| **SFDC** | [MGEN - Head of Data](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000VvQP2YAN/view) |

The account is at a very early stage — first meeting with the decision maker (Adrien Blind) is scheduled for **July 10, 2026**. No active subscription or POC yet.

---

## 2. Background and Project Drivers

### Why MGEN is moving now

**Primary driver: Greenplum (Broadcom) contract ending in 2028.** MGEN needs to choose an alternative before then. Greenplum works technically but Broadcom has a very bad reputation since the acquisition, and there are scalability concerns. MGEN is currently on-prem but wants to migrate to the cloud.

### Cloud constraint: SecNumCloud mandatory

MGEN has a contractual sovereignty obligation (public contracts with the French Education Ministry) → target cloud stack = **Google Workspace Sense (SecNumCloud)**. This is not a free choice — it's a regulatory constraint. Harmonie Mutuelle, in the same group, does not have this constraint and remains on-prem.

### Current production stack

| Component | Technology |
|---|---|
| Storage (ex-Hadoop) | GCS |
| Database | Cloud SQL (PostgreSQL) |
| Document management | GCS |
| Operational data | Couchbase (SaaS) |
| Hadoop | Decommissioned |

### Under evaluation: BigQuery

The target SQL engine being considered is **BigQuery** (bronze/silver/gold data lake approach + Iceberg). However, **BigQuery is not yet in production and has not been formally approved.**

Key political point: the Architecture team (Philippe Caron) was called out by the CIO for writing "BigQuery selected" without a proper justification. The CIO is demanding a solid business case on costs and reversibility before signing off. **This is Starburst's window of opportunity.**

---

## 3. Contact Map

### MGEN side

| Name | Role | Importance | Notes |
|---|---|---|---|
| **Adrien Blind** | Head of Data and AI IS | ⭐⭐⭐ Decision maker | ablind@mgen.fr — leading the data platform redesign. First call July 10. |
| **Yann Leglaud** | Enterprise Architect | ⭐⭐⭐ Champion | Knows Pascal from a previous cycle. Supportive of Starburst, will weigh in on stack decisions. Keep him in the loop. |
| **Philippe Caron** | Director of Architecture & Labs | ⭐⭐ Influencer | Yann's manager. Was called out by the CIO on BigQuery — sensitive to the reversibility argument. |
| **Cédric Romero** | CCOE (Cloud Center of Excellence) | ⭐⭐ Must engage | Started BigQuery training. Cannot be bypassed on cloud decisions. Not yet contacted. |
| **Mathieu Goulin** | CCOE | ⭐⭐ Must engage | Same as Cédric Romero. |

> ⚠️ Yann was explicit: "If we leave them [CCOE] out, it won't go through." Cédric Romero and Mathieu Goulin must be included in the conversations.

### Starburst side

| Name | Role |
|---|---|
| Christophe Xavier | AE — account owner |
| Sacha Bertrand | SDR — initiated contacts, schedules calls |
| Pascal Gasp | SA — participated in initial conversations |

---

## 4. What Has Been Done

### Call with Yann Leglaud — July 4, 2026

First reconnection call after ~2 years of no contact. Yann provided the MGEN data context and internal dynamics. Key takeaways:
- Confirmed BigQuery has not been approved and the CIO wants a proper business case
- Identified the 2 angles for Starburst: cost and reversibility
- Flagged the CCOE as a mandatory stakeholder to include
- Suggested a joint meeting (Adrien + Architecture + CCOE) after the July 10 call

**Chorus recording:** [Call with Yann Leglaud — July 4, 2026](https://chorus.ai/meeting/2F6027BC79804A259BB0ED20368F7663?start=3.286419&ro_company_id=44976404)

---

## 5. Immediate Next Steps

### July 10, 2026 at 4:30pm — Call with Adrien Blind (30 min)

This is a **first contact** — Adrien does not know Starburst in detail yet. The session is short (30 min). Goals:
1. Understand the data landscape and Adrien's ambitions
2. Introduce Starburst through the Harmonie Mutuelle reference
3. Set the stage for a deeper technical meeting

**What NOT to do:** do not go deep on architecture, do not run a technical demo during this call.

### After July 10 — Joint meeting

Organize a meeting with: Adrien Blind + Yann Leglaud + Philippe Caron + Cédric Romero + Mathieu Goulin. This is where the full technical pitch and business case can be presented.

### CCOE outreach

Sacha needs to reach out to Cédric Romero and Mathieu Goulin to bring them into the loop before the joint meeting.

---

## 6. Talk Tracks and Key Arguments

### Argument 1 — Harmonie Mutuelle reference (Groupe VYV)

Harmonie Mutuelle (same group) is a successful Starburst customer. Adrien Blind already knows Starburst through this connection. Lead with this — immediate credibility and an intra-group reference.

### Argument 2 — Reversibility / anti-lock-in

The CIO is sensitive to reversibility. Starburst = Trino (open source). If MGEN ever wants to change engine or if commercial conditions change, the core engine remains available as open source. With Iceberg as the storage format, the "best buy" remains valid regardless of the compute engine. This is a strong argument against BigQuery's proprietary nature.

### Argument 3 — Cost vs BigQuery

BigQuery is not yet in production at MGEN → no contract signed. Now is the time to raise the total cost question. Important: do not attack without solid numbers. Work with Christophe on a comparative estimate.

### Argument 4 — BigQuery / Starburst co-existence

Complementary (non-exclusive) approach: Starburst can co-exist with BigQuery via **external Iceberg tables**. If BigQuery consumes Iceberg tables stored on GCS, Starburst can do the same job — without forcing a migration. This avoids imposing a binary choice and lets MGEN move incrementally.

### Argument 5 — Public sector / healthcare credentials

References: CNAM, INCA, Pôle emploi. Starburst has experience working with organizations of this type (regulatory constraints, data sovereignty, sensitive data).

### Argument 6 — AI / NL→SQL

MGEN has active AI projects (augmented developer, natural language querying for business users). The AIDA + NL→SQL angle is a relevant additional argument — not the primary focus at discovery stage, but worth mentioning.

---

## 7. Watch-outs

- **Don't position Starburst as a direct BigQuery competitor in a frontal way** — the CIO wants a business case, not a vendor war. Position Starburst as complementary or alternative depending on the use case.
- **Don't bypass the CCOE** — Yann was explicit: they are mandatory on cloud decisions.
- **Adrien Blind is new in his role** — his scope is still being defined; internal stakeholders may still push back on the direction he's taking.
- **Harmonie Mutuelle is a "stroppy" customer** (per pipeline notes) — do not present HM as a perfect case without verifying deployment details with Thierry or Pascal first.
