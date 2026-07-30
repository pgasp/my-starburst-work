Date: July 9, 2026
_(Last 1:1: July 2, 2026 — 7 days)_

---

## 🟢 Wins Since Last 1:1

- **IMSA — Informix connector unblocked** ✅ (July 8) — After 2 failed approaches (IBM native driver: regex rejection in SEP; CData: DRDA-only, not supported on IMSA server), built a custom JDBC wrapper (~4KB) that rewrites the URL scheme before delegating to the IBM driver. JAR published on GitHub, deployment instructions sent to Clément Boulay July 8, acknowledged. POC can now progress.
- **CAGIP — PO Professional Services signed** ✅ (July 8) — PS order confirmed. Intervention starts mid-July. Meeting July 7 with Gilles Barthe: 300 Elite + 1500 vCPU commercial extension plan confirmed for H2, Stargate GCP budget requested internally (response expected this week).
- **CNAV — First demo delivered** ✅ (July 3) — New prospect. 360° insured reconstitution (Oracle/Teradata/SAS/S3) + fraudulent document detection. Audience: Franck, David, Lionel. Demo built from scratch on warpspeed2.
- **Caisse des Dépôts — New account opened** ✅ (July 7) — First meeting with Guillaume Charrasse (sponsor), Cyrus Farokhinia, Djaffar Belaid. Context: 2 Cloudera/Impala clusters, upgrade in progress, evaluating decommission. Interest in TCO analysis + compute/storage decoupling. Next meeting: September.
- **MGEN — KT delivered + warm handoff** ✅ (July 7) — Account transferred to Philippe Boukaka. KT document produced from Yann Leglaud call (July 4). BigQuery not yet approved, CIO demanding business case on costs and reversibility. First call with decision maker Adrien Blind: **tomorrow July 10, 16h30**.
- **CCF / MyMoneyBank — OAuth PBI Desktop resolved** ✅ (July 7) — AADSTS650057 error fixed in session (missing Power Query for Excel as authorized client in Entra ID). PBI Desktop now operational on SIT cluster.
- **France Travail — Sizing qualification** ✅ (July 3) — Sizing questionnaire sent to Guillaume Brisard / Agathe Ravilly.

---

## 🔴 Top of Mind — Urgent

### 1. MGEN — Call Adrien Blind tomorrow July 10, 16h30

**Context:** New Head of Data & AI at MGEN (Groupe VYV, same group as Harmonie Mutuelle). First contact. Greenplum EOL 2028. BigQuery being considered but NOT yet approved — CIO wants a formal business case. This is the window.

**Objective:** Discovery only — understand data landscape, introduce Starburst via HM reference, set up joint meeting (Adrien + Yann + Philippe Caron + CCOE).

**Watch-out:** Do not go deep technically. Do not bypass CCOE (Cédric Romero, Mathieu Goulin) — Yann was explicit: mandatory.

### 2. IMSA — Kerberos workshop July 10, 10h–12h

**Context:** CDP/Kerberos connector workshop with anglophone Starburst consultant. Clément Boulay + Nicolas Lesueur attending.

**Action needed:** Confirm consultant availability today. _(Todo open)_

### 3. CA Egypt — OFs expiring July 31

**Context:** Two OFs sent June 25 (Q-17254 IDC / Q-17255 InfaTech). InfaTech recommended ($878K TCV vs $941K IDC — $63K cheaper over 3 years, local Egypt presence). Decision from Mohamed Gad Elnaggar needed before Jul 31.

**Action:** Thierry to chase — 22 days left.

### 4. CAGIP PS — Bon de Commande signature

**Context:** Thierry meeting Angel (CAGIP buyer) tomorrow July 11 to close the BdC signature + start commercial extension discussion (300 Elite + 1500 vCPU).

---

## 🟡 Active Accounts — Key Updates

### Crédit Agricole (Group)

| Entity | Status | Update |
|---|---|---|
| **CAGIP** | 🟢 PS signed | Starts mid-July. Gilles targeting Stargate on GCP (budget response this week). Commercial extension H2: 300 Elite + 1500 vCPU, Thierry closing BdC July 11. |
| **EDFG/CASA** | 🟡 $185K ARR pipeline | Build rush June→Dec 2026 — critical window. Arnaud de Valois (CASA) maturing data domain / Stargate use cases. |
| **CA Egypt** | 🔴 OFs expiring Jul 31 | InfaTech recommended. Thierry chasing Elnaggar. |
| **CA Assurance** | 🟡 Pipeline | Accenture/BigQuery risk. Gilles targeting GCP deployment end 2026. |

### iMSA

- Informix JDBC wrapper delivered July 8. Waiting on Clément (Artifactory) + Nicolas (keytab Kerberos).
- Kerberos workshop July 10.
- Sizing issue: 12 vCPU/64GB VMs — below recommended (32 vCPU). To raise.
- Competition: Dremio + Denodo POCs planned Sept–Oct — Starburst is first → momentum to maintain.

### Caisse des Dépôts *(New prospect)*

- First meeting July 7. Stack: Cloudera Impala, Hadoop, Dataiku (GPU / Outscale), Dremio.
- Explicit ask: TCO analysis (project + maintenance + team training).
- CDC will provide Cloudera metrics (CPU/RAM/usage) for sizing.
- Next step: September meeting with ROI/TCO, case studies.
- Account: **Thierry AE, Sacha SDR**.

### MGEN *(Handoff to Philippe Boukaka)*

- KT complete. Christophe Xavier AE, Sacha SDR.
- Key angle: Greenplum EOL 2028 + BigQuery CIO pushback = window.
- July 10 call with Adrien Blind → then joint meeting with Architecture + CCOE.

### BNPP Group

| Entity | Status | Update |
|---|---|---|
| **PA3i AIDA PoC** | 🟢 Active | Kick-off with Hamza + Toan — to launch |
| **BCEF** | 🟢 Assessment delivered | ITG meeting to schedule mid-July (WLM + FTE + bucket migration) |
| **Cardif** | 🟡 Blocked | Olivier Besnard still unanswered — urgent before CoPil |
| **CIB** | 🟡 New | Presentation July 6 |

### CNAM

- Architecture committee July 7 happened (confirm outcome).
- Matis project (medical data, RLS/masking, SSO LemonLDAP): scoping in progress.
- PS delivery ongoing (Ravidhu / Lucie): Architecture Assessment + Service Credits.

### Harmonie Mutuelle

- Renewal October 2026. ~$70K at risk.
- Plan: hors-prod upgrade → vanilla benchmark → WarpSpeed comparative test.
- Pinot competitor maintained politically by Director Franck — hors-prod POC is the only lever.

### Geodis

- July 2 meeting on vCPU consumption + Portal license. New licence with correct Portal features to generate.

---

## 📦 Commercial Pipeline

| Account | Deal | ARR/TCV | Stage | Close |
|---|---|---|---|---|
| CA CAGIP | PS + Agentic tier amendment | PS signed · extension TBD | In progress | — |
| CA EDFG/CASA | SEP Expansion | $185,000 ARR | S2 | Dec 2026 |
| CA Egypt | New logo | $878K TCV | OFs out 🔴 | Jul 31 expiry |
| CNAV | New logo | TBD | Post-demo | — |
| iMSA | New logo | ~$185,000 ARR | POC | Dec 2026 |
| MGEN | New logo | ~$185,000 ARR | S1 | Dec 2026 |
| Caisse des Dépôts | New logo | TBD | Qualification | Sept 2026 |
| Harmonie Mutuelle | Renewal | ~$70K | Retention 🔴 | Oct 2026 |
| Carrefour Brazil | Renewal FY27 Q4 | $22,869 | 🔴 Churn risk | Dec 2026 |

---

## 🚧 Blockers

| Blocker | Account | Ask |
|---|---|---|
| CA Egypt OFs expiring Jul 31 | CA Egypt | Thierry to chase Elnaggar — 22 days |
| Informix: Clément must upload JAR to Artifactory | iMSA | Client-side action — follow up |
| Kerberos keytab not delivered | iMSA | Nicolas Lesueur — follow up this week |
| Cardif unanswered | BNPP Cardif | 2 unanswered emails — sync before CoPil |
| Geodis Portal licence | Geodis | Generate new licence with Portal features enabled |
| CNAM demo outcome | CNAM | Architecture committee July 7 — confirm next step with Stéphane Henry |
| MGEN CCOE not engaged | MGEN | Sacha to reach out to Cédric Romero + Mathieu Goulin before joint meeting |

---

## 🎯 Focus for the Next 2 Weeks

1. **MGEN (July 10):** Discovery call with Adrien Blind — introduce via HM reference, set up joint meeting. Follow up with Sacha on CCOE outreach.
2. **IMSA (July 10):** Kerberos workshop — confirm consultant. Monitor Clément on Artifactory + catalog-values.yaml.
3. **CA Egypt (by Jul 31):** Decision needed — Thierry chasing Elnaggar. Prepare to adjust OF if needed.
4. **CAGIP PS (July 11):** Thierry closes BdC with Angel — intervention starts mid-July.
5. **Harmonie Mutuelle:** Trigger hors-prod upgrade — only lever against Pinot before October renewal.
6. **BNPP BCEF:** Schedule ITG meeting mid-July (Hamza + PA3i + Ravidhu).
7. **Caisse des Dépôts:** Prepare TCO framing and case studies for September.

---

*Pascal Gasp — SE South EMEA · Sources: account notes July 2–9, 2026*
