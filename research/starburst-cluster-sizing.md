# Starburst Cluster Sizing — Référence consolidée

> Sources :
> - **GTM Best Practices / Cluster Sizing Playbook** — Kobi Luz, avril 2026 ([Confluence](https://starburstdata.atlassian.net/wiki/spaces/STARBURST/pages/4951638022/GTM+Best+Practices))
> - **T-Shirt Sizing deck** — Thierry Salmon Legagneur & Pascal Gasp, mars 2025 ([Google Slides](https://docs.google.com/presentation/d/1R2FuRP-AzBWco6fj7FaJUx8-XsZqpGRaC8-K1ljyzaE))
> - **Citi Cluster Sizing Methodology** — Pat Bates (basé sur Brian Luisi), août 2025 ([Google Slides](https://docs.google.com/presentation/d/1sDIIx6SUkarT0nP2QNGvhVD_lRL2PII3))
> - **SQL Best Practices** — Max Fomenko, mai 2026 ([Confluence](https://starburstdata.atlassian.net/wiki/spaces/STARBURST/pages/3385884736/Best+Practices+How+to+run+efficient+SQL+queries+in+Starburst))

---

## 1. Les 3 paramètres déterminants

| Paramètre | Description | Questions à poser |
|---|---|---|
| **Data Volume Scanned** | GB actifs par requête après column subsetting et filtres SQL | Quelle taille de données est scannée par requête type ? |
| **Query Concurrency** | Nombre d'utilisateurs/requêtes simultanés | Combien d'users concurrents aujourd'hui ? Growth pattern ? |
| **Query SLA** | Latence cible par requête | Quelle latence acceptable (P50/P95/P99) ? SLA contractuel ? |

Facteurs secondaires : type de data sources (JDBC single-thread vs Lake multi-thread), complexité des requêtes, caching.

---

## 2. T-Shirt Sizing

### Scoring (méthode Citi)

Pour chaque métrique, attribuer un score : **S = 1pt / M = 2pts / L = 3pts** selon les plages observées. Sommer les 3 scores → T-shirt.

| Score total | T-shirt |
|---|---|
| 3 | S |
| 4–6 | M |
| 7–9 | L |

### Grille de référence production (deck Thierry/Pascal)

| T-shirt | vCPUs | Scenario 1 | Scenario 2 | Scenario 3 |
|---|---|---|---|---|
| **Small** | **160** | 10 users / 5s SLA / 5 GB | 50 users / 10s SLA / 2 GB | 100 users / 10s SLA / 1 GB |
| **Medium** | **288** | 10 users / 5s SLA / 10 GB | 50 users / 10s SLA / 5 GB | 100 users / 10s SLA / 2 GB |
| **Large** | **480** | 10 users / 5s SLA / 20 GB | 50 users / 10s SLA / 10 GB | 100 users / 10s SLA / 5 GB |

**Lecture :** trouver le scénario qui correspond au profil client → taille associée.
Ex : 50 users concurrents, SLA 10s, 5 GB scannés → **Medium (288 vCPUs)**.

### Tailles complètes

| Size | Usage type |
|---|---|
| XS | Demo interne Starburst |
| S | Premier déploiement / adoption initiale |
| M | Use cases additionnels post-adoption |
| L | Extension multi-départements |
| XL | Analytics petabyte-scale haute concurrence |

---

## 3. Process de sizing complet (3 phases)

```
Pre-POC                  POC                       Post-POC
──────────────────────   ───────────────────────   ──────────────────────
T-Shirt / estimation  →  JMeter load testing    →  Formule linéaire
(inputs imprécis)        (concurrence croissante    (extrapolation
                          jusqu'à saturation)        vers production)
```

---

## 4. Phase POC — Configuration initiale (GTM Playbook)

### Philosophie : start large → measure → trim

Sous-dimensionner le POC = données de perf inexploitables. Surcapacité = quelques heures de cluster en plus.

### Config de départ recommandée Galaxy

| Composant | Défaut POV |
|---|---|
| Coordinator | **8 (x-large)** — le défaut Galaxy est 1, **toujours overrider** |
| Workers | **8 nodes** |
| Worker size | Standard 8xlarge |

> Rationale : le coordinator est le bottleneck le plus fréquent sous concurrence. Les métriques coordinator ne sont pas visibles dans Galaxy UI → prendre de la marge.

### Prérequis avant de commencer

- Requêtes représentatives disponibles (5–10 queries couvrant peak + common patterns)
- `ANALYZE` exécuté sur toutes les tables de test (stats manquantes = cluster qui paraît sous-dimensionné)
- QPS limit relevée au-dessus de 40 (défaut Galaxy) **avant** le load test
- Pas de small-file problem sur les data sources cibles

### Questions de discovery pré-POV

| Catégorie | Questions |
|---|---|
| Workload | Sample de requêtes représentatives ? Mix BI/batch/data science ? |
| Performance | Latences cibles (P50/P95) ? SLA contractuels ? |
| Concurrency | Users concurrents typ. et peak ? |
| Usage patterns | Journée type ? Peaks heure/jour/trimestre ? |
| Data sources | Connecteurs utilisés ? Volumes ? Gouvernance ? |
| Infra | Cloud provider / région ? Contraintes réseau/sécurité ? |
| Existant | Cluster legacy actuel ? Taille ? (→ référence de départ) |

---

## 5. Phase POC — Load testing (méthode Citi)

### Outil : JMeter

Tester à concurrences croissantes : **1 → 5 → 10 → 20 → 30 → …** jusqu'à saturation (OOM ou timeouts).

### Option A vs Option B

| Approche | Description | Avantage |
|---|---|---|
| **Option A** — Mixed workload | Un plan de test avec le mix réel (ex: 8 ad-hoc + 2 batch) | Simple à construire |
| **Option B** — Workloads séparés | Un plan par type, pondérés en post-traitement | Plus flexible pour ajustements ultérieurs |

### Métriques à capturer pendant le DITL

| Métrique | Source | Seuil d'alerte |
|---|---|---|
| Peak CPU coordinator (%) | Galaxy metrics / JMX | > 80% → coordinator bottleneck |
| Peak RAM coordinator (%) | Galaxy metrics / JMX | Surveiller GC pressure |
| Peak CPU workers (%) | Galaxy metrics / JMX | > 85% soutenu → scale-out |
| Peak RAM workers (%) | Galaxy metrics / JMX | Spill = signe de sous-dimensionnement |
| QPS max et moyen | Query logs / Galaxy metrics | Limite défaut : 40 |
| P50 / P95 / P99 latency | Query history / Trino UI | Comparer aux SLA cibles |
| Concurrent query count peak | Trino UI / query logs | ≠ QPS : une requête lente occupe un slot |
| Error rates et types | Trino error logs | OOM, timeout, coordinator queue overflow |

> Les métriques coordinator CPU/RAM ne sont pas exposées dans Galaxy UI — utiliser JMX ou Starburst Insights.

---

## 6. Processus itératif de sizing

### Diagnostic du bottleneck

| Symptômes | Cause | Action |
|---|---|---|
| Queue qui grossit, slow query submission, GC pauses | Coordinator CPU/RAM saturé | Doubler la taille du coordinator |
| Spill fréquent, execution lente mais acceptance rapide | Workers CPU/RAM | Doubler le nombre de workers |

### Règles d'itération

1. Run DITL → collecter métriques
2. Workload non soutenu → identifier le bottleneck (coordinator vs workers)
3. Appliquer l'action : **doubler** la ressource contrainte (**une seule à la fois**)
4. Re-run DITL → vérifier
5. Répéter → convergence en **2–3 rounds** typiquement
6. Workload soutenu → enregistrer config et métriques

> Max 32 workers par coordinator. Au-delà → multi-coordinator requis.

---

## 7. Formule de sizing production (méthode Citi)

Après POC, modéliser la scalabilité linéaire :

```
Trendline slope : y = Ax + B
  x = niveau de concurrence
  y = response time observé

Response time production = ((C × A) + B) / XFactor

  C       = concurrence cible en production (ex : 100)
  A, B    = coefficients de la droite POC (Excel, pas Google Sheets)
  XFactor = ratio vCPUs prod / vCPUs cluster POC (ex : 10×)
```

Itérer XFactor jusqu'à ce que le response time calculé = SLA cible → taille de production.

---

## 8. Conclusion sizing et sizing multi-environnements

### Right-sizing après POC (GTM Playbook)

- Coordinator : si utilisation < 50% → tester un cran en dessous
- Workers : cible **60–75% CPU peak** en production (headroom pour les spikes)
- Si peak < 60% → réduire de 25% et re-tester

### Multi-environnements (méthode Citi)

| Env | Capacité |
|---|---|
| Production | 100% des vCPUs calculés |
| UAT | ~30% de la prod |
| DEV | ~10% de la prod |

Ajouter les vCPUs pour : Coordinator, Caching Service, HMS, Ranger (on-prem SEP).

### Headroom et facteurs correctifs

| Facteur | Recommandation |
|---|---|
| Croissance 6–12 mois | Ajouter un % de headroom (new teams, adoption success, budget cycles longs) |
| Sources non-lake (JDBC) | Scalabilité non-linéaire → jugement, ne pas appliquer le modèle linéaire aveuglément |
| HA/DR | Active/Passive vs Active/Active → impact licensing variable |
| Workloads inattendus | Documenter toutes les hypothèses, invalident le sizing si non capturés |

### Livrables client

- Coordinator : taille et nombre recommandés
- Workers : nombre et taille recommandés
- Métriques peak observées à la config recommandée
- Tuning appliqué pendant l'exercice
- Autoscaling min/max (si applicable)
- Workloads/queries qui ont guidé le sizing

---

## 9. Pricing reminder

Starburst = moteur SQL pur. **Prix = nb total de vCPUs du cluster.**
Pas lié au nombre d'users, à la mémoire, ni au stockage.

---

## 10. SQL Best Practices liées au sizing

Mauvaises pratiques SQL = cluster qui paraît sous-dimensionné. Vérifier avant tout sizing :

| Règle | Impact sizing |
|---|---|
| Filtres de partition absents | Scans complets → data volume × 10–100 |
| Fonctions sur colonnes filtrées (`WHERE upper(col)=…`) | Désactive partition pruning |
| Vues très imbriquées (> 150 stages) | Query plan explosé, CPU coordinator saturé |
| Small files (< 64 MB) | Overhead I/O → cluster paraît lent |
| Stats manquantes (ANALYZE) | CBO sous-optimal → mauvais join order, memory pressure |
| Inserts ligne par ligne | Surcharge coordinator et backend DB |
| UNION au lieu de UNION ALL | Deduplication inutile → CPU wasted |
| Extraction massive vers client BI | Bottleneck JDBC → activer Spooling Protocol |
| JSON/CSV non convertis | Pas columnar → scan complet systématique |
| Window functions sans CTE+sort | OOM sur gros partitions → sous-estime RAM nécessaire |

> Toujours exécuter ces vérifications **avant** de conclure qu'un cluster est sous-dimensionné.

---

## 11. Limites connues Galaxy (avril 2026)

| Limite | Valeur | Contournement |
|---|---|---|
| QPS default | 40 | Relever avant le POV — contacter SE manager ou product team |
| Max workers / coordinator | 32 | Au-delà → multi-coordinator (DSR) |
| Coordinator metrics dans Galaxy UI | Non exposées | JMX ou Starburst Insights |
| Concurrency matrix (XS→XL × 10/25/50/100 users) | Pas encore disponible | Utiliser process itératif de cette page |

---

## 12. Ressources

| Ressource | Lien |
|---|---|
| GTM Sizing Playbook (Confluence) | https://starburstdata.atlassian.net/wiki/spaces/STARBURST/pages/4951638022/GTM+Best+Practices |
| SQL Best Practices (Confluence) | https://starburstdata.atlassian.net/wiki/spaces/STARBURST/pages/3385884736/Best+Practices+How+to+run+efficient+SQL+queries+in+Starburst |
| T-Shirt Sizing deck | https://docs.google.com/presentation/d/1R2FuRP-AzBWco6fj7FaJUx8-XsZqpGRaC8-K1ljyzaE |
| Citi Sizing Methodology deck | https://docs.google.com/presentation/d/1sDIIx6SUkarT0nP2QNGvhVD_lRL2PII3 |
| Sizing Estimator Calculator (Citi) | https://docs.google.com/spreadsheets/d/12pp1yY0lHzc6kR9gqeDqK0L9esuBcFJW |
| JMeter Load Testing notes (Confluence) | https://starburstdata.atlassian.net/wiki/spaces/~474376315/pages/4372004885/JMeter+Load+Testing |
| Citi Sizing Methodology notes (Confluence) | https://starburstdata.atlassian.net/wiki/spaces/~474376315/pages/4372168725/Citi+Cluster+Sizing+Methodology |
| Query Analyzer | https://query-analyzer.in.starburst.io |
| Starburst Academy — Query Plans | https://academy.starburst.io/exploring-query-plans |
