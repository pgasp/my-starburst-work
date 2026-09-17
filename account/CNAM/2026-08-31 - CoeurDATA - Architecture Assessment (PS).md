# CoeurDATA — Architecture Assessment (livrable principal PS)

Lundi 31 août 2026 — synthèse Pascal du document PS partagé (Google Doc)

Lien : https://docs.google.com/document/d/1McGFsNNcDezsp-9MIZQ8F8aOcf67VDd0/edit

Complète l'annexe [[2026-08-31 - CoeurDATA - Revue des usages cluster Bigdata (PS).md]] (même mission, même RSA, même période).

## Métadonnées

| Champ | Valeur |
|---|---|
| Client | CNAM |
| Resident Solutions Architect | Ravidhu Dissanayake |
| Dates d'intervention | Mars 2026 – Juillet 2026 |
| Référence SOW | Q-17115 / SOW v2 (20/01/2026), phase "Architecture Assessment" |
| Environnements | prd / rec / dev (OpenShift, GitLab helmfile) |
| Version SEP | 477-e.1 |

## Synthèse (verdict global)

**La capacité de calcul actuelle est suffisante pour la charge.** Les requêtes lisent plus de données que nécessaire à cause de (1) partitionnement non aligné avec les usages, (2) absence de statistiques, (3) requêtes trop larges (scans complets) — trois leviers actionnables **sans ajout d'infrastructure**. Deux risques structurels s'y ajoutent : l'instance PostgreSQL partagée (non répliquée, sans sauvegarde) = point de défaillance unique.

Décomposition des temps de requête : **99% du temps (médiane) est en exécution**, ~5% en analyse/planification → la latence est dominée par le volume scanné, pas par le métastore.

## Architecture actuelle (état des lieux)

- **Déploiement** : GitOps GitLab helmfile → Helm → OpenShift. 3 environnements (PROD/REC/DEV), 1 namespace chacun. Secrets en variables CI/CD GitLab (Vault présent mais non connecté à ce pipeline).
- **Infra** : 2 clusters OpenShift sur VMware vSphere/vSAN (1 PROD, 1 hors-prod REC+DEV). Stockage SSD vSAN (pas NVMe).
- **Cluster SEP PROD** : 1 coordinateur (64 Gio/8 vCPU) + 5 workers statiques (85 Gio/15 vCPU chacun), requests=limits, 5 nœuds dédiés (taint). Mode classique (pas de FTE).
- **Connecteurs** : Hive (métastore Starburst chart, 2 instances/env : fast+standard), Iceberg (glue_v2 via Starburst Portal/Data Catalog), PostgreSQL (2 catalogues), jmx, tpch.
- **Charge principale** : GRC/VGRC_BCMI (~3,5-4 To, chargement hebdo ~20 Go depuis ERASME) + BNTSA (~300 Go, ponctuel). **Un seul utilisateur actif** à ce jour (phase pilote).
- **Socle métadonnées** : 1 instance PostgreSQL partagée par env (1 Gio/1 vCPU, volume 20 Gio) portant 5 rôles logiques (Insights, 2 métastores Hive, référentiel Portal, 2 catalogues SEP). **Aucune sauvegarde.**
- **Sécurité** : OAuth2/OIDC (Keycloak), AD national, BIAC activé, bastion RDP enregistré vidéo. TLS interne et NetworkPolicy désactivés (réseau plat).
- **Observabilité** : SEP Insights actif ; export Prometheus/ServiceMonitor désactivés côté Starburst.

## Points de douleur exprimés par le client

1. Lenteurs sur requêtes GRC (question du redimensionnement)
2. Stabilité du cluster (taux d'échec élevé, concentré sur certains jours)
3. Échéance GRC2/Itérants (alimentation MGCE) qui amplifiera tout écart non corrigé

## Diagnostic détaillé

- **Forme des requêtes** : 50% `SELECT *`, 66% sans filtre, 5,4% seulement filtrent sur `ID_MIAM` (clé de partition actuelle, technique/héritée ERASM, non métier)
- **Statistiques** : aucun `ANALYZE` en 800 jours — ingestion 100% Spark (écriture externe), SEP ne collecte des stats que sur ce qu'il écrit lui-même
- **Small file problem** : VGRC_BCMI = 148 870 fichiers pour ~2,4 To (taille moyenne 16 Mio), 95/114 partitions sous 32 Mio, déséquilibre jusqu'à 230x entre partitions
- **Vues imbriquées** (test atelier, pas prod) : double balayage des mêmes tables (~2 To lus en ~20 min dont une partie en double)
- **Instabilité** : erreurs "perte de tâche worker" concentrées sur 2 journées = signature d'événements cluster (éviction/redémarrage worker), pas un effet du volume. Cause : fenêtres d'arrêt progressif ramenées à 5s (au lieu de 300s/120s par défaut) + absence de PodDisruptionBudget

## Tableau des recommandations (5 thèmes, par priorité)

| Thème | Sujet | État actuel → cible | Priorité |
|---|---|---|---|
| A — Données | Repartitionnement | `ID_MIAM` (non filtré) → colonnes réellement filtrées (`datsol_bso`, `assmac_bds`, `codqlb_bso`, `benidf_bds`), via migration Iceberg | **Haute** |
| A — Données | Statistiques | Aucun ANALYZE en 800j → ANALYZE puis planifié après chaque chargement | **Haute** |
| A — Données | Compaction | ~16 Mio/fichier, déséquilibre → ~128 Mio via réécriture Iceberg + tâches Data Maintenance planifiées | **Haute** |
| B — PostgreSQL | Socle partagé | 1 instance non répliquée/sans backup, 5 rôles → rôles séparés, HA, sauvegardes, dimensionné (repères Starburst : ~8 vCPU/64 Go par rôle métastore) | **Haute** |
| B — PostgreSQL | Convergence métastores | HMS Thrift (PROD/DEV) vs SDC (REC, Iceberg) → migration progressive vers SDC puis décommission HMS | Basse |
| B — Connecteurs | Config connecteurs | Propriétés cache Hive mal posées sur catalogues Iceberg, S3 incohérent, file status cache sans effet | Moyenne |
| C — Supervision | Métriques Starburst | Exporteur JMX/Prometheus désactivé → activer + Centréon + Grafana + alertes (offre PS clé en main ~25-30h) | Moyenne |
| C — Mémoire | Concurrence/coordinateur | `maxConcurrentQueries=3` (défaut) cause des `EXCEEDED_LOCAL_MEMORY_LIMIT` → abaisser à 2 à court terme, coordinateur 8→15 vCPU à moyen terme | Moyenne |
| D — Cluster | Arrêt progressif/PDB | Fenêtres à 5s (héritage non intentionnel), pas de PDB → restaurer 300s/120s + PodDisruptionBudget (prérequis autoscaling) | **Haute** |
| D — Cluster | CTE reuse | Vues imbriquées double-balayées → activer CTE reuse (GA en 480-e, nécessite exchange manager) | Moyenne |
| D — Cluster | Groupes de ressources | Charge mixte indifférenciée → arbre `interactif`/`etl`/`default` | **Haute** |
| D — Hygiène | Dérive environnements | REC sur Glue vs PROD/DEV sur Thrift, clés dupliquées, `environment` codé en dur | Moyenne |
| E — Sécurité | TLS interne/NetworkPolicy | Désactivés (réseau plat), PostgreSQL en mode debug | Basse |
| E — Sécurité | Rôles PostgreSQL | Super-utilisateur unique partagé par 5 rôles → rôles dédiés moindre privilège | Moyenne |
| E — Sécurité | BIAC/matrice d'autorisation | Matrice V1.4 pas maintenue systématiquement ; cas d'usage GRC reprend le scope BNTSA sans adaptation (à confirmer) | Moyenne |
| E — Sécurité | Gestion des secrets | Secrets en variables GitLab CI → intégration HashiCorp Vault native SEP (GA en 477-e) | Moyenne |

## Trajectoires d'architecture (pas des actions immédiates — post Thèmes A-E)

1. **Séparation des charges sur un second cluster en FTE** : cluster interactif (classique) pour l'exploration + cluster dédié traitements longs (MGCE, PyStarburst) en tolérance aux pannes (`retry-policy=TASK`) — pertinent quand la charge de chargement/raffinement grossit (GRC2, GeoLoc, DataVis)
2. **Warp Speed** pour accélérer les explorations répétées (profil DataVis) — **nécessite du NVMe local** (le cluster est actuellement en SSD vSAN, pas NVMe) et **n'est pas inclus dans le niveau de licence actuel de CNAM** (évolution contractuelle nécessaire)

Compléments DataVis évoqués : spooling client (GA en 477-e, décharge le coordinateur pour les gros résultats), Data Products as code (public preview, pas encore actionnable).

## Points de vigilance commerciaux/contractuels à retenir

- **Warp Speed** = feature Enterprise non incluse dans la licence actuelle → upsell potentiel si la trajectoire DataVis se confirme
- Solution de supervision Grafana/Prometheus clé en main PS : ~25-30h de crédits de service, hors offre Starburst standard (support/maintenance à la charge CNAM après transfert)
- BIAC nécessite confirmation du niveau de licence (fichier de licence non fourni au moment de l'assessment)
- Provisionnement PostgreSQL HA/managé = hors périmètre SOW (infra client)
- Migration secrets vers Vault dépend de la feuille de route infrastructure CNAM (le document mentionne un "plan MATIS" à ce sujet — confirmé par Pascal comme **sans rapport** avec le [[2026-08-28 - Cadrage Projet Matis.md|projet Matis]] suivi par ailleurs ; simple homonymie)

## Pertinence pour le compte

- Confirme et détaille la base factuelle déjà résumée dans l'annexe Usage Pattern Review
- Le repartitionnement Iceberg (Thème A) est LE levier prioritaire — remonté aussi dans l'annexe usages
- Portefeuille de cas d'usage à venir sur ce même socle CoeurDATA : **GRC2/Itérants** (~2 To one-shot via MGCE), **GeoLoc** (fraude transport ambulancier, GPS+SIAM, pas encore connecté), **DataVis** (exploration métier directe, avant industrialisation VDD)
- Le document mentionne un "plan MATIS" comme feuille de route infrastructure CNAM (contexte migration Vault) — **homonymie confirmée par Pascal, sans rapport avec le [[2026-08-28 - Cadrage Projet Matis.md|projet Matis]]** suivi par ailleurs
