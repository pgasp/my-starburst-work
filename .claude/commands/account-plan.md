---
name: account-plan
description: >
  Generate a full account plan combining stakeholder & deal qualification, project vision, and
  Command of the Message framing — with a Starburst-branded PowerPoint presentation.
  Triggers on: "create an account plan", "generate an account plan", "account plan for X",
  "prepare the account plan", "make an account plan for", "build an account plan".
---

# Account Plan Generator

Produce a complete account plan for a named account combining stakeholder & deal qualification,
a project vision (current delivery state, roadmap, milestones), and Command of the Message.
Sourced from the Obsidian vault, Glean, and web research.
Output: a Markdown note + a Starburst-branded PPTX saved in `account/<Account>/`.

**Output language: French by default (customer files); write in English only if Pascal explicitly asks for an English version.** The template's section headings are kept as-is.

---

## Step 1 — Identify the account

Extract the account name from the user's message. If ambiguous or missing, ask.

---

## Step 2 — Gather intelligence (run all in parallel)

### 2a — Vault (local)
- Read `account/<Account>/<Account>.md` (fiche: ARR, statut, AE, renouvellement, contacts)
- Read all meeting notes in `account/<Account>/` dated within the last 90 days (files matching `YYYY-MM-DD - *.md`)
- Also scan subfolders (e.g. `account/BNPP/CARDIF/`)

### 2b — Glean (internal signals)
Search Glean with these queries **in parallel**:
- `"<Account> Starburst"` — Chorus summaries, SFDC tasks, internal notes
- `"<Account> renewal"` or `"<Account> renouvellement"` — commercial signals
- `"<Account> champion"` or `"<Account> sponsor"` — stakeholder mapping

Use both `search` and `chat` tools. Extract: key contacts, open risks, executive signals, PS engagements, competitive mentions.

### 2c — Web research (company strategy)
Run WebSearch queries **in parallel**:
- `"<Account> annual report 2024 2025 strategy"` or `"<Account> rapport annuel stratégie"`
- `"<Account> digital transformation data strategy"`
- `"<Account> CTO CDO data news 2025 2026"`

Extract: company strategic priorities, data/AI initiatives, org changes, regulatory pressures, stated investments. Cite sources with URLs.

---

## Step 3 — Qualification & Stakeholders

Synthesize all gathered intelligence. Be specific — use numbers, names, and dates from the vault.
Flag gaps explicitly (e.g. "⚠️ Economic Buyer not confirmed").

| Dimension | What to fill |
|---|---|
| **Business Value** | Quantified impact: cost saved, time reduced, risk avoided, revenue enabled. Use Before/After numbers where possible. |
| **Economic Buyer** | Who has budget authority? Name, title, confirmed or inferred. Relationship status with Pascal/Thierry. |
| **Decision Process** | Steps to purchase: internal approvals, steering committee, IT architecture board, procurement, legal. Timeline. |
| **Procurement Path** | Direct, via partner, public tender. Signature authority. Known legal/security gates (HDS, RGPD, SecNumCloud…). |
| **Pain Points** | Specific, confirmed pain points (quotes from meeting notes preferred). Link each pain to a consequence of inaction. |
| **Champion(s)** | Internal advocate(s): name, role, motivation, level of influence. Can they sell internally? |
| **Competition** | Named alternatives: Denodo, Dremio, Trino OSS, Snowflake, etc. Their positioning and how Starburst counters each. |

**Stakeholder color-coding convention** — apply consistently across sections and slides:
- 🟢 Champion / Engaged — actively supports Starburst, can sell internally
- 🟡 Neutral / To convince — aware but not committed, needs nurturing
- 🔴 Risk / Blocker — opposed, skeptical, or controls a gate (procurement, security, competing vendor)

---

## Step 3b — Book of Business

Build a financial snapshot of all active contracts. Source from vault fiche (`<Account>.md`) and Glean SFDC. One row per entity.

| Entity | ACV | Renewal Date | Partner | vCPU | Status |
|---|---|---|---|---|---|
| <Entity> | $xx,xxx | YYYY-MM-DD | Direct / <Partner> | xxx | ✅ On-track / ⚠️ At risk / 🔴 URGENT |

Flags to apply automatically:
- 🔴 URGENT — renewal within 90 days
- ⚠️ At risk — usage logs missing, no recent activity, or known competitive threat
- 📈 Expansion in progress — upsell or new use case being scoped

---

## Step 3c — Pipeline

List all identified upsell, new logo, and expansion opportunities with estimated ARR. Source from vault meeting notes and Glean.

| Opportunity | Type | Est. ARR | Stage | Next Action |
|---|---|---|---|---|
| <Entity> expansion | Upsell / New logo / New entity | $xx,xxx | Qualification / POC / Negotiation | <concrete next action> |

If no ARR estimate is available, write "To qualify" — do not invent numbers.

---

## Step 4 — Project Vision

Synthesize the technical delivery picture — separate from MEDDPICC qualification. This is
the "where do we actually stand" section that grounds the account plan in reality.

### 4a — Customer Journey Position
Place the account on the Starburst maturity journey:
```
[1] Fragmented Data  →  [2] Federation / Virtualisation  →  [3] Semantic Layer  →  [4] Data Products  →  [5] AI Agents
```
Mark current phase, target phase (12 months), and any phases already completed.

### 4b — Active Projects
List every technical project currently in flight or planned. For each:

| Project | Phase | Owner (customer) | Status | Target date |
|---|---|---|---|---|
| <project name> | POC / Pilot / Prod / Expansion | <name> | On track / At risk / Blocked | <date> |

Use meeting notes and Glean to fill this — do not invent projects.

### 4c — Key Milestones
Next 3–5 concrete milestones that define progress. Format:
- `[date] <Milestone>` — e.g. `[2026-06-09] Data Nova — customer presents live use case`
- Flag dependencies between milestones

### 4d — Success Criteria
How do Pascal and the customer define success for the current phase? Use the customer's
own language from meeting notes where available. Distinguish:
- **Technical win criteria** (e.g. "query latency <2s on 10TB federated join")
- **Business win criteria** (e.g. "business team autonomously creates 3 data products")

### 4e — Technical Risks & Blockers
List open risks that could delay delivery or kill the project. For each:
- Risk description
- Impact (High / Medium / Low)
- Mitigation / owner
- Status (Open / In progress / Resolved)

### 4f — SA Track

List all active technical workstreams owned or co-owned by Pascal (SA). This section is mandatory — it makes the SA's contribution visible and surfaces delivery risks early.

| Workstream | Phase | Customer contact | Open blocker | Notes |
|---|---|---|---|---|
| <workstream name> | Architecture / POC / Deployment / Prod support | <name> | <blocker or "None"> | <link to meeting note if relevant> |

Also capture:
- **Architecture decisions in flight** — design choices pending customer validation
- **PS engagements** — active or requested Professional Services days, owner, timeline
- **Technical dependencies on Starburst product** — known product gaps, ENG tickets, workarounds in place

---

## Step 5 — Command of the Message framing

Structure the value narrative using these four elements:

### Before scenario
Current state — what pain looks like today. Use customer's own language from meeting notes.
Example: "Today, data teams spend 3 weeks per quarter reconciling reports across Synapse, Oracle, and Power BI, with no single version of truth."

### After scenario (with Starburst)
Target state — measurable improvement. Use quantified metrics.
Example: "With Starburst, analysts query across all sources in real time with a single SQL interface, eliminating ETL pipelines and cutting report delivery from weeks to hours."

### Required Capabilities
What the customer needs Starburst to do technically to achieve the After state.
Format: bullet list, each tied to a specific Starburst feature.
Example:
- Federate Oracle + Iceberg/S3 + Synapse without data movement → Starburst connectors + Trino MPP engine
- Enable Power BI DirectQuery at scale without Synapse → Starburst JDBC/ODBC + materialized views
- Enforce row-level security per business unit → RBAC/ABAC + data masking

### Positive Business Outcomes (PBOs)
Business-level results the customer achieves. Frame in the customer's strategic language.
- Cost: "Eliminate €300k/year Synapse spend"
- Speed: "Deliver new data products in days, not months"
- Risk: "Enforce data residency compliance across all queries automatically"
- AI: "Unlock conversational AI on federated data (AIDA) without moving data to a central lake"

### Negative Consequences of Inaction
What happens if they do nothing or choose an inferior solution.
- "Synapse costs continue to grow with BI user adoption"
- "Migration risk from an uncontrolled BO→Power BI cutover without a semantic layer"
- "Lock-in to a proprietary warehouse prevents hybrid/on-prem repatriation"

---

## Step 6 — Action Plan (30/60/90 days)

Define concrete next steps across three horizons. Each horizon must cover both the
**commercial track** (MEDDPICC progression) and the **technical/delivery track** (project milestones).

| Horizon | Commercial track | Technical / Delivery track |
|---|---|---|
| **30 days** | Confirm key stakeholders, clarify decision process, align on scope and success criteria | Unblock current technical blocker, deliver next milestone, align on success criteria with technical team |
| **60 days** | Deliver architecture proposal, get technical win, present ROI to Economic Buyer | Complete PoC or pilot phase, validate success criteria with business users, identify next use case |
| **90 days** | Address procurement path, respond to security/legal gates, negotiate commercial terms | Reach production milestone or expand to new team/entity, document lessons learned |

Populate each cell with account-specific actions from the intelligence gathered. No generic placeholders.

---

## Step 7 — Save Markdown account plan

Save the full analysis to:
```
account/<Account>/YYYY-MM-DD - Account Plan.md
```

Use this structure:
```markdown
# Account Plan — <Account>
_Généré le YYYY-MM-DD | AE: <AE> | SA: Pascal Gasp_

## Company Context
<Strategic priorities from web research — with source URLs>

## Book of Business
<Table: Entity | ACV | Renewal Date | Partner | vCPU | Status>

## Pipeline
<Table: Opportunity | Type | Est. ARR | Stage | Next Action>

## Qualification & Stakeholders
### Business Value
### Economic Buyer
### Decision Process
### Procurement Path
### Pain Points
### Champion(s) — 🟢🟡🔴
### Competition

## Project Vision
### Customer Journey Position
<Journey stage diagram with current and target phase marked>

### Active Projects
<Table: Project | Phase | Owner | Status | Target date>

### Key Milestones
<Dated milestone list>

### Success Criteria
<Technical win criteria + Business win criteria>

### Technical Risks & Blockers
<Table: Risk | Impact | Mitigation | Status>

### SA Track
<Table: Workstream | Phase | Customer contact | Open blocker | Notes>
<Architecture decisions in flight>
<PS engagements>

## Command of the Message
### Before
### After
### Required Capabilities
### Positive Business Outcomes
### Negative Consequences of Inaction

## Action Plan
### 30 days
### 60 days
### 90 days
```

---

## Step 8 — Generate PPTX presentation

After saving the Markdown, generate a Starburst-branded PowerPoint using
`~/Documents/Obsidian/Work/template/2025_Starburst_Brand_Template.pptx` as the base.

Save to: `account/<Account>/YYYY-MM-DD - Account Plan - <Account>.pptx`

Write and execute the following Python script via Bash (fill `CONTENT` dict with actual
extracted data before running):

```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import copy, datetime

TEMPLATE = "/Users/pascal.gasp/Documents/Obsidian/Work/template/2025_Starburst_Brand_Template.pptx"
OUTPUT   = "account/<Account>/YYYY-MM-DD - Account Plan - <Account>.pptx"

# Layout indices (from template inspection)
L_TITLE      = 0   # TITLE
L_SECTION    = 1   # SECTION_HEADER (dark, with subtitle)
L_BODY_DARK  = 5   # TITLE_AND_BODY_1_1_1
L_BODY       = 6   # TITLE_AND_BODY
L_TWO_COL    = 9   # TITLE_AND_TWO_COLUMNS
L_THREE_COL  = 7   # TITLE_AND_TWO_COLUMNS_2_1_1 (3 cols)
L_THANKS     = 34  # 1_Thank You

def add_slide(prs, layout_idx):
    layout = prs.slide_layouts[layout_idx]
    return prs.slides.add_slide(layout)

def set_text(slide, placeholder_idx, text, bold=False, size=None):
    try:
        tf = slide.placeholders[placeholder_idx].text_frame
        tf.clear()
        p = tf.paragraphs[0]
        run = p.add_run()
        run.text = text
        if bold:
            run.font.bold = True
        if size:
            run.font.size = Pt(size)
    except (KeyError, IndexError):
        pass

prs = Presentation(TEMPLATE)
# Remove template example slides — keep only slide masters/layouts
for _ in range(len(prs.slides)):
    rId = prs.slides._sldIdLst[0].rId
    prs.part.drop_rel(rId)
    del prs.slides._sldIdLst[0]

# --- Slide 1: Title ---
s = add_slide(prs, L_TITLE)
set_text(s, 0, "Account Plan\n<ACCOUNT_NAME>")
set_text(s, 1, "Pascal Gasp  |  <DATE>")

# --- Slide 2: Agenda ---
s = add_slide(prs, L_SECTION)
set_text(s, 0, "Agenda")
set_text(s, 1, "1. Company Overview\n2. MEDDPICC Analysis\n3. Project Vision & Roadmap\n4. Command of the Message\n5. Action Plan 30/60/90")

# --- Slide 3: Company Overview ---
s = add_slide(prs, L_BODY)
set_text(s, 0, "Company Overview")
set_text(s, 1, "<COMPANY_OVERVIEW>")

# --- Slide 4: Strategic Priorities ---
s = add_slide(prs, L_TWO_COL)
set_text(s, 0, "Strategic Priorities")
set_text(s, 1, "<STRATEGIC_PRIORITIES_LEFT>")
set_text(s, 2, "<STRATEGIC_PRIORITIES_RIGHT>")

# --- Slide 5: Book of Business ---
s = add_slide(prs, L_BODY)
set_text(s, 0, "Book of Business")
set_text(s, 1, "<BOOK_OF_BUSINESS>")

# --- Slide 6: Pipeline ---
s = add_slide(prs, L_BODY)
set_text(s, 0, "Pipeline FY27")
set_text(s, 1, "<PIPELINE>")

# --- Slide 7: Section — Qualification ---
s = add_slide(prs, L_SECTION)
set_text(s, 0, "Qualification & Stakeholders")
set_text(s, 1, "Business Value · Stakeholders · Decision Process · Pain Points · Competition")

# --- Slide 6: Business Value + Pain Points ---
s = add_slide(prs, L_TWO_COL)
set_text(s, 0, "Business Value & Pain Points")
set_text(s, 1, "📊 BUSINESS VALUE\n<BUSINESS_VALUE>")
set_text(s, 2, "🔥 PAIN POINTS\n<PAIN_POINTS>")

# --- Slide 9: Stakeholders + Decision Process ---
s = add_slide(prs, L_TWO_COL)
set_text(s, 0, "Stakeholders & Decision Process")
set_text(s, 1, "👥 STAKEHOLDER MAP\n🟢 Champion / Engaged\n🟡 Neutral / To convince\n🔴 Risk / Blocker\n\n<CHAMPION>")
set_text(s, 2, "🔄 DECISION PROCESS\n<DECISION_PROCESS>")

# --- Slide 8: Competition ---
s = add_slide(prs, L_BODY)
set_text(s, 0, "Competitive Landscape")
set_text(s, 1, "<COMPETITION>")

# --- Slide 10: Section — Project Vision ---
s = add_slide(prs, L_SECTION)
set_text(s, 0, "Project Vision & Roadmap")
set_text(s, 1, "Customer Journey · Active Projects · Milestones · Success Criteria · Risks")

# --- Slide 11: Customer Journey + Active Projects ---
s = add_slide(prs, L_TWO_COL)
set_text(s, 0, "Where We Are")
set_text(s, 1, "📍 CUSTOMER JOURNEY\n<JOURNEY_POSITION>\n\n[Federation] → [Semantic Layer] → [Data Products] → [AI Agents]")
set_text(s, 2, "🚧 ACTIVE PROJECTS\n<ACTIVE_PROJECTS>")

# --- Slide: Milestones + Risks ---
s = add_slide(prs, L_TWO_COL)
set_text(s, 0, "Milestones & Risks")
set_text(s, 1, "🏁 KEY MILESTONES\n<KEY_MILESTONES>")
set_text(s, 2, "⚠️ RISKS & BLOCKERS\n<TECHNICAL_RISKS>")

# --- Slide: SA Track ---
s = add_slide(prs, L_TWO_COL)
set_text(s, 0, "SA Track — Technical Workstreams")
set_text(s, 1, "🔧 ACTIVE WORKSTREAMS\n<SA_WORKSTREAMS>")
set_text(s, 2, "📋 PS ENGAGEMENTS & ARCH DECISIONS\n<SA_PS_AND_ARCH>")

# --- Slide 13: Section — Command of the Message ---
s = add_slide(prs, L_SECTION)
set_text(s, 0, "Command of the Message")
set_text(s, 1, "Before · After · Required Capabilities · PBOs · Negative Consequences")

# --- Slide 14: Before / After ---
s = add_slide(prs, L_TWO_COL)
set_text(s, 0, "Before / After Scenario")
set_text(s, 1, "⬛ BEFORE\n<BEFORE_SCENARIO>")
set_text(s, 2, "✅ AFTER (with Starburst)\n<AFTER_SCENARIO>")

# --- Slide 15: Required Capabilities + PBOs ---
s = add_slide(prs, L_TWO_COL)
set_text(s, 0, "Required Capabilities & Business Outcomes")
set_text(s, 1, "⚙️ REQUIRED CAPABILITIES\n<REQUIRED_CAPABILITIES>")
set_text(s, 2, "🎯 POSITIVE BUSINESS OUTCOMES\n<PBOS>")

# --- Slide 16: Negative consequences ---
s = add_slide(prs, L_BODY)
set_text(s, 0, "Negative Consequences of Inaction")
set_text(s, 1, "<NEGATIVE_CONSEQUENCES>")

# --- Slide 17: Section — Action Plan ---
s = add_slide(prs, L_SECTION)
set_text(s, 0, "Action Plan")
set_text(s, 1, "30 · 60 · 90 days")

# --- Slide 18: 30/60/90 ---
s = add_slide(prs, L_THREE_COL)
set_text(s, 0, "30 / 60 / 90 Day Plan")
set_text(s, 1, "<ACTION_30_COMMERCIAL>\n---\n<ACTION_30_TECHNICAL>")
set_text(s, 2, "<ACTION_60_COMMERCIAL>\n---\n<ACTION_60_TECHNICAL>")
set_text(s, 3, "<ACTION_90_COMMERCIAL>\n---\n<ACTION_90_TECHNICAL>")

# --- Slide 19: Thank You ---
s = add_slide(prs, L_THANKS)
set_text(s, 0, "Pascal Gasp")
set_text(s, 1, "<DATE>")

prs.save(OUTPUT)
print(f"Saved: {OUTPUT}")
```

**Before running the script**, replace every `<PLACEHOLDER>` with actual content derived from Steps 2–5. Newlines within a text block use `\n`. Keep each block concise (max 6 bullet points per placeholder) — slides must be readable.

New placeholders added:
- `<BOOK_OF_BUSINESS>` — one line per entity: "Entity | $ACV | Renewal | Partner | vCPU | ✅/⚠️/🔴"
- `<PIPELINE>` — one line per opportunity: "Opportunity | Type | Est. ARR | Stage"
- `<SA_WORKSTREAMS>` — active technical workstreams (Phase · Contact · Blocker)
- `<SA_PS_AND_ARCH>` — PS engagements + architecture decisions in flight

---

## Step 9 — Confirm to the user

Report:
- Markdown saved at: `account/<Account>/YYYY-MM-DD - Account Plan.md`
- PPTX saved at: `account/<Account>/YYYY-MM-DD - Account Plan - <Account>.pptx`
- Key qualification gaps flagged (⚠️ items)
- Suggested next action

---

## Edge Cases

| Situation | Behaviour |
|---|---|
| Account folder not found | Ask before creating |
| No meeting notes in last 90 days | Use all available notes + flag staleness |
| Glean returns no results | Proceed with vault + web; note gap |
| Web research returns no strategy info | Mark Company Overview as "À compléter" |
| python-pptx not installed | Run `pip3 install python-pptx` first |
| PPTX placeholder index mismatch | Catch KeyError silently; skip that placeholder |
| Economic Buyer not identified | Flag as ⚠️ gap — do not invent a name |
| Champion not confirmed | Distinguish "potential champion" from "confirmed champion" |

| Multiple sub-accounts (e.g. BNPP/CARDIF) | Ask which entity to focus on, or produce a group-level plan |
