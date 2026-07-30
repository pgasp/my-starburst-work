
Date: June 7, 2026
_(Last 1:1: May 21, 2026 — 17 days gap — OOO May 22–28)_

---

## 🟢 Wins Since Last 1:1

- **iMSA — Denodo écarté, Starburst finaliste vs Dremio** ✅ (June 4) — Denodo vetoed by the data chief in front of the full team (price 2× Starburst). Team unanimously prefers Starburst. Budget already approved by COGE. POC starts now.
- **CAGIP — AIDA demo for 130 people** ✅ (June 1) — Mohamed delivered a full AIDA/Data Products demo to all LPI squads on Teams. Bâle 4 use case. Extremely well received. Multiple CASA contacts reached out to Mohamed directly after. The actual AIDA conversational agent hasn't been shown yet — that's the next step, more impressive.
- **BCEF Architecture Assessment** ✅ (June 2) — Ravidhu delivered the on-site workshop. Deep-dive on sizing, workload management, performance bottlenecks (COS/S3), and Warp Speed. Multiple follow-up workshops to plan.
- **DataNova Paris (June 9)** — Démo scénario `Suivi_Risque_Et_Conformite_360` déployé sur warpspeed2 (`data_products.datanovaparis_risque_conformite_360`). RLS/CLS governance demo, federation over 3 silos (PostgreSQL, Iceberg, MySQL), AIDA. Emma Tippet attending.
- **User Club June 9** — La Maison des Centraliens. Multiple accounts invited: CAGIP, BNPP Cardif/BCEF, SNCF C&T, Thales, CNAM. 4 client speakers + VP Product US. Christophe Xavier attending.

---

## 🔴 Top of Mind — Urgent

### 1. iMSA — POC kick-off blocked on air gap + no business use cases

**Context:** Starburst is clear leader vs Dremio. COGE budget approved. Infrastructure: K8s with 6 workers × 12 vCPU × 64 GB RAM, air gap via artifactory, CephFS.

**Two live blockers:**
- Air gap: Pascal must deliver full Docker images + Helm charts list (due start of this week) to unblock artifactory promotion
- No business use cases defined — Paul (Sopra Steria) has been trying to extract them from MSA for 3 months without success. Pascal is reluctant to go full POC without scope against an active competitor.

**Plan:** Phase 1 = technical connectivity (Oracle, PostgreSQL, Hive, Informix + Qlik/SAS validation) — independent of use cases. Phase 2 unlocks when use cases are defined.

**Bonus lead:** AIFE (Agence pour l'Informatique Financière de l'État, petabyte scale) is reconsidering their current solution. Paul in discussion with their architects. Thierry interested.

### 2. BNPP Xuan-Son + Emma Tippet — June 10

Lunch with Xuan-Son NGUYEN (CTO AI & IT Innovation, BNP Paribas Group) + Emma Tippet (R&D Chief of Staff, CEO office). Separate Cardif meeting same day at 17h–18h (Jean-Paul Félix CDO + Christophe Guélin IT Data & AI lead).

Key topics:
- **AIDA at group scale** — PA3i POC active. Bank of America as reference. What's his deployment vision for Cardif, BCEF, others?
- **SAS migration** — ITGA (Dominique DO) owns it. Cardif already has SAS→Python LLM. Pascal's idea: adapt to generate PyStarburst directly.
- **Teradata → BigQuery risk** — Accenture/Google already approached Xuan-Son. Starburst counter: IBM Private Cloud, no data movement, no GCP lock-in, progressive federation.
- **PA3i TCO** — Custom Helm charts = expensive to maintain. Xuan-Son's aspiration: Starburst off-the-shelf on IBM Private Cloud. IBM + Starburst partnership conversation to initiate.

---

## 🟡 Active Accounts — Key Updates

### Crédit Agricole (Group)

| Entity | Status | Next Step |
|---|---|---|
| **CAGIP** | 🟢 Demo 130 pax ✅ — upgrade to 4.80 pending | Lundi 8 juin: Vault AppRole + Spark REST + Power BI workshop |
| **EDFG/CASA** | 🟡 $185K ARR pipeline, S2 | CAGIP momentum → leverage for CASA expansion |
| **CA Assurance** | 🟡 At risk — Accenture/BigQuery pressure | Engage before Accenture locks in |
| **CA Egypt** | 🟡 RFP finaliste (Infatech/Starburst) | Session CASA ~June 8 — outcome pending |
| **CACIB ESG** | 📋 Early stage | Intro François Painlong → Arnaud de Valois |
| **PS CAGIP $23,998** | S4 close June 18 | PO pending |

**CAGIP detail (June 1):**
- Demo AIDA delivered (130 pax LPI) — Bâle 4 use case, axes d'analyse automatiques. Very positive reception. Several CASA teams asked Mohamed for more.
- Two bugs fixed before the demo: UI toggle (fixed in 4.80 LTS), Mixtral endpoint replaced with Gemma for system prompt compatibility.
- **Upgrade 4.80 scheduled** — AIDA conversational agent (`/agent`) natively available, Guardrail, Vault AppRole.
- **Next demo target:** AIDA conversational mode (`/agent`) — the "wow" moment not yet delivered.
- **Prochain point:** Monday June 8, 10h–11h (Mohamed) — Vault AppRole, Spark + REST catalog, Power BI workshop prep, HMS KSIB.
- **Watch:** Mohamed exploring MCP integrations (email via Gmail, Jira tickets from AIDA) — strong fit for agentic expansion pitch.

### BNPP Group

| Entity | Status | Update |
|---|---|---|
| **PA3i AIDA PoC** | 🟢 Active — 4.80 deploy pending | Hamza champion, AIDA next step after Data Products demo |
| **BCEF PS** | 🟢 Assessment atelier delivered June 2 | Performance optimization workshops to schedule |
| **Cardif** | 🟡 Active — ODBC v3 + Data Products strategy | Emma Tippet meeting June 10 (CDO + IT lead) |
| **Fortis** | 🔴 Denodo risk | Left for Denodo (data product creation UX argument) — group fragmentation risk |
| **MarTech/Adobe** | S2 — July 24 close | Pending CDF cybersec sign-off + architecture review |
| **Xuan-Son lunch** | 🔴 June 10 — key account moment | Emma Tippet + IBM Private Cloud + AIDA group vision |

**Cardif detail (June 1):**
- ODBC v3 Linux: partial corrections validated, spooling not yet retested.
- Performance/Domino: Pascal identified root cause (38-min transfer = network, not Starburst). Solution: `UNLOAD` + intermediate tables in Starburst workspace (SAS files replacement pattern).
- New org: 4 tribes under IT Data & AI — Data Platform (Pierre), Data Usage (Patrice Campan), AI Platform, AI Usage (Hugo Gromangin).
- Olivier Besnard pushing Data Products strategy inside Cardif pipeline generator (governance by design).
- BCEF and Cardif want to share Data Products cross-entity — Pascal positioned: share products, not catalogs.

### BNPP BCEF — Architecture Assessment (June 2)

Key findings from Ravidhu's on-site workshop:
- Cluster well-dimensioned (no saturation) — root cause of slowdowns is COS/S3 contention (shared with Spark), not Starburst itself.
- "Trous de run" = peak queue + COS bottleneck + occasional large query hitting max-memory without spilling.
- Workload Manager technically connected but zero config — workshop to plan.
- Iceberg ANALYZE and compaction not in place → DESCRIBE up to 45s (abnormal).
- Multiple follow-up sessions planned: Workload Manager, execution plans, security (BIAC/LDAP).

### iMSA *(POC in progress)*

**Status as of June 4:** Denodo eliminated. Starburst finalist vs Dremio.
- Starburst advantages: fixed vCPU pricing (vs Dremio usage), SAP acquisition distrust on Dremio, Starburst better resource management (validated at Lucine), open source Apache Trino vs proprietary.
- POC scope: 5–6 weeks, connectivity-focused (Oracle, PostgreSQL, Hive/CDP, Informix → Qlik, SAS BI).
- **Infrastructure:** 6 workers × 12 vCPU × 64 GB, air gap via artifactory, CephFS.
- **Main risk:** still no business use cases from MSA teams (Paul working on it for 3 months).
- Clément Boulay (CNAM, knows Starburst well) supporting Paul on the K8s setup.

### SNCF Connect & Tech *(June 4)*

- New Data organization (since March): 3 sub-poles — Gouvernance, **Data Services** (Andrea Gomes), **Data Plateforme** (Emmanuel Guidès).
- Phase 1 (migration Postgres → Starburst/Iceberg): complete. Current usage: Clic dashboards via DBT + Starburst (~6%).
- Phase 2 (H2 2026 / Q3): Data Products for métiers (Client/User + Sales), governance framework, embarquement data analysts.
- AIDA: Andrea interested for the target. Pre-req: finish governance + stable Data Products. Session to organize with Emmanuel Guidès.
- Christophe Xavier confirmed for User Club June 9 (after 16h30).

### CNAM

- PS in progress (Ravidhu leading) — Architecture Assessment + Usage Pattern Review + Service Credits running in parallel.
- Pre-workshop with Joyce Lambert (Soprasteria): done.
- First Discovery Workshop: June 2 done (Clément + architects + Ravidhu/Lucie).
- Weekly standup: Thursdays 15h.
- **Projet Matisse signal** still active — new independent Starburst cluster, pre-project. Loop in Pascal + Thierry before contractualization.
- VDD Iceberg prototype: officially started.

### INCA

- Onboarding near-closure. ENG-1682 (Kerberos ODBC v3 Linux) PR merged by Song Gao — INCA testing nightly build.
- SMDS incremental script redirected to Claranet.

### Thales *(new logo)*

- No new meeting since May 12 (User Club invite sent).
- Attending User Club June 9.
- Next: architect deep-dive session to schedule.

### Société Générale *(existing customer — $200K ARR)*

- No update since May 18. Scoping session with SG Assurance pending (Taki, Damien, Christophe).

---

## 📦 Commercial Pipeline

| Account | Deal | ARR/TCV | Stage | Close |
|---|---|---|---|---|
| CA CAGIP | PS Architecture | $23,998 | S4 | June 18 |
| CA EDFG/CASA | SEP Expansion | $185,000 ARR | S2 | Sept. 1 |
| BNPP ITG | License Expand (groupe) | $185,000 ARR | S2 | July 24 |
| BCEF | PS Architecture Assessment | $25,500 TCV | ✅ Closed | Signed May 19 |
| CNAM | Services | $44,625 TCV | ✅ In delivery | Kicked off May 21 |
| iMSA | New logo | $185,000 ARR | POC | Nov. 25 |
| Thales | New logo | TBD | S1 Discovery | — |

---

## 🚧 Blockers

| Blocker | Account | Ask |
|---|---|---|
| Air gap artifactory — artefacts to deliver | iMSA | Pascal delivers Docker/Helm list this week (critical path) |
| No business use cases defined | iMSA | Paul + MSA teams — 3 months without result |
| Fortis → Denodo defection | BNPP | Group coherence risk — Xuan-Son aware June 10 |
| COS/S3 contention | BCEF | Need COS metrics from ITG (request in progress) |
| Licence POV CAGIP expired | CAGIP | Thierry to renew (urgent) |

---

## 📣 Marketing & Visibility

- **DataNova Paris — June 9** — Démo Risque & Conformité 360, AIDA, RLS/CLS governance. Emma Tippet attending.
- **User Club June 9** — La Maison des Centraliens, 13h30. CAGIP, Cardif, BCEF, SNCF C&T, Thales, CNAM.
- **Emma Tippet Paris week (June 9–10)** — Cardif CDO + IT lead meeting June 10. Xuan-Son lunch June 10.

---

## 🎯 Focus for the Next 2 Weeks

1. **iMSA (this week):** Deliver Docker/Helm images list → unblock air gap. Send architecture doc (sizing, pod dimensions). Keep Thierry in sync on POC licence process.
2. **CAGIP (June 8):** Vault AppRole + Spark REST catalog test. Power BI workshop. Align on AIDA conversational demo prep.
3. **BNPP (June 10):** Emma Tippet — Xuan-Son lunch + Cardif CDO meeting. Key account moment.
4. **User Club (June 9):** DataNova demo delivery. Account coverage: CAGIP, Cardif, SNCF C&T, Thales, CNAM.
5. **SG Assurance:** Scoping session still pending — close with Christophe.
6. **Thales:** Schedule architect deep-dive.

---

*Pascal Gasp — SE South EMEA · Sources: account notes May 22 – June 7, 2026*
