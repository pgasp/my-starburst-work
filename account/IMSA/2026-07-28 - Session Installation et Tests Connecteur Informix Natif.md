**Attendees:**
- Pascal Gasp — Starburst, SA
- Nicolas Lesueur — IMSA (partie collective)
- Lionel Naessens — IMSA (partie collective)
- Jérémy Pascal — IMSA, équipe ETL/AIELs (partie collective)
- Clément — IMSA, infrastructure K8s (session installation)

**Action Items:**
- Clément to déployer v1.0.0 du connecteur natif Informix sur SEP ce soir
- Jérémy to tester ses AIELs en se connectant via `sep_informix` (après redéploiement v1.0.0 par Clément)
- Lionel to identifier un dashboard Dig Dash existant avec volume + caractères spéciaux pour test perf comparatif Cloudera vs Starburst
- Pascal to activer `informix.full-outer-join.enabled=true` dans `catalog-values.yaml` — version Informix 11.70 confirmée, feature supportée

*(Pas d'enregistrement Chorus — session de travail technique)*

---------

# Session Installation et Tests Connecteur Informix Natif — POC IMSA

Lundi, 28 Jul 26

## Partie 1 — Point collectif (14h01–14h23)

### Tests types de données Informix (Jérémy + Nicolas + Lionel)

- Jérémy a testé des requêtes SQL complexes (fonctions SQL, formats de données divers) : concluant, aucun type problématique identifié à ce stade
- Besoin d'identifier des données aux valeurs extrêmes (ex. varchar(5000–6500)) — difficile car les chemins Informix passent par des synonymes ; un type varchar très large est sur une base désactivée et ne doit pas être testé
- Jérémy a développé un programme de test automatisé qui fait tourner des requêtes paramétrables et permettra des comparatifs multi-systèmes

### Benchmark performance Cloudera vs Starburst (Lionel)

- Table testée : 14 millions de lignes
- Résultat brut : 2 minutes d'écart, légèrement en faveur de Starburst — en apparence peu significatif
- **Pascal rectifie** : Starburst utilise 3 workers (8 vCPU chacun = 24 vCPU total). Le nombre de nœuds Hive alloués n'est pas connu précisément — Lionel a confirmé qu'un nœud Hive dispose d'au moins 64 vCPU. À compute au moins ×2.7 inférieur (et probablement bien davantage si plusieurs nœuds Hive mobilisés), Starburst fait jeu égal → **argument TCO fort**
- L'ancien connecteur JDBC (generic-jdbc) ne fait pas de pushdown JOIN : les tables sont scannées séparément puis jointes dans Starburst → requêtes de jointures à 1+ minute vs quelques secondes côté Informix natif

### Architecture de la solution (explication Pascal pour Clément)

- **Avant** : driver IBM Informix en generic-jdbc → pas de pushdown → Starburst charge les tables entières et joint en mémoire
- **Approche Jérémy (workaround)** : encapsulation SQL dans une table function (PTF `system.query`) dans le composant AIEL → pushdown forcé manuellement, transparent pour les développeurs mais nécessite un composant intermédiaire
- **Solution connecteur natif** : plugin Starburst dédié dérivant le framework Trino JDBC → join pushdown, predicate pushdown, aggregation pushdown, LIMIT pushdown activés nativement → aucune modification côté AIELs
- Pour Beaver et autres outils SQL directs (pas de composant intermédiaire), le connecteur natif est la seule solution propre

### Prochaines étapes (décidées en collectif)

- Test du connecteur natif en session avec Clément cet après-midi
- Lionel : tests depuis un dashboard Dig Dash existant (données volumineuses + cas particuliers de caractères)
- Nicolas : Lionel côté Dig Dash pas de besoin pour CDP — le reste est porté par les autres intervenants
- Pascal disponible jusqu'au **10 août** pour tests complémentaires avant congés

---

## Partie 2 — Installation connecteur natif (14h24–18h16)

### Processus de déploiement

- Livrable : ZIP `trino-informix-<version>-plugin.zip` (17 MB) via GitHub release `pgasp/trino-informix`
- Déploiement sur K8s SEP IMSA : script `deploy/install-plugin.sh` → découpe le ZIP en chunks → secrets Kubernetes → `additionalVolumes` + `initFile` qui reconstitue et installe dans `/usr/lib/starburst/plugin/informix/`
- Catalogue configuré en parallèle de l'ancien (`informix` generic-jdbc conservé, nouveau catalogue `sep_informix` ajouté)

### Incidents rencontrés

- **Limite taille chunks** : le script généraient trop de chunks → augmenter la taille à 512 KB
- **Dry-run commenté** : la section apply était commentée dans le script → correction à la main
- **SPI version mismatch** : premières versions rejetées par SEP — version `480-e.1.10` nécessaire dans le manifest JAR (patchée par `build/patch-sep-version.sh`)
- **Tiret dans le nom de catalogue** (`sep-informix`) : Trino n'aime pas les tirets dans les noms de catalogue → renommé `sep_informix`
- Multiples itérations en live : v0.1.3 → v0.1.4 → v0.1.5 → v0.1.7 → v0.1.8 → v0.1.9 → v0.1.10

### Jalons de la session

| Heure | Événement |
|---|---|
| 16:18 | ✅ Connecteur déployé, tables visibles dans SEP Insights |
| 16:23 | Premier test requête JOIN : 22 s (join pushdown non actif) |
| 16:55 | Pascal bascule `join-pushdown.strategy=EAGER` (ANALYZE non supporté par Informix → l'optimizer CBO ne décide jamais de pusher) |
| 17:41 | ✅ **3 secondes** avec join pushdown actif |
| 18:15 | ✅ Validation finale : 2 rows/sec, ~5 s avec prédicat — **connecteur opérationnel** |

### État final

- **Infrastructure** : 1 coordinateur + 2 workers, 8 vCPU chacun (12 vCPU allouable par nœud)
- **Pushdown actif** : JOIN (INNER), predicate (CHAR/VARCHAR FULL_PUSHDOWN), LIMIT (`SELECT FIRST n`), aggregations
- **PTF `system.query`** : fonctionnel — testé avec les requêtes encapsulées de Jérémy, compatibilité ascendante assurée
- **LEFT OUTER JOIN** : non activé (`informix.full-outer-join.enabled=false`) — version Informix confirmée 11.70, compatible → à activer prochainement
- **Analyse des logs** envoyés par Clément (QueryInfo JSON + logs SEP) : join pushdown validé, problème metadata overhead 2.2s/requête identifié → corrigé avec `metadata.cache-ttl=10m` (inclus dans v1.0.0)

### Livrables

- **v1.0.0** publiée : https://github.com/pgasp/trino-informix/releases/tag/v1.0.0
- `deploy/catalog-values.yaml` mis à jour avec `metadata.cache-ttl=10m` (élimine 2.2s d'overhead planning par requête)
- Code source disponible, Clément prend en charge le déploiement continu ; partners/intégrateurs peuvent reprendre le plugin
