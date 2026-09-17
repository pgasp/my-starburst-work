# CoeurDATA — Revue des usages, cluster Bigdata (annexe PS à l'évaluation d'architecture)

Lundi 31 août 2026 — synthèse Pascal du document PS partagé (Google Doc)

Lien : https://docs.google.com/document/d/1IGQ5DQC4dcuv98wUe2fTlQDO_bPLYZFp/edit

## Métadonnées du document

| Champ | Valeur |
|---|---|
| Client | CNAM |
| Resident Solutions Architect | Ravidhu Dissanayake |
| Dates d'intervention | Mars 2026 – Juillet 2026 |
| Référence SOW | Q-17115 / SOW v2 (20/01/2026), phase "Usage Pattern Review" |
| Environnements | prd / rec / dev |
| Version SEP | 477-e.1 |

## Objet

Annexe au livrable principal "évaluation d'architecture" — porte spécifiquement sur **comment la charge interroge réellement le cluster Bigdata** (socle CoeurDATA) : classification des usages SQL, bonnes pratiques, mécanismes d'encadrement dérivés de l'usage. Le livrable principal couvre topologie, dimensionnement, mémoire, groupes de ressources, HMS/PostgreSQL, HA/DR, sécurité — non répété ici.

Contexte : CNAM en phase de montée en compétence sur SEP ; le volume/diversité des requêtes reste à l'échelle pilote (pas encore en production généralisée).

## Méthodologie et base factuelle

- Export anonymisé à la source (NIR retiré, identifiants utilisateurs hachés)
- Période couverte : **800 jours** (8 mars 2024 → 18 mai 2026), **20 utilisateurs distincts**
- **1 252 requêtes analysées**, dont **922 abouties** (FINISHED)
- Réserves de représentativité :
  - Faible parallélisme (pic de 9 requêtes simultanées, file d'attente quasi nulle)
  - Multi-version : historique agrège 4 versions SEP (462-e.2 : 447 requêtes ; 429-e.0 : 249 ; 443-e.7 : 246 ; **477-e.1 (version en service) : seulement 71**)

## Constats clés sur le profil de charge

- `SELECT *` dans **50,2 %** des requêtes
- `FROM` sans `WHERE` dans **69,0 %**
- Ni `WHERE` ni prédicat de partition dans **65,9 %**
- Clé de partition actuelle `ID_MIAM` référencée dans seulement **5,4 %** des requêtes
- Scans complets fréquents → amplification mesurée **~404x**
- Small file problem + fort déséquilibre entre partitions sur les tables volumineuses (famille **VGRC_BCMI** : BSO ≈ 4,1 To, BEC ≈ 3,8 To, BCT ≈ 3,6 To)
- `ID_MIAM` = dimension technique héritée d'ERASM (non métier) ; asymétrie de partitionnement 170-230x, une partition atteignant ~6 500 fichiers

## Grille de classification (Idéal / Correct / Déconseillé)

| Niveau | Sélection colonnes | Filtrage | Effet |
|---|---|---|---|
| Idéal | Colonnes explicites | `WHERE` aligné sur partition/bucketing/tri/Bloom filter | Seul le périmètre utile est lu — **quasi absent aujourd'hui** |
| Correct | Colonnes explicites | `WHERE` métier non aligné sur partition | Colonnes réduites, mais tous les fichiers ouverts |
| Déconseillé | `SELECT *` | Aucun filtre ou filtre sur `ID_MIAM` seul | Scan intégral — **cas majoritaire observé** |

Objectif : faire migrer les usages vers "correct" puis "idéal", en parallèle du repartitionnement Iceberg (livrable principal, Thème A) qui doit aligner les colonnes de partition sur les colonnes réellement filtrées par les usages métier (`datsol_bso`, `assmac_bds`, `codqlb_bso`, `benidf_bds`).

## Recommandations de bonnes pratiques SQL

1. **Filtrer sur une colonne de partition** — pas sur `ID_MIAM`. Sur Iceberg, un `WHERE` sur la colonne source déclenche le pruning même en hidden partitioning.
2. **`LIMIT` ≠ filtre** — protège en lecture simple, mais ne protège plus dès `ORDER BY`/`GROUP BY`/`DISTINCT`/jointure (le moteur lit/trie tout avant d'appliquer le `LIMIT`). Utilisé dans 36,0 % des requêtes, usage exploratoire légitime.
3. **Éviter `SELECT *`** — Parquet est columnar, SEP ne lit que les colonnes nommées.
4. **S'assurer que les tables ont des statistiques** (`ANALYZE`) — sans elles, le CBO ne peut choisir la bonne stratégie de jointure (broadcast vs redistribution) ni le bon ordre de jointure.
5. **Éviter les vues imbriquées qui relisent les mêmes tables** — SEP déplie les vues/CTE à chaque référence (pas de CTE reuse en 477-e.1). Cas observé isolé lors de l'atelier du 5 juin 2026 (~2 To lus en ~20 min, non représentatif prod).

## Mécanismes d'encadrement dérivés de l'usage

**Retenus dès maintenant** (cluster partagé) :
- `query.max-scan-physical-bytes` — plafonne le volume scanné par requête (protection directe contre les scans complets)
- `query.max-memory` (20 Go par défaut) et `query.max-run-time` (100j par défaut) — à resserrer sur mesures réelles, pas à l'aveugle
- Groupes de ressources — séparer exploration interactive/BI vs PyStarburst/ETL, filet de sécurité pour requêtes non classées

**À anticiper selon évolution des usages** :
- **DataVis** (ouverture aux utilisateurs métier) → montée en concurrence, durcir progressivement les plafonds (durée max, volume scanné, mémoire par requête, concurrence max, timeout file d'attente) une fois l'observabilité en place — ne pas durcir trop tôt (nuit à l'adoption)
- **Requêtes multi-sources (GRC2, GeoLoc)** → surveiller le nombre de stages (plafond actuel `query.max-stage-count=100`, suffisant pour l'instant)

## Usage actuel principal

Exploration **GRC4** sur les tables **VGRC_BCMI**, + petit cas à requêtes ciblées **BNTSA**.

## Pertinence pour le compte

- Confirme le périmètre **CoeurDATA** comme bien plus large que le seul POC fédération SNIIRAM ([[2026-08-05 - Comite Suivi Pilotage POC.md]]) — c'est le cluster Bigdata de production qui sert de socle à plusieurs cas d'usage (GRC4, BNTSA, à terme DataVis, GRC2, GeoLoc)
- Le repartitionnement Iceberg (Thème A du livrable principal) est un prérequis structurant pour améliorer les performances observées ici
- Angle utile pour les prochains échanges CoeurDATA/CNAM : cadrer l'adoption progressive des plafonds (query.max-*) en fonction de la montée en charge (DataVis)
