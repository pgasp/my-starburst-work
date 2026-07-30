**Attendees:**
- Pascal Gasp — Starburst, Solutions Engineer
- Antoine Coubray-Meillier — BNP Paribas Cardif (prestataire externe)
- Olivier Besnard — BNP Paribas Cardif, contact principal
- Speaker 3 — non identifié

**Action Items:**
- Pascal → Envoyer à Antoine la commande `ALTER TABLE … SET PARTITIONING` Iceberg pour repartitionner la table client
- Antoine → Appliquer le repartitioning Iceberg sur la table `client_aoc` (partition par `effective_star_dead_date` ou clé mensuelle à valider)
- Olivier / Antoine → Supprimer les BETWEEN sur les années dans les clauses WHERE (remplacer par des égalités) sur les autres requêtes
- Olivier / Antoine → Réordonner les JOINs (table la plus sélective en premier) sur les requêtes restantes
- Olivier → Fournir à Laurent Poulain : version exacte du driver ODBC utilisée avec le spooling + logs du serveur qui distribue les fichiers spooling + logs du driver ETL Informatica
- Olivier → Répondre à Thierry (PS) : montants HT ou TTC ? → arbitrage budget à soumettre au CoDir Data & AI

**Meeting Summary:**
- Avant la session : Olivier envoie le JSON du query plan (14h05) pour pré-analyse + réunion SECOIA/Maestro (15h30–16h00) avec les architectes — risque abandon CTDF si pas de solution avant la rentrée (projet E0920)
- Analyse requête Antoine via Starburst Insights : full table scan + absence de dynamic filtering → root cause : fonctions de date dans le WHERE
- Fix 1 (−50%) : réordonner les JOINs → requête qui ne passait pas → 2m20s ; Fix 2 (−5s) : remplacer BETWEEN/parsers par des égalités → 2m15s
- Discussion repartitionnement Iceberg sur `client_aoc` (455M lignes) — Pascal doit envoyer la commande ALTER TABLE
- Accès Starburst Insights ouvert aux utilisateurs ; piste LLM + query plan comme coach intermédiaire
- Email ODBC v3 (15h45) : SAS OK sauf spooling timeout (workaround dispo), ETL Mutu Informatica KO — old driver 50× trop lent, new driver v3.2.4 fail `SQL_DRIVER_ODBC_VER: 03.80` — Laurent demande logs
- PS : Thierry a fait une proposition — Olivier arbitrage au CoDir Data & AI

*(No Chorus recording)*

---------

# Atelier Optimisation Requêtes — Starburst Insights & Iceberg

Mercredi 22 juillet 2026

## Analyse Starburst Insights — Requête Antoine

Pascal partage l'écran et ouvre l'analyse de la requête dans Starburst Insights.

**Diagnostics identifiés :**
- CPU : 12% seulement → requête sous-optimale, pas bloquée par le compute
- **Full table scan** sur plusieurs tables — pas de partition pruning
- **Absence de dynamic filtering** — Starburst ne peut pas filtrer côté source

**Root cause :** les filtres de date utilisent des fonctions (`YEAR()`, `BETWEEN`, parsers) → les fonctions empêchent le pushdown vers les sources et rendent le predicate non-sargable.

> Règle : dès qu'une fonction s'applique à une colonne de partition dans le WHERE, Starburst doit scanner toute la table.

## Optimisations appliquées

### Fix 1 — Supprimer les fonctions de date dans le WHERE

Remplacer les constructions du type :
```sql
WHERE YEAR(date_col) = 2020
-- ou
WHERE date_col BETWEEN '2020-01-01' AND '2020-12-31'
```
Par des égalités directes sur les valeurs de partition :
```sql
WHERE date_col = DATE '2020-01-01'  -- si partitionné par jour
-- ou filtre sur la clé de partition exacte
```

**Résultat :** −5 secondes (2m15s au lieu de 2m20s) — requête qui ne passait pas → passe.

### Fix 2 — Réordonner les JOINs (most selective first)

Placer la table la plus sélective (celle qui filtre le plus de lignes) en premier dans la séquence de JOINs.

**Résultat :** −50% du temps d'exécution sur la requête 2020.

> Antoine vient d'Oracle — les réflexes index/partition d'Oracle ne s'appliquent pas tels quels à Starburst. Les fonctions appliquées aux colonnes de partition sont particulièrement coûteuses car elles bloquent aussi le pushdown vers les connecteurs externes.

## Partitionnement Iceberg — Table client_aoc

**Contexte :** Antoine a recréé la table `client_aoc` en CTAS (CREATE TABLE AS SELECT DISTINCT) pour corriger les doublons introduits par le dev Radouane (900K→450M lignes corrigées). Table non partitionnée à ce stade.

**Volume :** 455 millions de lignes, ~80 millions de dossiers distincts.

**Partitions existantes sur les tables liées :**
- Partitionnées par `effective_star_dead_date` / `star_dead_date` → partitions de 31 valeurs maximum → partition pruning quasi-nul, scan systématique
- Recommandation : repartitionner sur un critère mois/année (granularité plus utile pour les requêtes métier)

**Cas d'usage de la table client :**
- Jointure sur `num_dossier` pour récupérer la date de naissance
- Filtre : clients arrivés avant 2023

**Décision :** Pascal enverra la commande `ALTER TABLE … SET PARTITIONING` Iceberg. Iceberg permet de repartitionner en ~30 minutes sans reconstruire les pipelines d'intégration — avantage clé vs Hive.

> Partitionner par `num_dossier` n'a pas de sens ici (80M partitions distinctes → overhead massif). Partitionner par `effective_star_dead_date` tronqué au mois est la piste retenue.

## Starburst Insights — Accès utilisateurs

Olivier a ouvert l'accès à Starburst Insights à tous les utilisateurs Cardif. Les utilisateurs curieux peuvent analyser leurs propres requêtes, identifier les full scans, et potentiellement optimiser eux-mêmes.

**Limite :** l'analyseur ne connaît pas le schéma de partitionnement des tables → il peut signaler un problème de partition sans pouvoir suggérer le bon fix automatiquement.

## Acculturation et outils — Vision à moyen terme

**Problème identifié :** impossible d'accompagner individuellement les 40 000 utilisateurs sur les bonnes pratiques SQL Starburst. PyStarburst a souffert d'une mauvaise image chez un actuaire qui faisait `.show()` à chaque étape (collectait toutes les données localement → performances désastreuses).

**Pistes discutées :**
1. **LLM + query plan (Olivier)** — injecter le plan de la requête dans un LLM avec des règles Starburst → coach d'optimisation intermédiaire. Olivier prêt à expérimenter.
2. **Feature produit (Pascal)** — Emma Tippet a présenté un outil d'optimisation de requêtes intégré à Starburst — dès la sortie en prod, les utilisateurs seront autonomes. Pascal vérifiera la roadmap.

## Contexte — Réunion SECOIA & Maestro (15h30–16h00, juste avant l'atelier)

Organisée par Damien TASTEYRE (16/07). Olivier a invité Pascal le 21/07 en profitant de sa disponibilité sur le créneau.

**Participants :** Damien TASTEYRE, Antoine COUBRAY-MEILLIER, Olivier BESNARD, Arnaud VIGREUX, Xavier ONOPTCHENKO — CC : Patrice CAMPAN, Pierre CHOUVALIDZE, Cindy RAVENET, Yacine MOUKKES.

**Sujet :** Le projet E0920 (Remédiation SECOIA & Maestro) rencontre des problèmes de performances pour récupérer les données SECOIA depuis Maestro via Starburst/CTDF.

**Risque explicite :** si aucune solution d'ici la rentrée → le projet abandonnera la CTDF et reviendra à une alimentation directe SECOIA–Maestro. Autre app concernée : REPPI pour Karapass.

**Contexte structurel :** la direction data Cardif a imposé Starburst (CTDF) comme couche d'exposition. Les équipes applicatives n'ont pas eu le choix, se retrouvent dépendantes d'un driver ETL qui ne performe pas, et font face à des délais de support. Sentiment "marteau et l'enclume" bien réel.

---

## État ODBC v3 Linux — Email Olivier → Pascal + Laurent (22/07 15h45)

Point de situation envoyé par Olivier à Pascal et Laurent Poulain juste après la réunion SECOIA.

### SAS

| Status | Détail |
|---|---|
| ✅ Bugs requêtes | Toutes les itérations ont corrigé les bugs. Tous les cas de test passent. |
| ⚠️ Spooling timeout | Sur gros volumes, timeout quand le spooling est activé. |

- **Workaround** : paramètre SAS pour désactiver le spooling → non-bloquant à court terme
- **Cause probable** : zone réseau — SAS est dans "Data Center Cloud IT", Starburst dans la dMZR (même zone que Domino)
- **Plan** : tests avec APS + experts réseau pour investiguer le timeout
- **Objectif final** : réactiver le spooling (meilleur débit + réduction de la charge sur le coordinator)

### ETL Mutu Informatica PowerCenter — Bloquant 🔴

| Status | Version | Détail |
|---|---|---|
| ⚠️ Lent (NO GO) | Ancienne (juillet 2024) | Fonctionnel mais ~50× plus lent qu'Oracle — ~800 rows/sec → inacceptable sur gros volumes |
| ❌ Échec connexion | v3.2.4 (+ v3.2.3) | `isql` OK, mais connexion ETL KO |

**Erreur driver v3.2.4 :**
```
Server is not set.[DataDirect][ODBC lib] Driver's SQLSetConnectAttr failed
The driver returned invalid (or failed to return) SQL_DRIVER_ODBC_VER: 03.80
```

**Comparaison librairies :**
```
(KO) 43 Mo — libstarburst-odbc-amd64.so.3.2.4.281   (juillet 2026)
(OK mais lent) 72 Mo — libstarburstodbc_sb64.so       (juillet 2024)
```

**Contrainte organisationnelle** : l'équipe Cardif n'a pas la main sur l'installation ETL Mutu — dépendance sur une équipe ETL Mutu peu disponible. Pascal a participé à la réunion de synchro avec les architectes et responsables applicatifs qui ont des échéances courtes.

**Réponse Laurent Poulain (22/07 17h01)** — demandes pour investiguer :
- Version exacte du driver ODBC utilisée avec le spooling
- Logs du serveur distribuant les fichiers retournés par le spooling
- Logs du driver ODBC côté ETL (note : Laurent ne connaît pas l'environnement Cardif et s'interroge sur l'usage d'un driver DataDirect)

---

## Contexte — Organisation de la session + PS

Thread email du 20/07 : Olivier avait sollicité Pascal + Thierry pour un atelier ad-hoc sur la requête lente d'Antoine + sur les jours de PS (Professional Services). Pascal a proposé le 22/07 15h–16h30, Olivier a confirmé et envoyé l'invite.

Thierry a répondu en proposant un accompagnement PS avec un nouveau consultant français disponible. Olivier : arbitrage budget à soumettre au CoDir Data & AI — a demandé si les montants sont HT ou TTC.
