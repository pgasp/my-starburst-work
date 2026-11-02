# Thales — Context
_Consolidé : 2026-09-28 — 3 fichiers traités_

## Résumé Exécutif
Thales est en statut Qualify Out depuis le 2 juillet 2026 sur l'opportunité "Thales - Big Data Architect" (close cible initiale déc. 2026, AE Sacha Bertrand) — deux deals précédents (Dell Pipeline, Data Marketplace) déjà Closed Lost. La dernière interaction (30/06/2026, cortAIx) a confirmé l'absence de projet data mesh exploitable côté militaire (réseau bunkerisé, pas de contact décisionnel) et une préférence GCP/Gemini côté civil. Blocage historique persistant : OAuth2 passthrough non supporté sur Hive Connector/MinIO (POC nov. 2023). Compte à réouvrir uniquement si un projet data mesh concret émerge côté civil/DSI. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : 🔴 Qualify Out → [[Thales.md]]
- **Opportunité** : Thales - Big Data Architect → [[Thales.md]]
- **ARR** : — — **Abonnement actif** : Non — **Produit évalué** : SEP on-prem → [[Thales.md]]
- **Close cible** : Déc. 2026 — **AE** : Sacha Bertrand → [[Thales.md]]
- ⚠️ 2 deals précédents Closed Lost en 2025-2026 : Dell Pipeline + Data Marketplace → [[Thales.md]]

## Dernière interaction
- 2026-06-30 — [[2026-06-30 - Thales cortAIx - Demo et Echange Starburst.md]]
- "_Aucun action item formel défini — appel introductif, Benoît reste en veille_"

## Open Action Items
_aucune donnée trouvée_ — "Aucune action ouverte — compte en Qualify Out depuis le 2 juillet 2026" → [[Thales.md]]

## Points de blocage
- "Blocage historique POC (nov. 2023) : OAuth2 passthrough non supporté sur Hive Connector pour MinIO — était classé must-have sécurité" → [[Thales.md]]
- "Réseau on-prem : les règles réseau dans les environnements militaires ne permettent pas le data mesh — approche locale (une BDD + un dashboard local) est la norme" → [[2026-06-30 - Thales cortAIx - Demo et Echange Starburst.md]]
- "Homologation : expliquer en quoi une techno comme Trino/Starburst est sécurisée reste un défi dans les environnements défense" → [[2026-06-30 - Thales cortAIx - Demo et Echange Starburst.md]]
- "GCP / Gemini déjà en place côté civil — Starburst doit se différencier sur la gouvernance et la souveraineté" → [[2026-06-30 - Thales cortAIx - Demo et Echange Starburst.md]]
- "Pas de contact décisionnel dans cet échange — Benoît est en rôle de veille / conseil interne" → [[2026-06-30 - Thales cortAIx - Demo et Echange Starburst.md]]
- "Qualify Out — projet cortAIx : aucun projet data mesh identifié, pas de contact décisionnel, environnements militaires incompatibles avec l'approche Starburst" → [[Thales.md]]
- "Raisons : environnements militaires incompatibles (réseau bunkerisé, pas de data mesh), pas de contact décisionnel identifié, GCP/Gemini déjà en place côté civil, 2 deals Closed Lost antérieurs" → [[Thales.md]]

## Milestones
- "Close cible : Déc. 2026" _(probablement obsolète — compte Qualify Out depuis le 2 juillet 2026)_ → [[Thales.md]]
- "À réouvrir uniquement si un projet data mesh concret émerge dans le périmètre civil/DSI" → [[Thales.md]]

## Stack Technique
- Projet ATLAS : Global Data Platform — virtualisation S3, OpenSearch, Apache Pulsar → [[Thales.md]]
- Déploiement envisagé : SEP on-prem K8s/Helm, air-gapped potentiel → [[Thales.md]]
- Blocage historique POC (nov. 2023) : OAuth2 passthrough non supporté sur Hive Connector/MinIO → [[Thales.md]]
- Kast Data / BU SIX : Trino interne en difficulté de scaling → opportunité remplacement → [[Thales.md]]
- cortAIx (accélérateur IA groupe) : discussions "prometteuses" juin 2025 → [[Thales.md]]
- Concurrence : Dell (travaille avec DIS sur plateforme IA) + Dataiku (DIS) → [[Thales.md]]
- "Trino déjà utilisé : côté civil/DSI pour data mesh sur données non unifiées (RH, engineering, etc.)" → [[2026-06-30 - Thales cortAIx - Demo et Echange Starburst.md]]
- "Data products avec documentation enrichie par LLM (Claude Sonnet 4.5)" → [[2026-06-30 - Thales cortAIx - Demo et Echange Starburst.md]]
- "Fédération cross-BU avec isolation par cluster et propagation de sécurité" → [[2026-06-30 - Thales cortAIx - Demo et Echange Starburst.md]]
- "Already implementing Trino for data federation across multiple client engagements" → [[2026-05-12 Échange Thales <> Starburst.md]]

## Matrice RACI locale
- VP Group Chief Enterprise Architect & Group IS/IT CTO (Thales) : Axel Hurgon → [[Thales.md]]
- Tribe Lead Data — ATLAS platform (Thales) : Yassir Salhi → [[Thales.md]]
- VP Technology & Innovation, CDO Digital Identity & Security (Thales DIS) : Didier Hugot → [[Thales.md]]
- AE Starburst (compte) : Sacha Bertrand → [[Thales.md]]
- AE Starburst (sur le compte) : Thierry Salmon-Legagneur → [[Thales.md]]
- SA Starburst : Pascal Gasp → [[Thales.md]]
- Design Authority Data & IA, cortAIx Factory (Thales) : Benoît Huyot → [[2026-06-30 - Thales cortAIx - Demo et Echange Starburst.md]]
- Data/AI technical referent (Thales Services Numériques) : Thomas Delavallade → [[2026-05-12 Échange Thales <> Starburst.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (fichiers > 30j)
