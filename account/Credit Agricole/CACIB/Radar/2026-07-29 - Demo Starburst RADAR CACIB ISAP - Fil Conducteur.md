	# Demo Starburst RADAR — CACIB ISAP — Fil conducteur
Mardi 29 juillet 2026 — 10h00–11h30

**Audience :** Architectes ISAP (Singapour) — connaissent Trino open-source, pas encore Starburst
**Observateurs :** Christophe Jourdan (CACIB), Gilles Barthe + product owner CAGIP
**Format :** Intro (10 min) → Demo live (60 min) → Discussion POV (20 min)
**Cluster démo :** warpspeed2
- `sqlserver.radar_hot` — HOT data (SQL Server — simule le RDBMS RADAR en prod)
- `iceberg.radar_cold` — COLD data (Iceberg/S3 — données archivées)
- `iceberg.radar_demo.v_expositions` — vue de fédération cross-catalog

---

## PHASE 1 — Intro : de Trino à Starburst (10 min)

**Message central :** vous connaissez déjà 90% de Starburst.

| Trino (open-source) | Starburst Enterprise |
|---|---|
| Moteur SQL distribué | Distribution enterprise de Trino (même moteur) |
| Communauté | Support production + SLA |
| Connecteurs communautaires | Connecteurs certifiés (SQL Server, Oracle, Iceberg, Delta…) |
| Pas de gouvernance | Data Products + Catalog + RBAC/RLS (Ranger) |
| Pas de UI | Galaxy / SEP UI — query editor, data explorer |

**Ce que ça change pour RADAR :**
- Trino que vous connaissez = le moteur. Starburst = le moteur + la couche opérationnelle qui permet de le faire tourner en production chez une banque (audit, sécurité, gouvernance, SLA).
- Starburst est déjà déployé sur l'infra CAGIP (Flexible Lake House) — vous n'avez pas à partir de zéro.

---

## PHASE 2 — Rappel contexte RADAR (5 min)

_Ne pas re-expliquer tout — Siva l'a fait hier. Juste ancrer le problème._

**Le problème :** RADAR aujourd'hui = monolithe SQL Server 44 TB. Croissance 4–5 TB/an. D'ici 2028 → ~30 TB rien que pour RADAR DB. Le split en 4 bases (short-term plan) réduit la taille unitaire mais ne résout pas la croissance structurelle.

**La solution midterm :** tirer parti d'une architecture tiered :
- **Hot** : données récentes (ASOF ≥ 2 ans) → restent sur RDBMS SQL Server pour la performance transactionnelle
- **Cold** : données archivées (ASOF < 2 ans) → migrées vers S3 + Apache Iceberg (coût ÷10, scalabilité illimitée)
- **Starburst** : le point d'accès unique qui fédère les deux — les 3 000 consommateurs RADAR ne voient qu'une seule table

**Le fil rouge de la démo :** montrer que le champ `ASOF` — que vous avez déjà dans chaque table RADAR — suffit à construire cette architecture. Pas de refactoring applicatif, pas de migration de schéma.

---

## PHASE 3 — Demo live (60 min)

> Cluster : warpspeed2 — ouvrir l'UI Starburst avant la réunion.
> Avoir les requêtes prêtes dans un éditeur texte ou dans l'UI.

---

### Act 1 — Exploration : l'architecture réelle sur deux catalogues (10 min)

**Message :** Starburst fédère nativement un SQL Server et du stockage objet Iceberg. Vous requêtez les deux avec le même SQL.

```sql
-- Côté HOT : SQL Server (simule le RDBMS RADAR en production)
SHOW TABLES FROM sqlserver.radar_hot;
```
→ `dim_contreparties`, `expositions_credit`, `ref_business_lines`, `ref_pays`

```sql
-- Côté COLD : Iceberg/S3 (données archivées)
SHOW TABLES FROM iceberg.radar_cold;
```
→ `expositions_credit`

```sql
-- Explorer les données HOT — directement sur SQL Server via Starburst
SELECT * FROM sqlserver.radar_hot.expositions_credit LIMIT 5;
```
→ Montrer les colonnes : `asof_date`, `annee_asof`, `ead`, `rwa`, `pd`, `lgd`, `ecl`, `rating_interne`, `stage_ifrs9`

**Souligner :** `annee_asof` est dérivé de `asof_date` — c'est le champ pivot hot/cold. Il existe déjà dans vos tables RADAR sous le nom ASOF.

---

### Act 2 — La vue unifiée : le cœur du pattern (10 min)

**Message :** une seule vue, deux sources, zéro impact applicatif.

```sql
-- Montrer la définition de la vue
SHOW CREATE VIEW iceberg.radar_demo.v_expositions;
```

Lire la définition à voix haute et commenter :

```sql
-- Ce que fait la vue — deux catalogues, un seul objet SQL :
CREATE OR REPLACE VIEW iceberg.radar_demo.v_expositions AS
  SELECT *, 'hot' AS tier
  FROM sqlserver.radar_hot.expositions_credit      -- ← SQL Server (RDBMS)
  WHERE annee_asof >= year(current_date) - 2
  UNION ALL
  SELECT *, 'cold' AS tier
  FROM iceberg.radar_cold.expositions_credit       -- ← Iceberg / S3
  WHERE annee_asof < year(current_date) - 2
```

**Point fort à souligner :** la vue fédère un SQL Server et un lac de données S3 dans une seule requête SQL standard. C'est exactement ce que fera RADAR en production.

**Point clé :** le WHERE dans la vue est la "règle de routage". Si un consommateur requête `annee_asof = 2025`, Starburst sait qu'il faut aller chercher dans hot. Il ne touche pas au cold. C'est du partition pruning.

```sql
-- Validation : compter par tier
SELECT
    tier,
    count(*)                      AS nb_expositions,
    round(sum(ead) / 1e9, 2)      AS ead_mrd_eur,
    round(avg(pd) * 100, 4)       AS pd_moyen_pct
FROM iceberg.radar_demo.v_expositions
GROUP BY 1
ORDER BY 1;
```
→ hot : ~100k lignes / cold : ~500k lignes

---

### Act 3 — Partition pruning : l'argument de performance (15 min)

**Message :** Starburst ne scanne que ce qu'il faut. Avec ASOF comme partition, une requête sur 2025 ne touche pas les 500k lignes cold.

```sql
-- EXPLAIN : montrer que seul le hot est scanné
EXPLAIN
SELECT bl_id, count(*), sum(ead)
FROM iceberg.radar_demo.v_expositions
WHERE annee_asof = 2025
GROUP BY 1;
```
→ Lire le plan d'exécution — montrer que `radar_cold` n'apparaît pas (ou est éliminé par partition pruning).

**Requête hot — données récentes uniquement :**
```sql
SELECT
    bl_id,
    count(*)                      AS nb_expositions,
    round(sum(ead) / 1e9, 2)      AS ead_mrd_eur,
    round(avg(pd) * 100, 3)       AS pd_moyen_pct,
    round(avg(lgd) * 100, 1)      AS lgd_moyen_pct
FROM iceberg.radar_demo.v_expositions
WHERE annee_asof = 2025
GROUP BY 1
ORDER BY ead_mrd_eur DESC;
```
→ Résultat instantané — Starburst n'a scanné que les partitions 2025 du hot.

**Requête cold — données historiques uniquement :**
```sql
SELECT
    pays_code,
    stage_ifrs9,
    count(*)                      AS nb_expositions,
    round(sum(ecl) / 1e6, 1)      AS ecl_m_eur
FROM iceberg.radar_demo.v_expositions
WHERE annee_asof = 2019
GROUP BY 1, 2
ORDER BY ecl_m_eur DESC
LIMIT 15;
```
→ Résultat — Starburst n'a scanné que les partitions 2019 du cold.

**Message à marteler :** le consommateur écrit exactement la même requête dans les deux cas. Il ne sait pas — et ne doit pas savoir — si les données sont en SQL Server ou en S3. La vue est le contrat d'interface.

---

### Act 4 — Cross-tier : transparence totale pour les consommateurs (15 min)

**Message :** une requête cross-tier fonctionne exactement comme avant. C'est ça le découplage.

```sql
-- Évolution du RWA sur 7 ans — hot + cold dans une seule requête
SELECT
    annee_asof,
    tier,
    count(*)                      AS nb_expositions,
    round(sum(rwa) / 1e9, 2)      AS rwa_mrd_eur,
    round(sum(ead) / 1e9, 2)      AS ead_mrd_eur
FROM iceberg.radar_demo.v_expositions
WHERE annee_asof BETWEEN 2020 AND 2026
GROUP BY 1, 2
ORDER BY 1, 2;
```
→ Starburst fédère automatiquement hot (2024-2026) et cold (2020-2023) en un seul résultat.

**Requête avec JOIN — enrichissement depuis la dimension contrepartie :**
```sql
-- Top 10 contreparties par exposition — données 2026
SELECT
    c.nom_contrepartie,
    c.secteur_nace,
    c.pays_siege,
    e.rating_interne,
    e.stage_ifrs9,
    round(sum(e.ead) / 1e6, 1)    AS ead_m_eur,
    round(sum(e.ecl) / 1e6, 1)    AS ecl_m_eur
FROM iceberg.radar_demo.v_expositions e
JOIN iceberg.radar_hot.dim_contreparties c
  ON e.contrepartie_id = c.contrepartie_id
WHERE e.annee_asof = 2026
GROUP BY 1, 2, 3, 4, 5
ORDER BY ead_m_eur DESC
LIMIT 10;
```

**Requête analytique cross-tier — anomalies IFRS9 :**
```sql
-- Évolution des expositions en Stage 3 (défaut) sur 5 ans
SELECT
    annee_asof,
    count(*)                      AS nb_en_defaut,
    round(sum(ead) / 1e6, 1)      AS ead_defaut_m_eur,
    round(sum(ecl) / sum(ead) * 100, 2) AS taux_ecl_pct
FROM iceberg.radar_demo.v_expositions
WHERE stage_ifrs9 = 3
  AND annee_asof BETWEEN 2019 AND 2026
GROUP BY 1
ORDER BY 1;
```
→ Cette requête traverse 7 ans de données, hot et cold, en SQL standard. L'application ETL ou SAP BI n'a rien à changer.

---

### Act 5 — Migration progressive : Starburst comme accélérateur (10 min)

**Message :** Starburst n'est pas seulement la couche d'accès — c'est aussi l'outil qui rend la migration réversible et testable.

**Scénario POV suggéré :**
1. On prend RADAR_APL DB (13 TB — la plus petite des grandes)
2. On copie les données dans Iceberg via Starburst (`CREATE TABLE iceberg.radar_cold.apl_expositions AS SELECT ...`)
3. On crée une vue qui UNION ALL le SQL Server et l'Iceberg
4. On bascule les consommateurs sur la vue
5. Si OK → on vide le SQL Server. Si KO → on change une ligne dans la vue.

```sql
-- Simuler le basculement : voir ce que représente le cold aujourd'hui
SELECT
    annee_asof,
    count(*)        AS nb_lignes,
    round(sum(ead) / 1e9, 2) AS ead_mrd_eur
FROM iceberg.radar_cold.expositions_credit
GROUP BY 1
ORDER BY 1;
```

**Point de conclusion :** le pattern `ASOF` que vous avez déjà est exactement le découplage qu'il faut. Pas de refactoring de schéma, pas de migration en masse en J. On fait la migration partition par partition, année par année, en gardant la vue comme filet de sécurité.

---

## PHASE 4 — Discussion POV (20 min)

**Objectif :** sortir avec une proposition de périmètre et un premier créneau.

### Questions à poser

1. **Périmètre de départ :** RADAR DB (16 TB) ou RADAR_APL DB (13 TB) ? APL est plus petite mais plus stratégique (modèles risk). RADAR DB est plus grande mais les schémas sont plus simples.

2. **Accès infra CAGIP :** est-ce que Siva peut accéder au cluster Starburst existant sur FLH ? Ou besoin d'un namespace dédié CACIB ?

3. **Données réelles vs données anonymisées :** pour le POV, on travaille sur des données réelles (env. non-prod) ou on génère un dataset représentatif ?

4. **Critères de succès :** qu'est-ce qui valide le POV ? Temps de réponse ? Transparence totale pour les consommateurs PRISM/SAP BI ? Coût storage S3 vs SQL Server ?

5. **Timeline :** objectif go/no-go avant fin Q3 2026 ?

### Proposition de plan POV (à adapter)

| Semaine | Activité |
|---|---|
| S1 | Setup environnement CAGIP — accès cluster, namespace dédié |
| S2 | Connexion SQL Server RADAR via Starburst — premier SELECT cross-source |
| S3 | Migration ASOF < 2022 vers Iceberg (une table pilote) — création vue |
| S4 | Tests consommateurs sur la vue — benchmark temps de réponse |
| S5 | Go/No-Go — décision sur périmètre full RADAR |

---

## Check-list pré-démo

- [ ] Ouvrir warpspeed2 UI avant 10h (éviter le cold start)
- [ ] Lancer la requête de validation ci-dessous
- [ ] Avoir les requêtes Act 1–5 prêtes dans l'éditeur (copier depuis ce fichier)
- [ ] Slides RADAR Midterm Plan ouvertes (partager si demandé pour référence)
- [ ] Contact Siva confirmé : SIVAPRAKASAM.Sivakumar@cacib.com (à vérifier)
- [ ] Invitation avec lien envoyée à Gilles Barthe (CAGIP)

## Requête de validation (lancer avant 10h)
```sql
SELECT tier, count(*), round(sum(ead)/1e9, 2) AS ead_mrd_eur
FROM iceberg.radar_demo.v_expositions GROUP BY 1;
-- Attendu : hot 100k (SQL Server), cold ~500k (Iceberg S3)
```

## Architecture finale — récap
```
sqlserver.radar_hot.dim_contreparties       5 000 lignes
sqlserver.radar_hot.ref_pays                   50 lignes
sqlserver.radar_hot.ref_business_lines         10 lignes
sqlserver.radar_hot.expositions_credit     100 000 lignes  ASOF 2024-07 → 2026-07
iceberg.radar_cold.expositions_credit      ~500 000 lignes  ASOF 2016-07 → 2024-06
iceberg.radar_demo.v_expositions            vue UNION ALL sqlserver + iceberg
```
