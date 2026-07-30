Date: July 16, 2026
_(Last 1:1: July 9, 2026 — 7 days)_

---

## 🟢 Wins Since Last 1:1

- **IMSA — Informix connector v1.6.1 validated** ✅ (July 16) — Root cause found: Starburst generated 3-part identifiers (`"syn11"."inf11adm"."table"`) rejected by Informix. Wrapper v1.6.1 deployed by Sopra Steria — SELECT + JOINs working. **Real competitive differentiator vs Dremio**: Dremio requires CData driver + DRDA listener activation server-side — IMSA explicitly refused. Our wrapper works with existing onsoctcp setup, zero server-side changes.
- **IMSA — Business workshops launched** ✅ (July 16) — First business workshop with IMSA business team today. 2 additional sessions already scheduled: July 21 and July 23. POC shifting to business validation phase.
- **BNPP BCEF — Audit completed + POC planning confirmed** ✅ (July 10) — Architecture assessment finalized. Findings applicable to other BNP entities. POC planning phase launched, target mid-September. MarTech POC (Adobe Analytics → Starburst via APIM/mTLS) progressing — senior sponsorship confirmed, results will drive rollout to Arval, Factor and other entities.

---

## 🔴 Top of Mind — Urgent

### 1. CA Egypt — CZ Committee July 27 + OFs mismatch (**11 days**)

Call with Moustafa (InfaTech) July 10. Key updates:
- **Tech stack locked**: Starburst is the mandatory tool for CA Egypt data lakehouse — zero tech risk
- **Negotiation in rounds**: 1st round done (~$2.2M proposal), 2nd round week of July 14, more rounds possible. Bank budget estimated ~$1.4–1.5M
- **CZ committee July 27**: bank must finalize vendor by this date (project deadline Jan 1, 2028, committed to CA Group CEO)
- **PO timeline**: decision July 27 → CAE PO to InfaTech in 2–3 weeks (~mid-August) → InfaTech PO to Starburst in 3–5 days

⚠️ **OF mismatch**: our OFs (Q-17254/Q-17255) expire July 31 but the actual PO won't arrive until mid-August. **OFs need to be extended.**

**Action:** Thierry to extend OFs beyond July 31 — no point letting them expire when deal is confirmed and PO is 2–3 weeks out post July 27 decision.

### 2. BNPP — SAS Connector POC blocker

Dominique Dao was supposed to confirm NAS/bank share availability for K8s PVC mount by **July 11** — no update received.

**Action:** Chase Dominique this week. Also need to involve APIM/Apigee team to design mTLS auth flow (MarTech POC).

### 3. Harmonie Mutuelle — Renewal October 2026

~$70K ARR at risk. Hors-prod upgrade not yet triggered — only lever against Pinot (maintained politically by Director Franck).

**Action:** Trigger hors-prod upgrade this week — window is closing.

---

## 🟡 Active Accounts — Key Updates

### iMSA

- Informix: ✅ unblocked, v1.6.1 validated. Business workshops: today + July 21 + July 23.
- CDP/Kerberos: first SELECT working. Open: `hdfs-site.xml` for HA hostname resolution (Clément), flux K8s→CDP (Nicolas), CDP access strategy (impersonation vs service account — not yet decided).
- Competition: Dremio + Denodo POCs planned Sept–Oct — momentum to maintain.

### Crédit Agricole

| Entity | Status | Update |
|---|---|---|
| **CAGIP** | 🟢 PS active | Intervention started mid-July. Commercial extension H2 (300 Elite + 1500 vCPU) + Stargate GCP — Gilles Barthe driving. |
| **EDFG/CASA** | 🟡 $185K pipeline | Build rush June→Dec 2026 — Arnaud de Valois maturing data domain / Stargate use cases. |
| **CA Egypt** | 🔴 CZ committee Jul 27 | Tech confirmed (Starburst mandatory). Nego rounds in progress (~$2.2M → ~$1.4M budget). Decision Jul 27 → PO mid-August. ⚠️ OFs expire Jul 31 — need extension. |

### BNPP Group

| Entity | Status | Update |
|---|---|---|
| **BCEF** | 🟢 POC planning | Audit done. PA3i pending (HMS + Cloud Management). MarTech POC (mTLS/APIM) in progress. DataStage perf review in 2 weeks. Target: mid-Sept. |
| **PA3i AIDA PoC** | 🟢 Active | BCEF waiting on PA3i to unblock HMS upgrade — dependency. |
| **Cardif** | 🟡 Blocked | Olivier Besnard still unanswered — needs sync before CoPil. |

### MGEN

- July 10 call with Adrien Blind (Head of Data & AI) — discovery call, KT to Philippe Boukaka complete.
- Greenplum EOL 2028 + BigQuery CIO pushback = window.
- Next: joint meeting with Architecture + CCOE (Cédric Romero, Mathieu Goulin — Sacha to engage).

### Caisse des Dépôts *(New prospect)*

- July 10: Cloudera discovery questionnaire sent to Guillaume Charrasse.
- Stack: Cloudera Impala + Hadoop + Dataiku (GPU/Outscale) + Dremio.
- Next: September meeting with TCO/ROI framing.

### CNAM

- Architecture committee July 7 — outcome to confirm with Stéphane Henry.
- Matis project: RLS/masking + SSO LemonLDAP — scoping ongoing.
- PS delivery (Ravidhu/Lucie) active.

### Geodis

- New licence with Portal features to generate — open action.

---

## 📦 Commercial Pipeline

| Account | Deal | ARR/TCV | Stage | Close |
|---|---|---|---|---|
| CA CAGIP | PS + Agentic tier amendment | PS active · extension TBD | In progress | — |
| CA EDFG/CASA | SEP Expansion | $185,000 ARR | S2 | Dec 2026 |
| CA Egypt | New logo | $878K TCV | Nego rounds — CZ Jul 27 🔴 | **Aug mid** (PO) |
| CNAV | New logo | TBD | Post-demo | — |
| iMSA | New logo | ~$185,000 ARR | POC — business phase | Dec 2026 |
| MGEN | New logo | ~$185,000 ARR | S1 | Dec 2026 |
| Caisse des Dépôts | New logo | TBD | Qualification | Sept 2026 |
| Harmonie Mutuelle | Renewal | ~$70K | Retention 🔴 | Oct 2026 |
| Carrefour Brazil | Renewal FY27 Q4 | $22,869 | 🔴 Churn risk | Dec 2026 |

---

## 🚧 Blockers

| Blocker | Account | Ask |
|---|---|---|
| OFs expiring Jul 31 but PO not before mid-Aug | CA Egypt | Thierry to extend OFs — mismatch with actual PO timeline |
| SAS connector: NAS/PVC availability | BNPP | Dominique Dao — due Jul 11, no update |
| BCEF: PA3i HMS + Cloud Management | BNPP BCEF | Client-side — Christophe monitoring |
| BCEF: APG config files not deployed | BNPP BCEF | APG team — POC blocked without it |
| Cardif unanswered | BNPP Cardif | 2+ unanswered emails |
| Geodis Portal licence | Geodis | Generate new licence |
| HM hors-prod upgrade not triggered | Harmonie Mutuelle | Pascal to initiate this week |

---

## 🎯 Focus for the Next 2 Weeks

1. **IMSA (July 21 + 23):** Business workshops — transition from technical to business use case validation.
2. **CA Egypt (Jul 27 CZ committee):** Tech confirmed. Extend OFs before Jul 31 — PO not before mid-August. Thierry monitors negotiation rounds.
3. **Harmonie Mutuelle:** Trigger hors-prod upgrade — last lever before October renewal.
4. **BNPP BCEF:** Chase APIM team on mTLS design. Confirm Dominique on SAS NAS availability.
5. **MGEN:** Sacha to engage CCOE (Romero + Goulin) — required before joint meeting with Adrien Blind.
6. **Caisse des Dépôts:** Build TCO framing for September meeting.

---

*Pascal Gasp — SE South EMEA · Sources: account notes July 9–16, 2026*
