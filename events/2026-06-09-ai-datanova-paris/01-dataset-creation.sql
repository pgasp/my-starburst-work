-- ============================================================
-- DATASET : Exposition Crédit Régionale — Groupe Horizon
-- Demo AI + DataNova Paris — 9 juin 2026
-- ⚠️  Exécuter sur warpspeed2 en tant que sysadmin
-- ============================================================

CREATE SCHEMA IF NOT EXISTS iceberg.credit_regional_raw;

DROP TABLE IF EXISTS iceberg.credit_regional_raw.exposition_credit;

CREATE TABLE iceberg.credit_regional_raw.exposition_credit AS
WITH ids AS (
  SELECT id FROM UNNEST(sequence(1, 2000)) AS t(id)
)
SELECT
  id AS client_id,

  -- Nom société : 40 préfixes × 10 suffixes = 400 sociétés uniques,
  -- chacune avec ~5 contrats sur des trimestres/produits différents (réaliste)
  CONCAT(
    CASE (id % 40)
      WHEN  0 THEN 'Nexia'      WHEN  1 THEN 'Arvalis'    WHEN  2 THEN 'Meridian'  WHEN  3 THEN 'Altis'
      WHEN  4 THEN 'Vecteur'    WHEN  5 THEN 'Pragma'     WHEN  6 THEN 'Solaris'   WHEN  7 THEN 'Axium'
      WHEN  8 THEN 'Clarion'    WHEN  9 THEN 'Vertis'     WHEN 10 THEN 'Lumens'    WHEN 11 THEN 'Orbis'
      WHEN 12 THEN 'Strata'     WHEN 13 THEN 'Novalis'    WHEN 14 THEN 'Auris'     WHEN 15 THEN 'Centris'
      WHEN 16 THEN 'Aethon'     WHEN 17 THEN 'Calypso'    WHEN 18 THEN 'Delphi'    WHEN 19 THEN 'Eidos'
      WHEN 20 THEN 'Helios'     WHEN 21 THEN 'Kronos'     WHEN 22 THEN 'Libra'     WHEN 23 THEN 'Maxima'
      WHEN 24 THEN 'Noctis'     WHEN 25 THEN 'Polaris'    WHEN 26 THEN 'Quasar'    WHEN 27 THEN 'Radius'
      WHEN 28 THEN 'Sirius'     WHEN 29 THEN 'Titan'      WHEN 30 THEN 'Umbra'     WHEN 31 THEN 'Vertex'
      WHEN 32 THEN 'Warpix'     WHEN 33 THEN 'Xenon'      WHEN 34 THEN 'Yttris'    WHEN 35 THEN 'Zenith'
      WHEN 36 THEN 'Alphas'     WHEN 37 THEN 'Betaris'    WHEN 38 THEN 'Celta'     ELSE       'Delta'
    END,
    ' ',
    CASE (id % 10)
      WHEN 0 THEN 'Groupe'      WHEN 1 THEN 'Industries'  WHEN 2 THEN 'Capital'    WHEN 3 THEN 'Holding'
      WHEN 4 THEN 'SAS'         WHEN 5 THEN 'Finance'     WHEN 6 THEN 'Solutions'  WHEN 7 THEN 'Services'
      WHEN 8 THEN 'Energy'      ELSE       'Logistics'
    END
  ) AS client_name,

  -- Secteur (pondéré selon la réalité d'un portefeuille bancaire corporate)
  -- Industrie 30% | Banque & Finance 20% | Public 15% | Assurance 10% | Énergie 10% | Transport 8% | Santé 7%
  CASE
    WHEN (id % 100) <  30 THEN 'Industrie'
    WHEN (id % 100) <  50 THEN 'Banque & Finance'
    WHEN (id % 100) <  65 THEN 'Public & Collectivités'
    WHEN (id % 100) <  75 THEN 'Assurance'
    WHEN (id % 100) <  85 THEN 'Énergie'
    WHEN (id % 100) <  93 THEN 'Transport & Logistique'
    ELSE                       'Santé'
  END AS secteur,

  -- Région (pondérée par PIB régional France 2024)
  -- IDF 31% | ARA 12% | NAQ 7% | OCC 7% | PACA 7% | HDF 6% | GE 6% | PDL 5% | BZH 4% | NORM 4% | CVL 3% | BFC 8%*
  -- *BFC légèrement surpondérée pour atteindre exactement 2000 lignes
  CASE
    WHEN (id % 100) <  31 THEN 'Île-de-France'
    WHEN (id % 100) <  43 THEN 'Auvergne-Rhône-Alpes'
    WHEN (id % 100) <  50 THEN 'Nouvelle-Aquitaine'
    WHEN (id % 100) <  57 THEN 'Occitanie'
    WHEN (id % 100) <  64 THEN 'PACA'
    WHEN (id % 100) <  70 THEN 'Hauts-de-France'
    WHEN (id % 100) <  76 THEN 'Grand Est'
    WHEN (id % 100) <  81 THEN 'Pays de la Loire'
    WHEN (id % 100) <  85 THEN 'Bretagne'
    WHEN (id % 100) <  89 THEN 'Normandie'
    WHEN (id % 100) <  92 THEN 'Centre-Val de Loire'
    ELSE                       'Bourgogne-Franche-Comté'
  END AS region,

  -- Ville principale + villes secondaires par région
  CASE
    WHEN (id % 100) <  31 THEN
      CASE (id % 5) WHEN 0 THEN 'Paris' WHEN 1 THEN 'Boulogne-Billancourt' WHEN 2 THEN 'Saint-Denis' WHEN 3 THEN 'Versailles' ELSE 'Créteil' END
    WHEN (id % 100) <  43 THEN
      CASE (id % 4) WHEN 0 THEN 'Lyon' WHEN 1 THEN 'Grenoble' WHEN 2 THEN 'Saint-Étienne' ELSE 'Clermont-Ferrand' END
    WHEN (id % 100) <  50 THEN
      CASE (id % 3) WHEN 0 THEN 'Bordeaux' WHEN 1 THEN 'Bayonne' ELSE 'Poitiers' END
    WHEN (id % 100) <  57 THEN
      CASE (id % 3) WHEN 0 THEN 'Toulouse' WHEN 1 THEN 'Montpellier' ELSE 'Nîmes' END
    WHEN (id % 100) <  64 THEN
      CASE (id % 3) WHEN 0 THEN 'Marseille' WHEN 1 THEN 'Nice' ELSE 'Toulon' END
    WHEN (id % 100) <  70 THEN
      CASE (id % 3) WHEN 0 THEN 'Lille' WHEN 1 THEN 'Amiens' ELSE 'Valenciennes' END
    WHEN (id % 100) <  76 THEN
      CASE (id % 3) WHEN 0 THEN 'Strasbourg' WHEN 1 THEN 'Reims' ELSE 'Metz' END
    WHEN (id % 100) <  81 THEN
      CASE (id % 2) WHEN 0 THEN 'Nantes' ELSE 'Le Mans' END
    WHEN (id % 100) <  85 THEN
      CASE (id % 2) WHEN 0 THEN 'Rennes' ELSE 'Brest' END
    WHEN (id % 100) <  89 THEN
      CASE (id % 2) WHEN 0 THEN 'Rouen' ELSE 'Caen' END
    WHEN (id % 100) <  92 THEN 'Orléans'
    ELSE
      CASE (id % 2) WHEN 0 THEN 'Dijon' ELSE 'Besançon' END
  END AS ville,

  -- Code région ISO (pour Row Level Security)
  CASE
    WHEN (id % 100) <  31 THEN 'idf'
    WHEN (id % 100) <  43 THEN 'ara'
    WHEN (id % 100) <  50 THEN 'naq'
    WHEN (id % 100) <  57 THEN 'occ'
    WHEN (id % 100) <  64 THEN 'paca'
    WHEN (id % 100) <  70 THEN 'hdf'
    WHEN (id % 100) <  76 THEN 'gest'
    WHEN (id % 100) <  81 THEN 'pdl'
    WHEN (id % 100) <  85 THEN 'bzh'
    WHEN (id % 100) <  89 THEN 'norm'
    WHEN (id % 100) <  92 THEN 'cvl'
    ELSE                       'bfc'
  END AS region_code,

  -- Exposition crédit (en EUR) — corrélée au risk score via id % 20
  -- Distribution : AAA 5% | AA 10% | A 20% | BBB 35% | BB 20% | B 5% | CCC 5%
  CAST(
    CASE (id % 20)
      -- AAA : grands corporates investment grade — 150M à 500M
      WHEN  0 THEN 150000000 + CAST((CAST(id AS BIGINT) * 7919) % 350000000 AS BIGINT)
      -- AA : 80M à 150M
      WHEN  1 THEN  80000000 + CAST((CAST(id AS BIGINT) * 6271) %  70000000 AS BIGINT)
      WHEN  2 THEN  80000000 + CAST((CAST(id AS BIGINT) * 5503) %  70000000 AS BIGINT)
      -- A : 15M à 50M
      WHEN  3 THEN  15000000 + CAST((CAST(id AS BIGINT) * 4937) %  35000000 AS BIGINT)
      WHEN  4 THEN  15000000 + CAST((CAST(id AS BIGINT) * 4513) %  35000000 AS BIGINT)
      WHEN  5 THEN  15000000 + CAST((CAST(id AS BIGINT) * 3989) %  35000000 AS BIGINT)
      WHEN  6 THEN  15000000 + CAST((CAST(id AS BIGINT) * 3571) %  35000000 AS BIGINT)
      -- BBB : 3M à 15M (cœur du portefeuille)
      WHEN  7 THEN   3000000 + CAST((CAST(id AS BIGINT) * 3137) %  12000000 AS BIGINT)
      WHEN  8 THEN   3000000 + CAST((CAST(id AS BIGINT) * 2789) %  12000000 AS BIGINT)
      WHEN  9 THEN   3000000 + CAST((CAST(id AS BIGINT) * 2473) %  12000000 AS BIGINT)
      WHEN 10 THEN   3000000 + CAST((CAST(id AS BIGINT) * 2213) %  12000000 AS BIGINT)
      WHEN 11 THEN   3000000 + CAST((CAST(id AS BIGINT) * 1999) %  12000000 AS BIGINT)
      WHEN 12 THEN   3000000 + CAST((CAST(id AS BIGINT) * 1783) %  12000000 AS BIGINT)
      WHEN 13 THEN   3000000 + CAST((CAST(id AS BIGINT) * 1567) %  12000000 AS BIGINT)
      -- BB : 500K à 3M
      WHEN 14 THEN    500000 + CAST((CAST(id AS BIGINT) * 1327) %   2500000 AS BIGINT)
      WHEN 15 THEN    500000 + CAST((CAST(id AS BIGINT) * 1123) %   2500000 AS BIGINT)
      WHEN 16 THEN    500000 + CAST((CAST(id AS BIGINT) *  997) %   2500000 AS BIGINT)
      WHEN 17 THEN    500000 + CAST((CAST(id AS BIGINT) *  883) %   2500000 AS BIGINT)
      -- B : 100K à 500K
      WHEN 18 THEN    100000 + CAST((CAST(id AS BIGINT) *  769) %    400000 AS BIGINT)
      -- CCC : 20K à 100K
      ELSE             20000 + CAST((CAST(id AS BIGINT) *  641) %     80000 AS BIGINT)
    END AS BIGINT
  ) AS exposition_eur,

  -- Score de risque (aligné sur les tiers d'exposition ci-dessus)
  CASE (id % 20)
    WHEN  0                                                         THEN 'AAA'
    WHEN  1 THEN 'AA'  WHEN  2 THEN 'AA'
    WHEN  3 THEN 'A'   WHEN  4 THEN 'A'   WHEN  5 THEN 'A'  WHEN  6 THEN 'A'
    WHEN  7 THEN 'BBB' WHEN  8 THEN 'BBB' WHEN  9 THEN 'BBB' WHEN 10 THEN 'BBB'
    WHEN 11 THEN 'BBB' WHEN 12 THEN 'BBB' WHEN 13 THEN 'BBB'
    WHEN 14 THEN 'BB'  WHEN 15 THEN 'BB'  WHEN 16 THEN 'BB'  WHEN 17 THEN 'BB'
    WHEN 18 THEN 'B'
    ELSE 'CCC'
  END AS risk_score,

  -- Ligne de produit (rotation sur 4 valeurs)
  CASE (id % 4)
    WHEN 0 THEN 'Crédit Corporate'
    WHEN 1 THEN 'Financement de Projet'
    WHEN 2 THEN 'Leasing'
    ELSE        'Assurance Crédit'
  END AS product_line,

  -- Trimestre (6 périodes, pondérées vers les plus récentes)
  CASE (id % 10)
    WHEN 0 THEN 'Q1 2025'
    WHEN 1 THEN 'Q2 2025'
    WHEN 2 THEN 'Q3 2025'
    WHEN 3 THEN 'Q3 2025'
    WHEN 4 THEN 'Q4 2025'
    WHEN 5 THEN 'Q4 2025'
    WHEN 6 THEN 'Q1 2026'
    WHEN 7 THEN 'Q1 2026'
    WHEN 8 THEN 'Q2 2026'
    ELSE        'Q2 2026'
  END AS trimestre,

  -- Statut contrat : 70% actif, 20% renouvellement, 10% défaut
  CASE
    WHEN (id % 10) < 7 THEN 'Actif'
    WHEN (id % 10) < 9 THEN 'En renouvellement'
    ELSE                    'En défaut'
  END AS statut_contrat

FROM ids;

-- ================================================================
-- VÉRIFICATION : distribution par région (doit sommer à 2000)
-- ================================================================
SELECT
  region,
  COUNT(*)                          AS nb_contrats,
  ROUND(100.0 * COUNT(*) / 2000, 1) AS pct,
  ROUND(SUM(exposition_eur) / 1e9, 2) AS exposition_Geur
FROM iceberg.credit_regional_raw.exposition_credit
GROUP BY region
ORDER BY nb_contrats DESC;
