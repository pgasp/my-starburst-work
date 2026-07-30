# La Banque Postale — Context
_Consolidé : 2026-07-27 — 4 fichiers traités_

## Pipeline
- **Statut** : 🔴 Pas d'abonnement actif — opportunités ouvertes → [[La Banque Postale.md]]
- **Opportunité active** : La Banque Postale - Head of Data Domain (Open Meetings) → [[La Banque Postale.md]]
- **SFDC** : [Head of Data Domain](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000ULIv8YAH/view) → [[La Banque Postale.md]]

## Dernière interaction
- 2026-07-24 — [[2026-07-24 - Présentation Starburst LBPAM et La Financière de l'Echiquier.md]]
- Présentation Starburst élargie avec Patrick Pansier (LBPAM, Direction Data) + Sébastien Ubeda (LFDE, Responsable IT). Réactions très positives des deux côtés. Pas de next step acté en fin de réunion.

## Open Action Items
- [ ] **Thierry** — Relancer Patrick Pansier pour acte le next step (démo approfondie ? POC ?) → [[2026-07-24 - Présentation Starburst LBPAM et La Financière de l'Echiquier.md]]
- [ ] **Pascal** — Explorer implémentation NLP/AI pour utilisateurs non-techniques (AIDA présenté → approfondir si intérêt confirmé) → [[2026-07-24 - Présentation Starburst LBPAM et La Financière de l'Echiquier.md]]

## Contexte — Fusion LBPAM + La Financière de l'Échiquier (LFDE)

- **Chantier en cours** : fusion des SI LBPAM + LFDE planifiée en Q4 2026 (organisation apps + convergence SI)
- Patrick pilote côté LBPAM ; Sébastien Ubeda = Responsable IT LFDE, impliqué dans la fusion
- **Question centrale de Patrick** : l'architecture actuelle est-elle scalable ? Peut-on adresser tous les use cases sans rebâtir from scratch ?
- Starburst positionné comme : (1) stratégie de migration agnostique des choix sous-jacents OU (2) couche d'accès à la donnée unifiée même sans migration complète

## Contexte technique — LFDE (Sébastien Ubeda)
- SQL Server (principal), Power BI on-premise, cubes SSAS (migration MDX → Tabular en cours)
- Consommation : Excel ad hoc + Power BI au-dessus des cubes
- Volumes : dizaines/centaines de millions de lignes (pas énorme) — non-structuré pas encore traité
- Sujets en cours : migration droits AD (granularité), chiffrage à froid, données sensibles HLFDE
- Flux de données redéversés depuis golden sources (pas API, contrairement à LBPAM)
- 2 SI dans des data centers différents → VPN/firewall distincts → accès inter-DC complexe

## Contexte technique — LBPAM (Patrick Pansier)
- SQL Server (structuré) + MarkLogic (non-structuré) intégré via API → [[2026-06-18 La Banque Postale AM <> Starburst.md]]
- Exposition via stack Python complète, gestion droits complexe
- Cubes rafraîchis toutes ~10 min → contrainte opérationnelle → [[2026-07-24 - Présentation Starburst LBPAM et La Financière de l'Echiquier.md]]
- Ont évalué Snowflake et Denodo (scalabilité + fine-grained access control) → [[2026-06-18 La Banque Postale AM <> Starburst.md]]
- Pas de data catalog en place → besoin identifié → [[2026-07-24 - Présentation Starburst LBPAM et La Financière de l'Echiquier.md]]

## Use Cases identifiés
- **Cross-DC federation** : liste unifiée produits LBPAM + LFDE en une seule requête SQL (Sébastien, use case explicite)
- **Migration progressive** : gateway Starburst masquant les 2 SI existants pendant la fusion → modernisation sans disruption
- **AIDA** : accès en langage naturel aux data products pour utilisateurs non-techniques (demande Patrick depuis le dîner)
- **Data Products marketplace** : urbanisation SI Data, référentiel produits cross-entités

## Fichiers récents (30j)
[[2026-07-24 - Présentation Starburst LBPAM et La Financière de l'Echiquier.md]], [[2026-06-18 La Banque Postale AM <> Starburst.md]]
