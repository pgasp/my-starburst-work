**Contexte :**
- Tests réalisés le 2026-08-06 sur le cluster SEP IMSA
- 7 fichiers QueryInfo analysés : 5 requêtes FAILED ("Query was canceled"), 2 FINISHED
- Deux séries distinctes : **A) fédération Oracle+Iceberg (URL analytics)** et **B) migration Informix→Iceberg**

---

# Analyse Plans d'Exécution — Tests Fédération + Migration Iceberg

Mercredi, 06 Aug 26

## Série A — Requête URL analytics (5 runs, tous FAILED)

### Requête testée

Même requête sur 3 tables : `dm_l3_enet_suivi_url` (grande table de faits MSA/URL), `st_organisme_d` (dimension caisse), `st_l3_enet_url` (référentiel URL — CASE matching sur mots-clés).

Objectif du test : **quelle combinaison de catalogues donne le meilleur temps** pour cette requête de reporting MSA ?

### Résultats par configuration

| Query | `dm_l3_enet_suivi_url` | `st_organisme_d` | `st_l3_enet_url` | CPU | Wall | PeakMem | Stages | Exchange |
|---|---|---|---|---|---|---|---|---|
| 00158 | oracle-prod | oracle-prod | oracle-prod | **2.63s** | 7.03m | 2 MB | 3 | GATHER seul |
| 00194 | oracle-prod | oracle-prod | iceberg.demo | 1.55s | 7.25m | 3 MB | 4 | GATHER seul |
| 00188 | oracle-prod | iceberg.demo | oracle-prod | 3.18m | 9.56m | 143 MB | 6 | REPARTITION + GATHER |
| 00128 | oracle-prod | oracle-prod | iceberg.demo | 6.61m | 5.79m | 1.1 GB | 5 | REPARTITION + GATHER |
| **00177** | **iceberg.demo** | **iceberg.demo** | **iceberg.demo** | 3.15m | **22.80s** | 1.5 GB | 6 | REPARTITION + GATHER |

> **Toutes ces requêtes ont été annulées manuellement** — "Query was canceled" = cancellation utilisateur. Les 183 141 lignes d'output sont des résultats partiels émis avant l'annulation.

### Interprétation des patterns d'exécution

**Pattern 1 — Join pushdown Oracle (00158, 00194)**
- Trino détecte que toutes les tables (ou quasi) sont dans le même connecteur Oracle → délègue la jointure à Oracle
- CPU Trino : quasi nul (2.63s / 1.55s) — Oracle fait tout le travail
- Wall time : 7 minutes → Oracle exécute sans statistiques à jour sur les colonnes de jointure → plan sous-optimal côté Oracle
- Mémoire minimale (2–3 MB) — aucune donnée ne transite par Trino
- **Problème** : avec `join-pushdown.strategy=AUTOMATIC` et sans `ANALYZE TABLE` Oracle, le pushdown est aveugle — Oracle choisit un mauvais ordre de jointure

**Pattern 2 — Fédération cross-catalogue (00128, 00188)**
- Tables réparties entre oracle-prod et iceberg → aucun pushdown possible
- Trino doit lire toutes les données des deux connecteurs et les joindre en mémoire
- REPARTITION exchanges nécessaires → coûteux en CPU et mémoire (1.1 GB / 143 MB)
- Wall time intermédiaire (5–10 min) — lecture parallèle partiellement compensée

**Pattern 3 — Full Iceberg, join distribué (00177)**
- Toutes tables dans iceberg.demo → 14 tasks parallèles, 6 stages, REPARTITION + GATHER
- **Wall time 22.80s** avec 3.15m CPU total = parallélisme ×8 environ
- Mémoire haute (1.5 GB) car toutes les données sont scannées par Trino
- **Résultat optimal** en temps mur malgré la consommation mémoire plus élevée

### Recommandation

**Migrer les 3 tables vers Iceberg** est la stratégie gagnante pour cette requête de reporting :

- Wall time : 22.80s (Iceberg) vs 7–10 min (Oracle ou fédération)
- Le facteur limitant n'est pas la puissance de calcul Trino mais le parallélisme sur les lectures Iceberg (partitionnement)
- **Action immédiate** : pour `dm_l3_enet_suivi_url` (grande table de faits), s'assurer qu'elle est partitionnée sur `WID_MOIS` et/ou `JOURPARTITION` lors de la migration Iceberg — sinon le scan complet restera coûteux

---

## Série B — Migration `table_valeurs` Informix → Iceberg (2 runs, FINISHED)

### Requête testée

`SELECT DISTINCT` sur individus/prestations/activités sportives — jointure de 8 tables Informix.
Seule `table_valeurs` varie entre les deux runs.

| Query | `table_valeurs` | Autres 8 tables | CPU | Wall | PeakMem | Output |
|---|---|---|---|---|---|---|
| 00143 | informix.informix | informix (×8) | 21.73s | 4.69m | 79.8 MB | 3 790 |
| 00168 | iceberg.demo | informix (×8) | **12.56s** | 4.75m | 77.2 MB | 3 790 |

### Interprétation

**Gain CPU : -42%** (21.73s → 12.56s) en déplaçant `table_valeurs` vers Iceberg.
- Iceberg lit `table_valeurs` en columnar + vectorisé vs scan séquentiel Informix
- Le résultat (3 790 lignes) est identique — la migration est transparente

**Wall time inchangé (~4.75m)** : les 8 tables Informix restantes sont le bottleneck.
- Informix impose un accès séquentiel JDBC sans parallélisme intra-table
- Tant que les autres tables restent en Informix, le wall time ne bougera pas

### Recommandation

La migration de `table_valeurs` est un succès partiel. Pour réduire le wall time :
1. **Priorité haute** : migrer `s_individus`, `s_pfpmt`, `s_pfindiv` vers Iceberg (tables probablement les plus volumineuses d'après le schéma)
2. **Objectif** : wall time < 30s une fois toutes les tables dans Iceberg (16 tasks parallèles estimés)
3. **Vérifier** : les `CREATE TABLE AS SELECT` pour la migration doivent inclure un partitionnement sur les colonnes de filtrage les plus fréquentes

---

## Synthèse et actions

| # | Action | Priorité | Cible |
|---|---|---|---|
| 1 | Migrer `dm_l3_enet_suivi_url`, `st_organisme_d`, `st_l3_enet_url` vers Iceberg (avec partitionnement `WID_MOIS`) | 🟡 | Nicolas |
| 2 | Migrer `s_individus`, `s_pfpmt`, `s_pfindiv` (et les 5 autres tables Informix de la requête B) vers Iceberg | 🟡 | Nicolas |
| 3 | Faire tourner `ANALYZE TABLE` Oracle (`DBMS_STATS.GATHER_TABLE_STATS`) sur les 3 tables URL analytics si Oracle reste en place | 🟡 | DBA Oracle IMSA |
| 4 | Tester la requête A sur full-Iceberg sans annulation pour valider les 22.80s sur résultat complet | 🟡 | Pascal + Nicolas |
| 5 | Configurer `join-pushdown.strategy=EAGER` sur oracle-prod si les statistiques Oracle sont disponibles | 🟢 low | Pascal |

*(Pas d'enregistrement Chorus — session de test autonome)*
