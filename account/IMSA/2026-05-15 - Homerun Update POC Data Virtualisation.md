# IMSA (via Sopra Steria) — POC Data Virtualisation

*Update: May 15, 2026*

**Status: 🟡 POC Active — Installation terminée (4-22 mai), phase de testing à venir (juillet 2026)**

---

## Context

IMSA (Mutualité Sociale Agricole) explore une solution de virtualisation de données pour moderniser sa plateforme décisionnelle vers une architecture Lakehouse, décommissionner Info Centre (Oracle/OpenText), et fédérer l'accès à des sources hétérogènes (Cloudera, Oracle, Kafka). L'accès se fait via le partenaire **Sopra Steria** (contact : Paul Huynh).

Compétition : **Starburst vs Denodo vs Dremio** (Trino testé en interne par MSA séparément). Note : MSA a exprimé des inquiétudes sur le rachat récent de Dremio — à surveiller.

---

## What's Happened

- **14 avril** — Réunion de cadrage POC : 3 vendors retenus après RFP (Starburst, Denodo, Dremio). Starburst sélectionné comme l'un des 2 vendors à tester. POC planifié mai-juillet. ~67% win probability.
- **11 mai** — Présentation complète solution (~2h) avec Pascal : fédération, Iceberg, Data Products, AIDA (conversationnel IA). Différenciation vs Trino mise en avant. Sizing estimé : **192 vCPU**. Invitation Club Utilisateur 9 juin envoyée.

---

## POC Scope

- Virtualisation des sources existantes : Cloudera (data lake), Oracle (Info Centre / décisionnel)
- Fédération multi-sources avec transparence applicative pour les AIL (applications locales)
- Data Products sur couche sémantique
- Test AIDA (agent conversationnel) si cas d'usage métier qualifié
- 7-8 applications candidates avec requêtes existantes à benchmarker

---

## Open Items

| Item | Owner | Status |
|---|---|---|
| Envoyer présentation Trino vs Starburst (1h de contenu) | Pascal | 🟡 À faire |
| Appel dédié cas d'usage métier avec Paul | Thierry + Paul | 🟡 À planifier |
| Invitation Club Utilisateur 9 juin | Thierry | ✅ Envoyée |
| Décision finale 2 vendors à tester | Paul Huynh (MSA) | ✅ Starburst retenu |

---

## Next Steps

- Envoyer doc Trino vs Starburst à Paul (différenciateurs techniques pour équipes internes MSA)
- Qualifier le cas d'usage métier avec Paul avant lancement des tests (juillet)
- Support technique POC si installation nécessite assistance
