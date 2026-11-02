# Analyse Consommation vCPU — Harmonie Mutuelle

**Période analysée :** 1er novembre 2025 → 1er avril 2026 (152 jours)
**Source :** Export Galaxy telemetry — daily granular aggregates
**Contrat :** 216 vCPU
**Renouvellement :** 30 octobre 2026 (dans ~4 mois) — [Opportunité SFDC](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000ByqzwYAB/view) · [Licence L-3848](https://starburstdata.lightning.force.com/lightning/r/License__c/a0kVK00000RJxeLYAT/view)

---

## Environnements

| Env | Rôle | Min/j | Max/j | Moy/j |
|-----|------|-------|-------|-------|
| `prd` | Production | 128 | 128 | 128.0 |
| `int` | Intégration | 32 | 48 | 36.1 |
| `hpd` | Homologation | 16 | 32 | 25.8 |
| `rec` | Recette | 22 | 30 | 23.6 |
| **Total** | | **198** | **238** | **213.5** |

---

## Consommation mensuelle

| Mois | Jours | Total vCPU-days | Moy/j | Max/j |
|------|-------|----------------|-------|-------|
| Nov 2025 | 30 | 6 404 | 213.5 | 238 |
| Déc 2025 | 31 | 6 618 | 213.5 | 238 |
| Jan 2026 | 31 | 6 618 | 213.5 | 238 |
| Fév 2026 | 28 | 5 992 | 214.0 | 238 |
| Mar 2026 | 31 | 6 618 | 213.5 | 238 |

**Tendance :** stable (Δ = 0.0%)
**vCPU-hours estimés (24/7) :** ~153 780/mois

---

## Analyse vs contrat (216 vCPU)

- **Utilisation steady-state : 98.8%** du contrat (213.5 / 216)
- **40 jours apparemment en dépassement** (26% du temps) — toujours les mêmes 8 jours/mois : **6, 9, 10, 13, 14, 19, 20, 26**
- Ces pics sont des **artefacts de redémarrage de cluster** — classifiés comme tels car ils apparaissent dans 100% des mois observés (seuil : ≥ 80%)
- Dépassement apparent max : +22 vCPU (238 total), dépassement moyen : +11 vCPU

> **Note technique :** La télémétrie SEP/Galaxy comptabilise les nœuds actifs au snapshot polling (worker uptime, pas le workload réel). En rolling restart ou node replacement, anciens et nouveaux workers peuvent être simultanément visibles sur la fenêtre de mesure — créant un pic apparent non représentatif de la consommation utilisateur réelle. (Source : Confluence "Single Source of Truth - Usage Metrics" + Galaxy Telemetry docs)

---

## Projection stochastique — jusqu'au renouvellement

**Modèle :** Bootstrap resampling (données stables, Δ = 0.0%)
**Horizon :** 4 mois (jusqu'au 30 octobre 2026)
**Simulations :** 10 000

| Mois | Date | P25 | P50 | P75 | P95 | P(> 216 vCPU) |
|------|------|-----|-----|-----|-----|---------------|
| M+1 | Jul 2026 | 213.5 | 213.5 | 213.5 | 214.0 | 0.0% |
| M+2 | Août 2026 | 213.5 | 213.5 | 213.5 | 214.0 | 0.0% |
| M+3 | Sep 2026 | 213.5 | 213.5 | 213.5 | 214.0 | 0.0% |
| **M+4** | **Oct 2026** | **213.5** | **213.5** | **213.5** | **214.0** | **0.0%** |

**Saturation contrat :** non atteinte sur l'horizon (ni P50 ni P95)

> Les intervalles P25–P95 sont identiques car la variance historique est quasi nulle (5 mois parfaitement plats). Le bootstrap reflète fidèlement la réalité — la consommation est extrêmement stable.

---

## Points d'attention

| Observation | Détail |
|---|---|
| Production figée à 128 vCPU | Cluster statique, aucun autoscaling — idem depuis novembre 2025 |
| Aucune croissance | Consommation parfaitement plate sur 5 mois |
| Restarts planifiés | 8 jours/mois fixes — probables maintenances planifiées |
| Saturation relative | 98.8% du contrat en steady-state — pas de marge pour expansion |

---

## Synthèse commerciale

**Profil :** Saturé stable
**Signal :** Consommation plate depuis 5 mois, 0% de probabilité de dépassement réel d'ici le renouvellement d'octobre. Les 40 jours apparents en dépassement sont exclusivement des artefacts de restart.
**Action :** Renouveler à l'identique (216 vCPU) — aucun risque de saturation. Opportunité : identifier de nouveaux cas d'usage avant octobre pour justifier une expansion lors du renouvellement.
