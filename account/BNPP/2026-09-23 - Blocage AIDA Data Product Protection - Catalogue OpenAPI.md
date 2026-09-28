**Contexte :**
- Source : mail d'Abdou BARAKBA (BNPP), 23 sept. 2026 16h07, à Pascal, Thierry, TRAN (Khanh-Toan), HACIANE, CHTIOUI (Hamza)
- S'inscrit dans le chantier 1 de l'extension PoC AI PA3i (intégration OpenAPI ServiceNow/Jira) → [[2026-09-24 - Extension PoC Starburst AI PA3i]]

**Mail d'Abdou (verbatim) :**
> Bonjour Pascal,
> Comme je pense que tu t'en doutais les equipes du POC AI me demande s'il est possible d'utiliser le catalogues straburst openapi avec AIDA / le mcp ?
> J'ai demandé a AIDA d'utiliser le data product et le catalogue starburst open api. j'ai eu ce message :
> "This request was declined by data product protection.
> Bonjour, Je ne peux pas combiner le data product courant avec le catalogue externe que vous mentionnez : ma portée est strictement limitée au data product ITSM Incident & Change Analytics (son propre catalogue et ses tables). Toute requête visant ce catalogue externe, même en complément des données courantes, sort du périmètre autorisé pour cette session et je ne peux pas y répondre, ni produire d'analyse mixte."
> Personnellement au vu du fait qu'on utilise une fonction pour appeler une API ça me semble tres limité.

**Analyse — comportement confirmé (recherche interne Glean, 2026-09-25) :**
- Ce n'est pas un bug : c'est le comportement documenté de la **Data Product Protection** sur AIDA (docs produit AI Guardrails Galaxy/SEP + Confluence "Implementation Guide: Creating AIDA-optimized Data Products")
- Chaque session AIDA est scopée à **un seul** data product. Protection activée (réglage par défaut) → AIDA refuse tout SQL hors du périmètre de ce DP, même avec permissions Trino directes de l'utilisateur, et résiste aux tentatives de contournement par formulation
- AIDA ne peut pas croiser plusieurs data products dans une même session — deux jeux de données à analyser ensemble doivent être dans le **même** DP
- Le cas d'Abdou (DP ITSM Incident & Change Analytics + catalogue OpenAPI externe) tombe exactement dans cette règle

**Pistes de contournement identifiées :**
1. **Data product composite** — construire un DP unique couvrant à la fois les tables ITSM et les tables issues du connecteur OpenAPI (pattern documenté/recommandé)
2. **Désactiver Data Product Protection** (réglage cluster/compte) — AIDA traite alors le DP comme contexte seulement, exécute tout SELECT autorisé y compris hors DP — affaiblit le garde-fou, nécessite nouvelle session
3. Un **outil MCP externe** attaché à la session n'est pas soumis à la Data Product Protection (mécanisme distinct du moteur de chat AIDA)
4. Le SQL Trino classique (hors AIDA) fédère déjà nativement entre catalogues — pas une limite

**Roadmap produit :**
- **RM-1050** — "AI-Agent: Domains & Multiple Data Products (CASTLE integration)" — Problem Statement Approved, Private Preview, In Progress — ciblé roadmap FY27 Q3 "November LTS" (non engagé, sujet à changement)
- **ENG-27092** — "QE Agent BE: data-product-less sessions grounded on catalog.schema" — effort connexe plus étroit (sessions sans DP dans Query Editor), explicitement hors scope pour le cross-catalogue

**Décision (2026-09-25) :**
- Pascal souhaite organiser une session avec l'équipe (Abdou + PA3i / Hamza / Toan) pour mieux comprendre précisément ce que l'équipe métier IT Asset Management cherche à faire (quel use case nécessite réellement de croiser DP ITSM + ServiceNow/Jira OpenAPI) avant de proposer une solution (DP composite vs désactivation protection)

**Action Items :**
- [ ] **Pascal** — Organiser une session avec Abdou / Hamza / Toan pour clarifier le besoin exact derrière la demande de croisement DP + catalogue OpenAPI
- [ ] **Pascal** — Une fois le besoin clarifié, évaluer DP composite vs désactivation Data Product Protection comme solution
- [ ] **Pascal** — Vérifier avec Product/Eng le calendrier réel de RM-1050 (Multiple Data Products) avant de s'appuyer dessus dans une réponse client
