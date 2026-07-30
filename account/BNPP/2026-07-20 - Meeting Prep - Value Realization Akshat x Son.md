# Meeting Prep — Value Realization with SEP
**Lundi 20 juillet 2026**

| | |
|---|---|
| **Client** | Xuan-Son NGUYEN — BNP Paribas, CTO PA3i |
| **Starburst** | Akshat Nair (Field CTO EMEA, presenter) + Pascal Gasp (SE) + Thierry (AE) |
| **Deck** | [Value realization with SEP](https://docs.google.com/presentation/d/1MsWqpCE1vwOTN4q7wHLm81m86pjsAMze/edit) |

---

## Qui est Son — contexte essentiel pour Akshat

**Xuan-Son NGUYEN = CTO PA3i**, l'entité qui est le *Group AI, DATA & Automation enabler* de BNP Paribas. PA3i a l'exclusivité infrastructure GPU Nvidia au sein du groupe. Son est le décideur data/AI pour tout le groupe — c'est lui qui a inscrit **"Starburst as a single entry point"** dans la roadmap officielle 2026.

**Sa vision** : "Token Factory" (concept Jensen Huang / Nvidia) — la data est le fuel des agents IA. Objectif 2030 : coût data ÷5, entreprise pleinement agentique.

**Ce qu'il a demandé explicitement lors du déjeuner du 10 juin :**
> 1. "Show me the value" — extend federation to other areas and businesses
> 2. "Show me you can prove it" — une vraie méthodologie pour construire son propre business case

→ Le deck Akshat répond exactement à ces deux demandes. Son sait déjà que Starburst est le bon outil — il a besoin des chiffres pour défendre le budget en interne.

---

## Alignement deck ↔ roadmap PA3i

| Pilier Akshat | Jalon PA3i | Année |
|---|---|---|
| **CONNECT** — HDP exit, Cloudera offload | "HDP exit — Starburst as single entry point" | **2026** ✅ |
| **CONNECT** — SAS exit, Teradata rationalization | "Prepare SAS exit", "Teradata rationalization" | **2027** 🎯 |
| **CONNECT** — Denodo replacement | "Denodo federation layer replacement" | En discussion |
| **ORGANIZE** — Semantic layer, data products | "Semantic layer, metadata catalog" | **2026** 🎯 |
| **ORGANIZE** — Data Marketplace | "Data Marketplace POC" | **2026** 🎯 |
| **ACTIVATE** — AIDA, agentic | "Data tooling for Agentic (MCP → CLI)" | **2028** |

**Lecture critique** : la roadmap PA3i inscrit **Databricks for all C1→C2→C3 workloads à partir de 2028**. La fenêtre pour ancrer Starburst est **2026–2027**. Ce meeting est dans cette fenêtre.

---

## Points à faire passer / angles à renforcer

### 1. Starburst n'est pas concurrent de Databricks — c'est complémentaire
Son a un deal Databricks (300M€ BNP). Ne pas ignorer le sujet — l'adresser frontalement :
> "Starburst does not need to be the only agent. Starburst needs to be the trusted intelligence layer every agent depends on." *(citation dans le deck)*

→ Databricks pour C1/C2/C3 à partir de 2028 = Starburst fournit la couche de gouvernance et de fédération que Databricks ne remplace pas (cross-sources, non-Databricks workloads, BCEF, SAS, Oracle, Informix…).

### 2. La fenêtre 2026–2027 est maintenant
HDP exit et SAS exit sont sur le plan. Akshat peut relier la méthodologie ROI directement à ces deux chantiers comme points d'entrée concrets pour le Workload Assessment.

### 3. AIDA = preuve vivante du Pilier 3
PA3i a un POC AIDA en cours (avec Hamza + Toan). C'est le proof point "Activate" pour Son — il n'a pas besoin de l'imaginer, c'est déjà dans son entité.

### 4. La méthodologie ROI répond exactement à son ask
Son a besoin de défendre son budget. Les 5 catégories du Workload Assessment (data processing, storage, compute, ops, dev & integration) sont des leviers très concrets sur HDP exit et SAS migration — les deux chantiers qui sont déjà budgétés côté BNP.

---

## Questions probables de Son — préparation

| Question | Angle de réponse |
|---|---|
| "Où en est Starburst sur l'open source ?" | Son a posé cette question explicitement en juin. Akshat doit avoir une réponse claire (MCP analogy : ouvrir pour devenir standard). |
| "Comment vous vous positionnez face à Databricks ?" | Couche de fédération non-exclusive, trusted intelligence layer, Databricks for compute ≠ Starburst for access. |
| "Le worked example c'est bien, mais avec nos chiffres ça donne quoi ?" | C'est exactement le Workload Assessment — proposer de le lancer maintenant sur HDP exit comme périmètre pilote. |
| "Qui sont les stakeholders pour les workshops ?" | Architecture + transformation teams (à identifier avec Son). On a déjà des contacts : Christophe Grosmaire (BCEF), Hamza (PA3i). |

---

## Next steps à pousser en fin de meeting

1. **Valider le périmètre du Workload Assessment** — commencer par HDP exit (2026, déjà dans le plan)
2. **Identifier 2-3 stakeholders** architecture/transformation pour les Transformation Workshops (Pilier 2)
3. **Strategy Alignment Review** — mapper les initiatives AI/agent BNP existantes (AIDA POC, Data Marketplace, Air IDs) contre les capacités Starburst

---

## Contexte Pascal pour le meeting

- Ne pas couper la présentation Akshat — laisser les 3 pilliers se dérouler
- Prêt à intervenir sur : BCEF (audit architecture, POC mid-sept), PA3i AIDA POC (en cours avec Hamza + Toan), Denodo (question ouverte depuis juin)
- Briefer Akshat avant le call sur : roadmap PA3i 2026-2030, contexte Databricks 300M€, vision Token Factory Son, demande open source non répondue

---

*Sources : deck Akshat Nair · 2026-06-12 Call Suivi Déjeuner Xuan-Son NGUYEN · 2026-06-12 PA3i Stratégie 2026-2030*
