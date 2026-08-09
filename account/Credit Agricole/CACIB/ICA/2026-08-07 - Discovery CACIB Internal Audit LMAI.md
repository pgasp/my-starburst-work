**Attendees:**
- Anthony Saade — CACIB, Audit Interne (anthony.saade@ca-cib.com)
- Refaat Bouricha — CACIB, Audit Interne (refaat.bouricha@ca-cib.com)
- Sacha Bertrand — Starburst (sacha.bertrand@starburstdata.com)
- Thierry Salmon-Legagneur — Starburst AE (thierry.salmonlegagneur@starburstdata.com)
- Pascal Gasp — Starburst SE

**Action Items:**
- Thierry / Pascal to envoyer l'estimation sizing + fourchette de prix à Anthony et Refaat — avant départ d'Anthony (aujourd'hui) et de Refaat (semaine prochaine)

**Meeting Summary:**
- Discovery call avec l'équipe Audit Interne CACIB (projet LMAI) — centralisation de données multi-sources d'audit sur objet storage + Iceberg + Starburst
- ICA a été refusé sur FLH → ils étudient une option autonome Starburst "dans leur coin"
- 5 sources (SQL Server / Oracle), ~500 GB données structurées + 1 TB pièces jointes non structurées, 40 snapshots sur 5 ans
- Architecture cible : ETL (Astro/Airflow) → S3 + Iceberg → Starburst → Power BI / SQL — approche médaillon
- Starburst confirmé comme solution parfaitement adaptée par Thierry ; Databricks éliminé (cloud-only) ; Denodo repositionné (utilise Trino pour le data lake)
- Sizing préliminaire : 3 environnements Dev / Preprod / Prod — Prod : 1 coordinator + 3 workers
- Urgence : étude à livrer avant les vacances (Anthony part aujourd'hui, Refaat la semaine prochaine)

*(Pas d'enregistrement Chorus)*

---------

# Discovery CACIB — Internal Audit / Projet LMAI

Jeudi, 07 août 2026

## Contexte projet — LMAI (Ligne Métier Audit et Inspection)

L'équipe Audit Interne CACIB porte un projet de centralisation des données d'audit à l'échelle du **groupe CA** (LCL, KCI, KCIB, Samundi, et autres entités mondiales).

**Objectif :** regrouper les données de toutes les applications d'audit dans un réceptacle unique pour permettre des croisements multi-entités, multi-sources et des analyses de tendance sur 5 ans.

**Cas d'usage illustratif :** mesurer l'impact des formations d'auditeurs sur la qualité des missions dans le temps → analyse sur 5 ans de l'évolution des résultats après formation.

## Sources de données — 5 systèmes

| Application | Éditeur / Type | Backend |
|---|---|---|
| **Ramsès** | TeamMate (éditeur) | SQL Server |
| 4 autres apps | In-house | SQL Server ou Oracle |

## Volumétrie

| Données | Volume |
|---|---|
| Données structurées (état actuel, toutes sources) | ~500 GB |
| Pièces jointes / données non structurées | ~1 TB |
| Snapshots historiques | 40 snapshots sur 5 ans |

**Règle de snapshotting :**
- 10 derniers jours ouvrés
- 24 derniers mois
- 3 années antérieures : 6 semestres

→ Approche **delta** (pas de copie complète à chaque snapshot).

**Usage des pièces jointes :** pas d'extraction de contenu PDF/PPT — utilisation des **métadonnées** pour filtrer et télécharger les fichiers liés à une mission d'audit.

## Architecture cible

```
Sources (SQL Server / Oracle)
    ↓ ETL (Astro / Airflow)
S3 + Iceberg (médaillon : bronze → silver → gold)
    ↓
Starburst (query engine)
    ↓
Power BI / SQL direct
```

- Les utilisateurs finaux consomment des **data marts préparés** — le requêtage Starburst porte sur des données déjà nettoyées/transformées
- Pas de fédération live sur les sources (ETL en amont)
- SLA performance attendu : réponse < 1-2 secondes (résultats "réactifs")

**Point ouvert — stratégie de snapshot :**
Iceberg time travel vs. copies physiques. Le choix n'est pas encore tranché. La préférence va vers des copies protégées pour les raisons réglementaires (éviter suppressions ou corruptions de fichiers).

## Contexte commercial — FLH refusé

ICA a été **refusé sur FLH** (la plateforme Starburst mutualisée CAGIP). Ils doivent donc étudier une option de déploiement autonome Starburst.

Position de Gilles (CAGIP) : deux instances Starburst séparées ne seraient pas dans la politique du groupe → mais ICA doit quand même présenter l'étude avec la fourchette de coût pour que les décideurs puissent trancher.

**Ce call avait pour objectif :** obtenir une fourchette de prix et une recommandation de sizing, avant la remise de leur étude.

## Analyse concurrentielle

| Solution | Statut |
|---|---|
| **Starburst** | ✅ Confirmé comme totalement adapté (Thierry) |
| Databricks | ❌ Éliminé — cloud-only, non adapté à leur contexte |
| Denodo | Repositionné — Thierry a expliqué que Denodo utilise Trino (notre moteur open source) pour accéder au data lake ; pas natif chez eux |
| IBM | Mentionné, pas approfondi |

Note : le client a utilisé GitHub Copilot pour une estimation initiale de sizing (4-12 vCPU par env.). Thierry a indiqué que c'est très en dessous de la réalité.

## Sizing préliminaire — recommendation Pascal

**3 environnements :** Dev, Preprod, Prod

| Environnement | Configuration recommandée |
|---|---|
| **Prod** | 1 coordinator + 3 workers |
| **Preprod** | ISO-Prod (même sizing) |
| **Dev** | À dimensionner (plus petit) |

- Facturation Starburst : au vCPU (somme de tous les environnements)
- Minimum cluster CAGIP à titre de comparaison : 150 vCPU

## IA / AIDA

- Evoqué dans l'expression de besoin CACIB, mais **pas priorité 1-2**
- Utilisateurs : SQL + drag-and-drop (Power BI) en priorité
- Natural language querying : "nice to have" si natif dans l'outil
- Ils ont vu AIDA lors d'une présentation CAGIP antérieure

## Next steps

- **Thierry / Pascal** : envoyer estimation sizing + fourchette tarifaire dès que possible (urgence : Anthony part ce soir, Refaat la semaine prochaine)
- Décision finale : entre les mains des responsables ICA au retour des vacances
