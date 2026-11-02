# Atelier sur site BCEF — 2 juin 2026

**Type :** Architecture Assessment — Atelier on-site  
**SA :** Ravidhu Dissanayake  
**CR envoyé :** 2026-06-04 par Ravidhu

## Participants

| Nom | Org | Rôle |
|---|---|---|
| Ravidhu Dissanayake | Starburst | SA (lead assessment) |
| Christophe Grosmaire | BCEF | |
| Rachid Souah | BCEF | |
| Salem Moheissen | BCEF | |
| Amy Traore | BCEF | |
| Pierre Bajac | BCEF IT – 2DAI2 | Responsable Squad Socles Data (cc) |
| Pascal Gasp | Starburst | SA (cc) |
| Thierry Salmon-Legagneur | Starburst | AE (cc) |
| Lucie Canuet | Starburst | (cc) |

## Action Items

- [ ] **BCEF** — Activer logs plus détaillés sur QUAL pour capturer un "trou de run"
- [ ] **BCEF** — Exporter requêtes problématiques + plans / DESCRIBE à Ravidhu
- [ ] **BCEF** — Confirmer topologie Postgres : HMS distinct du back-end Starburst ?
- [ ] **BCEF** — Fournir métriques COS / S3 (demande en cours avec ITG)
- [ ] **BCEF** — Confirmer contrôle d'accès effectivement actif en QUAL / PROD : BIAC ou Ranger ?
- [ ] **BCEF** — Confirmer OS DataStage (Linux ou Windows) → détermine driver ODBC V2 vs V3
- [ ] **Ravidhu** — Approfondir fonctionnement partage de données multi-cluster
- [ ] **Ravidhu** — Présenter Warp Speed en détail (fonctionnement + pilotage)
- [ ] **Ravidhu / Pascal** — Planifier workshop dédié Workload Manager (hors assessment)
- [ ] **Ravidhu / Pascal** — Planifier atelier lecture plans d'exécution (hors assessment)
- [ ] **Ravidhu / Pascal** — Planifier session sécurité dédiée (habilitation LDAP/Entra ID, obfuscation)
- [ ] **Ravidhu** — Proposer créneau pour point cas d'usage et projection de charge

**Créneaux proposés par Ravidhu :**
- Lundi 8/06 : 10h–11h / 14h–15h / 15h30–16h30
- Vendredi 12/06 : 15h30–16h30
- Lundi 15/06 : 10h–11h / 14h–15h / 15h30–16h30
- Mardi 16/06 : 11h–12h / 14h–15h / 15h30–16h30

## Résumé

Atelier sur site chez BCEF dans le cadre du deal PS Architecture Assessment & Performance Optimization ($25,500). Sujets couverts : dimensionnement, ingestion, fédération, gestion de charge, accélération, spilling, accès données, réseau, et le point central des ralentissements observés.

## 1. Synthèse des sujets couverts

Dimensionnement plateforme, patterns d'ingestion et fédération, gestion de charge, accélération (Warp Speed), spilling, accès données (BIAC/LDAP), exposition réseau (Azure), et localisation des ralentissements.

## 2. Dimensionnement de la plateforme (QUAL)

- **Cluster :** 1 coordinateur + 5 workers — ~26–28 vCPU / 290 Gio RAM par nœud (JVM heap 223 Go, query.max-memory 130 Go, 52 Go par nœud) → cluster bien dimensionné, pas de saturation visible
- **HMS Iceberg :** 2 Gio / 1 vCPU (ne stocke qu'un pointeur → dimensionnement cohérent)
- **HMS S3 :** 4 Gio / 2 vCPU
- **Postgres HMS :** cluster managé PostgreSQL 14 HA (réplication synchrone 2 standbys, pgBackRest, TLS) — effective_cache_size ≈ 10 Go. Allocation exacte à confirmer côté infra.
- **Postgres back-end Starburst :** 4 vCPU / 16 Go — porte deux bases : Insights/métriques/queries-overview + resource groups. Paliers Starburst : non-prod 8 Go / 4 vCPU (minimum), prod 64 Go / 8 vCPU. QUAL à 16 Go / 4 vCPU se situe au-dessus du palier non-prod. Topologie distincte du cluster HMS à confirmer.

## 3. Ingestion et données

- Données en J-1, flux continu d'inserts par partition
- Pattern 100% Starburst : CSV bucket → table de travail (Parquet) → INSERT…SELECT → table Iceberg (1 partition = 1 fichier du jour)

## 4. Fédération et usages

- **Oracle :** usages transactionnels / applicatifs, nouveaux périmètres à intégrer. Besoin catalogues dynamiques.
- **Teradata :** usages BI et historiques, préparation Dataiku + consommation Tableau
- **Datahub-first :** nouveaux cas d'usage passent par Starburst en priorité
- Cas transactionnel en lecture : enrichissement multi-produits, exigence < 4 s

## 5. Gestion de charge (Workload Manager)

- Besoin inspiré du Workload Manager Teradata : resource groups batch vs nominatif, priorisation dynamique, "penalty box"
- Mécanisme branché techniquement en QUAL mais couloirs/priorités non configurés → workshop dédié à planifier hors assessment

## 6. Ralentissements observés

### 6.1 "Trous de run" — priorité, encore à cadrer

- Creux ponctuels dus à : file d'attente / contention aux pics (jusqu'à 124 requêtes simultanées le matin) + goulot probable COS/S3
- Échecs ciblés : ingestion sur répertoire COS vide + rares requêtes lourdes atteignant query.max-memory (130 Go) sans spilling
- ⚠️ Pas une pénurie mémoire/workers — le cluster reste largement dimensionné

**Plan d'action :**
1. Activer logs détaillés QUAL pour capturer un "trou"
2. Exporter requêtes problématiques + plans/DESCRIBE à Ravidhu
3. Planifier atelier lecture plans d'exécution (hors assessment)

### 6.2 DESCRIBE très longs (jusqu'à ~45 s)

- Anormal sur tables Iceberg (le metastore ne renvoie qu'un pointeur)
- Oriente vers lecture métadonnées sur COS, possiblement aggravée par accumulation de fichiers faute de maintenance
- Rejoint vraisemblablement le goulot COS (§9)

## 7. Accélération — Vue matérialisée & Warp Speed

| | Vue matérialisée | Warp Speed |
|---|---|---|
| **Principe** | Snapshot calculé une fois | Cache/index adaptatifs sur NVMe workers |
| **Avantage** | Lectures ultra-rapides, stable | Accélère un ensemble mouvant de requêtes, transparent |
| **Contrainte** | Figée à la dernière actualisation, requête unique | Warm-up progressif, rebuild après restart, SEP Enterprise requis, incompatible FTE |
| **Idéal pour** | Dashboard récurrent et stable | Workloads variés, BI self-service |

## 8. Spilling

- Non activé — le disque est à capacité contrainte (risque de saturation si activé en continu)
- Activable par session (désactivé par défaut), ciblable par resource group / tags

## 9. COS / S3

- Goulot probable identifié — contention partagée avec Spark et d'autres charges accédant directement à S3
- Point d'entrée mutualisé → impossible d'isoler les métriques BCEF aujourd'hui
- Demande métriques COS en cours avec ITG — à défaut : logs coordinateur/broker (couverture partielle)

## 10. Tables Iceberg — Statistiques & Maintenance

- **Constat :** ANALYZE et maintenance Iceberg (compaction, snapshots) non en place
- **Solution native Starburst :** Data Maintenance — planification par fréquence ou cron : compaction, profil & stats, expiration snapshots, fichiers orphelins
- **Question organisation :** qui est responsable de la maintenance ? Socle central vs équipes propriétaires des données

## 11. Accès aux données

- Configuration QUAL fait apparaître BIAC actif **et** éléments Ranger → à confirmer : lequel est effectivement actif (QUAL / PROD) ?
- Auth observée : OAuth2 + mot de passe + LDAP
- Modèle habilitation (LDAP/Entra ID, données privées/non privées) + obfuscation → session sécurité dédiée hors assessment

## 12. Multi-cluster & Exposition réseau

- **Multi-cluster :** ambition d'isoler les traitements par cluster → Ravidhu creuse le partage de données inter-cluster
- **Réseau :** scénario en évaluation — application Azure (client JDBC) communicant avec Starburst via DMZ. Approches évoquées : proxy applicatif, ingress. Reste à étudier.

## 13. Points ponctuels

- **Driver ODBC DataStage :** V3 (spooling) disponible Windows uniquement. DataStage probablement Linux → V2. OS à confirmer côté BCEF.

## 14. Points en attente côté BCEF

1. Topologie Postgres : HMS et back-end Starburst sur clusters distincts ? (enjeu : périmètre d'impact incident Postgres)
2. Métriques COS / S3
3. Requêtes des "trous de run" + plans/DESCRIBE associés
