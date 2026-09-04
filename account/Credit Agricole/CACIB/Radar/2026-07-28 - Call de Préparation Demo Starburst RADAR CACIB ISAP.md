**Attendees:**
- Christophe Jourdan — CACIB, Enterprise Data Architect (christophe.jourdan@ca-cib.com)
- SIVAPRAKASAM Sivakumar — CACIB ISAP (Singapour), Architecte Senior / Tech Lead RADAR
- Pascal Gasp — Starburst, Sr Solution Architect
- Speaker 5 — identité non confirmée (probablement Thierry Salmon-Legagneur, Starburst AE)
- Speaker 6 — identité non confirmée (CACIB ISAP)

**Action Items:**
- Pascal — Préparer démo du pattern hot/cold (vues UNION partitionnées sur le champ ASOF : SQL Server ↔ Iceberg S3) sur son infra perso pour la session du 29 juillet 🔴
- Pascal — Faire une intro courte Trino/Starburst en ouverture de la session de demain (avant la démo)
- Pascal — Envoyer à Siva (ISAP) les éléments nécessaires pour un sizing cluster Starburst d'ici fin de semaine

**Meeting Summary:**
- Call de cadrage pré-démo pour aligner ISAP sur le contexte RADAR avant la session du 29 juillet
- RADAR = plateforme credit risk CACIB (Risk Analytics & Data Reporting) — ~3 000+ utilisateurs, périmètre risk/finance/inspection générale
- Architecture actuelle : monolithe SQL Server 44 TB → après short-term plan : 4 bases séparées (~30 TB hot) + 30 TB cold ≈ 60 TB total ; croissance ~4–5 TB/an
- Midterm plan : couche d'accès unifiée Starburst/Trino (CAGIP) fédérant hot (RDBMS) + warm/cold (S3 Iceberg) → "Unified Data Access Layer" déjà validé dans la roadmap CACIB
- Pattern confirmé : vues UNION hot/cold partitionnées sur le champ ASOF (présent dans toutes les tables RADAR) — consommateurs agnostiques du stockage sous-jacent
- Temps de réponse attendu : secondes (reporting/dashboard analytique) → compatible avec Starburst, pas du sub-milliseconde
- Objectif long terme : migrer 100% vers Iceberg ; RDBMS = palier intermédiaire pour assurer une transition transparente pour les 3 000 utilisateurs
- Infra actuelle : serveur physique, ~1,5 TB RAM, ~100 cœurs physiques
- Demain : intro Trino/Starburst → démo pattern hot/cold → discussion plan POV
- Attendus demain : Gilles Barthe (CAGIP) + product owner CAGIP ("Shilpat")

*(No Chorus recording — call court de cadrage)*

---------

# Call de Préparation — Demo Starburst RADAR CACIB ISAP

Lundi, 28 juillet 2026

## Contexte — RADAR (Risk Analytics & Data Reporting)

RADAR est la plateforme credit risk centrale de CACIB, conçue ~2017 pour ingérer et requêter des données opérationnelles et référentielles à des fins de calcul d'indicateurs économiques et réglementaires (RWA, country risk, commercial risk, ESG scoring, early warning…).

**Utilisateurs :** ~3 000+ (risk managers, finance, lignes métier, inspection générale)

**4 composants principaux :**

| Composant | Description |
|---|---|
| Base SQL Server | Monolithe principal — ~35 sources d'alimentation (transactionnel + référentiel) |
| APL (Calculation Library) | C++ custom (Quant) — modèles risk réglementaires (RWA, country risk) — API REST simulation |
| PRISM | Web UI ActivePivot — analyse multidimensionnelle avec mesures custom (post-process) |
| SAP BI | Reporting analytique — accès univers de données |
| PB3 | Suivi des provisions (bucket de provision) |
| MAIA | ESG / grid scoring |

## Architecture actuelle et Short-term Plan

**Situation avant short-term plan :**
- SQL Server monolithique : **44 TB** (dbo 31 TB, ing 13 TB, pb3 12 GB, esg 1 GB, TEC 5 GB)
- RADAR COLD DB Servers : **30 TB** (cluster de 5 petites DBs ~6 TB chacune)

**Situation cible après short-term plan (en cours de déploiement) :**

| Base | Taille | Schémas |
|---|---|---|
| RADAR DB (HOT) | 16 TB | dbo 16 TB, TEC 5 GB |
| RADAR_APL DB | 13 TB | api |
| PB3 DB | 12 GB | pb3 |
| MAIA DB | 1 GB | esg |
| RADAR COLD DB Servers | 30 TB | cluster 5 x ~6 TB |

→ Total : ~60 TB combiné (hot ~30 TB + cold ~30 TB)

**Amélioration RTO/RPO obtenue par le split :**
- Recovery DB Core (16 TB, D-1) : **19 heures** (vs 28 heures avant) — RADAR APL DB récupérable en parallèle
- Step 1 (DB restore full + differential) : ~5 h (-50/60% grâce à la réduction de taille)
- Step 2 (daily integrations + lib calculations) : ~14 h

**Problème structurel persistant :**
- Croissance RADAR DB : **2–3%/mois** (depuis Jan-2024)
- CRRv4.5 + 106 nouveaux champs + nouvelles sources (CAESAR, FRESH, SMAC) vont accélérer la croissance
- Ingestion entrant (~80M records/mois) > rythme d'archivage (~10–20M) → taille bounce back inévitable
- Projection : ~4–5 TB/an → RADAR DB ≈ **30 TB d'ici fin 2028**

## Midterm Plan — Rôle de Starburst

**Architecture cible midterm :**

```
[ETL] [PRISM] [SAP BI] [LIB] [PB3] [MAIA]
              ↕ (SQL unifié)
┌─────────────────────────────────────────────────────────┐
│          Unified Data Access Layer                      │
│    SPARK (writes) + STARBURST/TRINO (reads)             │
│    Data Abstraction · Data Contracts · Catalog · Gov    │
└─────────────────────────────────────────────────────────┘
              ↕
┌─────────────────────────────────────────────────────────┐
│              Data Storage Layer                         │
│  HOT (RDBMS) : RADAR DB, APL DB, PB3, MAIA             │
│  WARM (S3 + Iceberg)                                    │
│  COLD (S3 + Iceberg)                                    │
└─────────────────────────────────────────────────────────┘
```

Starburst est déjà inscrit dans la roadmap CACIB et déployé sur l'infra CAGIP (Flexible Lake House).

## Pattern Hot/Cold — Discussion technique

**Déclencheur :** Pascal propose un pattern de vues Starburst pour abstraire la localisation des données.

**Mécanique :**
- Chaque table métier a un champ `ASOF` (date de snapshot) — déjà utilisé comme partition dans RDBMS
- Vue Starburst = `UNION ALL` entre la source hot (SQL Server) et la source cold (Iceberg S3), filtrée sur `ASOF`
- La vue switche automatiquement vers SQL Server pour les données récentes, vers Iceberg pour les données archivées
- Transparence totale pour les consommateurs — même objet, peu importe le tier

**Confirmation clé de Siva :** le champ ASOF est présent dans toutes les tables de l'écosystème RADAR → pattern directement applicable.

**Analogie BNP Paribas citée par Pascal :** même pattern déployé (Oracle → S3 Iceberg, partitionnement sur date de dernière mise à jour).

**Clarification importante (Pascal → Siva) :**
- Si l'utilisateur oublie de filtrer sur ASOF dans sa requête, Starburst scannera les deux sources → full scan hot + cold
- Bonne pratique à documenter et à enforcer pour les consommateurs

**Temps de réponse :** secondes (confirme Christophe) → compatible avec Starburst ; pas de contrainte sub-milliseconde.

## Infra actuelle SQL Server

- Serveur physique dédié
- ~1,5 TB RAM
- ~100 cœurs physiques
- Performances actuelles "très efficaces" grâce au hardware haute gamme

→ Pascal : CAGIP n'est pas un problème d'infra — c'est une question de sizing cluster Starburst.

## Transition progressive vs full Iceberg

- RDBMS hot = **palier intermédiaire** voulu (pas de big bang pour 3 000 utilisateurs)
- Objectif long terme = **100% Iceberg** — Christophe et Siva le confirment
- Pascal propose : pendant le POV, sélectionner **une base** et la migrer entièrement en Iceberg pour tester la viabilité ; la vue permettra de basculer sans impact consommateur
- Starburst comme **accélérateur de migration** : découplage technique → liberté de changer le stockage sans replatformer les applications

## Session de demain — Format décidé

1. **Intro Trino/Starburst** (5–10 min) — Pascal — pour les ISAP qui ne connaissent pas encore Starburst (connaissent Trino open-source)
2. **Démo pattern hot/cold** — Pascal sur son infra perso — vues ASOF SQL Server ↔ Iceberg
3. **Discussion plan POV** — organisation prototype sur l'infra CAGIP

**Attendus demain :**
- ISAP : Siva + architectes Singapour
- CACIB : Christophe Jourdan
- CAGIP : Gilles Barthe (product owner) + "Shilpat" (représentant CAGIP)

## Sizing — Prochaine étape

Speaker 5 suggère d'envoyer à Siva un questionnaire de sizing pour préparer le dimensionnement du cluster Starburst (volume, workloads, concurrence…). Pascal s'engage à envoyer les éléments d'ici fin de semaine.
