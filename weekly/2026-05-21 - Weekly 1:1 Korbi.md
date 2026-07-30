
Date: May 21, 2026
_(Last 1:1: May 6, 2026 — 15 days gap)_

---

## 🟢 Wins Since Last 1:1

- **BCEF PS deal closed — $25,500** ✅ (May 19) — Architecture Assessment & Performance Optimization. Internal PS sync scheduled with Ravidhu, Max, Lucie, and Thierry.
- **SantExpo Paris** — May 20-21 ✅ — PMSI Data Product + AIDA demo delivered. Target accounts: CHU Toulouse, INCA, Unicancer.
- **BNPP PA3i AIDA PoC** — AIDA demo May 11 well received, Hamza highly motivated. Formal kick-off not yet done. Agentic use case (Emmanuel Salzard, Jean-Michel Garcia) emerging as an extension.
- **CNAM PS deal closed — $44,625** ✅ — Services win confirmed. Kick-off delivered today May 21.
- **Multi-agent demo pipeline** — Shared on Slack with Monica + Ryo: agentic pipeline that auto-generates and deploys Starburst Data Products. Showcases AIDA + agentic capabilities in a real SE workflow.

---

## 🔴 Top of Mind — Urgent

### 1. CAGIP — AIDA Demo May 29 *(8 days away)*
**Most time-sensitive deal in the portfolio.**

- Demo environment built with Data Product around **Basel 4 Credit Risk** (6 views: EAD, PD/LGD/CCF, counterparty profiles, mitigants, provisions)
- Agentic license installed ✅
- CAGIP providing their own LLM via **vLLM** (Qwen / mixtral-8x22b)
- **Current blocker:** `litellm.BadRequestError` — conversation roles must strictly alternate user/assistant; AIDA message format not compliant with vLLM API
  - Escalated to Ryo + Matt (May 18) → connected to **Alex Albu (Senior Staff Engineer, Engineering)**
  - Alex had a call with Mohamed Biane, actively investigating
  - **Handoff done ✅ May 21:** email sent to Alex Albu, Mohamed Biane, Ryo, Thierry, Gilles Barthe
  
### 2. CNAM — Services PO blocked
~~SOW signed since May 5, but partner Purchase Order not yet issued~~
**→ Resolved ✅ — PS deal closed $44,625. Kick-off delivered May 21.**
- VDD Iceberg prototype (June) can now officially start

---

## 🟡 Active Accounts — Key Updates

### Crédit Agricole (Group)
| Entity               | Status                        | Next Step                                       |
| -------------------- | ----------------------------- | ----------------------------------------------- |
| **CAGIP**            | 🔴 AI demo May 29 at risk     | Unblock GCP + LLM before May 25                 |
| **EDFG/CASA**        | 🟡 $185K ARR pipeline, S2     | Move to S3 after June demo                      |
| **CA Assurance**     | 🟡 At risk — PS not started   | Engage before Accenture locks in BigQuery       |
| **CA Egypt**         | 🟢 Infatech (Starburst) favored — RFP review June 8 | Sizing workshop + Gilles comments before end of May |
| **CACIB ESG**        | 📋 Early stage                | Intro François Painlong → Arnaud de Valois      |
| **PS CAGIP $23,998** | S4 close June 18              | PO to receive — email agreement already in hand |

**CA Egypt update (May 19 — Gilles Barthe / Thierry call):**
- RFP presentations done: **Infatech** (Kafka + MinIO + Starburst + OpenShift) impressed CASA architects — aligned with group standards. **Boussma** (Denodo + Informatica, ETL-only, no streaming) viewed as old school. **Cloudera** eliminated (group contract in wind-down).
- Gilles positioned: use group contracts, converge on run/security, 8-year horizon requires modern stack. Starburst implicitly preferred by CASA.
- Decision timeline: Gilles sends written comments before end of May → session with CASA ~June 8 → procurement committees June–July.
- **Sizing gap to resolve:** Egypt wants 3 workers, Starburst estimated 5–6. Propose T-shirt sizing workshop with 3-year budget projection.
- New CASA contacts: **Jean-Louis Deville** + **Guillaume Patou** (architects) — Thierry sending User Club June 9 invitations.

### BNPP Group
- **PA3i AIDA PoC**: Kicked off, cluster shared with FRESH — agentic enterprise use case with Emmanuel Salzard to watch
- **FRESH**: Power BI unblocked, AIDA demo well received. David Pédussaut wants to double platform capacity for 2027. Budget deadline **May 27** with Cyrille.
- **BCEF PS**: $25,500 signed — engagement to kick off. Internal sync in progress.
- **Fortis**: ⚠️ Denodo risk — exploring cheaper alternative. Needs monitoring.
- **MarTech / Adobe (Thierry Laborde)** — S2-Scope, close July 24 — fait partie de l'expand de licence global BNPP (pas un deal standalone). Starburst as data gateway (mTLS/Apigee/Private Link) pour 6 entités. Architecture validée, docs envoyés à Dominique DO le 28 avril. Pending: CDF (cybersec) sign-off + revue architecture (Dominique DO + Nabil + Duhaillon). Aucune deadline côté BNPP confirmée.

### CNAM
- **PS deal closed $44,625 ✅ — kick-off May 21** (Ravidhu engaged)
- SOW scope: **Architecture Assessment** + **Usage Pattern Review** + Service Credits — running in parallel
- Pre-workshop with Joyce Lambert (Soprasteria pipeline owner): **Tuesday May 27, 16h** — Ravidhu
- First Discovery Workshop: **Tuesday June 2, 16h** — Clément + architects + Ravidhu/Lucie
- Weekly standup: **Thursdays 15h, 30 min** — Lucie to send invite
- 🟡 **Projet Matisse signal** — new independent Starburst cluster, Starburst retained ✅. Still pre-project (architecture + business discussions ongoing). Loop in Pascal + Thierry before contractualization.
- DMEX still blocked by Kerberos certificate (Stéphane Henry — resolution targeted week of May 18, still open)
- Iceberg prod workshop delivered May 12 with Clément + Christian ✅
- VDD Iceberg prototype (June) unblocked — can now start officially

### INCA
- Onboarding near-closure (end of May)
- SMDS incremental script → redirected to Claranet (email sent today to Stéphane De Graeve)
- Kerberos ENG-1682: ✅ PR merged by Song Gao — ODBC v3 Linux non-forwardable ticket fix. Nightly build incoming. INCA stays on v2 in the meantime (extension secured).

### Harmonie Mutuelle *(new account — opened May 21)*
- Existing Starburst customer. AE: Christophe Xavier (new AE replacing Thierry).
- **Inbound May 12** — Mathieu WINGEL (Responsable ETL & Outils) wants to interface Apache Superset with Starburst — potential PS engagement.
- Christophe Xavier proposed a joint scoping call with Pascal — no availability confirmed from Mathieu yet.
- **User Group relance sent May 21** to 5 contacts — no RSVP yet.
- **Next step:** Confirm Superset scoping call with Mathieu WINGEL.

### Thales *(new account — opened May 12)*
- Thomas Delavallade — Data/AI technical lead, Thales Services Numériques
- Already using Trino (CAST platform, Ministry of Defense)
- Strong appetite for Starburst vs. OSS Trino + sovereign AIDA use case
- **Next step:** architect deep-dive early June + User Club invitation June 9

### iMSA *(POC via Sopra Steria)*
- Installation phase April 4 – May 22 — ongoing
- Competition: Starburst vs. Denodo vs. OSS Trino
- Testing July. ~67% win probability.

### Société Générale *(existing customer — $200K ARR)*
- **SG Assurance** is the 2026 priority entity — re-engaged May 18 with Christophe Xavier (AE)
- Use case: **~600 ingestion jobs/day** (Oracle, S/400 → Snowflake) + permanent federation layer for on-prem data that can't migrate
- Pascal proposed Starburst as **migration gateway** (decouple Lucide → Snowflake progressively, use-case by use-case)
- POC approach: free if demonstrates footprint growth; otherwise PS-billed
- **Next step:** Scoping session early June — Taki Kadiri, Damien Petithory, Pascal, Christophe, Mathieu Bolloré + Venkata (GTE architects for group validation)

---

## 📦 Commercial Pipeline

| Account      | Deal                       | ARR/TCV      | Stage        | Close             |
| ------------ | -------------------------- | ------------ | ------------ | ----------------- |
| CA CAGIP     | PS Architecture            | $23,998      | S4           | June 18           |
| CA EDFG/CASA | SEP Expansion              | $185,000 ARR | S2           | Sept. 1           |
| BNPP ITG     | License Expand (groupe)    | $185,000 ARR | S2           | July 24           |
| BCEF         | PS Architecture Assessment | $25,500 TCV  | ✅ Closed     | Signed May 19     |
| CNAM         | Services                   | $44,625 TCV  | ✅ Closed     | Kicked off May 21 |
| iMSA         | New logo                   | $185,000 ARR | POC          | Nov. 25           |
| Thales       | New logo                   | TBD          | S1 Discovery | —                 |

---

## 🚧 Blockers — Potential Escalation

| Blocker                            | Account  | Ask                                                                     |
| ---------------------------------- | -------- | ----------------------------------------------------------------------- |
| AIDA/vLLM conversation roles error | CAGIP    | Alex Albu (Engineering) investigating — resolution needed before May 26 |
| ~~Partner PO not issued~~          | ~~CNAM~~ | ✅ Resolved — kicked off May 21                                          |
| Fortis → Denodo risk               | BNPP     | Competitive pricing support                                             |
| ~~ENG-1682 Kerberos~~              | ~~INCA~~ | ✅ PR merged (Song Gao) — nightly build incoming, INCA to validate       |

---

## 📣 Marketing & Visibility

- **SantExpo Paris** ✅ — May 20-21, PMSI + AIDA demo delivered
- **Data Sovereignty Tribune** ✅ — Approved and submitted
- **ITforBusiness interview** ✅ — Conducted May 4, publication upcoming
- **User Club June 9** — Invitations to send (Thales, CNAM, CA...)
- **CAP IT Tech Impulse Podcast** — Published June 2

---

## 🎯 Focus for the Next 2 Weeks

> ⚠️ **OOO May 22–28** — Pascal on vacation. Back May 29.

> 🔴 **Critical overlap: CAGIP demo is May 29 (return day).** Handoff to Mohamed + Gilles + Alex Albu fully done. Engineering owns the blocker.

**Before leaving today (May 21):**
1. **CAGIP:** Handoff done ✅ — Alex Albu investigating, Mohamed + Gilles informed. Follow up with Alex by EOD if no signal.
2. **BCEF PS:** Confirm kick-off logistics with Ravidhu + Pierre Bajac.
3. **Thales:** Send User Club June 9 invitation.

**On return (May 29 +):**
1. **CAGIP (May 29):** Attend or debrief end-of-sprint demo — assess next steps toward Agentic license expansion.
2. **CA Egypt:** Review Gilles' written comments (due end of May) + prepare June 8 session with CASA.
3. **SG Assurance:** Schedule scoping session early June (Taki, Damien, Christophe).
4. **User Club June 9:** Final prep — CA, CNAM, Thales, BNPP contacts.

---

*Pascal Gasp — SE South EMEA · Sources: account notes + Gmail emails May 2026*
