# Starburst Corporate Pitch — Justin Borgman
*2026-06-29 — préparation pitch corpo / certification*
*Source slide : "Engineering the AI Leap" — keynote Justin Borgman*

---

## Q&A — Réponses travaillées

### Step-function change vs incremental improvement

**Question :** Justin describes AI as a "step-function change" rather than incremental improvement. What does this mean for companies that delay action?

**Réponse :**
A company that delays action on a step-function change like AI doesn't just fall behind — it exposes itself to exponential competitive disadvantage in an extremely short time. While competitors who acted early are compounding their gains from a higher baseline, late movers are still building the foundation. The gap doesn't stay constant; it accelerates.

**Citation source (slide) :**
> *"Companies don't drift up to the next step. They engineer their way onto it — and once they're there, they don't come back down. That's what makes step changes different from trends. The gap between the step you're on and the step above you is permanent until you build the way up."*

---

### The Executive Problem — deux forces en tension

**Contexte :** "Enterprises Face Higher Cost and Greater Risk" — two opposing forces: Enterprise Data Gravity (below) vs. AI & Application Volatility (above).

**Question :** What is pulling in each direction, and why does it matter for your customer conversations?

**Data Gravity** pulls down: data is anchored in legacy systems, regulated, too massive or too risky to migrate.

**AI Volatility** pulls up: AI use cases evolve fast, teams want access to everything now, business pressure is immediate.

**For customer conversations:** this framework lets you name their tension before they articulate it. With a FSI CIO, you're not selling technology — you're identifying an organizational problem they feel but haven't put into words. Starburst becomes the obvious answer: resolve the tension without forcing a choice between migrating and moving forward.

**Citation source (slide) :**
> *"The volatility above the line is not going away. It's the new normal. [...] Data gravity is not going to suddenly become weightless to match AI's pace. So this is the executive problem. How do you move faster on AI — without taking on more cost, more complexity, and more risk?"*

---

### Performant Analytics Engine — critique pour les workloads agentiques

**Question :** Why is a Performant Analytics Engine (Step 2) especially critical for agentic workloads, as opposed to traditional analyst workloads?

**Réponse :**
Traditional analysts tolerate latency — they run a query, wait, interpret, move on. An agentic workflow can't wait: it chains multiple queries in real time, each output feeding the next step. If the analytics engine is slow, it doesn't just frustrate a user — it breaks the chain. The engine becomes a bottleneck that degrades the entire AI workflow, not just one query.

**Citation source (slide) :**
> *"An AI agent doesn't run one query and wait. It runs a chain of queries — sometimes dozens — to reason its way to an answer. And each one feeds the next. When the first query is slow, the entire chain stalls. When an agent is running thousands of these chains in parallel for thousands of business users — the engine is no longer a tool that returns answers when it's ready. It becomes the bottleneck of the entire business."*

---

### AIDA — Governed Intelligence vs générateur SQL

**Contexte :** AIDA — Available Now ; conversational governed intelligence ; explains its reasoning step by step.

**Question :** How is AIDA fundamentally different from other AI tools that generate SQL and return results? Why does this matter for enterprise trust?

**Réponse :**
Most AI SQL tools generate a query and return a result — you trust the output or you don't. AIDA is different because it explains its reasoning step by step: you see how it interpreted the question, what it queried, and why. That transparency is what makes it governed intelligence, not just generative SQL. In an enterprise, a result you can't explain is a liability. AIDA turns AI answers into auditable, defensible decisions.

**Citation source (slide) :**
> *"AIDA reasons against governed data products. It uses the context from Context Studio. It respects your governance rules. And it explains its reasoning, step by step, so you can see exactly how it got to the answer. That's why the answers are trusted. Not because the model is smarter. Because the meaning is already there."*

---

## Keynote — Structure & messages clés

### Accroche : Ask. Know. Go.
> *"Ask any question, in plain language. Know the answer is grounded in your full enterprise context. And Go — fast enough to act on it, not next quarter."*

### Thèse centrale
> *"It's not weather. It's not a wave. It's a structural problem — and structural problems get solved by engineering."*

### Pourquoi le coding domine l'AI revenue (chart A16z)
Le coding est le seul secteur où l'IA génère massivement du revenu (3B$, 6× le suivant) — non pas parce que le modèle est meilleur, mais parce que la **donnée est en bon état** (structurée, complète, accessible). Finance, Healthcare, Legal sont en retard parce que la donnée est dispersée et sans contexte métier.

> *"So this chart isn't really a story about AI. It's a story about data."*

### Les 3 blocages terrain (CDO)
1. **AI is waiting for data** — migrations qui prennent des trimestres
2. **Data lacks business context** — le modèle ne connaît pas *votre* définition de "revenue"
3. **AI outputs aren't trusted** — personne n'agit sur des résultats qu'on ne peut pas expliquer

### Les 4 étapes — Engineering the AI Leap

| Étape | Nom | Promesse |
|---|---|---|
| 1 | Flexible Data Foundation | AI value in weeks, not months |
| 2 | Performant Analytics Engine | Data at the speed of business |
| 3 | Enterprise Context Layer | One ground truth for every decision |
| 4 | Trusted Agentic Interface | AI that can act, not just advise |

### Message clé Step 3 — Context Layer
> *"The bottleneck is no longer the model. The meaning is."*

Un agent AI ne pause pas pour clarifier la définition de "active customer". Il choisit une définition et agit. Le risque n'est plus une mauvaise requête SQL — c'est une **action business incorrecte**.

### Context Studio
Fédère le contexte (business catalogs, BI tools, ETL, query history) sans le centraliser — même philosophie que Starburst pour les données. Produit des **data products gouvernés** porteurs de sens, réutilisables par tous les agents.

> *"A data product isn't a table. It's a trusted, reusable unit of meaning."*

### BI is Failing (chiffres Luzmo 2025)
- 51% des users ne peuvent pas interagir avec leurs données
- 41% des entreprises passent 4+ mois à construire des dashboards
- 72% des users contournent les dashboards via Excel
- 67% ont peu confiance dans leurs analytics

### AIDA à Starburst — proof point interne
- Objectif : 2.5× revenue, 1.5× headcount → le gap = productivité AI
- Leadership team runs on AIDA (pipeline, forecasting, recommended actions)
- Salesforce + HubSpot + web connectés pour la première fois = 1 GTM ground truth

### Anchor line finale
> *"Leaders can't wait for multi-year transformation programs. They need their data accessible, contextual, and AI-ready — immediately. The winners are not rebuilding — they are activating."*

### Brand ambassador
Lando Norris, champion F1 2025 — analogie : 300 capteurs, 1.5M data points/lap, fenêtres stratégiques en fractions de seconde. **Ask. Know. Go.**

---

## Chiffres à retenir

| Stat | Source |
|---|---|
| 84% des entreprises voient leurs marges brutes érodées de +6% par l'AI | Mavvrik 2025 |
| 1 sur 4 : érosion de +16% de marge brute | Mavvrik 2025 |
| 85% ratent leurs forecasts AI de +10% | Mavvrik 2025 |
| 67% planifient de rapatrier des workloads AI (+ 19% évaluent) | Mavvrik 2025 |
| Coding AI revenue = 3B$ annualisé, 6× la catégorie suivante | A16z |
| Starburst sur NVIDIA Vera : 2.7× faster query perf vs x86 | Starburst |
| Starburst engine : jusqu'à 2× la perf d'open-source Trino sur même hardware | Starburst |
| 72% des users contournent les dashboards via Excel | Luzmo 2025 |
