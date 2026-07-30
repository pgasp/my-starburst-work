Date: July 2, 2026
_(Last 1:1: June 7, 2026 — 25 days gap — Kids Weeks / partial OOO late June)_

---

## 🟢 Wins Since Last 1:1

- **CNAV — New prospect qualified** ✅ — New account, first demo scheduled tomorrow July 3, 14h–15h30 (Franck, David, Lionel). Use cases: 360° insured reconstitution (multi-source) + fraudulent document detection. Stack: Oracle / Teradata / SAS / S3. RGCU ~14–15M individuals. High potential.
- **CAGIP — AIDA POV tech review delivered** ✅ (July 1) — Technical REX of the AIDA v4.8.0 POV delivered. Basel IV Data Products deployed on sandbox. Agentic tier amendment in progress with Gilles.
- **Harmonie Mutuelle — OLAP/WarpSpeed use case qualified** ✅ (July 1) — Meeting with El Bachir HAMDOUNI (Lead Data Engineer). Sizing challenged and converged (320 vCPU max, RAM to tune post-POC). Plan agreed: hors-prod upgrade → vanilla benchmark + Superset → WarpSpeed comparative test. Competitor Pinot maintained as political decision by Franck (Director). Could be PoV
- **CNAM — Architecture committee July 7 confirmed** ✅ — Two meetings on June 24 (Matis + Target Data Architecture). Matis project qualified (medical data, RLS/masking, SSO LemonLDAP, Q3 2026 target). Stéphane Henry positioning Starburst in front of TAMART DWHs for regional CPAM agencies.
- **Thales — cortAIx ~~contact opened~~ → Qualify out** (June 30) — First call with Benoît HUYOT (Design Authority Data & AI, cortAIx Factory). Decision: not pursuing.
- **BNPP CIB — Prep meeting** ✅ (June 30) — New contact opened in the BNP sphere.
- **CAE — Cluster sizing delivered** ✅ (June 22) — Sizing recommendations for CA Egypt (3 workers, QPS limit, coordinator dimensioning).
- **Carrefour Brazil — Workshop strategy agreed** ✅ (July 1) — Decision to run the federation demo in the warpspeed2 demo environment rather than waiting for the client to configure their own infra (blocked for 3 months). Salesforce products confirmed by Elissandro: Marketing Cloud + Service Cloud + Data Cloud.

---

## 🔴 Top of Mind — Urgent

### 1. CNAV — Demo tomorrow July 3, 14h

**Context:** New prospect, first-ever demo. Heavy stack (Oracle, Teradata, SAS, S3). Audience: Franck, David, Lionel.

**Two use cases to cover:**
- Multi-source 360° insured reconstitution
- Fraudulent document detection

**Risk:** Demo needs to be built today — synthetic data on warpspeed2.

### 2. CNAM — Architecture committee July 7 ⏸ Pending

**Context:** Architecture committee in 5 days — no news from CNAM confirming the demo slot. Status pending.

**Constraint:** Available datasets (MIAM 42 = Rhône-Alpes-Auvergne, SNIRAM = Normandie) don't have overlapping geographies — demo on synthetic data is mandatory.

**Plan:** On hold until confirmation received. Demo environment (warpspeed2) ready to be stood up once green light.

---

## 🟡 Active Accounts — Key Updates

### Crédit Agricole (Group)

| Entity | Status | Next Step |
|---|---|---|
| **CAGIP** | 🟢 AIDA POV REX delivered | Agentic tier amendment in progress — follow up with Gilles |
| **EDFG/CASA** | 🟡 $185K ARR pipeline | Build rush June→Dec 2026 — critical window for new licenses |
| **CA Egypt** | 🟡 OFs out — decision pending | InfaTech recommended ($878K vs $941K IDC) — expiry **Jul 31** 🔴 |
| **CA Assurance** | 🟡 Pipeline | Accenture/BigQuery risk — engage before lock-in |
| **CACIB ESG** | 📋 Early stage | — |

**CA Egypt detail:**
- Two OFs sent June 25 (Q-17254 IDC / Q-17255 InfaTech). Both expire July 31, 2026.
- Recommendation: InfaTech — $520/vCPU vs $560 IDC, $62,720 cheaper over 3 years, local Egypt presence, already RFP technical favorite (CASA, May 2026).
- vCPU ramp: 448 → 512 → 608 over 3 years. Grand Total: $878,360 (InfaTech) vs $941,080 (IDC).
- PS identical in both: Guided Deployment ($39K) + 80 Service Credits ($24K) = $63K.
- End user contact: Mohamed Gad Elnaggar (ca-egypt.com) — Thierry to chase for decision.

**CAGIP detail:**
- AIDA v4.8.0 POV: Basel IV Data Products deployed, tech REX delivered July 1.
- Agentic tier amendment in progress with Gilles Barthe.
- Target Stargate: 3 presence points (AWS + GCP + OnPrem), cross-cluster federation — June→Dec 2026 build rush = critical expansion window.

### BNPP Group

| Entity            | Status                               | Update                                                          |
| ----------------- | ------------------------------------ | --------------------------------------------------------------- |
| **PA3i AIDA PoC** | 🟢 Active                            | Kick-off with Hamza + Toan — to launch                          |
| **BCEF**          | 🟢 Architecture Assessment delivered | ITG meeting to schedule mid-July (WLM + FTE + bucket migration) |
| **Cardif**        | 🟡 Active                            | Olivier Besnard unanswered — sync before CoPil 🔴               |
| **MarTech/Adobe** | S2                                   | Ongoing (Starburst API authentication → Adobe)                  |
| **CIB**           | 🟡 New                               | Prep meeting June 30                                            |

**BCEF detail:**
- Architecture assessment restituted May 29. Recommendations: WLM → FTE → Iceberg metadata cache → HMS resizing.
- Urgent: bucket migration (S3 endpoints will change) — dedicated point to organize with Christophe Grosmaire.
- BIAC: ~6-month delay minimum — blocks Iceberg maintenance UI.
- ITG meeting (Hamza + PA3i) + Ravidhu to organize mid-July.

### CNAM

- ARR $89,280, contract through Jan 2029.
- Architecture committee July 7 — **demo to be built this week**.
- Matis project (medical data): pre-project scoping, team kickoff July 1 with Cécile. Starburst + Airflow in scope. SSO LemonLDAP qualified.
- Target data architecture: Starburst in front of TAMART DWHs for CPAM agencies — positive internal momentum per Stéphane.
- PS in delivery (Ravidhu / Lucie) — Architecture Assessment + Service Credits.

### CNAV *(New prospect)*

- First demo tomorrow July 3, 14h–15h30.
- Use cases: 360° insured reconstitution (multi-source Oracle/Teradata/SAS/S3) + fraudulent document detection.
- RGCU ~14–15M individuals — strong volumetric potential.

### iMSA *(POC in progress)*

- On-prem K8s POC blocked on multiple client-side items: Informix credentials, Ingress SSL endpoint, Keycloak not configured, Kerberos keytab not delivered.
- Meeting today 14h with Clément Boulay (Sopra) + Nicolas Lesueur.
- Competition: Denodo + internal Trino. Starburst finalist.
- Testing planned July 2026.

### SNCF C&T

- ARR $176,889, active, renewal Jan 2027.
- Phase 1 complete. Phase 2 H2 2026: onboarding business analysts.
- AIDA: interest identified by Andrea Gomes. Session with Emmanuel Guidez to organize.
- Meeting today 10:30 — Emmanuel Guidez attending → direct opportunity to qualify the AIDA use case.

### Harmonie Mutuelle

- Galaxy client, 216 vCPU, renewal October 2026.
- Plan agreed after July 1 meeting: hors-prod upgrade → vanilla + Superset benchmark → WarpSpeed comparative activation.
- Pinot competitor: Franck (Director) maintained the decision politically — no technical opposition. Bachir is on our side.

### Carrefour Brazil

- ARR $22,869 — high churn risk, renewal Dec 2026.
- Strategy: federation workshop in warpspeed2 demo env (Salesforce + BigQuery). Salesforce products confirmed: Marketing Cloud + Service Cloud + Data Cloud.
- Pascal to verify Salesforce instance availability on warpspeed2.

### Société Générale

- SG Assurance: Lucide → Snowflake ingestion POC (600 jobs/day) — scoping pending.
- GTS COE: ~800 vCPU, ~64 clusters, ARR $200K Jan 2026.

---

## 📦 Commercial Pipeline

| Account | Deal | ARR/TCV | Stage | Close |
|---|---|---|---|---|
| CA CAGIP | Agentic tier amendment | TBD | In progress | — |
| CA EDFG/CASA | SEP Expansion | $185,000 ARR | S2 | — |
| CA Egypt | New logo | $878K TCV | OFs out | Jul 31 expiry |
| CNAV | New logo | TBD | Demo tomorrow | — |
| iMSA | New logo | ~$185,000 ARR | POC | — |
| Carrefour Brazil | Renewal FY27 Q4 | $22,869 | 🔴 Churn risk | Dec 2026 |
| Harmonie Mutuelle | Renewal | ~$70K | Retention | Oct 2026 |

---

## 🚧 Blockers

| Blocker | Account | Ask |
|---|---|---|
| CA Egypt OFs expiring | CA Egypt | Decision needed from Mohamed Gad Elnaggar before Jul 31 — Thierry to chase |
| Demo to build today | CNAV | Synthetic data on warpspeed2 — 360° reconstitution + fraud use cases |
| Demo to build this week | CNAM | Synthetic data — architecture committee July 7 |
| Client not delivering infra items | iMSA | Informix credentials, SSL endpoint, Keycloak, Kerberos keytab — Clément Boulay to chase |
| Pinot political decision | Harmonie Mutuelle | Franck (Director) maintained Pinot — hors-prod POC is the only lever |
| BIAC ~6-month delay | BNPP BCEF | Blocks Iceberg maintenance UI — ITG meeting to organize mid-July |
| Cardif Olivier Besnard unanswered | BNPP Cardif | Two emails with no reply — sync before CoPil urgent |

---

## 🎯 Focus for the Next 2 Weeks

1. **CNAV (tomorrow July 3):** First demo 14h — build synthetic data environment (360° reconstitution + fraud) on warpspeed2 today.
2. **CNAM (July 7):** ⏸ Pending — no confirmation from CNAM. Chase for green light before building demo environment.
3. **iMSA (week of July 6):** Chase Clément Boulay on the 4 blocking items — no response = POC at risk.
4. **BNPP BCEF:** Schedule ITG meeting mid-July (Hamza + PA3i + Ravidhu) — present architecture assessment recommendations.
5. **Harmonie Mutuelle:** Trigger the hors-prod upgrade — only way to counter Pinot with real performance data.
6. **CA CAGIP:** Close the agentic tier amendment with Gilles — June→Dec 2026 build rush window.

---

*Pascal Gasp — SE South EMEA · Sources: account notes June–July 2026*
