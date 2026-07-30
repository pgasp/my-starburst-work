# Weekly 1:1 — Pascal Gasp / Korbi Zollner

Date : 6 mai 2026

---

## 🔴 Top of Mind — Cette Semaine

### 1. Crédit Agricole CAGIP — Démo AI 29 mai (100-200 stakeholders)
**C'est le deal le plus time-sensitive du portefeuille.**

- Mohamed (CAGIP) prépare la démo AIDA agent conversationnel. Gilles Barthe est le champion côté CA.
- **Bloquants critiques non résolus :**
  - Accès GCP (service account + ouverture réseau landing zone) — pas encore sécurisé
  - Licence LLM (interne CA ou Vertex AI GCP) — pas encore sécurisé
  - Sandbox Starburst 4.8.0 + AIDA en cours (trial licence via Thierry)
- Décision architecture GCP attendue cette semaine (GKE vs IaaS+KDP)
- **Besoin de support :** Pascal présent le 29 mai doit être validé par Gilles → Thierry relance. Si tu peux pousser en interne pour accélérer la trial licence / escalade, c'est le bon moment.

---

### 2. BNPP ITG PA3i — PoC AIDA Kick-off 11 mai
- Licence livrée le 5 mai (Thierry via Deal Desk)
- Hamza CHTIOUI : *"PoC Starburst AI va m'aider pour demander/défendre du budget pour un MVP"* — motivation très claire
- **Nouveau :** Emmanuel SALZARD (JMG Production) veut brancher Starburst comme data layer de sa **plateforme agentic** (Digital Reliability / ITAM). Hamza reste product owner, Emmanuel apporte le use case. C'est l'extension naturelle du PoC vers un usage agentic enterprise.
- **Kick-off à planifier cette semaine avec Hamza + Toan**

---

### 3. BNPP ITG FRESH — Power BI + SAS migration
- Power BI Gateway validé comme workaround (ODBC, SSO fonctionnel)
- SAS migration : trajectoire progressive 4 phases présentée → bonne réception
- AIDA sandbox tests prévus **11 mai** — liés au même cluster que PA3i
- Contrainte à surveiller : données sensibles transitant par Azure tenant BNP (évaluation risque en cours chez eux)

---

## 🟡 POCs Actifs

### iMSA (via Sopra Steria)
- **Phase installation : 4-22 mai en cours**
- Compétition : Starburst vs Denodo vs Trino (Trino testé en interne par MSA)
- Denodo avancé sur la couche sémantique ; Starburst différencié sur les connecteurs + AI
- Testing juillet. ~67% probabilité de sélection.
- **Action Pascal :** Support technique POC si sélectionné

### CNAM — Workshop livré 30 avril
- 2 sessions livrées ; démo AIDA sur données fraude transport — 20 min pour deployer les Data Products
- Décisions clés actées : architecture décentralisée obligatoire, Data Products prérequis à l'IA, qualité données avant IA conversationnelle
- **Statut :** Bonne avancée, next step à définir avec Thierry

---

## 📦 Pipeline — Points d'attention

| Compte | Opportunité | Statut | Next Step |
|---|---|---|---|
| **ADP** | Migration Synapse → Starburst (€250k/an, SPA 1TB/jour, 2K Power BI users) | Sizing livré 4 mai | Follow-up Yann — confirmer réception et next step |
| **Unicancer** | OncoDS — federated health data network (20 cancer centers) | Discovery faite, no reply 11 jours | Thierry relancer Axelle Menu |
| **Uniko** | New inbound — Galaxy eval (digital real estate, Grèce) | Fit scorecard fait, RFP reçu | Vincent (Mid-Market) qualifie compétition + budget |

---

## 🚧 Blockers — Escalade possible

| Blocant | Compte | Ce qu'il faut |
|---|---|---|
| GCP access + LLM license non sécurisés | CAGIP | Accélérer si contacts internes CA Groupe possibles |
| Validation présence Pascal le 29 mai | CAGIP | Gilles doit confirmer → Thierry bloqué |
| France Travail — PyStarburst doc | France Travail | Action Pascal overdue, pas de blocage externe |
| INCA — Kerberos fix ENG-1682 | INCA | Track Engineering LTS mai |

---

## 📣 Marketing & Visibilité

- **Interview ITforBusiness** (Alain Clapaud) ✅ — réalisée le 4 mai, dossier Cloud hybride/multicloud, publication à venir
- **Tribune Souveraineté des données** 🔴 — Final Approval Pascal manquant, deadline **14 juin**
- **SantExpo Paris** 🟡 — 20-21 mai, préparation messaging à faire
- Podcast CAP IT Tech Impulse publié le 2 juin

---

## 🎯 Focus Semaine Prochaine

1. **CAGIP** : Décider architecture GCP + débloquer accès réseau avant que Mohamed soit bloqué
2. **BNPP PA3i** : Kick-off AIDA confirmé 11 mai — préparer le onboarding
3. **Tribune Souveraineté** : Valider le doc (15 min) avant que Carla relance
4. **ADP** : Confirmer next step avec Yann post-sizing

---

*Pascal Gasp — SE South EMEA · Sources : notes compte mai 2026 + daily briefs 29 avr / 5 mai*
