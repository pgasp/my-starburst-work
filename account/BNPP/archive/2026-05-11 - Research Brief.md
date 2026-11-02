# Research Brief — BNP Paribas (BNPP)
_Généré le : 2026-05-11_

## Synthèse rapide
BNPP est le plus gros contrat actif ($550K ARR) avec un potentiel d'expansion majeur sur 4 fronts simultanés : PA3i AIDA POC (kick-off à lancer aujourd'hui), MarTech/Adobe en validation sécurité, FRESH qui veut doubler sa capacité, et SAS migration ($500K ARR upside si RM-995 se débloque). Le risque immédiat est Denodo chez Fortis — à contre-attaquer via Dominique DO et Xuan-Son NGUYEN avant que ça se formalise.

---

## Statut SFDC
| Champ | Valeur |
|---|---|
| **Statut** | ✅ Abonnement actif |
| **ARR** | $550,710 |
| **Renouvellement** | Nov. 2027 |
| **Produit évalué** | SEP on-prem (1 500 vCPU, ext. sept. 2026) |
| **Dernière réunion** | 2026-05-11 |
| **AE** | Thierry Salmon-Legagneur |

> 💼 Opportunité ouverte **"BNP Paribas DP for IA"** — $185K, S1 Discovery, centrée sur PA3i AIDA POC.

---

## Contacts clés
| Nom | Rôle | Notes |
|---|---|---|
| **Cyrille Dupuydauby** | Head Architect Groupe ITG | Interlocuteur stratégique — budget, gouvernance, capacité |
| **Hamza CHTIOUI** | PA3i Lead | Champion AIDA POC — "stratégique pour défendre son budget MVP" |
| **Toan** | PA3i | Co-lead POC avec Hamza |
| **Emmanuel SALZARD** | JMG Production / Digital Reliability | Inbound proactif — use case agentic platform ITAM |
| **Dominique DO** | Lead Data Architect (org Xuan-Son) | Clé sur MarTech, SaaS migration, Fortis |
| **Xuan-Son NGUYEN** | CTO AI & IT Innovation | Stakeholder exécutif — décision Fortis/Denodo |
| **David Pédusso** | ITG STFS Fresh | Veut doubler la capacité pour 2027, intéressé par AIDA |
| **Jocelyn Sedes** | Fresh Local Regulatory Reporting | Data products via Starburst exposés BI/API/SQL |
| **Pierre BAJAC** | BCEF IT — Squad Socles Data | 2 SOW signés mars 2026 |
| Thierry Salmon-Legagneur | AE Starburst | Owner opportunités |
| Pascal Gasp | SA Starburst | — |

---

## Ce qu'on sait (interne)

### Appels récents (Chorus)
- **2026-05-11** — Point BNPP/Starburst avec Cyrille : Fresh veut doubler sa capacité 2027 + intérêt AIDA ; Fortis compare Denodo (moins cher) ; MarTech Adobe en cours de validation CDF ; deadline budget 27 mai ; stratégie +20% vCPU à budget stable pour réduire le coût unitaire
- **2026-05-06** — POV AI AIDA : licence AIDA trial livrée à PA3i le 5 mai ✅ ; kick-off Hamza + Toan à planifier avant le 11 mai ; Emmanuel SALZARD inbound pour use case agentic
- **2026-05-05** — Projets connexes : MarTech/Adobe architecture validée (mTLS/Apigee), doc envoyée le 28 avril — en attente validation CDF + review ITJ ; BCEF IT 2 SOW signés (Architecture Assessment + Data Product Advisory)

### Activité CRM (SFDC via Glean)
- ITG STFS Fresh : **en production** (stress tests Prométhée, simulation financière, calcul profil de risque)
- FRESH Local Regulatory Reporting : **en scoping** avec Jocelyn Sedes — data products exposés BI/API/SQL, stack Teradata-heavy
- AIDA trial license obtenue Deal Desk et livrée PA3i le 5 mai ✅
- SOW BCEF IT x2 signés mars 2026 en cours d'exécution
- Opport. ELA documentée : scénarios à **$8M ACV** (Hadoop + Teradata + SAS + AI)
- **RM-995** (SAS take-out roadmap) : statut **On Hold** au 28 avril 2026 — bloquant pour formaliser la motion SAS

### Actions ouvertes
- [ ] **Pascal** — Répondre à David Pedoussaut (david.pedoussaut@bnpparibas.com) sur ses 4 questions SAS migration 🔴 EN ATTENTE (email reçu ~5 mai, pas encore répondu)
  - Q1 : Starburst peut-il lire et exécuter des programmes SAS natifs depuis NAS/DW/S3 DMZR ?
  - Q2 : Si oui, quelles sont les limitations actuelles du connecteur SAS ?
  - Q3 : Les futurs modèles devront-ils obligatoirement être redéveloppés hors SAS (ex. Dataiku) ?
  - Q4 : Le connecteur SAS est-il en version release et déjà utilisé en production ?
- [ ] **Pascal + Thierry** — Lancer kick-off PA3i AIDA POC avec Hamza + Toan 🔴 AUJOURD'HUI (dû avant 11 mai)
- [ ] **Thierry** — Qualifier use case agentic Emmanuel SALZARD (Jean-Michel Garcia Production) 🟡
- [ ] **Thierry** — Clarifier projet MarTech + identifier contact Fortis (Michael Khyber) 🟡
- [ ] **Thierry** — Fournir benchmarks SaaS migration + sizing à Cyrille/Dominique 🟡
- [ ] **Cyrille** — Répondre à Fresh sur le besoin de capacité 2027 avant le **27 mai** 🟡
- [ ] **Cyrille** — Coordonner avec Dominique sur MarTech capture requirements + SaaS program 🟡

---

## Intel externe (Web)

### Signaux marché
- **LLM-as-a-Service souverain** : BNPP a déployé une plateforme LLM interne sur ses propres datacenters (GPU on-prem), avec Mistral AI comme partenaire — aligne avec le positionnement SEP on-prem + AIDA ([BNP Paribas](https://group.bnpparibas/en/press-release/bnp-paribas-provides-its-businesses-with-an-llm-as-a-service-platform-to-accelerate-the-industrialization-of-generative-ai-use-cases))
- **750+ use cases IA en production** — la banque est dans une phase d'industrialisation, pas d'expérimentation, ce qui favorise une plateforme data robuste ([BNP Paribas](https://group.bnpparibas/en/news/at-bnp-paribas-artificial-intelligence-has-entered-a-new-dimension))
- **Stratégie IA** : objectif €500M de valeur IA, accent sur souveraineté et sécurité — renforce le positionnement SEP on-prem vs. SaaS cloud ([The Banking Scene](https://thebankingscene.com/opinions/bnp-paribas-accelerates-ai-integration-what-this-means-in-practice/))

### Recrutement
- Pas de signaux de recrutement data spécifiques identifiés — BNPP internalise fortement

---

## Projets actifs
| Projet | Statut | Contact | Signal |
|---|---|---|---|
| **PA3i AIDA POC** | 🔴 Kick-off à lancer | Hamza, Toan | Licence livrée, POC décroché du upgrade 474→479 |
| **MarTech / Adobe** | 🟡 Validation CDF en cours | Dominique DO | Architecture mTLS/Apigee validée, deadline ~mai |
| **FRESH capacité 2027** | 🟡 Budget planning (deadline 27 mai) | David Pédusso | Veut doubler + intérêt AIDA |
| **BCEF IT SOW x2** | 🟢 En cours | Pierre BAJAC | Architecture Assessment + Data Product Advisory |
| **Emmanuel SALZARD — Agentic** | 🟡 À qualifier | Emmanuel SALZARD | Inbound proactif, use case ITAM production AI |
| **Fortis / Denodo** | 🔴 CONFIRMÉ | Dominique DO, Xuan-Son | Fortis réduit son footprint Starburst au profit de Denodo (confirmé 11 mai) — impact ARR à chiffrer |
| **SAS migration** | 📋 Bloqué RM-995 | Cyrille | €10M budget BNPP, +$500K ARR potentiel — roadmap On Hold |
| **FRESH Local Regulatory** | 🟡 Scoping | Jocelyn Sedes | Data products exposés BI/API/SQL, Teradata-heavy |
| **Migration BNP Pologne** | 🟡 En cours | Cyrille | Hadoop → Object Storage + Starburst + Airflow |

---

## Signaux de qualification
| Signal | Statut |
|---|---|
| Budget identifié | ✅ Contrat actif $550K + SOW BCEF + $185K pipeline IA |
| Champion technique | ✅ Hamza (PA3i), Cyrille (groupe), David (FRESH) |
| Cas d'usage défini | ✅ AIDA POC, MarTech, FRESH, SAS migration |
| Timeline | ✅ POC mai 2026, budget deadline 27 mai, renouvellement nov. 2027 |
| Compétition | Denodo (Fortis — Data Marketplace), BigQuery possible via Accenture |

---

## Prochaine action recommandée
**Action :** Lancer le kick-off PA3i AIDA POC avec Hamza + Toan — définir scope, critères de succès, data product showcase
**Avec :** Hamza CHTIOUI, Toan (PA3i)
**Accroche :** "Le POC AIDA peut démarrer maintenant, indépendamment de l'upgrade 474→479 — la licence est livrée."

> 🔴 **Fortis confirmé le 11 mai** : réduction footprint Starburst → Denodo. Contacter Dominique DO + Xuan-Son NGUYEN en urgence pour contenir la décision et éviter la contagion sur les autres entités. Angle : Denodo ne couvre pas AIDA/agentic.

---

## Sources
- Fiche locale : `BNPP.md`
- Notes de réunion : 2026-05-11, 2026-05-06, 2026-05-05
- Glean SFDC : opportunités BNP Paribas DP for IA, FRESH, ELA, SAS take-out
- Glean Chorus : Point BNPP/Starburst 11 mai, POV AI 6 mai
- Web : BNP Paribas group press, The Banking Scene
