-- ============================================================
-- RLS SETUP : Row Level Security — 3 personas de démo
-- Demo AI + DataNova Paris — 9 juin 2026
-- Exécuter APRÈS 01-dataset-creation.sql
-- ============================================================

CREATE SCHEMA IF NOT EXISTS iceberg.credit_regional;

-- ================================================================
-- OPTION A : VUES FILTRÉES PAR PERSONA — recommandé pour la démo
-- Plus simple, pas de dépendance à CURRENT_USER ou LDAP.
-- Chaque vue est assignée à un utilisateur AIDA dédié via les ACLs.
-- ================================================================

-- CFO / DG : toutes régions, toutes colonnes
CREATE OR REPLACE VIEW iceberg.credit_regional.vw_credit_cfo AS
SELECT
  client_id, client_name, secteur, region, ville, region_code,
  exposition_eur, risk_score, product_line, trimestre, statut_contrat
FROM iceberg.credit_regional_raw.exposition_credit;

-- Directeur Régional Sud : PACA + Occitanie + Nouvelle-Aquitaine
CREATE OR REPLACE VIEW iceberg.credit_regional.vw_credit_dir_sud AS
SELECT
  client_id, client_name, secteur, region, ville, region_code,
  exposition_eur, risk_score, product_line, trimestre, statut_contrat
FROM iceberg.credit_regional_raw.exposition_credit
WHERE region_code IN ('paca', 'occ', 'naq');

-- Directeur Régional IDF
CREATE OR REPLACE VIEW iceberg.credit_regional.vw_credit_dir_idf AS
SELECT
  client_id, client_name, secteur, region, ville, region_code,
  exposition_eur, risk_score, product_line, trimestre, statut_contrat
FROM iceberg.credit_regional_raw.exposition_credit
WHERE region_code = 'idf';

-- Head of Risk : toutes régions, mais exposition_eur masquée (NULL)
-- Voir les défauts et scores de risque — pas les montants financiers
CREATE OR REPLACE VIEW iceberg.credit_regional.vw_credit_risk AS
SELECT
  client_id,
  client_name,
  secteur,
  region,
  ville,
  region_code,
  CAST(NULL AS BIGINT) AS exposition_eur,   -- intentionnellement masqué
  risk_score,
  product_line,
  trimestre,
  statut_contrat
FROM iceberg.credit_regional_raw.exposition_credit;

-- ================================================================
-- OPTION B : VUE DYNAMIQUE via CURRENT_USER — optionnel
-- Nécessite que l'authentification JWT/LDAP retourne le username exact.
-- Plus élégant pour la démo (un seul data product, résultat dynamique).
-- ================================================================

-- Table de mapping username → régions autorisées
CREATE TABLE IF NOT EXISTS iceberg.credit_regional.user_region_mapping (
  username     VARCHAR,
  region_codes ARRAY(VARCHAR)
);

-- Truncate si re-run
DELETE FROM iceberg.credit_regional.user_region_mapping WHERE true;

INSERT INTO iceberg.credit_regional.user_region_mapping VALUES
  ('demo.cfo',       ARRAY['idf','ara','naq','occ','paca','hdf','gest','pdl','bzh','norm','cvl','bfc']),
  ('demo.dir_sud',   ARRAY['paca','occ','naq']),
  ('demo.dir_idf',   ARRAY['idf']),
  ('demo.head_risk', ARRAY['idf','ara','naq','occ','paca','hdf','gest','pdl','bzh','norm','cvl','bfc']);

-- Vue RLS dynamique — filtre selon l'utilisateur connecté
CREATE OR REPLACE VIEW iceberg.credit_regional.vw_credit_rls AS
SELECT ec.*
FROM iceberg.credit_regional_raw.exposition_credit ec
WHERE ec.region_code IN (
  SELECT element
  FROM iceberg.credit_regional.user_region_mapping m,
  UNNEST(m.region_codes) AS t(element)
  WHERE m.username = CURRENT_USER
);

-- ================================================================
-- VÉRIFICATION — lignes et exposition par persona
-- Résultats attendus :
--   CFO       : 2000 lignes, ~14B EUR
--   Dir Sud   :  280 lignes, PACA+OCC+NAQ uniquement
--   Dir IDF   :  620 lignes, IDF uniquement
--   Head Risk : 2000 lignes, exposition_eur = NULL partout
-- ================================================================
SELECT 'CFO (toutes régions)'       AS persona,
       COUNT(*) AS lignes, SUM(exposition_eur) AS exposition_eur
  FROM iceberg.credit_regional.vw_credit_cfo
UNION ALL
SELECT 'Dir Sud (PACA+OCC+NAQ)', COUNT(*), SUM(exposition_eur)
  FROM iceberg.credit_regional.vw_credit_dir_sud
UNION ALL
SELECT 'Dir IDF', COUNT(*), SUM(exposition_eur)
  FROM iceberg.credit_regional.vw_credit_dir_idf
UNION ALL
SELECT 'Head Risk (exposition masquée)', COUNT(*), SUM(exposition_eur)
  FROM iceberg.credit_regional.vw_credit_risk
ORDER BY 1;
