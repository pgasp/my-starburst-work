# Doctrine — Architecture Starburst

_Résumé dérivé — régénéré le 2026-11-03 depuis `.claude/commands/starburst-sizing.md`, `.claude/commands/starburst-data-product.md` et `.context-portfolio/08-preferences-and-constraints.md`. Ne pas éditer à la main : en cas de désaccord, les sources font foi._

## Sizing — règles absolues

| Règle | Raison |
|---|---|
| Nœud min : 16 vCPU / 64 GB RAM | Hard floor Starburst — aucune exception |
| Workers prod min : 3 | Jamais moins |
| Tous les workers homogènes (même spec) | Contrainte plateforme |
| Warp Speed → tous les workers NVMe, jamais de mix | Homogénéité du stockage |
| Coordinator ≥ 32 vCPU / 128 GB pour POV/prod | Sous-dimensionné = goulot garanti |
| Ne jamais scaler coordinator + workers dans la même itération POC | Impossible d'attribuer l'amélioration sans isolation |
| Jamais de modèle linéaire sur sources JDBC seules | Débit plafonné ~5 MB/s single-thread |
| Toujours montrer le network check ou expliquer le N/A | T-shirt et network peuvent diverger |
| Max 32 workers par coordinator | Limite plateforme — flag immédiat si dépassé |
| QPS limit = 40 par défaut SEP | Toujours sur la checklist pré-POV |
| Toujours clarifier le mode DR avant sizing | Peut doubler le coût — impliquer l'AE |
| Table de sensibilité si ≥ 1 input incertain | Une seule réponse sur hypothèse fragile = fausse précision |
| Jamais de Warp Speed sur workload ETL-dominant | Cache hit rate < 10% — aucun bénéfice |
| Toujours quantifier le trade-off NVMe vs standard | L'AE doit valider l'impact licence Elite |
| RAM worker dérivée du workload, jamais 128 GB en constante | `max(64, ceil((volume_GB × overhead_factor × concurrency) / (workers × heap_fraction)))` |

## Dimensionnement — grille T-shirt

| Score | T-shirt | Workers |
|---|---|---|
| 3 pts | S | 3–5 |
| 4–6 pts | M | 5–9 |
| 7–8 pts | L | 9–15 |
| 9 pts | XL | > 15 |

Axes : Concurrency (≤10 / 11–50 / >50 users), Volume/query (≤2GB / 2–10GB / >10GB), SLA (>15s / 5–15s / <5s).

## Multi-environnement

Prod = N ; UAT = ceil(N×0.30) ; DEV = max(2, ceil(N×0.10)) ; DR selon mode (Active/Active = ×2, Warm = max(2, ceil(N×0.40)), Cold = 1 coordinator).

## Connecteurs — data products

- Toujours vérifier que `catalogName` et `dataDomainName` existent réellement sur le cluster cible — ne jamais inventer (source d'erreur `DATA_DOMAIN_NOT_FOUND`).
- `name:` fields en ASCII pur, max 40 caractères — jamais d'accents ni d'em-dash.
- `description:` en Markdown 4 sections (Overview / Business context / Business use cases / Sample questions for AIDA), langue du client (français par défaut pour un client français, anglais sur demande explicite de Pascal).
- Toujours interroger les vues du data product, jamais les tables sources, dans les sample queries.
- Colonnes énumérées/catégorielles : toujours lister les valeurs possibles explicitement dans la description — signal le plus impactant pour AIDA.

## Détail complet

Voir `.claude/commands/starburst-sizing.md` (formules complètes, phases A–E, agents de vérification) et `.claude/commands/starburst-data-product.md` (schéma YAML complet, règles de formatage).
