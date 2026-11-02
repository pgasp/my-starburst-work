---
name: sep-vcpu-analysis
description: >
  Analyze the vCPU consumption of a SEP/Galaxy customer from a telemetry CSV export.
  Compares against the contract, identifies overages, detects restart artifacts,
  and produces a stochastic projection (bootstrap / Monte Carlo) with confidence intervals.
  Triggers: "analyze the vCPU consumption", "here is the consumption of", "analyze the consumption file",
  "vCPU consumption", "SEP telemetry", "galaxy telemetry", "vCPU analysis", "analyze vCPU",
  "vCPU consumption of", "Galaxy export", "SEP export", "vCPU projection", "forecast vCPU".
---

# SEP/Galaxy — vCPU Consumption Analysis

Analyzes a SEP/Galaxy telemetry CSV export (daily granular aggregates) and produces
a per-environment report, a comparison against the contract, and a commercial summary.

**Output language: French by default (customer files); write in English only if Pascal explicitly asks for an English version.**
The output templates and the saved filename below are in French; translate them only on such a request
(English filename then: `YYYY-MM-DD - vCPU Consumption Analysis.md`).

---

## Phase 1 — Inputs

If not provided, ask in a single block:

> "To analyze vCPU consumption, tell me:
>
> - **CSV file**: path to the export (`event - daily view of granular aggregates`)
> - **Customer**: account name
> - **vCPU contract**: total contracted vCPUs (optional)
> - **Renewal date**: (optional — to put the analysis in context)"

Inference:
- Customer → can be inferred from the conversation context
- Contract missing → produce the analysis without the "vs contract" section
- Renewal missing → omit the mention

---

## Phase 2 — Parse and compute

### Parsing

UTF-16 file, tab separator. Columns: `Day | Month | Node Environment | Selected Aggregation Values`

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

### Metrics to compute

**Per environment** (whole period): min, max, daily average, number of days.

**Per month**: number of days, total vCPU-days (sum of all envs), avg/day, max/day.

**Daily total** (sum of all envs per day): min, max, average.

**Trend**: compare the monthly average of the first vs. the last complete month.
- Δ > +5% → growth
- Δ between -5% and +5% → stable
- Δ < -5% → decline

**Estimated vCPU-hours/month** (if cluster runs 24/7): `daily_avg × 24 × days_in_month`

### Environment codes

| Code | Role |
|------|------|
| `prd` | Production |
| `rec` | Acceptance / Staging |
| `int` | Integration |
| `hpd` | Homologation / Preprod |
| other | Keep the code as is |

---

## Phase 3 — Analysis vs contract

> Skip this phase if the contract is not provided.

```python
over_days = {k: v for k, v in day_totals.items() if v > CONTRACT}
```

Compute:
- Days over contract: count and % of total
- Overage max, average, cumulative (vCPU-days)
- Recurring days of the month: count in how many months each day_of_month appears

### Restart artifact detection

**Threshold**: if a day of the month appears as an overage in ≥ 80% of the observed months → classify as a **restart artifact**.

> **Technical note:** SEP/Galaxy telemetry counts the nodes active at polling snapshot (worker uptime, not actual workload). During a rolling restart or node replacement, old and new workers can be visible simultaneously within the measurement window — creating an apparent spike that does not reflect user consumption. (Source: Confluence "Single Source of Truth - Usage Metrics" + Galaxy Telemetry docs)

**Overage classification:**

| Pattern | Criterion | Interpretation |
|---------|---------|----------------|
| Restart artifact | Same days (≥80% of months) | Planned maintenance — no real consumption |
| Real usage | Random days | Usage growth — expansion signal |
| Mixed | Both | Restarts + growing usage |

---

## Phase 4 — Stochastic projection

> Always run this phase. Default horizon: **12 months**. Adjust if a renewal date is provided (project up to that date).

### Automatic model selection

| Trend detected (Phase 2) | Model used |
|-----------------------------|----------------|
| Stable (Δ ±5%) | **Bootstrap resampling** — resample from history, no trend assumption |
| Growth or decline (Δ > ±5%) | **Monte Carlo with trend** — linear regression + residual noise |

Both models produce P25 / P50 / P75 / P95 confidence intervals.

---

### Model A — Bootstrap resampling (stable data)

Input: list of monthly daily averages (`monthly_avgs`).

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
            'prob_exceed': None,  # computed separately if contract provided
        })
    return projections, results
```

**Principle:** for each simulated month, a historical month is drawn at random. Over 10,000 simulations, the distribution of values converges to the observed percentiles. Suited when there is no clear trend.

---

### Model B — Monte Carlo with trend (growing/declining data)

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

**Principle:** linear regression on the monthly averages → estimated trend. Noise = resampled residuals (bootstrap of errors). Captures the trajectory without assuming a normal distribution.

---

### Probability of exceeding the contract (if contract provided)

```python
def prob_exceed(raw_results, contract, n=10_000):
    return [sum(1 for v in month_vals if v > contract) / n
            for month_vals in raw_results]
```

For each projected month: P(consumption > contract).

**Alert threshold:** P(overage) ≥ 50% → ⚠️ high risk.

### "Months before saturation" (if contract provided)

First month where P50 ≥ contract → expected saturation horizon.
If P95 ≥ contract before P50 → state "conservative risk at M+X".

---

### Projection output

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

**Recommendation table by probability of overage at renewal:**

| P(overage) | Recommendation |
|----------------|----------------|
| < 10% | Comfortable contract — renew as is |
| 10–40% | Monitor — offer an upward extension option |
| 40–70% | High risk — start the upsell conversation now |
| > 70% | Near-certain saturation — adjust the contract before renewal |

---

## Phase 5 — Output and save

### Output format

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

### Commercial profiles

| Profile | Criterion | Signal | Recommended action |
|--------|---------|--------|--------------------|
| **Saturé** (saturated) | Avg ≥ 95% of contract, stable | Fixed base, little headroom | Look for new use cases — expansion opportunity |
| **Croissance** (growth) | Avg increases > +5%/month | Expanding usage | Anticipate renewal, propose upsell |
| **Sous-utilisé** (under-utilized) | Avg < 70% of contract | Churn risk | Strengthen engagement, ROI review |
| **Dépassement usage** (usage overage) | Random spikes > contract | Unplanned growth | Propose a contract adjustment |
| **Dépassement restart** (restart overage) | Fixed recurring spikes | Technical artifact | Reassure — no real billing impact |

### Save

`account/<Client>/YYYY-MM-DD - Analyse Consommation vCPU.md`

Confirm:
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

| Situation | Behavior |
|-----------|-------------|
| Non-UTF-16 encoding | Try UTF-8, then latin-1 — report if all fail |
| Contract not provided | Omit Phase 3 + the "VS CONTRAT" block |
| Data < 2 complete months | Warn: projection unreliable — too few points for bootstrap/MC |
| Data < 1 complete month | Warn: trend not significant |
| Static cluster (constant value) | State explicitly: no autoscaling |
| Several contracts (prd separate from non-prod) | Ask for the split before analyzing |
| Account folder does not exist | Ask for confirmation before creating it |
