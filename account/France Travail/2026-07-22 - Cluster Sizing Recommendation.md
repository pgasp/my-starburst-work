# Starburst Cluster Sizing — France Travail
_Pascal Gasp · Starburst Data · 2026-07-22_
_Méthodologie : GTM Playbook v1.0 — T-shirt grid + linear model_

---

## Résumé exécutif

Pour 60 utilisateurs ETL (nuit) et ~50 utilisateurs BI (journée) avec un SLA cible de 5–30 secondes, Starburst requiert **15 workers (480 vCPUs) en production** sur des nœuds 32 vCPU / 128 Go.

Le bottleneck critique est la concurrence ETL nuit — 60 jobs simultanés pilotent le dimensionnement global et imposent le haut de plage T-shirt L.

**Note architecture** : ETL et BI ont des fenêtres temporelles distinctes (nuit / journée). Une architecture 2 clusters séparés réduirait le coût total (~11 ETL + ~10 BI vs 15 combinés) et permettrait d'activer Warp Speed sur le cluster BI uniquement. À évaluer en phase POC.

---

## Inputs du questionnaire

| Paramètre | Valeur | Statut |
|---|---|---|
| Concurrence ETL (nuit) | 60 concurrent | Confirmé |
| Concurrence BI (journée) | ~50 (dérivé : 200 req/min × 15s / 60) | Assumption |
| Volume / requête | 2–10 Go → médiane 5 Go | Assumption (plage) |
| SLA | 5–30s interactif + batch nuit | Confirmé |
| Profil workload | Mixed (ETL + BI Analytics) | Confirmé |
| Déploiement | On-premises (infrastructure France Travail) | Confirmé |
| Sources | Object storage (S3/HDFS/MinIO) + JDBC (Oracle, PostgreSQL) | Confirmé |
| Environnements | Production + Recette (UAT) | Confirmé |
| Disponibilité | Quelques heures acceptable | Confirmé |
| PRA DNUM | À confirmer avec DSI | En attente |
| Croissance | 50 To/an absolu → 20% défaut (base inconnue) | Assumption |

**Contraintes spécifiques France Travail :**
- Sécurité : OIDC / SSO / JWT
- Fédération Kerberos avec Cloudera (phase transition)
- OPA pour les habilitations et RGPD
- Intégration OpenMetadata
- Stockage objet sur baies Pure Storage FlashBlade STS (S3 compatible)

---

## T-shirt scoring

### Sensitivity table (volume non confirmé)

| Scénario | Concurrence | Volume | SLA | Score | T-shirt | Workers bruts | +20% |
|---|---|---|---|---|---|---|---|
| Optimiste | 50 (BI) | 2 Go | 30s | 2+1+1 = 4 | **M** | 6 | **8** |
| **Médian** ✅ | **60 (ETL)** | **5 Go** | **15s** | **3+2+2 = 7** | **L** | **12** | **15** |
| Conservateur | 60 (ETL) | 10 Go | 5s | 3+2+3 = 8 | **L** | 15 | **18** |

### Détail scénario médian (retenu)

```
Concurrence  : 60 → > 50        → L  (3 pts)
Volume       :  5 Go → 2–10 Go  → M  (2 pts)
SLA          : 15s  → 5–15s     → M  (2 pts)
             ──────────────────────────
Total        :  7 pts  →  T-Shirt L  →  plage 9–15 workers

Calibration  : Concurrence HIGH + Volume MID + SLA MID → haut de plage
Modifier Mixed (ETL + BI) : top of range → 15 workers bruts
Croissance +20% : ceil(15 × 1.20) = 15 workers  (growth absorbé dans top of range)
```

---

## Network check

```
Chemin BI (dominant en journée) :
  total_concurrent_GB  = 5 Go × 50 = 250 Go
  throughput_Gbps      = 250 / 15 × 8 = 133 Gbps
  network_workers      = ceil(133 / 12.5) = 11 workers

T-shirt (15) > réseau (11)  →  T-shirt dominant  →  15 workers retenus

⚠️  On-prem : référence 12.5 Gbps/worker = standard cloud
    FlashBlade STS peut délivrer 500+ GB/s en agrégat → facteur favorable
    Vérifier configuration S3 endpoint avant load test (path-style vs virtual-hosted)
```

---

## Mémoire query

```
heap_total_GB            = 15 × 128 Go × 0.70  =  1 344 Go
fair_share_GB            = 1 344 / 60           =  22.4 Go
processing_overhead_GB   = 5 Go × 0.20          =   1.0 Go  (facteur Mixed)

query.max-memory         = max(4, min(22.4, 1.0)) = 4 Go  ← plancher appliqué
query.max-memory-per-node = (128 × 0.70) / 60    = 1.5 Go
```

> Le plancher 4 Go est appliqué car l'overhead de traitement (1 Go) est inférieur au minimum Starburst. Pour des workloads ETL avec des joins complexes sur des volumes plus importants, envisager d'ajuster `query.max-memory` à 8–16 Go lors du POC.

---

## Recommandation production

### Configuration nœuds

| Rôle | Nœuds | vCPU | RAM | Notes |
|---|---|---|---|---|
| Coordinator | 1 | 32 | 128 Go | ≥ 32/128 obligatoire |
| Workers | 15 | 32 | 128 Go | Homogènes — spécification identique |
| **Total Prod** | **16** | **512** | **2 048 Go** | |

**RAM 128 Go : override appliqué** — RAM dérivée formulaire = 64 Go, élevée à 128 Go car workload ETL présent (risque spill-to-disk sur joins / sorts lourds). `[NODE-SPEC]`

### Paramètres SEP

```yaml
# coordinator
query.max-memory: 4GB
query.max-memory-per-node: 1.5GB

# autoscaling
# Cluster BI (si séparation — recommandé)
task.min-workers: 4
task.max-workers: 10

# Cluster ETL — autoscaling désactivé, batch scheduling préféré
```

---

## Multi-environnements

| Environnement | Workers | Coordinator | vCPUs |
|---|---|---|---|
| **Production** | 15 | 1 | 512 |
| **DR Cold (steady-state)** | 0 | 1 | 32 |
| DR Cold (failover max) | 15 | 1 | 512 |
| **UAT / Recette** | 5 | 1 | 192 |
| DEV | — | — | Non demandé |
| **TOTAL licensed (steady-state)** | | | **736 vCPUs** |
| TOTAL envelope (failover) | | | 1 216 vCPUs |

---

## Disaster Recovery

| Mode | Steady-state DR | Failover | RTO | Impact licensing |
|---|---|---|---|---|
| Active/Active | = 15 workers | Immédiat | ~0 | ×2 — doublement vCPUs |
| **Active/Passive Warm** | 6 workers (×0.40) | ≤ 30 min | Modéré | +192 vCPUs |
| **Active/Passive Cold** ← retenu | 1 coordinator | ≤ quelques h | Élevé | +32 vCPUs seulement |

**Mode retenu : Active/Passive Cold** (d'après "quelques heures" acceptable).

> ⚠️ **PRA DNUM à confirmer avec la DSI.** France Travail étant un opérateur de service public, une obligation réglementaire de PRA pourrait imposer Active/Passive Warm (+192 vCPUs steady-state). Impliquer l'AE avant signature.

---

## Option 2 clusters séparés (recommandée)

ETL et BI ont des fenêtres temporelles distinctes. Une séparation améliore l'isolation, réduit les interférences, et permet Warp Speed sur le seul cluster BI.

| Cluster | Workload | Workers | Autoscaling | Warp Speed |
|---|---|---|---|---|
| **ETL (nuit)** | Batch, full scans | 11 | ❌ Batch scheduling | ❌ Non applicable |
| **BI (journée)** | Dashboards + ad-hoc | 10 | ✅ min=3 / max=10 | ✅ Éligible |

**Total 2 clusters : 21 workers** vs 15 combinés (+6 vCPUs) — surcoût compensé par isolation QoS.

### Warp Speed BI (si Option 2 retenue)

```
Hot data estimé      : 3–6 derniers mois (à confirmer)
Cache hit rate       : ~85%  (dashboards partagés, données récentes prédominantes)
Volume effectif      : 5 Go × (1 - 0.85) = 0.75 Go après cache
Workers cache min    : à affiner selon volume hot data réel

Gain estimé          : réduction cluster BI de 10 → 6-7 workers NVMe
Node type            : NVMe-backed (ex. Azure L32s_v3, ou on-prem NVMe spec)
⚠️  Elite tier — impliquer AE pour chiffrage (trade-off licence + nœuds NVMe)
```

---

## Workloads futurs

| Workload | Statut | Impact sizing |
|---|---|---|
| **Netezza** | Remplacement en cours | +10–20% concurrence ETL conservative |
| **SAS connector** | Futur (intérêt confirmé) | Négligeable — queries légères sur fichiers SAS |

> À intégrer dans une révision sizing avant go-live si Netezza est dans le périmètre POC.

---

## Comparaison Cloudera (sanity check)

| Plateforme | Workers | vCPU / worker | Total vCPUs |
|---|---|---|---|
| Cloudera actuel | 18–20 | 64 | 1 152–1 280 |
| **Starburst recommandé (prod)** | **15** | **32** | **480** |
| Réduction | | | **~2.5×** |

> Cohérent avec les gains Starburst vs Impala observés en production (2–4×). Guillaume anticipait "significativement moins" — validé.

---

## Configuration POC de départ

```
Start   →  1 coordinator + 8 workers — 32 vCPU / 128 Go  (homogènes)
Iterate →  scaler workers OU coordinator — jamais les deux simultanément
Target  →  15 workers prod

Valider en priorité :
  1. Requêtes Hive/Impala portées sur Trino (compatibilité SQL, syntaxe)
  2. Sources JDBC Oracle/PostgreSQL (pushdown, performance single-thread)
  3. Fédération Kerberos Cloudera (avant coupure)
  4. FlashBlade S3 endpoint (path-style vs virtual-hosted, STS config)
  5. OPA integration (policy engine for row/column-level security)
```

---

## Checklist pré-POV

- [ ] `ANALYZE` sur toutes les tables de test — stats manquantes = pires plans de requête
- [ ] QPS limit relevé au-dessus de 40 — défaut SEP bloquant (requêtes en attente)
- [ ] Taille cible des fichiers : 64–512 Mo — petits fichiers dégradent indépendamment du cluster
- [ ] 5–10 requêtes représentatives sélectionnées — ETL nuit + dashboards BI journée (P50/P95/P99)
- [ ] Tous les nœuds workers homogènes : 32 vCPU / 128 Go
- [ ] FlashBlade STS : endpoint S3 validé + type d'adressage (path-style recommandé on-prem)
- [ ] Kerberos federation Cloudera testé avant migration

---

## Flags

| Flag | Détail |
|---|---|
| `[ASSUMPTIONS]` | Concurrence BI dérivée de 200 req/min × 15s ; volume = médiane 5 Go ; croissance = 20% (50 To/an absolu, base totale inconnue) |
| `[MIXED]` | ETL nuit + BI journée — recommander 2 clusters séparés (ETL > 4h) |
| `[JDBC]` | Oracle + PostgreSQL — pushdowns critiques ; tester séparément des scans lake |
| `[NODE-SPEC]` | RAM 128 Go (override depuis 64 Go dérivé — ETL présent, risque spill-to-disk) |
| `[HA/DR]` | PRA DNUM à confirmer avec DSI — Cold retenu par défaut ; si obligation légale → Warm (+192 vCPUs licensed) |

---

_Document généré par Pascal Gasp · pascal.gasp@starburstdata.com_
_À transmettre à Guillaume Brisard (guillaume.brisard@francetravail.fr) et Agathe Ravilly_
