# Account Plan — Crédit Agricole Group
_Généré le 2026-05-20 | AE: Thierry Salmon-Legagneur | SA: Pascal Gasp_

---

## Company Context

**Crédit Agricole** — 1er groupe bancaire français, ~160 000 collaborateurs, 2 600 Mds€ de bilan. Structure fédérale : entités régionales autonomes + filiales spécialisées (CACIB, CA Assurance, CATS, LCL…) sous ombrelle CASA.

**Stratégie data & IA — Plan ACT 2028 :**
- **Programme IT 2025** : 1 milliard € sur 3 ans pour l'accélération technologique ([CA Pressroom](https://pressroom.credit-agricole.com/news/credit-agricole-s-a-unveils-its-strategic-plan-act-2028-fc45e-94727.html))
- **Data marketplace groupe** déployé en 2026 — partage inter-entités formalisé ; data & AI structure groupe créée en 2026 ([CIO Online](https://www.cio-online.com/actualites/lire-olivier-biton-credit-agricole--agir-a-l-echelle-du-groupe-sur-la-data-et-l-ia-16845.html))
- **Plateforme IA souveraine hybride** : CAGIP construit GPU-as-a-Service + LLM-as-a-Service + RAG — hybridation cloud totalement transparente d'ici 2026 ([LeMagIT](https://www.lemagit.fr/etude/Le-Credit-Agricole-se-construit-une-plateforme-souveraine-dIA-hybride))
- **CDO Groupe** : Aldrick Zappellini — *"proposer des usages utiles de l'IA, sans l'imposer"*
- ~30% des systèmes legacy à décommissionner sur 3 ans — migration active
- ⚠️ **Signal SAS** : renouvellement partenariat SAS Institute France signé déc. 2025 (banques de proximité) — migration SAS non universelle au niveau groupe, trajectoire à surveiller ([SAS](https://www.sas.com/fr_fr/news/press-releases/france/2025/decembre/le-credit-agricole-renouvelle-son-partenariat-strategique-avec-sas-institute-france.html))

---

## Book of Business

| Entité | ACV | Renouvellement | Partenaire | vCPU | Statut |
|---|---|---|---|---|---|
| **CAGIP** | $147,168 | Nov. 2028 | Direct (via Minayo) | ~300 | 📈 Amendement Agentic en cours — expansion attendue H2 2026 |

**Total ARR actif : $147,168** — contrat 36 mois, déc. 2025 → nov. 2028. TCV $441,504.

---

## Pipeline

| Opportunité | Type | ARR estimé | Stage | Prochaine action |
|---|---|---|---|---|
| **PS CAGIP** (10-20j) | Services | $23,998 | S4 — Negotiate & Close | BOC à réceptionner — close 18 juin |
| **EDFG / CASA expansion** | Upsell | $185,000 | S2 — Qualify | Valider chiffrage avec Arnaud → S3 |
| **CA Egypt RFP** | New entity | À qualifier | S2 — Qualify | Revue conjointe 8 juin — décision procurement juin-juil. |
| **CA Assurance PS** | Services | $30–50k (estimé) | S1 — Prospect | Débloquer engagement PS mai-juin avec Gilles |
| **License migration → Agentic** | Upsell contrat | À qualifier | Procurement | Gilles initie amendement — cible sept. 2026 |
| **CACIB ESG** | New entity | À qualifier | S1 — Prospect | Intro François Painlong → Arnaud (User Club 9 juin) |
| **CATS / KSIB / CMI / LCL** | New entity | À qualifier | Early stage | Pipeline long terme — coordination Gilles |

---

## Qualification & Stakeholders

### Business Value
| Dimension | Avant | Après Starburst |
|---|---|---|
| Fragmentation data groupe | 10+ entités en silos — chaque consommation = copie ou flux dédié | Stargate cross-cluster : fédération sans mouvement de données |
| Accès données non-SQL | Métiers bloqués sans aide technique sur data products | AIDA agent conversationnel : 100+ utilisateurs autonomes |
| Sécurité clusters Trino | Pas d'enterprise security, pas d'audit trail | RBAC/ABAC + row-level security + audit natif |
| Livraison data products | Semaines (ETL classique) | Jours via FLH mutualisée |
| Infrastructure par entité | Re-build spécifique à chaque entité | Mutualisation CAGIP — 1 plateforme pour 10+ entités |

### Economic Buyer
| Entité | Nom | Rôle | Statut |
|---|---|---|---|
| CAGIP | **Gilles Barthe** | Lead FLH — initie l'amendement | ✅ Confirmé |
| CASA/EDFG | **Antoine Imard** | Manager d'Arnaud de Valois | ⚠️ Inféré |
| Groupe | **Aldrick Zappellini** | Chief Data & AI Officer | ⚠️ Inféré — sponsor stratégique |
| CA Assurance | À identifier | — | ⚠️ Non confirmé |
| CA Egypt | **Tamer Anna** | CTO | ⚠️ À confirmer |

> ⚠️ Economic Buyer confirmé uniquement pour CAGIP. Mapping à compléter pour CA Assurance et CACIB.

### Decision Process
- **Stack groupe déjà validé** depuis contrat CAGIP déc. 2025 — pas de re-compétition pour entités adoptant FLH
- **Amendement contrat** : Gilles + Minayo + Starburst → cible sept. 2026 (complexité procurement)
- **Migration Agentic** : discussions procurement en cours — décision Gilles + Thierry
- **Entités hors FLH** (CAE, CACIB) : cycle RFP ou décision IT propre
- **Deal PS** : S4, accord email reçu le 22 avril — BOC attendu, close 18 juin

### Procurement Path
- Contrat direct Starburst ↔ CAGIP via partenaire **Minayo**
- Renouvellement actuel : nov. 2028 (36 mois)
- CAE : org structure non clarifiée (sous CASA, BPI ou autre ?) — impact contrat
- Contraintes : RGPD data residency enforced, pas de HDS/SecNumCloud identifié

### Pain Points
1. **Fragmentation inter-entités** : 10+ entités sans partage formalisé — conséquence : duplication des données, time-to-insight x5
2. **Barrière SQL** : métiers non-SQL exclus des data products FLH — conséquence : adoption limitée, SA sur-sollicité pour chaque requête
3. **Clusters Trino sans security** (Compliance) : RBAC/ABAC absents — conséquence : risque réglementaire RGPD
4. **Bloquants GCP + LLM** : démo AIDA 29 mai à risque — conséquence : perte de crédibilité devant 100-200 stakeholders
5. **Dépendance Accenture** (CA Assurance) : push BigQuery/GCP — conséquence : lock-in propriétaire, perte souveraineté
6. **ESG data fragmentée** (CACIB) : fournisseurs externes intégrés manuellement — conséquence : erreurs reporting réglementaire

### Champion(s) — 🟢🟡🔴
| Nom | Entité | Rôle | Engagement | Peut vendre en interne ? |
|---|---|---|---|---|
| 🟢 **Gilles Barthe** | CAGIP | Lead FLH — porte la plateforme groupe | Champion confirmé | ✅ Présente au User Club 9 juin |
| 🟢 **Mohamed Biyan** | CAGIP | Ingénieur full-time Starburst | Champion technique | ✅ Prépare démo AIDA 29 mai |
| 🟢 **Arnaud de Valois** | CASA/EDFG | Data Marketplace lead | Champion commercial | ✅ Porte $185k pipeline |
| 🟡 **François Painlong** | CACIB | Responsable Programme ESG IT | Potentiel — early stage | ⚠️ Pas encore converti |
| 🟡 **Tamer Anna** | CA Egypt | CTO | Engagé sur RFP | ⚠️ Décision partagée avec procurement |
| 🔴 **Accenture / équipe CA Assurance** | CA Assurance | Intégrateur | Pousse BigQuery | ❌ Risque actif à contrer |
| 🔴 **Betania Rogerio** | CAGIP | LLM product owner | Gate LLM non levée | ❌ Bloquant démo 29 mai |

### Competition
| Concurrent | Entité | Contexte | Counter Starburst |
|---|---|---|---|
| **Denodo** | CA Egypt, Compliance | Présenté par Infatechs et Boussma | Open formats Iceberg natifs, AIDA, stack groupe validé — Denodo hors FLH |
| **BigQuery / GCP** | CA Assurance | Accenture push | Souveraineté compromise, lock-in, pas d'hybride on-prem |
| **Dremio** | CAE, Personal Finance | Déjà déployé Personal Finance | Absence AI native, gouvernance moins mature, hors stack CA groupe |
| **Trino OSS** | Compliance | Clusters existants | Pas d'enterprise security, pas de Stargate, pas d'AIDA |
| **SAS** | Banques de proximité | Contrat renouvelé déc. 2025 | SAS ≠ data federation — Starburst complémentaire, pas concurrent direct sur ce périmètre |

---

## Project Vision

### Customer Journey Position
```
✅ [1] Fragmented Data
✅ [2] Federation / Virtualisation    ← 24 clusters FLH en production (Kubernetes)
🔄 [3] Semantic Layer                 ← EDFG Data Marketplace en cours (data contracts)
🔄 [4] Data Products                  ← Mohamed + Arnaud préparent les DP AIDA
🎯 [5] AI Agents                      ← Target 12 mois (AIDA Agentic tier)
```
Phase actuelle : transition [3]→[4]. Plateforme technique en production, chantier = sémantique + accès AI.

### Active Projects
| Projet | Phase | Owner (CA) | Statut | Target |
|---|---|---|---|---|
| **AIDA Demo 29 mai** (CAGIP) | POC | Mohamed Biyan | 🔴 Partiellement débloqué (LLM toggle bug résolu, GCP en cours) | 29 mai 2026 |
| **EDFG Data Marketplace** (CASA) | Production | Arnaud de Valois | 🟡 On track | Sept. 2026 |
| **CA Assurance deployment** | Pilot | Gilles + Accenture | 🔴 At risk (PS non démarré, Accenture BigQuery) | Sept. 2026 |
| **CA Egypt RFP** | Qualification | Tamer Anna + Infatechs | 🟡 On track | Q3 2026 |
| **Compliance Trino → Starburst** | Migration | Benoît Lecadre | 🟡 On track | Q3 2026 |
| **CACIB ESG data federation** | POC | François Painlong | 📋 Early stage | Q4 2026 |
| **License migration → Agentic** | Procurement | Gilles + Thierry | 🟡 En cours | Sept. 2026 |
| **CATS Data AI Studio** | Restart | Damien Payusson | 🔴 Sans réponse | Juin 2026 |
| **KSIB Singapore** | Demand confirmed | Gilles | 📋 À initier | — |
| **CMI / LCL** | Early stage | Vincent Orban | 📋 Préliminaire | — |

### Key Milestones
- `[2026-05-29]` Démo AIDA agent conversationnel — événement interne CAGIP 100-200 stakeholders *(🔴 dépend : GCP access)*
- `[2026-06-08]` Revue conjointe CA Egypt — finaliser recommandations RFP
- `[2026-06-09]` User Club / Data Nova — Gilles présente stratégie data groupe CA
- `[2026-06-18]` Close deal PS CAGIP ($23,998) — BOC attendu
- `[2026-09-01]` Close CASA/EDFG expansion ($185k ARR) *(dépend : jalon technique EDFG validé)*
- `[2026-09-30]` Go-live CA Assurance *(dépend : démarrage PS mai-juin)*
- `[2026-09-30]` Finalisation amendement contrat + migration Agentic

### Success Criteria
**Technical win criteria :**
- AIDA agent conversationnel opérationnel sur données CA réelles (démo 29 mai validée)
- Stargate cross-cluster actif entre au moins 2 entités (EDFG marketplace)
- Cluster GCP opérationnel avec LDAP/RBAC CA intégré

**Business win criteria :**
- 100+ utilisateurs non-SQL autonomes sur data products EDFG d'ici fin 2026
- 3+ entités en production active Starburst (hors CAGIP) d'ici déc. 2026
- CA Assurance go-live avant fin 2026

### Technical Risks & Blockers
| Risque | Impact | Mitigation | Owner | Statut |
|---|---|---|---|---|
| **Accès GCP** (service account + flows réseau landing zone) | Haut | Pascal contacte landing zone teams CA directement | Pascal | 🔴 Open |
| **Licence LLM interne** — bug toggle AIDA partiellement résolu (Alexandru Albu, 19 mai) | Haut | Toggle workaround validé — Mohamed doit retester | Mohamed | 🟡 In progress |
| **Dépendance Accenture** (CA Assurance) — risque BigQuery | Moyen | Démarrer PS Starburst dès mai pour contre-balancer | Gilles + Thierry | 🔴 Open |
| **Polaris/metastore direction** — irritant architecture | Moyen | Aligner avec équipe architecture CAGIP | Pascal | 🟡 In progress |
| **CAE org structure** — Egypt sous CASA/BPI/autre ? | Faible | Thierry clarifie structure contractuelle | Thierry | 🟡 In progress |
| **CATS sans réponse** | Faible | Thierry contact direct Damien Payusson par téléphone | Thierry | 🔴 Open |
| **SAS renewal** — CA banques de proximité ont renouvelé SAS déc. 2025 | Moyen | Positionner Starburst comme complémentaire (federation), pas substitutif | Pascal + Thierry | 🟡 À surveiller |

### SA Track
| Workstream | Phase | Contact CA | Bloquant | Notes |
|---|---|---|---|---|
| **AIDA Demo infra GCP** | Deployment | Mohamed Biyan | GCP access non sécurisé | Urgent — démo 29 mai |
| **EDFG Stargate architecture** | Architecture | Arnaud de Valois | Aucun | Workshops hebdo en cours |
| **CA Assurance GCP architecture** | Architecture | Gilles / Accenture | PS non démarré | 2-3 options GKE vs IaaS+KDP à préparer |
| **CA Egypt RFP tech support** | Architecture | Infatechs (Eslam, Mostafa) | Sizing 3 workers à valider | Revue conjointe 8 juin |
| **Compliance Trino → Starburst** | Migration | Benoît Lecadre, Joël Descônes | Aucun | Migration progressive |

**Architecture decisions in flight :**
- GCP : GKE vs IaaS+KDP pour CA Assurance — décision attendue avant fin mai
- Polaris vs HMS : direction metastore non tranchée avec CAGIP
- Stargate topology : 3 points de présence (AWS + GCP + OnPrem) — architecture validée en principe, déploiement non initié

**PS engagements :**
- PS CAGIP : 10-20 jours demandés par Gilles (à Gauthier Hamon) — BOC attendu, close 18 juin ($23,998)
- PS CA Assurance : 10-20 jours demandés — phases mai-juin + septembre, accord email non encore formalisé
- Gauthier Hamon (CAGIP AP) : onboardé mai 2026, interlocuteur commercial PS

---

## Command of the Message

### Before
> "Aujourd'hui, 10+ entités du groupe Crédit Agricole opèrent dans des silos data indépendants. Chaque consommation inter-entités nécessite un flux dédié ou une copie de données. Les métiers non-SQL n'ont pas accès aux data products sans assistance technique. Les clusters Trino existants fonctionnent sans enterprise security ni audit trail. La stratégie data groupe est définie, mais l'exécution est fragmentée entité par entité."

### After (with Starburst)
> "CAGIP opère une plateforme FLH unifiée avec 24 clusters Kubernetes en production. Les entités exposent leurs data products via Stargate cross-cluster, les droits d'accès se propagent automatiquement via les data contracts EDFG, et 100+ utilisateurs non-SQL interrogent les données du groupe en langage naturel via AIDA. L'infrastructure est souveraine, hybride, et réversible — sans déplacement de données entre GCP, AWS et on-prem."

### Required Capabilities
- Fédérer GCP + on-prem + AWS sans déplacement de données → **Starburst Stargate cross-cluster**
- agent conversationnel en français/anglais pour utilisateurs non-SQL → **AIDA 4.8.0+**
- Propager les droits d'accès automatiquement entre entités → **RBAC/ABAC + Stargate access propagation**
- Créer des data products avec documentation sémantique → **Starburst Data Products + Catalog**
- Garantir souveraineté et réversibilité sur architecture hybride → **Starburst KDP + GKE + formats ouverts Iceberg**

### Positive Business Outcomes
- **Adoption** : AIDA rend autonomes les métiers non-SQL sur les data products — sans formation SQL
- **Vitesse** : nouveau data product déployable en jours via FLH, contre des mois d'ETL classique
- **Coût** : infrastructure mutualisée CAGIP pour 10+ entités — pas de re-build par entité
- **AI** : tier Agentic + AIDA débloque l'accès LLM aux données fédérées sans déplacer une donnée
- **Conformité** : RGPD + data residency enforced à la couche requête, audit trail natif sur toutes les sources

### Negative Consequences of Inaction
- Démo AIDA 29 mai échoue → perte de confiance du management CAGIP sur la roadmap AI groupe
- Accenture impose BigQuery pour CA Assurance → lock-in GCP, souveraineté compromise
- Denodo s'implante à CACIB Compliance → tête de pont concurrente dans le groupe
- EDFG s'oriente vers solution propriétaire → marketplace sans réversibilité, formats fermés
- Délai amendement contrat → entités matures (EDFG $185k) bloquées commercialement

---

## Action Plan

### 30 jours — avant le 20 juin
| Track | Actions |
|---|---|
| **Commercial** | Réceptionner BOC PS CAGIP ($23,998) avant le 18 juin · Valider chiffrage EDFG avec Arnaud pour accélérer S2→S3 · Confirmer participation Pascal au User Club 9 juin avec Gilles |
| **Technical / SA** | Sécuriser accès GCP (service account + flows réseau landing zone) avant le 29 mai · Confirmer workaround LLM toggle avec Mohamed (Alexandru Albu validé le 19 mai) · Débriefer démo AIDA 29 mai avec Gilles + Mohamed · Préparer revue conjointe CA Egypt 8 juin |

### 60 jours — avant le 20 juillet
| Track | Actions |
|---|---|
| **Commercial** | Exploiter User Club 9 juin → identifier 2-3 nouveaux champions entités (LCL, KSIB, CMI) · Avancer EDFG vers S3-S4 (close date 1er sept.) · Formaliser engagement PS CA Assurance avec Gilles + Gauthier |
| **Technical / SA** | Préparer 2-3 architectures GCP pour CA Assurance (GKE vs IaaS+KDP) · Aligner CACIB ESG avec EDFG marketplace (intro François Painlong → Arnaud) · Valider décision metastore avec CAGIP (Polaris vs HMS) |

### 90 jours — avant le 20 août
| Track | Actions |
|---|---|
| **Commercial** | Finaliser amendement contrat (périmètre entités + migration Agentic) — cible sept. 2026 · Sécuriser engagement CAE post-décision RFP (juin-juil.) · Préparer pipeline KSIB + CMI avec Gilles (Q4) |
| **Technical / SA** | CA Assurance : atteindre jalon déploiement GCP (juil.) pour tenir deadline sept. · EDFG : démontrer 3 data products inter-entités actifs via Stargate · Compliance : finaliser migration Trino → Starburst |
