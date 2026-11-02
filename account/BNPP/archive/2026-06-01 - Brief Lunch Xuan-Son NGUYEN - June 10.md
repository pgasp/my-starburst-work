# Brief — Lunch with Xuan-Son NGUYEN | June 10, 2026
*Prepared by Pascal Gasp & Thierry Salmon-Legagneur — June 1, 2026*

---

## Understanding Xuan-Son's Role

**CTO AI & IT Innovation, BNP Paribas Group**

Xuan-Son provides infrastructure and solutions that group entities deploy and operate. He does not have direct influence over implementation — that sits with the business units (Cardif, BCEF, etc.). His scope of responsibility includes:

- **PA3i**: the technical team within his direct organization, responsible for operating Starburst for the group (QaaS platform) — this is his team, not a business entity
- **SAS migration**: program managed by ITGA (IT Group Architecture), with Dominique DO (Data Architect, reporting to him) as the key influencer
- **Teradata**: in his domain of responsibility
- Data infrastructure standards for group entities

His lever: **validate platform choices, define group standards, allocate infrastructure resources**. He doesn't tell entities how to build — he decides what gets made available and under what conditions.

---

## What's Happening in the Entities

### Cardif and BCEF are independently building on Data Products

Both entities have engaged a Starburst Data Products strategy on their own initiative:

- **BCEF**: 6 months of active work, published internally on BNP intranet, onboarding 15+ applications simultaneously, building an internal data marketplace
- **Cardif**: integrating Data Products into their pipeline generator — the final step now creates a Dataset inside a documented Data Product (governance by design, not by audit)
- Both want to **share Data Products with each other** — cross-entity federation without ETL or data duplication

This movement comes from the business units, not from Xuan-Son. But he needs to know it: his entities are building on Starburst what they cannot do with any other solution.

### Martec — Starburst as a group-level program

Martec (Adobe program, sponsored by Thierry Laborde, BNP Group CEO-1) uses Starburst as the data gateway for Adobe marketing operations across retail entities. This is a group-level program — Starburst is structurally embedded across BNP Paribas.

---

## Key Risk — Fortis Is Leaving for Denodo

Fortis (BNP Paribas Belgium) has exited Starburst in favor of Denodo for its Data Marketplace project. The business argument: **Denodo is perceived as more user-friendly for creating data products** — a simpler self-service interface for business users in the build phase.

**Why this is Xuan-Son's problem:**

He is the guarantor of platform coherence across the group. If Fortis sets a precedent, other entities will ask the same question. The risk is not just commercial — it is a fragmentation of the group's data infrastructure across two incompatible stacks.

**The right framing:**

Denodo addresses the data product *creation* phase. But once data products exist, business users will want to query them, cross them, and power them with conversational AI — that's where Denodo stops. Starburst covers the full cycle: federation → creation → governance → AI consumption (AIDA).

What Fortis chose is the starting point. What Cardif and BCEF are building is the destination.

---

## Conversation Agenda — by Priority

### 1. AIDA — Roadmap & Vision (Central Topic)

PA3i operates Starburst for the group — the conversational agent POC is running inside Xuan-Son's direct team (Hamza CHTIOUI, PO; Toan, SA). This is not a pitch — it's a conversation about priority and direction.

**Questions to open:**
- What is his vision for deploying the conversational agent to group entities (Cardif, BCEF, others)?
- What is the target timeline?
- Is the current PA3i deployment model (custom Helm charts, light image) the main bottleneck slowing down new feature adoption?

**Emma's role here:** bring the product roadmap and direction from the CEO office. Key reference to use: **Bank of America** — conversational agent deployed at scale in a comparable banking environment. This is proof of what's possible.

### 2. SAS Migration + Connector + Teradata

**SAS:** ITGA program is active (Dominique DO, Xuan-Son's org). Cardif already has an LLM SAS→Python conversion tool in place. Pascal has suggested adapting it to generate PyStarburst directly. The **SAS connector** is the key lever — Emma can bring visibility on its status and roadmap.

**Teradata → BigQuery:** ⚠️ Accenture, funded by Google, has already approached Xuan-Son about migrating Teradata to BigQuery. This is a defensive situation.

Starburst's structural counter-argument:
- BigQuery = full migration to GCP, data movement, cloud lock-in, complete infrastructure overhaul
- BNP Paribas runs on **IBM Private Cloud** — a BigQuery migration means changing the entire infrastructure stack, not just the database
- Starburst = federation over the existing stack (Teradata stays in place), zero data movement, zero GCP lock-in, progressive transition with no operational risk

Accenture/Google are proposing a big bang. Starburst proposes a progressive path.

### 3. TCO Optimization of the PA3i Offering

PA3i rewrote the Starburst Helm charts and deploys a lightweight Starburst image for security reasons. The consequences:
- **High TCO**: the QaaS offering that PA3i bills back to entities is expensive to maintain
- **Complex architecture**: customizations create technical debt
- **Reduced agility**: integrating new Starburst features (AIDA updates, BIAC, etc.) takes significantly longer than with a standard deployment

**Xuan-Son's stated aspiration**: having Starburst available off-the-shelf on IBM Private Cloud, without the PA3i customization layer, to reduce TCO and regain feature agility.

**Emma's role here:** validate this aspiration constructively — not as a criticism of PA3i, but by showing that other major banks operate Starburst at scale without this level of customization. **Bank of America** is the reference. This conversation also opens the door to an **IBM + Starburst partnership** for an off-the-shelf offering on IBM Private Cloud — a conversation that only the CEO office can initiate at the right level.

---

## Key Contacts

| Name | Role | Note |
|---|---|---|
| **Xuan-Son NGUYEN** | CTO AI & IT Innovation, BNPP Group | Lunch host |
| **Dominique DO** | Data Architect (Xuan-Son's org) | Key influencer on SAS migration |
| **Cyrille Dupuydauby** | QaaS Service Offer Manager | Collects entity needs, defines QaaS pricing |
| **Hamza CHTIOUI** | PA3i — AIDA POC Product Owner | AIDA champion |
| **Toan (Khanh-Toan Tran)** | PA3i — Solutions Architect | AIDA POC SA |
| **Pierre Bajac** | Squad Socles Data, BCEF | BCEF PS contact — cautious |
| **Olivier Besnard** | IT Data & AI, Cardif | Cardif Data Products champion |
