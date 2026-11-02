# BNPP — POV Starburst AI (ITG PA3i)

Mis à jour : 6 mai 2026

---

## Contexte & Opportunité

BNP Paribas ITG PA3i (Data Products) opère Starburst en mode **"Query as a Service"** pour les entités BNPP (BCEF, Fortis, BNL, BCNA, Cardif, Personal Finance, etc.). Après plusieurs mois de travail sur la migration Datahub V1→V2, les bonnes pratiques opérationnelles et le projet MarTech/Adobe, **l'équipe ITG PA3i est maintenant prête à tester les fonctionnalités AI de Starburst (AIDA)** dans le cadre d'un PoC structuré.

Hamza CHTIOUI (PA3i Lead) a confirmé explicitement que ce PoC est stratégique pour lui : *"Le PoC Starburst AI va m'aider pour demander/défendre du budget pour un MVP et pour assurer la suite."*

---

## Plateforme Starburst chez BNPP

| Dimension | Détail |
|---|---|
| Produit | Starburst Enterprise Platform (SEP) — on-prem |
| Version actuelle | 474 (upgrade en cours vers 479-e.5) |
| Modèle | "Query as a Service" géré par PA3i pour les entités BNPP |
| Licence | 1 500 vCPU (étendue jusqu'à fin sept. 2026 pour couvrir les tests AI) |
| Image custom | starburst-enterprise 479-e.5 avec plugins : Ranger, Iceberg, Kafka, netezza, cassandra, elasticsearch, mongodb, oracle, postgresql, teradata, geospatial, spooling-filesystem, ClickHouse |
| Infrastructure | On-prem BNPP, DMZR, intégration Apigee/APG + mTLS |

---

## PoC Starburst AI / AIDA

### Statut
**Licence livrée le 5 mai 2026 — Kick-off à planifier à partir du 11 mai 2026.**

### Chronologie

| Date | Événement |
|---|---|
| Fév. 2026 | Itération #2 Best Practices BCEF IT / PA3I / Starburst — premiers échanges sur usages BI/IA en autonomie |
| Avr. 2026 | Thierry : *"BCEF déploie largement les Data Products Starburst et l'équipe d'Hamza va tester très prochainement nos fonctionnalités IA"* |
| 15 avr. 2026 | Thread "Support version 474" — Hamza confirme que le PoC AI est décorrélé de l'upgrade 474→479 |
| 30 avr. 2026 | Toan demande la création de la licence PoC Starburst AI, démarrage souhaité le 11/05 |
| 30 avr. 2026 | Hamza : *"PoC Starburst AI va m'aider pour demander/défendre du budget pour un MVP"* |
| 5 mai 2026 | Thierry obtient la licence auprès du Deal Desk — fichier : `BNP Paribas ITG - 2026-05-05T171726.771.license` |
| 5 mai 2026 | Licence transmise à l'équipe PA3i |
| 5 mai 2026 | **Emmanuel SALZARD** (JMG Production) contacte Thierry en inbound — a discuté avec Hamza, souhaite tester Starburst pour alimenter sa plateforme agentic |
| 11 mai 2026 | Date de démarrage souhaitée par PA3i |

### Périmètre attendu du PoC
- **AIDA** : Natural Language Querying sur données fédérées — accès self-service pour Data Analysts et Data Scientists sans SQL avancé
- **Isolation des usages BI/IA** : spécialisation d'instances Starburst avec catalogues synchronisés (workloads opérationnels vs self-service)
- **Data Products IA** : usages IA au-dessus des Data Products déjà déployés dans le Datahub V2
- Scope pressenti : BCEF IT + PA3i dans un premier temps, puis extension aux entités via l'offre QaaS

### Motivation interne (Hamza)
Le PoC doit lui permettre de construire un **dossier budgétaire pour un MVP** et sécuriser la suite. Opportunité SE à fort impact pour transformer ce PoC en engagement commercial élargi.

---

## Nouveau Use Case — Plateforme Agentic JMG Production

**Contact inbound du 5 mai 2026 :** Emmanuel SALZARD contacte Thierry directement (*"Salut Thierry, t'es toujours chez Starburst ?"*) après avoir échangé avec Hamza.

### Contexte Emmanuel SALZARD
- **Manager** : travaille dans l'organisation de **Jean-Michel Garcia (JMG)** — [LinkedIn](https://www.linkedin.com/in/jean-michel-garcia/)
- **Périmètre** : ITAM (IT Asset Management), référentiels et **programme AI de la production** — domaine *Digital Reliability*
- **Démarche** : a discuté avec Hamza et souhaite tester les solutions Starburst pour **présenter de la data à sa plateforme agentic**
- **Organisation** : *"Hamza reste le product owner /// moi j'amène le use case"* — Emmanuel est le porteur du cas d'usage, Hamza est le fournisseur technique via QaaS

### Positionnement SE
Ce use case est stratégiquement important : il étend le PoC AIDA au-delà du self-service BI vers un **usage agentic natif** (data layer d'une plateforme d'agents AI). C'est exactement le scénario cible pour Starburst SEP + AIDA en entreprise.

Points à clarifier lors du kick-off :
- Architecture de la plateforme agentic JMG (LLM, orchestrateur, type d'agents)
- Données consommées : référentiels ? ITAM assets ? logs production ?
- Mode d'accès attendu : SQL via AIDA / NLQ, API REST, ou fédération directe ?
- Périmètre data côté BNPP : sources connectées via le QaaS PA3i

---

## Contacts Clés

| Nom                    | Rôle                                     | Entité          | Contact                                          |
| ---------------------- | ---------------------------------------- | --------------- | ------------------------------------------------ |
| **Jean-Michel Garcia** | Head (JMG) — Digital Reliability / Production AI | ITG Production | [LinkedIn](https://www.linkedin.com/in/jean-michel-garcia/) |
| **Emmanuel SALZARD**   | ITAM / Référentiels / Programme AI Production | JMG — Digital Reliability | emmanuel.salzard@bnpparibas.com |
| **Hamza CHTIOUI**      | Data Products Lead                       | ITG PA3i        | hamza.chtioui@bnpparibas.com · +33 6 65 80 60 36 |
| **TRAN Khanh-Toan**    | Data Engineer                            | ITG PA3i        | khanhtoan.tran@bnpparibas.com                    |
| **Dominique DO**       | Solution & Technical Architect           | ITG / A2I - APS | dominique.do@bnpparibas.com                      |
| **Cyrille DUPUYDAUBY** | Group Technical Reference Head Architect | ITG             | cyrille.dupuydauby@bnpparibas.com                |
| **Pierre BAJAC**       | Responsable Squad Socles Data            | BCEF IT – 2DAI2 | pierre.bajac@bnpparibas.com · 06 43 71 20 00     |
| **Xuan-Son NGUYEN**    | CTO AI & IT Innovations                  | BCEF            | xuanson.nguyen@bnpparibas.com · +336 81 68 16 12 |
| Ankur SAINI            | Externe                                  | ITG             | ankur.saini@externe.bnpparibas.com               |
| Frederic DHOME         | Externe                                  | ITG             | frederic.dhome@externe.bnpparibas.com            |
| Sofiane HACIANE        | Externe                                  | ITG             | sofiane.haciane@externe.bnpparibas.com           |

---

## Action Items

| Owner | Action | Échéance |
|---|---|---|
| **Pascal** | Transmettre la licence AIDA à Toan (version téléchargeable pour tests) | 🔴 Immédiat |
| **Pascal + Thierry** | Planifier le kick-off PoC Starburst AI avec Hamza + Toan | 🔴 Avant le 11 mai |
| **Thierry** | Organiser point avec Emmanuel SALZARD (JMG) à son retour — comprendre la plateforme agentic et qualifier le use case | 🔴 Dès retour Thierry |
| **Pascal** | Confirmer réception doc mTLS/Apigee par Dominique (problème rendu image signalé 28 avr.) | À faire |
| **Dominique** | Validation mTLS Adobe par sécurité CDF + revue architecture ITJ | En cours |
| **Thierry** | Vérifier contract terms + limites vCPU avec Cyrille | Prévu |
| **Hamza** | Aligner config timeout Apigee avec lifecycle requêtes Starburst | En attente |

---

## Sources Gmail

| Thread | Lien |
|---|---|
| Inbound Emmanuel SALZARD — "t'es toujours chez starburst ?" | [Gmail](https://mail.google.com/mail/u/#inbox/19df8d6ec7d03252) |
| starburst bi-weekly (PoC licence + kick-off) | [Gmail](https://mail.google.com/mail/u/#inbox/19dbf09ce1667a9d) |
| Test License for AIDA (Deal Desk) | [Gmail](https://mail.google.com/mail/u/#inbox/19df8bbc04eaed59) |
| Support de la version Starburst 474 (contexte PoC AI) | [Gmail](https://mail.google.com/mail/u/#inbox/19d913c4867b8e7c) |
| [BNP Prométhée] Connexion Starburst Power BI RS | [Gmail](https://mail.google.com/mail/u/#inbox/19db0aa681ddb88a) |
| [Datahub V2 BNPP BCEF] Demande SOW | [Gmail](https://mail.google.com/mail/u/#inbox/19ce244d1a8e6833) |
| [BNPP] Best Practices BCEF IT / PA3I / Starburst Itération #2 | [Gmail](https://mail.google.com/mail/u/#inbox/19c4e69e95012802) |
| Projet Data Market Place Fortis vs Denodo + BNP Pologne | [Gmail](https://mail.google.com/mail/u/#inbox/19cafaa948f17433) |

---

*Préparé par Pascal Gasp — SE South EMEA, Starburst Data*
