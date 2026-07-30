# STARBURST SIZING — Datanexion / Client bancaire (Guy Tsanga)
_2026-07-21 — SE : Pascal Gasp — v5 2026-07-03_

---

## Résumé

**Phase 1 — cluster unique.** Pour 130 utilisateurs BI simultanés avec SLA cible < 5 s :

- **Option 1 (Balanced)** : 12 workers × 32 vCPU / 128 GB → **576 vCPUs Phase 1**
- **Option 2 (Lean)** : 10 workers × 16 vCPU / 64 GB → **240 vCPUs Phase 1**

Architecture : SAP IQ → MinIO (Iceberg) → Starburst. Pas de connecteur SAP nécessaire.
Sécurité : compte de service Tableau unique → pas de RLS à évaluer côté Starburst.
Workload Phase 1 : dashboards packagés uniquement (pas d'ad-hoc).

DR et HA sont traités en Phase 2 — impact licence à valider avec l'AE avant signature.

---

## Architecture & Contexte

| Aspect | Détail |
|---|---|
| **Pipeline données** | SAP IQ → MinIO → Iceberg · Starburst interroge Iceberg directement · pas de connecteur SAP |
| **Authentification** | Active Directory → Tableau → **compte de service unique** vers Starburst |
| **Sécurité** | Habilitations fonctionnelles (portefeuille/agence) gérées dans Tableau uniquement · pas de RLS Starburst · overhead coordinator réduit |
| **Workload Phase 1** | Dashboards Tableau packagés uniquement · ad-hoc SQL en Phase 2 |
| **Déploiement** | SEP on-prem (K8s) · Phase 1 = cluster unique |

---

## Inputs retenus

| Paramètre | Valeur | Statut |
|---|---|---|
| Workload Phase 1 | BI dashboards packagés — Tableau (pas d'ad-hoc) | confirmé |
| Concurrence peak | 130 users (20 % × 650) | confirmé |
| Volume / requête | 2–10 GB · 5 GB médiane (Opt 1) · 2 GB effectif post-pruning (Opt 2) | confirmé |
| SLA cible | < 5 secondes | confirmé |
| Sources | MinIO/Iceberg (principal) + bases relationnelles | confirmé |
| Pipeline | SAP IQ → MinIO → Iceberg · pas de connecteur SAP nécessaire | confirmé |
| Authentification | AD → Tableau → compte service unique → pas de RLS Starburst | confirmé |
| Déploiement | On-premises (SEP K8s) · Phase 1 = cluster unique | confirmé |
| Disaster Recovery | Phase 2 — Warm RTO ≤ 30 min (Opt 1) · Cold RTO 2–4h (Opt 2) | confirmé |
| Environnements | Prod + Recette + Dev (Phase 1) · + DR site passif (Phase 2) | confirmé |
| Spec nœuds | 32 vCPU / 128 GB (Opt 1) · 16 vCPU / 64 GB tous nœuds (Opt 2) | ⚠️ opt 2 |
| Croissance | Trigger P95 Y1 — taux à clarifier (10 %/mois ou 10 %/an ?) | ⚠️ à clarifier |

---

## T-Shirt Scoring

| Axe | Valeur | Score |
|---|---|---|
| Concurrence | 130 users (> 50) | L — 3 pts |
| Volume/requête | 5 GB (2–10 GB médiane) | M — 2 pts |
| SLA | < 5 s | L — 3 pts |
| **Total** | — | **8 pts → T-shirt L → range 9–15 workers** |

**Calibration Option 1 :** concurrence HIGH (130 >> seuil L de 50), BI packagé + volume typique → **12 workers** (sans buffer croissance Y1)

**Calibration Option 2 :** volume effectif réduit (Iceberg pruning + workload prédictible packagé) → **10 workers** (bas de range L)

---

## Network Check

Déploiement on-prem → la formule cloud (12.5 Gbps/worker) ne s'applique pas.
La capacité réseau on-prem (liens inter-nœuds, bande passante MinIO) doit être vérifiée manuellement avec l'équipe réseau du client.

**Contrainte dominante : T-shirt → workers retenus ci-dessus.**

---

## Option 1 — Production : 12 workers · 32 vCPU / 128 GB

| Composant | Spec | Quantité |
|---|---|---|
| Coordinator | 32 vCPU / 128 GB RAM | 1 nœud |
| Workers | 32 vCPU / 128 GB RAM | **12 nœuds** |
| **Total vCPUs prod** | 32 + 384 | **416 vCPUs** |

**Autoscaling :** ✅ Recommandé — min = 6 workers / max = 12 workers

### Configuration mémoire

```
heap_total_GB             = 12 × 128 × 0.70       = 1 075 GB
fair_share / query        = 1 075 / 130            = 8.3 GB
processing_overhead       = 5 GB × 0.15 (BI)      = 0.75 GB
query.max-memory          = min(8.3, 0.75)         → plancher → 4 GB
query.max-memory-per-node = (128 × 0.70) / 130    → plancher → 1 GB
```

> Les deux valeurs atteignent le plancher — comportement normal pour des dashboards BI (requêtes filtrées, faible empreinte mémoire intermédiaire, Tableau cache en amont de Starburst).

---

## Option 2 — Production : 10 workers · 16 vCPU / 64 GB (tous nœuds)

| Composant | Spec | Quantité |
|---|---|---|
| Coordinator | 16 vCPU / 64 GB RAM | 1 nœud |
| Workers | 16 vCPU / 64 GB RAM | **10 nœuds** |
| **Total vCPUs prod** | 16 + 160 | **176 vCPUs** |

> ⚠️ Coordinator 16 vCPU / 64 GB en dessous du recommandé (32/128) pour 130 sessions BI simultanées. Monitorer JMX coordinator en priorité pendant le POV. [COORD-RISK]

---

## Multi-environnements

| Environnement | Opt 1 workers | Opt 1 vCPUs (32) | Opt 2 workers | Opt 2 vCPUs (16) |
|---|---|---|---|---|
| **Phase 1** | | | | |
| Production | 12 | 384 | 10 | 160 |
| Recette (UAT) | 4 | 128 | 3 | 48 |
| Dev | 2 | 64 | 2 | 32 |
| **TOTAL Phase 1** | **18** | **576** | **15** | **240** |
| **Phase 2 — DR (add-on)** | | | | |
| DR passif steady-state | +5 (Warm) | +160 | +1 coord (Cold) | +16 |
| DR failover | → 12 | → 384 | → 10 | → 160 |
| **TOTAL Phase 1 + DR** | **23** | **736** | **16** | **256** |

---

## Disaster Recovery (Phase 2)

| Paramètre | Option 1 | Option 2 |
|---|---|---|
| Mode | Active/Passive Warm | Active/Passive Cold |
| RTO cible | ≤ 30 minutes | 2–4 heures |
| Workers steady-state passif | max(2, ceil(12 × 0.40)) = **5 workers** | **1 coordinator** |
| Workers failover | 12 workers | 10 workers (fresh deploy) |
| Phase de mise en œuvre | Phase 2 | Phase 2 |

> ⚠️ Confirmer l'impact licence avec l'AE avant signature.

---

## Warp Speed — Fort candidat (non inclus — à explorer)

Dashboards partagés + workload packagé répétitif → **hit rate attendu 80–95 %**.

Questions à poser à Guy :
1. Volume de données "chaudes" — ex. 12 derniers mois = combien de Go ?
2. Capacité NVMe disponible par nœud on-prem ?

> Si hot data < 2 To → Warp Speed pourrait réduire le cluster prod de 30–40 % et absorber la pression réseau. Tier Elite requis — impliquer l'AE pour le trade-off financier.

---

## POV — Configuration de départ (Phase 1)

```
Start  →  1 coordinator + 8 workers — nœuds homogènes (spec cible de l'option choisie)
Scale  →  workers OU coordinator — jamais les deux simultanément
Cible  →  12 workers (Opt 1) / 10 workers (Opt 2) — DR ajouté en Phase 2
```

---

## Checklist pré-POV

- [ ] `ANALYZE` sur toutes les tables de test — sans statistiques, les plans de requêtes sont dégradés
- [ ] Relever la limite QPS au-dessus de 40 — défaut SEP = 40, le cluster semble sous-dimensionné à tort
- [ ] Taille cible des fichiers Iceberg : 64–512 MB — petits fichiers = overhead indépendant du cluster
- [ ] Préparer 5–10 workbooks Tableau représentatifs (peak + courants) — mesurer P50 / P95 / P99
- [ ] Vérifier homogénéité des nœuds : Opt 1 : tous 32 vCPU / 128 GB · Opt 2 : tous 16 vCPU / 64 GB

---

## Flags

| Flag | Détail |
|---|---|
| [ASSUMPTIONS] | Taux de croissance à clarifier — "10 % par mois glissant sur 10 ans" : mensuel ou annuel ? Si mensuel → sizing XL (~44 workers) à refaire entièrement |
| [JDBC] | Sources relationnelles présentes → débit ~5 MB/s en single-thread. Maximiser les pushdowns, envisager des MVs |
| [MIXED] | Tester les sources JDBC séparément des requêtes Iceberg/MinIO dans les benchmarks POV |
| [HA/DR] | DR en Phase 2 — impact licence à confirmer avec l'AE avant toute signature |
| [COORD-RISK] | Opt 2 : coordinator 16 vCPU / 64 GB en dessous du recommandé pour 130 sessions BI. Monitorer JMX coordinator en priorité |
| [NODE-SPEC] | Opt 1 : 128 GB standard recommandé. Opt 2 : 64 GB = plancher valide pour ce workload BI |

---

## Peer Review (inline)

```
V1 WORKLOAD   ✅  coordinator ≥ 32/128 (Opt 1) ✅ ; Opt 2 coordinator [COORD-RISK] flaggé ✅ ; plancher mémoire normal BI ✅
V2 T-SHIRT    ✅  score 8 → L · Opt 1 = 12 (mid range) · Opt 2 = 10 (bas range) — valide
V3 NETWORK    ⚠️  on-prem → formule N/A — flaggé, dominant = T-shirt ✅ ; vérification réseau client requise
V4 WARP SPD   SKIPPED
V5 DR         ✅  Phase 2 distincte — Warm (Opt 1) / Cold (Opt 2) — impact licence AE à confirmer ✅
V6 FLAGS      ✅  [ASSUMPTIONS] / [JDBC] / [MIXED] / [HA/DR] / [COORD-RISK] / [NODE-SPEC] — tous présents et justifiés

VERDICT: ❌ Blocking: 0  ⚠️ Warnings: 2  ✅ Ready: yes
```
