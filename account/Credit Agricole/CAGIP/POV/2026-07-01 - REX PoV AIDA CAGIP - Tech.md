# REX — PoV AIDA CAGIP

_Pascal Gasp · July 1, 2026_

---

## At a Glance

> [!success] Demo delivered — May 29, 2026
> **130 participants** on Teams · BALE IV Corporate Credit Risk

| | |
|---|---|
| **Account** | Crédit Agricole — CAGIP (transverse IT entity, CA Group) |
| **Cluster** | On-prem Kubernetes · SEP 4.80 LTS · Agentic license |
| **LLM** | Self-hosted vLLM → Mixtral (blocked) → **GMA/Gemma** (final) |
| **Key people** | Mohamed Biane (CA champion) · Alex Albu (Engineering escalation) |

---

## Crédit Agricole — Our Positioning

CAGIP is the transverse IT entity of the CA Group — it builds and operates shared platforms for all business lines. A successful demo at CAGIP level is a direct path to group-wide adoption.

```mermaid
%%{init: {'theme': 'neutral', 'themeVariables': {'fontSize': '12px', 'lineColor': '#cccccc'}, 'flowchart': {'nodeSpacing': 50, 'rankSpacing': 120}}}%%
flowchart LR
    classDef hollow fill:#ffffff,stroke:#cccccc,color:#333333
    classDef center fill:#1a237e,stroke:#1a237e,color:#ffffff,font-weight:bold

    CASA("🟢  CASA") --- CAGIP
    CACIB("🟠  CACIB") --- CAGIP
    CATS("🟠  CATS") --- CAGIP
    CAA("⚪  CAA") --- CAGIP
    CACI("🔵  CACI") --- CAGIP
    CALF("⚪  CALF") --- CAGIP

    CAGIP(("⚙️ CAGIP")) --- AVEM("🟢  AVEM")
    CAGIP --- CAPS("🔵  CAPS")
    CAGIP --- LCL("⚪  LCL")
    CAGIP --- CAPFM("🟡  CAPFM")
    CAGIP --- CAE("🟢  CA Egypte")

    class CAGIP center
    class CASA,CACIB,CATS,CAA,CACI,CALF,AVEM,CAPS,LCL,CAPFM,CAE hollow

    linkStyle 0,1,2,3,4,5,6,7,8,9,10 stroke:#dddddd,stroke-width:1px
```

| | Status |
|---|---|
| 🟢 | Active / in progress |
| 🟠 | Mixed — some active, some on hold |
| 🔵 | Discovery phase |
| 🟡 | Snowflake lock-in — reversibility at stake |
| ⚪ | On hold |

> [!info] Positioning
> Our entry point is **CAGIP** through the **FLH initiative** (Gilles Barthe). A validated demo at squad level triggers interest across all CA Group entities — CASA teams already reached out after May 29.

---

## Objectives

> [!abstract] Goal
> Build a BALE IV Corporate Credit Risk demo on real bank data and showcase AIDA to **130 internal stakeholders** — with the objective of attracting new business lines within the CA Group.

- Demonstrate AIDA conversational on a real regulatory use case (BALE IV)
- Run a live session for the PI squads — 100 to 200 target audience
- Generate interest beyond CAGIP: CASA and other CA Group entities

---

## The Challenge: From DDL to Business-Ready AIDA

CAGIP provided a working data model — 7 Iceberg tables with real BALE IV data. But raw DDLs are not something AIDA can reason over effectively, and they are not something business users can have a meaningful conversation with.

> [!warning] The gap
> Raw physical schema (`det_exposure_id`, `pd_cpy_init`, `lgd_unsecured`, `ccf_calculated`) → **not interpretable** by a business analyst asking *"what are our top exposures in default?"*

> [!tip] How we bridged it
> The **Starburst Data Product** framework was the bridge. Using the `/starburst-demo` skill (Claude Code), we generated the full semantic layer — business views, column-level documentation, and sample AIDA questions — directly from the source DDLs.
>
>  **Mohamed had difficulty conceptualizing ** what a Data Product needed to contain. The generated YAML made it concrete **immediately and unblocked** the delivery.

AIDA needs **semantic context** to generate accurate, relevant SQL:
- Business-friendly view names and column descriptions
- Documented relationships between entities
- Sample questions that anchor the conversational scope

This is exactly what a **Data Product** provides — but building one from scratch on top of an unfamiliar model is non-trivial, especially under time pressure.

```mermaid
flowchart LR
    A["🗃️ Raw DDL — 7 Iceberg tables — technical column names"] -->|"❌ AIDA can't reason over this"| B["🔴 Gap — No semantic layer — No business context"]
    B -->|"Data Product"| C["📦 6 Business Views — documented columns — sample questions"]
    C -->|"✅ AIDA ready"| D["💬 Conversational text-to-SQL for business users"]
```

---

## What We Built

> [!info] Data Product — BALE IV Corporate Credit Risk
> Built on top of the existing CA data model: **7 source tables** (`iceberg.bale_iv_raw`) → **6 business views** exposed to AIDA
>
> `corp_exposure_detail` · `corp_calculation_detail` · `counterparty_profile` · `corp_mitigant_detail` · `exposure_counterparty_summary` · `corp_provision_detail`

| Source table | Description |
|---|---|
| `corp_det_exposure` | EAD, gross amounts, risk type |
| `corp_calculation` | PD, LGD, CCF, RW, solvency base |
| `corp_exposure_counterparty` | Join — exposures ↔ counterparties |
| `corp_mitigant` | Collateral and guarantees |
| `corp_counterparty_mitigant` | Join — counterparties ↔ collateral |
| `counterparty_data_vertical` | Internal/external ratings, country, default status |
| `corp_provision_exposure` | Provisions ↔ corporate exposures |


---

## Data Model

Logical relationships between the **6 Data Product views** exposed to AIDA — `b4-corp-credit-risk-data-product`, domain `BALE 4`.

```mermaid
%%{init: {'theme': 'neutral', 'useMaxWidth': true, 'er': {'fontSize': 11, 'diagramPadding': 8}}}%%
erDiagram
    corp_exposure_detail ||--o{ corp_calculation_detail : "det_exposure_id"
    corp_exposure_detail ||--o{ corp_provision_detail : "det_exposure_id"
    corp_exposure_detail ||--o{ exposure_counterparty_summary : "det_exposure_id"
    counterparty_profile ||--o{ exposure_counterparty_summary : "counterparty_id"
    counterparty_profile }o--o{ corp_mitigant_detail : "via counterparty_mitigant"
```

| View | Role | Key |
|---|---|---|
| `corp_exposure_detail` | Core entity — EAD, gross amounts, risk type | `det_exposure_id` |
| `corp_calculation_detail` | Prudential params per exposure — PD, LGD, CCF, RW | `det_exposure_id` |
| `corp_provision_detail` | Provisions linked to each exposure | `det_exposure_id` |
| `counterparty_profile` | Counterparty entity — ratings, country, default status | `counterparty_id` |
| `exposure_counterparty_summary` | Consolidated view — exposure + counterparty + rating | `det_exposure_id` + `counterparty_id` |
| `corp_mitigant_detail` | Collateral and guarantees linked to counterparties | `mitigant_id` |

---

## How It Went

```mermaid
timeline
    title PoV AIDA CAGIP — May / June 2026
    May 6       : 🚀 Kick-off
                : SEP deployment on-prem K8s
                : Agentic license + K8s secrets + proxy config
    May 13      : 🔴 Blocker identified
                : vLLM message format incompatibility
                : Data Product BALE IV built in parallel
    May 18      : 🔧 Engineering escalation
                : Ryo Komatsuzaki → Alex Albu
    ~May 27     : ✅ Resolution
                : Endpoint switch Mixtral → GMA/Gemma
                : Mohamed reconfigures + end-to-end validation
    May 29      : 🎯 Demo
                : 130 LPI participants on Teams
                : BALE IV text-to-SQL — strong reception
    June 1      : 📋 Post-demo sync
                : SEP 4.80 · Vault AppRole · Power BI · MCP
```

---

## Blockers

> [!danger] B1 — vLLM / AIDA message format incompatibility · *~2 weeks blocked*
> ```
> litellm.BadRequestError: Conversation roles must alternate user/assistant/user/assistant/...
> ```
> **Root cause:** AIDA sends system prompts. Mixtral via vLLM enforced strict user/assistant alternation — system prompts not supported. Not a Starburst bug: a model constraint.
>
> **Resolution:** Full endpoint switch → GMA/Gemma (internal CAGIP model supporting system prompts).
>
> **What extended the diagnosis:** CAGIP's LLM and data teams were siloed. Without access to vLLM logs, debugging was blind. Mohamed was the only person with visibility on both sides.

> [!warning] B2 — AIDA UI toggle bug
> System mode activation toggle was inverted in the interface. Fixed in SEP **4.80 LTS** — migrated before the demo.

> [!warning] B3 — Network proxy (504 timeouts)
> Proxy configured at the **connector level** (not global JVM variable) to avoid side effects on all Starburst connections.


---

## Outcomes

> [!success] What landed
> - **130 participants** — full PI squad coverage
> - Automatic generation of analysis angles beyond the initial question → standout moment for business users
> - Technical validation: **AIDA works on-prem with vLLM** when the model supports system prompts
> - Spontaneous interest from multiple **CASA teams** → potential group-level pipeline

> [!abstract] Scope reminder
> This demo showed **conversational chat on Data Products**
> Autonomous AIDA agent (with tools) = **next step**.

---

## Lessons Learned

> [!quote] Acknowledgements
> Special thanks to **Ryo Komatsuzaki**  for the fast escalation, and to **Alex Albu** for jumping on the call immediately and driving the LLM blocker resolution to the finish line.

### Technical

> [!tip] L1 — Validate LLM compatibility before committing to a date
> Test the endpoint with a minimal message **including a system prompt** before any date is set.

> [!tip] L2 — Require joint LLM log access from kick-off
> If LLM and data teams are siloed, make this a **non-negotiable prerequisite** before starting.

> [!tip] L3 
> - Ask proxy/firewall questions in **session #1**, not session #3
> - Start every PoV on the **latest available LTS**
> - Proxy config at connector level — never as a global JVM variable

---

### Process & Delivery

> [!tip] L5 — Qualify the technical champion in week 1
> Without Mohamed staying until 8pm the Friday before the demo, there would have been no demo.

> [!tip] L6 — 48h rule for engineering escalation
> Blocker unresolved after 48h → immediate escalation. We waited ~5 days.

> [!tip] L7 · L8 · L9
> - **Data Product = week 1 deliverable**, not week 3
> - Use `/starburst-demo` from kick-off — don't assume the client can model a DP alone
> - Progressive demo: **step 1 = DP chat · step 2 = AIDA agent** — keeps a fallback
