**Attendees:**
- Xuan-Son NGUYEN — BNP Paribas, CTO PA3i
- Emma Tippet — Starburst, Chief of Staff Product
- Thierry — Starburst, AE

**Action Items:**
- Thierry to répondre rapidement à Son/Emma sur Denodo : ce que c'est, faisabilité d'intégration, comment le mettre en place
- Thierry to organiser une réunion avec Steve (VP Europe Starburst) sur la stratégie 2030 — Son provoque la réunion côté BNP

**Meeting Summary:**
- Son a présenté sa vision data 2030 : "Token Factory" (la data est le fuel des tokens IA), trois piliers — Cost Reduction / Platformization / AI & Data
- Roadmap 2026-2027 : préparer les Air IDs (identités agents) ; 2028-2029 : data quality, données non structurées, Multimodal Data Warehouse ; 2030 : Vibe Coding / Vibe Data Access (entreprise pleinement agentique)
- Starburst bien positionné comme Single Entry Point — Son a validé l'alignement de vision
- Databricks : Jean-Laurent Bonnafé a un deal avec Databricks (prêt de 300 M€ de BNP, obligation d'utiliser leurs produits) ; Justin Borgman (CEO Starburst) co-intervient à l'événement Databricks avec le CIO BNP ; Starburst doit clarifier son positionnement dans ce contexte multi-cloud
- CIB / MSA : projet MSA créé avec BNP Group à la demande de CIB, stagne ("ça traîne") ; Databricks commence à monter dans les conversations CIB
- ELA : pas encore mûr — besoin de ×4 sur les volumes ; Son ouvert à un deal 3 ans à terme ; à réévaluer fin 2027
- Open source : Son veut savoir ce que Starburst ouvrira vs gardera propriétaire — déterminant pour ses décisions de build/standard
- Bank of America : Starburst très largement déployé, IDAAL lancé sur cette base ; une personne de BofA a été sollicitée pour échanger avec Son — en attente de confirmation

*(No Chorus recording — call non enregistré via Chorus)*

> Call de suivi du déjeuner du **mercredi 10 juin** ([[2026-06-01 - Brief Déjeuner Xuan-Son NGUYEN - 10 juin]]).

---

# Call Suivi Déjeuner — Xuan-Son NGUYEN

Vendredi, 12 Jun 26

## Vision 2030 : Token Factory

Son structure sa stratégie autour du concept de **Token Factory** (term Jensen / NVIDIA) : la production de tokens IA nécessite de la data comme fuel. Trois orientations macro :

1. **Cost Reduction** — objectif : diviser les coûts par 3. Chantiers d'optimisation identifiés sur 5 ans en horizontale.
2. **Platformization** — à terme, les équipes font du "Vibe Coding" et du "Vibe Data Access" de façon autonome.
3. **AI & Data** — nouvelle génération de consommateurs (agents), data comme avantage compétitif, connaissance client valorisée.

Roadmap :
- **2026–2027** : préparation des Air IDs (identités pour les agents)
- **2028–2029** : data quality self-service, traitement automatique des données non structurées, Multimodal Data Warehouse
- **2030** : entreprise pleinement agentique

Une consultante de Kegemi (HEC), Elizabelle, a produit les slides de synthèse stratégique — Son la cite comme brillante et très humble.

## Positionnement Starburst

Son a confirmé l'alignement sur la vision : Starburst comme **Single Entry Point** across all data sources. Il voit une place claire pour Starburst dans la strate platformization.

Questions ouvertes posées à Thierry :
- Comment Starburst se positionne face à **Databricks** (multi-cloud) et face à **Pencroft** (américain, multi-cloud aussi)
- Quelle est la stratégie **open source** de Starburst ? Son veut savoir ce qui sera open source (pour devenir standard) vs ce qui reste propriétaire — décision stratégique pour BNP avant tout build interne.

Référence donnée par Thierry : Anthropic/NCP a open sourcé MCP précisément pour en faire un standard. Son valide ce raisonnement.

## Situation Databricks

- **Jean-Laurent Bonnafé** (entité BNP) : deal avec Databricks, prêt de **300 M€ de BNP** avec obligation d'utiliser les produits Databricks.
- **Justin Borgman** (CEO Starburst) : en ce moment aux US, speech à l'événement Databricks aux côtés des dirigeants Databricks. Emma va les rejoindre.
- Starburst doit définir comment se positionner dans cet écosystème — la place existe selon Son, mais il faut travailler la strate.

## Situation CIB / MSA

- Projet **MSA** créé avec BNP Group, initialement à la demande de CIB. Retours positifs lors de la présentation.
- Actuellement : ça stagne. Thierry n'a pas de visibilité claire sur l'état entre Starburst et CIB.
- Databricks commence à apparaître dans les conversations CIB.
- Son reconnaît un "brouillard" sur la situation CIB — à adresser.

## ELA (Enterprise License Agreement)

- Son est ouvert à un deal 3 ans à des montants raisonnables.
- Condition : volumes actuels trop faibles — besoin de **×4** avant que l'ELA soit économiquement intéressant pour BNP.
- Horizon : réévaluer **fin 2027** si tous les voyants sont au vert → rationalisation des coûts → ELA Starburst.

## Bank of America

Starburst très largement déployé chez BofA. IDAAL (interface conversationnelle notion Atlantique) lancé sur cette base. Une personne de BofA a été sollicitée pour échanger avec Son sur ce retour d'expérience — réponse en attente.

## Slides PA3i — Stratégie 2026–2030 (deck interne partagé pendant le call)

*Source : PA3i 2026–2030 strategy, 6/10/26 — Classification : Internal*

### Slide 4 — Where is PA3i today in 2026?

PA3i se définit comme le **Group AI, DATA & Automation enabler** de BNPP, "compliant by design", avec une **exclusivité infrastructure IA**. Les deux axes de focus actuels : améliorer le time-to-delivery et s'aligner sur les ambitions de réduction de coûts du Groupe.

Trois piliers :
- **Group Innovation Enabler** — crédibilité établie via LLMaaS, speech-to-text, Data Hub, RPA
- **AI Infrastructure Exclusivity** — exclusivité sur les GPU Nvidia next-gen au sein du groupe BNPP ; seule entité capable de supporter les workloads IA avancés à l'échelle
- **Compliant by Design** — framework scalable aligné sur les standards Groupe

Citation Jensen Huang (CEO Nvidia) affichée sur le slide : *"We are completely resetting and starting the largest build out of human history [...] every CEO in the world will study their business from now on... token factory. This is your AI factory. This is your revenues."* → C'est la source directe du concept "Token Factory" utilisé par Son.

### Slide 8 — Tendances redéfinissant les priorités bancaires 2030

**Business trends :**
- **Nouvelle génération de consommateurs** : monde agent-driven et AI-native → banques doivent avoir une infra IA agile, tech-agnostic, fiable, scalable, avec Bank-to-Agent interaction directe
- **Efficiency** : compression des marges, bases de coûts lourdes pour les G-SIBs → actions urgentes sur le ratio coût/revenu
- **Régulations** : AI Act, DORA, Cloud Outsourcing (supervision ECB), BCBS 239, qualité des données → "compliance by design" dans tous les processus

**Technological trends :**
- **Agentic AI** : stack agent-ready = trusted data (structuré + non structuré), orchestration de workflows, tool connectivity, observabilité, human-in-the-loop
- **Data** : la qualité de la donnée devient le facteur différenciant face aux modèles commoditisés → data real-time, trusted, workflow-ready, policy-aware, access-control enforcement, observabilité end-to-end
- **Cloud** : fine-tuning sur données propriétaires, contraintes réglementaires et souveraineté → architecture hybrid/private/multi-cloud souverain

### Slide 19 — How will PA3i fulfill its 2030 ambition?

Ambition "double fit-for-purpose" : répondre aux besoins stratégiques BNPP (Agentic, AI, Data, Automation) **et** anticiper les nouveaux besoins via les tendances technologiques. Équilibre performance / coûts / sécurité.

Trois chantiers :
1. **DATA** — transformer la data en "bank-grade moat" : optimiser les coûts, **platformiser et moderniser le stack**, fournir les prérequis data pour les capabilities AI/Agentiques
2. **Agentic, AI & Automation** — poser les fondations pour builder, scaler et contrôler les Agents ; maintenir l'offre AI + RPA/Smart Automation
3. **Tech & Infra** — capitaliser sur les évolutions technologiques comme moteur d'efficacité (contexte : programme Catalyst)

**Lecture Starburst :** Les chantiers DATA (platformisation, modernisation du stack, data readiness pour l'IA) et les exigences tech (data real-time, trusted, access-control, observabilité E2E) sont un alignement direct avec le positionnement Starburst comme Single Entry Point gouverné.

### Slide — Our Data Journey to 2030 ⚠️ slide à fort enjeu

Roadmap DATA PA3i sur trois axes (Platformization & Modernization / Cost Optimization / Data Readiness for AI & Agentic) :

**Platformization & Modernization**
| Année | Jalons |
|---|---|
| 2026 | Data ingestion modernization (Popsink, NiFi) — Data Marketplace POC — Data governance framework for AI |
| 2027 | Start Data Portal MVP — No-code prompting AI-assisted data interaction (ITG) |
| 2028 | **Data Portal MVP** — Data tooling for Agentic (MCP → CLI) |
| 2029 | Universal & personalized Data Portal |
| 2030 | Vibe data access — Waze for data (navigation) — Customizable by role |

**Cost Optimization of Data** ← zone Starburst + Databricks
| Année | Jalons |
|---|---|
| **2026** | **HDP exit — Starburst as a single entry point** — Datastage footprint reduction w/ DBT study |
| **2027** | **Prepare SAS exit** — Teradata rationalization — Lightweight data services (shared) |
| 2028 | **DataBricks for all : C1 data workloads** — Data Portal MVP — Data tooling Agentic — CDP exit |
| 2029 | **DataBricks for all : C2 data workloads** |
| 2030 | **DataBricks for all : C3 data workloads** — Simplified onboarding |

**Data Readiness for AI & Agentic**
| Année | Jalons |
|---|---|
| 2026 | Observability (DBT, vector DB federation) — Knowledge management : semantic layer, metadata catalog |
| 2027 | Data Label toolkit — Data Analyst/Engineer aaS — Multi-modal DWH study |
| 2028 | Automated data quality scoring — Explainable data results (lineage-driven insights) |
| 2029 | Data Label Factory + intégration AI/Agent frameworks — Data self-healing |
| 2030 | Data WH multimodaux — Pipeline automatique — Entreprise agentique alimentée par data de qualité — **Coût data ÷5 (incl. TCO)** |

**🔴 Lecture Starburst — points critiques :**
- **Starburst est inscrit dans le plan 2026** comme "single entry point" dans la ligne Cost Optimization → c'est une validation formelle dans la roadmap PA3i
- **"Prepare SAS exit" en 2027** → opportunité directe pour le pitch SAS migration (les documents qu'on vient de produire sont parfaitement timés)
- **Databricks est planifié pour TOUS les workloads data à partir de 2028** (C1 → C2 → C3) → risque de déplacement de Starburst après 2027 si on n'élargit pas l'empreinte
- **Semantic layer + metadata catalog en 2026** → Starburst Data Products sont un fit direct
- **La fenêtre d'action est 2026–2027** : ancrer Starburst sur des cas d'usage stratégiques avant que Databricks ne prenne les workloads C1

---

## Prochaines étapes

1. **Denodo** : Emma a demandé à Thierry de revenir rapidement — ce que c'est, si BNP peut le mettre en place et comment. Réponse rapide requise.
2. **Réunion Steve (VP Europe Starburst)** : Son veut un échange sur la stratégie produit 2030 — Thierry organise, Son provoque la réunion côté BNP.
3. **Stratégie open source** : Starburst doit préparer un positionnement clair pour Son avant la prochaine rencontre.
