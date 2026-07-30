---
name: sep-vcpu-analysis
description: >
  Analyse la consommation vCPU d'un client SEP/Galaxy depuis un export CSV de télémétrie.
  Compare vs contrat, identifie les dépassements, détecte les artefacts de restart,
  et produit une projection stochastique (bootstrap / Monte Carlo) avec intervalles de confiance.
  Triggers: "analyse la conso vCPU", "voici la consommation de", "analyse le fichier de conso",
  "vCPU consumption", "télémétrie SEP", "SEP telemetry", "galaxy telemetry", "analyse vCPU",
  "consommation vCPU de", "export Galaxy", "export SEP", "projection vCPU", "forecast vCPU".
---

# SEP/Galaxy — Analyse Consommation vCPU

Analyse un export CSV de télémétrie SEP/Galaxy (daily granular aggregates) et produit
un rapport par environnement, une comparaison vs contrat, et une synthèse commerciale.

---

## Phase 1 — Inputs

Si non fournis, demander en un seul bloc :

> "Pour analyser la consommation vCPU, dis-moi :
>
> - **Fichier CSV** : chemin vers l'export (`event - daily view of granular aggregates`)
> - **Client** : nom du compte
> - **Contrat vCPU** : total vCPU contractuels (optionnel)
> - **Date de renouvellement** : (optionnel — pour contextualiser l'analyse)"

Inférence :
- Client → inférable du contexte de la conversation
- Contrat manquant → produire l'analyse sans section "vs contrat"
- Renouvellement manquant → omettre la mention

---

## Phase 2 — Parser et calculer

### Parsing

Fichier UTF-16, séparateur tabulation. Colonnes : `Day | Month | Node Environment | Selected Aggregation Values`

```python
from collections import defaultdict

def parse_sep_csv(path):
    for enc in ('utf-16', 'utf-8', 'latin-1'):
        try:
            lines = open(path, encoding=enc).readlines()
            break
        except:
            continue

    data = []
    for line in lines[1:]:
        parts = line.strip().split('\t')
        if len(parts) == 4:
            day, month, env, val = [p.strip() for p in parts]
            try:
                data.append((int(day), month, env, int(val)))
            except:
                pass
    return data
```

### Métriques à calculer

**Par environnement** (toute la période) : min, max, moyenne journalière, nb jours.

**Par mois** : nb jours, total vCPU-days (somme toutes envs), moy/j, max/j.

**Total journalier** (somme toutes envs par jour) : min, max, moyenne.

**Tendance** : comparer moyenne mensuelle du premier au dernier mois complet.
- Δ > +5% → croissance
- Δ entre -5% et +5% → stable
- Δ < -5% → décroissance

**Estimation vCPU-hours/mois** (si cluster 24/7) : `moy_journalière × 24 × nb_jours_mois`

### Codes environnement

| Code | Rôle |
|------|------|
| `prd` | Production |
| `rec` | Recette / Staging |
| `int` | Intégration |
| `hpd` | Homologation / Preprod |
| autre | Garder le code tel quel |

---

## Phase 3 — Analyse vs contrat

> Sauter cette phase si le contrat n'est pas fourni.

```python
over_days = {k: v for k, v in day_totals.items() if v > CONTRACT}
```

Calculer :
- Jours en dépassement : nombre et % du total
- Dépassement max, moyen, cumulé (vCPU-days)
- Jours du mois récurrents : compter sur combien de mois chaque jour_du_mois apparaît

### Détection artefact restart

**Seuil** : si un jour du mois apparaît en dépassement dans ≥ 80% des mois observés → classer comme **artefact restart**.

> **Note technique :** La télémétrie SEP/Galaxy comptabilise les nœuds actifs au snapshot polling (worker uptime, pas le workload réel). En rolling restart ou node replacement, anciens et nouveaux workers peuvent être simultanément visibles sur la fenêtre de mesure — créant un pic apparent non représentatif de la consommation utilisateur. (Source : Confluence "Single Source of Truth - Usage Metrics" + Galaxy Telemetry docs)

**Classification des dépassements :**

| Pattern | Critère | Interprétation |
|---------|---------|----------------|
| Artefact restart | Mêmes jours (≥80% des mois) | Maintenance planifiée — pas de consommation réelle |
| Usage réel | Jours aléatoires | Croissance d'usage — signal d'expansion |
| Mixte | Les deux | Restarts + usage croissant |

---

## Phase 4 — Projection stochastique

> Toujours exécuter cette phase. Horizon par défaut : **12 mois**. Ajuster si une date de renouvellement est fournie (projeter jusqu'à cette date).

### Sélection automatique du modèle

| Tendance détectée (Phase 2) | Modèle utilisé |
|-----------------------------|----------------|
| Stable (Δ ±5%) | **Bootstrap resampling** — resample depuis l'historique, sans hypothèse de tendance |
| Croissance ou décroissance (Δ > ±5%) | **Monte Carlo avec tendance** — régression linéaire + bruit résiduel |

Les deux modèles produisent des intervalles de confiance P25 / P50 / P75 / P95.

---

### Modèle A — Bootstrap resampling (données stables)

Entrée : liste des moyennes journalières mensuelles (`monthly_avgs`).

```python
import random

def bootstrap_projection(monthly_avgs, months_ahead=12, n=10_000):
    results = [[] for _ in range(months_ahead)]
    for _ in range(n):
        for m in range(months_ahead):
            results[m].append(random.choice(monthly_avgs))

    projections = []
    for m, vals in enumerate(results):
        vals.sort()
        projections.append({
            'month': m + 1,
            'p25': vals[int(0.25 * n)],
            'p50': vals[int(0.50 * n)],
            'p75': vals[int(0.75 * n)],
            'p95': vals[int(0.95 * n)],
            'prob_exceed': None,  # calculé séparément si contrat fourni
        })
    return projections, results
```

**Principe :** à chaque mois simulé, on tire aléatoirement un mois historique. Sur 10 000 simulations, la distribution des valeurs converge vers les percentiles observés. Adapté quand il n'y a pas de tendance claire.

---

### Modèle B — Monte Carlo avec tendance (données en croissance/décroissance)

```python
def monte_carlo_trend(monthly_avgs, months_ahead=12, n=10_000):
    k = len(monthly_avgs)
    xs = list(range(k))
    mean_x = sum(xs) / k
    mean_y = sum(monthly_avgs) / k
    slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, monthly_avgs)) / \
            sum((x - mean_x) ** 2 for x in xs)
    intercept = mean_y - slope * mean_x
    residuals = [y - (slope * x + intercept) for x, y in zip(xs, monthly_avgs)]

    results = [[] for _ in range(months_ahead)]
    for _ in range(n):
        for m in range(months_ahead):
            trend = slope * (k + m) + intercept
            noise = random.choice(residuals)
            results[m].append(max(0, trend + noise))

    projections = []
    for m, vals in enumerate(results):
        vals.sort()
        projections.append({
            'month': m + 1,
            'p25': vals[int(0.25 * n)],
            'p50': vals[int(0.50 * n)],
            'p75': vals[int(0.75 * n)],
            'p95': vals[int(0.95 * n)],
        })
    return projections, results
```

**Principe :** régression linéaire sur les moyennes mensuelles → tendance estimée. Bruit = résidus rééchantillonnés (bootstrap des erreurs). Capture la trajectoire sans supposer une distribution normale.

---

### Probabilité de dépassement contrat (si contrat fourni)

```python
def prob_exceed(raw_results, contract, n=10_000):
    return [sum(1 for v in month_vals if v > contract) / n
            for month_vals in raw_results]
```

Pour chaque mois projeté : P(consommation > contrat).

**Seuil d'alerte :** P(dépassement) ≥ 50% → ⚠️ risque élevé.

### "Mois avant saturation" (si contrat fourni)

Premier mois où P50 ≥ contrat → horizon de saturation attendu.
Si P95 ≥ contrat avant P50 → préciser "risque conservateur à M+X".

---

### Output projection

```
PROJECTION STOCHASTIQUE (<modèle: Bootstrap | Monte Carlo>)
─────────────────────────────────────────────────────────────
Horizon : <N> mois  |  Simulations : 10 000  |  Base : <N> mois historiques

Mois    P25     P50     P75     P95     P(>contrat)
+1      ...     ...     ...     ...     ...%
+3      ...     ...     ...     ...     ...%
+6      ...     ...     ...     ...     ...%
+12     ...     ...     ...     ...     ...%
[si renouvellement fourni] → +<N> mois (date renouvellement) : P50=..., P(>contrat)=...%

Saturation contrat (<N> vCPU) :
  P50 dépasse contrat à : M+<N>  (ou "non atteint sur l'horizon")
  P95 dépasse contrat à : M+<N>  (ou "non atteint sur l'horizon")

Recommandation :
  <action basée sur la probabilité de dépassement à l'horizon de renouvellement>
```

**Table de recommandation par probabilité de dépassement au renouvellement :**

| P(dépassement) | Recommandation |
|----------------|----------------|
| < 10% | Contrat confortable — renouveler à l'identique |
| 10–40% | Surveiller — proposer option d'extension à la hausse |
| 40–70% | Risque élevé — engager la conversation d'upsell maintenant |
| > 70% | Saturation quasi-certaine — ajuster le contrat avant renouvellement |

---

## Phase 5 — Output et sauvegarde

### Format de sortie

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SEP vCPU ANALYSIS — <CLIENT>
Période : <mois début> → <mois fin>  (<N> jours)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PAR ENVIRONNEMENT
─────────────────────────────────────────────────
Env    Rôle            Min/j  Max/j  Moy/j
prd    Production       ...    ...    ...
int    Intégration      ...    ...    ...
hpd    Homologation     ...    ...    ...
rec    Recette          ...    ...    ...
─────────────────────────────────────────────────
Total                   ...    ...    ...

MENSUEL
─────────────────────────────────────────────────
Mois          Jours  vCPU-days  Moy/j  Max/j
...            ...     ...       ...    ...
─────────────────────────────────────────────────
Tendance : <stable / +X% / -X%>
vCPU-hours estimés (24/7) : ~<N>/mois

VS CONTRAT (<N> vCPU)            ← omettre si absent
─────────────────────────────────────────────────
Utilisation steady-state : <N> vCPU (<N>%)
Jours en dépassement     : <N>/<total> (<N>%)
Dépassement max          : +<N> vCPU (<total> total)
Pattern                  : <artefact restart | usage réel | mixte>
Jours récurrents         : <liste si restart>

SYNTHÈSE COMMERCIALE
─────────────────────────────────────────────────
Profil   : <voir table ci-dessous>
Signal   : <1-2 phrases>
Action   : <next step recommandé>
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Profils commerciaux

| Profil | Critère | Signal | Action recommandée |
|--------|---------|--------|--------------------|
| **Saturé** | Moy ≥ 95% contrat, stable | Base figée, peu de marge | Chercher nouveaux cas d'usage — opportunité expansion |
| **Croissance** | Moy augmente > +5%/mois | Usage en expansion | Anticiper renouvellement, proposer upsell |
| **Sous-utilisé** | Moy < 70% contrat | Risque churn | Renforcer l'engagement, ROI review |
| **Dépassement usage** | Pics aléatoires > contrat | Croissance non planifiée | Proposer ajustement contrat |
| **Dépassement restart** | Pics récurrents fixes | Artefact technique | Rassurer — pas d'impact facturation réel |

### Sauvegarde

`account/<Client>/YYYY-MM-DD - Analyse Consommation vCPU.md`

Confirmer :
```
✅ account/<Client>/YYYY-MM-DD - Analyse Consommation vCPU.md
   Période      : <mois début> → <mois fin> (<N> jours)
   Environnements : <liste>
   Moy/j        : <N> vCPU  [<N>% du contrat <N> vCPU]
   Tendance     : <stable / +X% / -X%>
   Profil       : <Saturé / Croissance / Sous-utilisé / ...>
```

---

## Edge cases

| Situation | Comportement |
|-----------|-------------|
| Encodage non UTF-16 | Tenter UTF-8, puis latin-1 — signaler si tous échouent |
| Contrat non fourni | Omettre Phase 3 + bloc "VS CONTRAT" |
| Données < 2 mois complets | Avertir : projection non fiable — trop peu de points pour bootstrap/MC |
| Données < 1 mois complet | Avertir : tendance non significative |
| Cluster statique (valeur constante) | Mentionner explicitement : pas d'autoscaling |
| Plusieurs contrats (prd séparé du non-prod) | Demander la répartition avant d'analyser |
| Dossier account inexistant | Demander confirmation avant création |
