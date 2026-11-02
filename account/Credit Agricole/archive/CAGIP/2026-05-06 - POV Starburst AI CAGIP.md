# CAGIP / CA Group — POV Starburst AI

Mis à jour : 6 mai 2026

---

## Contexte & Opportunité

Crédit Agricole Group évalue les capacités AI de Starburst depuis début 2026. La stratégie est claire : **passer des dashboards figés à des agents analytiques conversationnels** qui interrogent directement les data products fédérés, en langage naturel, en respectant les droits d'accès existants.

La demande vient à la fois **du bas** (Mohamed + équipe CAGIP qui préparent une démo pour 100-200 stakeholders le 29 mai) et **du haut** (Gilles Barthe, qui veut positionner AIDA comme accélérateur d'adoption de la plateforme FLH auprès des métiers non-SQL).

> *"Leveraging AI features as adoption accelerator for SQL-challenged users"* — compte-rendu interne, 28 avril 2026

---

## Ce que fait AIDA chez CA

### agent conversationnel / Natural Language Querying
- L'utilisateur pose une question en français ou en anglais → AIDA génère et exécute la requête SQL → retourne le résultat en langage naturel
- S'appuie sur les **data products déjà exposés** dans le catalogue Starburst — les droits d'accès sont automatiquement respectés
- Cible : Data Analysts et Data Scientists peu à l'aise avec SQL, chefs de projet, métiers

### Agents Analytiques (roadmap)
- Au-delà du agent conversationnel : agents capables de créer des graphes, interpréter les données, s'intégrer à des systèmes externes et des catalogues
- Architecture : couche agent au-dessus du moteur de fédération Starburst — la fondation reste le moteur de requêtes, l'agent ajoute l'interprétation
- Nom interne Starburst : **"Ida"** (IA for Decision Analytics) — à ne pas confondre avec le projet interne CA portant le même acronyme "AIDA"

> ⚠️ **Conflit de nommage** : CA possède un projet interne également appelé "AIDA". Utiliser "Starburst AI Data Assistant" ou "AIDA Starburst" pour différencier lors des présentations internes.

---

## Démo 29 Mai — Plan & Bloquants

### Contexte
- Événement interne CAGIP : fin de sprint, présentation aux 100-200 stakeholders (architectes, chefs de projet, business users)
- **Mohamed** prépare la démo agent conversationnel avec "surprises" (éléments d'effet waouh)
- Pascal coordonne sur le contenu et l'infrastructure

### Architecture cible de la démo
```
LLM (interne CA ou GCP Vertex AI)
          ↓
       AIDA (Starburst 4.8.0+)
          ↓
  Data Products fédérés (Starburst)
          ↓
Sources CA (on-prem + GCP)
```

### Bloquants critiques

| Bloquant | Responsable | Statut |
|---|---|---|
| **Accès GCP** (service account + flows réseau landing zone) | Pascal + Landing Zone CA | 🔴 Non sécurisé |
| **Licence LLM interne** (ou accès Vertex AI GCP) | Pascal + Gilles | 🔴 Non sécurisé |
| Cluster Starburst 4.8.0 (sandbox AIDA) | Mohamed + Pascal | 🟡 En cours |
| Framing "expérimentation" vs PoC (conformité licence) | Gilles + Thierry | 🟡 Validé verbalement |

### Architectures GCP à évaluer (Pascal + Mohamed)
1. **GKE (Google Kubernetes Engine)** — natif GCP, le plus simple opérationnellement
2. **IaaS + KDP (Kubernetes Data Platform)** — plus flexible, proche du modèle on-prem
3. ~~OpenShift sur GCP~~ — écarté (non viable)

---

## Positionnement Starburst AI chez CA

### Pourquoi maintenant
- CA Groupe passe à des déploiements production H2 2026 — les sandbox et dev actuels doivent prouver la valeur avant la bascule
- Les métiers ont du mal à adopter Starburst en SQL pur → AIDA est le déclencheur d'adoption
- EDFG Data Marketplace crée le stock de data products → AIDA les rend accessibles sans SQL

### Différenciateurs clés vs concurrents
| Axe | Starburst AI | Denodo / Dremio |
|---|---|---|
| Fédération multi-cloud | Natif (Stargate) | Partiel |
| Droits d'accès dans l'agent | Hérités automatiquement du moteur | Variable |
| Open standards (Iceberg, Trino) | Natif — pas de lock-in | Moins ouvert |
| Agent sur data products | Architecture cible | Non natif |
| Réversibilité | Garantie (formats ouverts) | Risque propriétaire |

### Références clients financiers (à utiliser en démo)
- **Bank of America** — plus grand deal Starburst ; rationalization + AI agent ; validation du marché financier
- **HSBC** — point d'accès unique sur BigQuery + Databricks + Azure ; même profil multi-cloud que CA
- *Ces références peuvent être citées anonymisées si nécessaire*

### "Golden Rules" — Gouvernance AI
CA insiste sur un cadre de bonnes pratiques pour éviter les dérives. À préparer :
- Règles d'usage des agents (scope des requêtes autorisées, pas d'export massif)
- Lifecycle management des data products exposés à AIDA
- Audit trail des requêtes générées par l'agent

---

## Roadmap AI CA Group

| Horizon | Étape |
|---|---|
| **29 mai 2026** | Démo agent conversationnel AIDA — événement fin de sprint (100-200 stakeholders) |
| **11-13 mai 2026** | Démo EDFG/CASA avec Arnaud — data products + fédération + AI en contexte |
| **H2 2026** | Déploiements production sur les entités matures (Assurance, EDFG, Compliance) |
| **H2 2026** | Migration licences → tier Agentic (procurement en cours) |
| **2027+** | Agents analytiques autonomes sur le marketplace EDFG inter-entités |

---

## Contacts AI

| Nom | Rôle | Lien avec AI |
|---|---|---|
| **Gilles Barthe** | Lead CAGIP | Champion AI côté CA — porte la démo 29 mai auprès du management |
| **Mohamed Biyan** | Ingénieur FLH dédié | Prépare la démo AIDA agent conversationnel |
| **Arnaud de Valois** | EDFG / CASA | Data products → couche sémantique pour les agents |
| **Tarek** | Renfort équipe (arrivée 11 mai) | Support Mohamed pour démo + sandbox |
| **Pascal Gasp** | SE Starburst | Coordination technique démo, infra GCP, sandbox |
| **Thierry Salmon-Legagneur** | AE Starburst | Licence Agentic, framing expérimentation, contacts PS |

---

## Action Items AI

| Owner | Action | Urgence |
|---|---|---|
| **Pascal** | Sécuriser accès GCP — service account + ouverture flows réseau landing zone | 🔴 Critique |
| **Pascal** | Valider option LLM : licence interne CA vs Vertex AI GCP | 🔴 Critique |
| **Pascal + Mohamed** | Monter sandbox Starburst 4.8.0 + AIDA (trial licence Thierry) | 🔴 Avant 29 mai |
| **Pascal + Mohamed** | Proposer 2-3 architectures GCP à Gilles pour décision rapide | 🔴 Cette semaine |
| **Pascal** | Préparer démo AIDA sur données CA contextualisées (pas de démo générique) | 🔴 Avant 29 mai |
| **Thierry** | Confirmer participation Pascal à l'événement interne 29 mai (Gilles doit valider) | 🔴 Immédiat |
| **Thierry** | Fournir trial licence AIDA pour le sandbox CA (comme fait pour BNPP) | 🟡 Dès que sandbox prêt |
| **Gilles** | Valider framing "expérimentation" avec son management (conformité licence) | 🟡 Mai |
| **Pascal** | Préparer références Bank of America / HSBC en version anonymisée pour la démo | 🟡 Avant 29 mai |

---

*Préparé par Pascal Gasp — SE South EMEA, Starburst Data*  
*Sources : notes bi-weekly CAGIP mars → avr. 2026 · réunion CACIB ESG avr. 2026*
