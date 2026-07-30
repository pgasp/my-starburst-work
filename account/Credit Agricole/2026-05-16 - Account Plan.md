# Account Plan — Crédit Agricole Group
_Généré le 2026-05-16 | AE: Thierry Salmon-Legagneur | SA: Pascal Gasp_

---

## Company Context

**Crédit Agricole** est le 1er groupe bancaire français et l'un des premiers en Europe (~160 000 collaborateurs, 2 600 Mds€ de bilan). Le groupe opère via une structure fédérale : entités régionales autonomes + filiales spécialisées (CACIB, CA Assurance, CATS, LCL…) sous ombrelle CASA.

**Stratégie data & IA 2026 (plan ACT 2028) :**
- Programme IT 2025 : **1 milliard € d'investissement** sur 3 ans pour l'accélération technologique
- **Data Marketplace groupe** en phase de déploiement 2026 — partage de données inter-entités
- Plateforme IA **hybride et souveraine** : CAGIP construit une infra GPU-as-a-Service + LLM-as-a-Service + RAG, hybridation cloud totalement transparente d'ici 2026
- **Aldrick Zappellini** (Chief Data & AI Officer groupe) : approche pragmatique AI — *"proposer des usages utiles et concrets, sans imposer l'IA"*
- ~30% des systèmes legacy à décommissionner sur 3 ans — vague de migration en cours
- Décommissionnement MEPS, migration BO → Power BI, réduction du time-to-market de 50%

Sources : [LeMagIT — Plateforme IA souveraine CA](https://www.lemagit.fr/etude/Le-Credit-Agricole-se-construit-une-plateforme-souveraine-dIA-hybride) · [CIO Online — Olivier Biton CDO](https://www.cio-online.com/actualites/lire-olivier-biton-credit-agricole--agir-a-l-echelle-du-groupe-sur-la-data-et-l-ia-16845.html) · [CA Pressroom — ACT 2028](https://pressroom.credit-agricole.com/news/credit-agricole-s-a-unveils-its-strategic-plan-act-2028-fc45e-94727.html)

---

## MEDDPICC

### Metrics
| Dimension | Valeur actuelle | Cible avec Starburst |
|---|---|---|
| ARR actif (CAGIP) | $147,168 | → $500k+ groupe via expansion entités |
| Clusters déployés | 30 (24 prod, 6 MinIO) | Objectif : couverture 10+ entités d'ici fin 2026 |
| PS deal en cours | $23,998 (S4 — close juin 2026) | Première tranche sur 10-20j demandés |
| CASA/EDFG pipeline | $185,000 ARR (S2, close sept. 2026) | Expansion direct sur contrat existant |
| Utilisateurs SQL non-autonomes | ~1 000+ data workers inter-entités | AIDA rend 100+ non-SQL autonomes |
| Temps de livraison data product | Semaines (ETL classique) | Jours via FLH mutualisée |

### Economic Buyer
| Entité | Nom | Rôle | Statut |
|---|---|---|---|
| CAGIP | **Gilles Barthe** | Lead FLH — initie l'amendement contrat | ✅ Confirmé |
| CASA/EDFG | **Antoine Imard** | Manager d'Arnaud de Valois | ⚠️ Inféré |
| Groupe | **Aldrick Zappellini** | Chief Data & AI Officer | ⚠️ Inféré — sponsor stratégique |
| CA Assurance | À identifier | — | ⚠️ Non confirmé |
| CAE | Tamer Anna (CTO) | Budget RFP Egypt | ⚠️ À confirmer |

> ⚠️ Economic Buyer confirmé uniquement pour CAGIP. Mapping à compléter pour CA Assurance, CACIB et CAE.

### Decision Criteria
**Techniques (explicitement validés) :**
- Open standards — Iceberg, Trino (Apache) → réversibilité garantie (exigence groupe)
- Architecture hybride on-prem + multi-cloud (GCP, AWS, on-prem Clichy/Marcoussis/Diderot)
- Starburst **déjà dans le stack recommandé groupe** (avec Spark, MinIO) — critère éliminatoire pour autres entités
- Intégration KDP/Kubernetes natif (OpenShift écarté)
- RBAC/ABAC + row-level security + data masking + audit trail (contraintes RGPD)
- AIDA/agent conversationnel — critère différenciant pour adoption non-SQL

**Commerciaux :**
- Mutualisation infrastructure via CAGIP (not buy & operate per entity)
- Gouvernance data contracts formels (EDFG marketplace)
- Souveraineté des données — pas de dépendance cloud propriétaire

### Decision Process
- **Stack groupe** : déjà validé depuis le contrat CAGIP (déc. 2025) — pas de re-compétition pour les entités adoptant la FLH
- **Amendement contrat** : Gilles initie avec Minayo (partenaire) + Starburst → cible **sept. 2026** (complexité procurement)
- **Migration vers tier Agentic** : discussions procurement en cours — décision Gilles + Thierry
- **Entités hors FLH** (CAE, CACIB) : cycle RFP ou décision IT propre à chaque entité
- **Deal PS** : S4 Negotiate & Close, close date 18 juin 2026 — accord email CAGIP déjà reçu

### Paper Process
- **Contrat direct** Starburst ↔ CAGIP via partenaire **Minayo**
- Renouvellement actuel : nov. 2028 (36 mois)
- Entités internationales (CAE, KSIB) : structure contractuelle à clarifier — CA Egypt sous CASA ou BPI ?
- Contraintes légales : RGPD (data residency enforced), pas de HDS, pas de SecNumCloud identifié
- PS : bon de commande attendu — accord email reçu, formalisation en cours

### Identify Pain
1. **Fragmentation data inter-entités** : 10+ entités opèrent des silos data sans partage formalisé, chaque consommation nécessite un flux dédié ou une copie de données
2. **Barrière SQL** : les métiers non-techniques n'accèdent pas aux data products FLH sans assistance technique → blocage adoption
3. **Legacy Trino non-sécurisé** (Compliance) : clusters existants sans enterprise RBAC/ABAC, masking, audit — risque réglementaire
4. **ESG data governance inexistante** (CACIB) : fournisseurs externes (S&P, Bloomberg, True Cost) intégrés manuellement, sans validation qualité → erreurs de reporting
5. **Dépendance Accenture + risque BigQuery** (CA Assurance) : intégrateur pousse GCP/BigQuery → risque lock-in et perte de souveraineté
6. **Démo AI 29 mai bloquée** : accès GCP non sécurisé + licence LLM non validée → risque crédibilité Starburst devant 100-200 stakeholders

### Champion
| Nom | Entité | Rôle | Niveau d'influence | Peut vendre en interne ? |
|---|---|---|---|---|
| **Gilles Barthe** | CAGIP | Lead FLH — porte la plateforme groupe | ⭐⭐⭐ Élevé | ✅ Oui — présente au June 9 event |
| **Mohamed Biyan** | CAGIP | Ingénieur full-time Starburst | ⭐⭐ Technique | ✅ Influence technique équipe |
| **Arnaud de Valois** | CASA/EDFG | Data Marketplace lead | ⭐⭐⭐ Élevé | ✅ Porte l'opportunité EDFG $185k |
| **François Painlong** | CACIB | Responsable Programme ESG IT | ⭐⭐ Moyen | ⚠️ Champion potentiel — early stage |

### Competition
| Concurrent | Entité | Contexte | Contre-argumentaire Starburst |
|---|---|---|---|
| **Denodo** | CACIB Compliance, CA Egypt | Présenté par Infatechs comme alternative, "moins cher" | Open formats Iceberg natifs, Agentic AI layer, stack groupe validé — Denodo n'est pas dans la FLH |
| **BigQuery / GCP** | CA Assurance | Accenture pousse GCP natif | Souveraineté compromise, lock-in propriétaire, pas d'architecture hybride on-prem |
| **Dremio** | CAE, Personal Finance | Déjà déployé à Personal Finance via Infatechs | Absence d'AI native (AIDA), gouvernance moins mature, pas dans le stack CA groupe |
| **Trino OSS** | Compliance | Clusters existants | Pas d'enterprise security, pas de support, pas de Stargate cross-cluster, pas d'AIDA |

---

## Project Vision

### Customer Journey Position
```
✅ [1] Fragmented Data
✅ [2] Federation / Virtualisation    ← 24 clusters FLH en production
🔄 [3] Semantic Layer                 ← EDFG Data Marketplace en cours
🔄 [4] Data Products                  ← Mohamed + Arnaud préparent les DP AIDA
🎯 [5] AI Agents                      ← Target 12 mois (AIDA Agentic tier)
```

**Phase actuelle** : transition [3]→[4]. La plateforme technique est en production, le chantier est la sémantique (data contracts, catalogage) + l'accès AI. Le saut vers [5] est possible d'ici fin 2026 si les bloquants GCP/LLM sont levés.

### Active Projects
| Projet | Phase | Owner (CA) | Statut | Target |
|---|---|---|---|---|
| **AIDA Demo 29 mai** (CAGIP) | POC | Mohamed Biyan | 🔴 Bloqué (GCP + LLM) | 29 mai 2026 |
| **EDFG Data Marketplace** (CASA) | Production | Arnaud de Valois | 🟡 On track | Sept. 2026 |
| **CA Assurance deployment** | Pilot | Gilles + Accenture | 🟡 At risk (PS non démarré) | Sept. 2026 |
| **CA Egypt RFP** | Pilot | Tamer Anna + Infatechs | 🟡 On track | Q3 2026 |
| **Compliance Trino → Starburst** | Migration | Benoît Lecadre | 🟡 On track | Q3 2026 |
| **CACIB ESG data federation** | POC | François Painlong | 📋 Early stage | Q4 2026 |
| **License migration → Agentic** | Procurement | Gilles + Thierry | 🟡 En cours | Sept. 2026 |
| **CATS Data AI Studio** | Pilot restart | Damien Payusson | 🔴 Sans réponse | Juin 2026 |
| **KSIB Singapore** | Demand confirmed | Gilles | 📋 À initier | — |
| **CMI** | Early stage | Vincent Orban | 📋 Préliminaire | — |

### Key Milestones
- `[2026-05-29]` Démo AIDA agent conversationnel — événement interne CAGIP 100-200 stakeholders *(🔴 dépend : GCP + LLM)*
- `[2026-06-09]` Data Nova / User Club — Gilles présente la stratégie data groupe CA (~70% customers, 100 personnes) *(dépend : confirmation Gilles)*
- `[2026-06-18]` Close deal PS CAGIP ($23,998) — accord email reçu, BOC attendu
- `[2026-09-01]` Close CASA/EDFG expansion ($185k ARR) *(dépend : jalon technique EDFG validé)*
- `[2026-09-30]` Go-live CA Assurance *(dépend : démarrage PS mai-juin)*
- `[2026-09-30]` Finalisation amendement contrat + migration Agentic *(complexité procurement)*

### Success Criteria
**Technical win criteria :**
- AIDA agent conversationnel opérationnel sur données CA réelles (démo 29 mai validée)
- Stargate cross-cluster actif entre au moins 2 entités (EDFG marketplace)
- Cluster GCP opérationnel avec LDAP/RBAC CA intégré

**Business win criteria :**
- 100+ utilisateurs non-SQL autonomes sur data products EDFG d'ici fin 2026
- 3+ entités en production active Starburst (hors CAGIP) d'ici déc. 2026
- CA Assurance go-live avant fin d'année avec équipe Accenture

### Technical Risks & Blockers
| Risque | Impact | Mitigation | Owner | Statut |
|---|---|---|---|---|
| **Accès GCP** (service account + flows réseau landing zone) | Haut | Pascal contacte landing zone teams CA directement | Pascal | 🔴 Open |
| **Licence LLM interne** (ou Vertex AI) pour AIDA | Haut | Gilles contacte Betania Rogerio (LLM product owner) | Gilles | 🟡 In progress |
| **Dépendance Accenture** (CA Assurance) — risque de push BigQuery | Moyen | Démarrer PS Starburst dès mai pour contre-balancer | Gilles + Thierry | 🔴 Open |
| **Polaris/metastore direction** — irritant architecture | Moyen | Aligner avec l'équipe architecture CAGIP sur feuille de route | Pascal | 🟡 In progress |
| **CAE org structure** — Egypt sous CASA/BPI/autre ? | Faible | Thierry clarifie structure contractuelle avec Gilles | Thierry | 🟡 In progress |
| **CATS sans réponse** — projet en risque | Faible | Thierry contact direct Damien Payusson par téléphone | Thierry | 🔴 Open |

---

## Command of the Message

### Before
> "Aujourd'hui, 10+ entités du groupe opèrent dans des silos data indépendants — chaque consommation inter-entités nécessite un flux dédié ou une copie de données, les métiers non-SQL n'ont pas accès aux data products sans assistance technique, et les clusters Trino existants fonctionnent sans enterprise security ni audit trail. La stratégie data groupe est définie, mais l'exécution est fragmentée entité par entité."

### After (with Starburst)
> "CAGIP opère une plateforme FLH unifiée avec 24 clusters en production — les entités exposent leurs data products via Stargate cross-cluster, les droits d'accès se propagent automatiquement, et les 100+ utilisateurs non-SQL interrogent les données du groupe en langage naturel via AIDA. Le Data Marketplace EDFG crée une économie de la donnée interne avec contrats formels et réversibilité garantie grâce aux formats ouverts (Iceberg)."

### Required Capabilities
- Fédérer GCP + on-prem (Clichy, Marcoussis) + AWS sans déplacement de données → **Starburst Stargate cross-cluster**
- agent conversationnel en français/anglais pour utilisateurs non-SQL → **AIDA 4.8.0+**
- Propager les droits d'accès automatiquement entre entités via les data contracts → **RBAC/ABAC + Stargate access propagation**
- Créer des data products avec documentation sémantique et catalogue → **Starburst Data Products + Catalog**
- Garantir la souveraineté et réversibilité sur architecture hybride → **Starburst on-prem KDP + GKE + formats ouverts Iceberg**

### Positive Business Outcomes
- **Adoption** : AIDA rend autonomes les métiers non-SQL sur les data products — sans apprentissage SQL
- **Vitesse** : nouveau data product déployable en jours via FLH mutualisée, contre des mois d'ETL classique
- **Coût** : infrastructure partagée sur 10+ entités via CAGIP — pas de re-build par entité
- **AI** : tier Agentic + AIDA débloque l'accès LLM aux données fédérées sans déplacer une seule donnée (souveraineté preservée)
- **Conformité** : RGPD + data residency enforced au niveau de la couche de requête, audit trail natif sur toutes les sources

### Negative Consequences of Inaction
- La démo AIDA du 29 mai échoue → perte de confiance du management CAGIP sur la roadmap AI du groupe
- Accenture impose BigQuery pour CA Assurance → lock-in GCP, perte de souveraineté et coûts en hausse
- Denodo s'implante à CACIB Compliance → tête de pont concurrente dans le groupe avec budget dédié
- EDFG s'oriente vers une solution propriétaire → marketplace sans réversibilité, formats fermés, lock-in à long terme
- Délai amendement contrat → entités matures (EDFG $185k) bloquées commercialement

---

## Action Plan

### 30 jours (avant le 16 juin)
| Track | Actions |
|---|---|
| **Commercial** | Clôturer deal PS CAGIP ($23,998) avant le 18 juin — BOC à réceptionner / Valider chiffrage EDFG avec Arnaud pour accélérer S2→S3 |
| **Technical** | Sécuriser accès GCP (service account + flows réseau landing zone) avant le 29 mai / Valider option LLM (interne CA via Betania vs Vertex AI) / Monter sandbox Starburst 4.8.0 + AIDA avec Mohamed / Confirmer participation Pascal à la démo 29 mai (Thierry → Gilles) |

### 60 jours (avant le 16 juillet)
| Track | Actions |
|---|---|
| **Commercial** | Exploiter l'audience Data Nova 9 juin → identifier 2-3 nouveaux champions entités (LCL, KSIB, CMI) / Avancer CASA/EDFG vers S3-S4 (close date 1er sept.) / Engager le PS CA Assurance (livrables + séniorité validés avec Gilles) |
| **Technical** | Débriefer démo AIDA 29 mai avec Gilles + Mohamed — valider les success criteria / Préparer architecture GCP CA Assurance (GKE vs IaaS+KDP — 2-3 options) / Aligner CACIB ESG avec EDFG marketplace (intro François Painlong → Arnaud) |

### 90 jours (avant le 16 août)
| Track | Actions |
|---|---|
| **Commercial** | Finaliser l'amendement contrat (périmètre entités + migration Agentic) — cible sept. 2026 / Sécuriser l'engagement CAE post-décision RFP / Préparer expansion KSIB + CMI avec Gilles (Q4 pipeline) |
| **Technical** | CA Assurance : atteindre le jalon déploiement GCP (juillet) pour tenir la deadline sept. / EDFG : démontrer 3 data products inter-entités actifs via Stargate / Compliance : finaliser migration Trino → Starburst |
