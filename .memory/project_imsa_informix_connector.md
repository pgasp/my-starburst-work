---
name: project-imsa-informix-connector
description: "Connecteur Trino natif pour Informix — repo trino-informix, déployé et fonctionnel sur SEP IMSA 480-e.1.10"
metadata:
  node_type: memory
  type: project
  originSessionId: d0634dfa-0158-4c81-88f7-40a9ddb00a43
---

**Statut 2026-07-30** : v1.4.0 buildée et release GitHub publiée — à déployer sur SEP IMSA.

**Dernière release** : **v1.4.0** — https://github.com/pgasp/trino-informix/releases/tag/v1.4.0

**Why:** Generic JDBC ne supporte pas join/aggregation pushdown. Wrapper v1.8.0 remplacé par connecteur natif avec pushdown complet.

**Repo local** : `~/git/trino-informix`
**GitHub** : `pgasp/trino-informix`

**How to apply:** Toute question connecteur Informix → pointer vers ce repo. Wrapper remplacé en production.

---

## Historique des versions

- **v1.4.0** (2026-07-30) : DATE FULL_PUSHDOWN (même pattern que TIMESTAMP) ; INTERVAL → DISABLE_PUSHDOWN (string comparison sémantiquement incorrecte)
- **v1.3.0** (2026-07-30) : TIMESTAMP FULL_PUSHDOWN — range predicates `deve >= '...' AND deve < '...'` pushés à Informix (gain ~30× lignes rapatriées sur s_stats_int)
- **v1.2.0** (2026-07-30) : C3 CLOB/TEXT guard (DISABLE_PUSHDOWN), C5 DECIMAL cap 32, P1 fetch size 1000, P2 table statistics via systables.nrows, R1 abortReadConnection
- **v1.1.0** (2026-07-29) : HikariCP connection pool (min 2, max 10) — élimine overhead TCP handshake par requête
- **v1.0.0** (2026-07-28) : Premier déploiement SEP IMSA opérationnel. metadata.cache-ttl=10m inclus.
- **v0.1.x** : itérations de débogage lors de la session d'installation avec Clément

## SQL compatibility (vérifié Informix 14.10 Docker, 2026-07-30)

| Feature | Résultat | Action |
|---|---|---|
| IS NOT DISTINCT FROM natif | ❌ error 201 | Emulation OR/IS NULL déjà en place |
| IN(1500 items) | ✅ | Pas de cap |
| TEXT = / LIKE | ❌ errors 615/219 | DISABLE_PUSHDOWN (v1.2.0) |
| DECIMAL(32) | ✅ max | — |
| DECIMAL(33+) | ❌ error 366 | Cap à 32 (v1.2.0) |
| NULLS FIRST/LAST | ✅ 14.10 ⚠️ absent en 11.70 | TopN deferred v1.3.0+ |
| Window functions | ✅ | Supporté 11.50+ |
| SKIP n FIRST n | ✅ | Offset pushdown dispo |
| STDEV/VARIANCE | ✅ | Déjà mappé |
| MEDIAN | ❌ segfault driver | Ne pas implémenter |
| systables.nrows | ✅ après UPDATE STATISTICS HIGH | getTableStatistics() v1.2.0 |
| syscolumns.colcard | ❌ n'existe pas | sysdistrib complexe → v1.3.0+ |

## Roadmap v1.4.0 (prochaine session)

- P3 : TopN pushdown (SKIP + FIRST uniquement, sans NULLS) — safe pour 11.70
- E5/E6 : Window function pushdown (ROW_NUMBER, SUM OVER)
- P2+ : Column-level statistics via sysdistrib
- OFFSET pushdown : SKIP n FIRST n

---

## Stack technique

- **SEP IMSA** : 480-e.1.10
- **Compilation** : open-source Trino 480 (Maven cache local) + patch `trino-spi-compile-time-version.txt` → `480-e.1.10`
- **Build SEP** : `JAVA_HOME=$(/usr/libexec/java_home -v 24) mvn package -DskipTests`
- **Java build** : JDK 24
- **Delivery** : `trino-informix-X.Y.Z-plugin.zip` → GitHub release `pgasp/trino-informix`

## Fix SPI version mismatch (leçon apprise)

`Versions.checkStrictSpiVersionMatch` lit `SpiVersionHolder` qui charge **`io/trino/plugin/base/trino-spi-compile-time-version.txt`** embarqué dans `trino-plugin-toolkit.jar`. Fix : `build/patch-sep-version.sh` remplace `480`→`480-e.1.10` via `jar uf`.

## Déploiement SEP (via initFile Kubernetes)

ZIP découpé en chunks 512 KB → secrets K8s → `additionalVolumes` → `initFile` reassemble → `/usr/lib/starburst/plugin/informix/`

## Wrapper précédent

v1.8.0 — gestion synonymes cross-DB (SELECT * WHERE 1=0). JAR : https://github.com/pgasp/informix-jdbc-wrapper-starburst/releases/tag/v1.8.0
