# Research Brief — Crédit Agricole (CAGIP)
_Généré le : 2026-05-11_

## Synthèse rapide
CAGIP est le compte le plus stratégique et le plus complexe du portefeuille : 30 clusters Kubernetes actifs, 10 projets en parallèle sur les entités du groupe, et deux deadlines critiques cette semaine et le 29 mai. Le risque principal est opérationnel — les bloquants GCP + LLM pour la démo AI du 29 mai ne sont pas levés. La prochaine action immédiate est la démo EDFG/CASA cette semaine (11-13 mai).

---

## Statut SFDC
| Champ | Valeur |
|---|---|
| **Statut** | ✅ Abonnement actif |
| **ARR** | $147,168 |
| **Renouvellement** | Nov. 2028 |
| **Produit évalué** | SEP (+ migration vers tier Agentic en cours) |
| **Dernière réunion** | 2026-05-06 |
| **AE** | Thierry Salmon-Legagneur |

> ⚠️ SFDC : l'opportunité principale est marquée **"Not Healthy"** avec des next steps stales — à mettre à jour avec Thierry.
> 💼 Opportunité PS-only **10 jours / $24K** en cours (S4 Negotiate & Close) — proposition envoyée le 23 avril, accord email de CAGIP le 22 avril.

---

## Contacts clés
| Nom | Rôle | Notes |
|---|---|---|
| **Gilles Barthe** | Lead CAGIP / FLH | Champion principal, pilote la plateforme et les entités |
| **Mohamed Biyan** | Ingénieur FLH Starburst (full-time) | Prépare la démo AIDA agent conversationnel du 29 mai |
| **Tarek** | Nouveau renfort CAGIP | Arrivé le 11 mai — à onboarder |
| **Arnaud de Valois** | EDFG / CASA — Data Marketplace | Démo cette semaine (11-13 mai) |
| **François Painlong** | CACIB — Responsable Programme ESG IT | Early stage, ESG data federation |
| **Tamer Anna** | CA Egypt — CTO | RFP actif, suivi post-29 avril |
| Gautier Hamon | CAGIP — AP | gautier.hamon@ca-gip.fr |
| Thierry Salmon-Legagneur | AE Starburst | Owner opportunités |
| Pascal Gasp | SA Starburst | — |

---

## Ce qu'on sait (interne)

### Appels récents (Chorus)
- **2026-04-21** — Point de Synchro CAGIP Starburst : Thierry à proposer date alternative pour présentation CA Egypt avec Tamer + Mohamed Elnagar ; Gilles à demander PS days à Starburst ; Gilles à initier discussion procurement pour upgrade licence Agentic ; Pascal + Mohamed à préparer infra GCP pour démo

### Activité CRM (SFDC via Glean)
- 2026-04-23 : Proposition PS-only envoyée (10 jours / $24K) — accord email CAGIP reçu le 22 avril
- 2026-04-21 : Meeting complété (Point de Synchro)
- 2026-04-19 : Discussion EDFG multi-entités
- Starburst positionné comme **offre groupe transversale** — pas uniquement CAGIP isolé

### Actions ouvertes
- [ ] **Pascal + Mohamed** — Sécuriser accès GCP + licence LLM pour démo 29 mai 🔴 CRITIQUE
- [ ] **Pascal** — Contacter landing zone teams pour ouverture flows réseau GCP 🔴 CRITIQUE
- [ ] **Pascal + Mohamed** — Préparer 2-3 architectures GCP (GKE vs IaaS+KDP) 🔴 Avant 29 mai
- [ ] **Pascal** — Préparer démo EDFG/CASA avec Arnaud de Valois 🔴 CETTE SEMAINE (11-13 mai)
- [ ] **Thierry** — Confirmer participation Pascal à l'événement interne 29 mai avec Gilles 🔴 Immédiat
- [ ] **Thierry** — Suivre CA Egypt post-meeting 29 avril avec Tamer Anna 🟡
- [ ] **Gilles** — Initier amendement contrat + évolution licences (mai) 🟡
- [ ] **Gilles** — Confirmer participation user club 9 juin à Thierry 🟡

---

## Intel externe (Web)

### Signaux marché
- **Plateforme IA souveraine hybride** : CA construit une infra IA hybride cloud/on-prem avec cloud bursting — aligne exactement avec le positionnement FLH + Starburst ([LeMagIT](https://www.lemagit.fr/etude/Le-Credit-Agricole-se-construit-une-plateforme-souveraine-dIA-hybride))
- **Structure data/IA groupe 2026** : CA crée une structure dédiée data, IA et confiance numérique en 2026 — data marketplace en phase de test ([CIO Online](https://www.cio-online.com/actualites/lire-olivier-biton-credit-agricole--agir-a-l-echelle-du-groupe-sur-la-data-et-l-ia-16845.html))
- **CACIB — AI + data** : lancement d'une plateforme de market research IA connectant ~100 sources externes — signal d'adoption AI active côté CACIB ([CA CIB](https://www.ca-cib.com/en/news/market-research-credit-agricole-cib-combines-ai-and-data))
- **Décommissionnement legacy** : ~30% des systèmes legacy à décommissionner sur 3 ans — opportunité migration et consolidation Starburst

### Recrutement
- Pas de signaux de recrutement data spécifiques identifiés — le groupe internalise via CAGIP/KDP

---

## Signaux de qualification
| Signal | Statut |
|---|---|
| Budget identifié | ✅ Contrat actif + PS-only $24K en négociation |
| Champion technique | ✅ Gilles Barthe (CAGIP), Mohamed Biyan |
| Cas d'usage défini | ✅ 10 projets actifs sur les entités |
| Timeline | ✅ Démo 29 mai, go-live CA Assurance sept. 2026 |
| Compétition | Denodo (CA Egypt, Fortis), BigQuery/Accenture (CA Assurance), Dremio (Personal Finance) |

---

## Projets actifs par entité
| Entité | Projet | Priorité | Échéance |
|---|---|---|---|
| EDFG / CASA | Data Marketplace (Arnaud de Valois) | 🔴 | Démo 11-13 mai |
| CA Assurance | 50 domaines data, PS 10-20j demandés | 🔴 | Go-live sept. 2026 |
| CAGIP interne | Démo AI agent conversationnel (100-200 stakeholders) | 🔴 | 29 mai 2026 |
| CA Egypt | RFP data lake, Starburst dans l'AO | 🟡 | En cours |
| CACIB | ESG data federation | 🟡 | User club 9 juin |
| Compliance | Migration Trino → Starburst | 🟡 | — |
| CATS | Data AI Studio restart | 🟡 | Fin mai / juin |
| KSIB | Cluster demandé | 📋 | — |
| CMI | Early stage | 📋 | — |
| LCL | Intérêt cloud / réversibilité | 📋 | — |

---

## Prochaine action recommandée
**Action :** Préparer et livrer la démo EDFG/CASA avec Arnaud de Valois
**Avec :** Arnaud de Valois, Gilles Barthe
**Accroche :** Marketplace de données inter-entités avec data products fédérés via Stargate — démo live Starburst 4.8 + AIDA

---

## Sources
- Fiche locale : `Credit Agricole.md` + `2026-05-06 -Projets Actifs par Entité.md`
- Glean Chorus : Point de Synchro CAGIP 2026-04-21
- Glean SFDC : opportunités CAGIP, CAGIP PS-only, CA Assurance
- Web : CIO Online, LeMagIT, CA CIB pressroom
