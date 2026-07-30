# Santexpo 2026 — Démo Data Product + AIDA

**Date :** 2026-05-20  
**Cluster :** warpspeed2 (sep-demo-aws-warpspeed2)  
**YAML :** `dataproduct/Santexpo/Demo/pmsi-activite-hospitaliere-dp.yaml`

---

## À faire AVANT l'événement

### 1. Vérifier le cluster warpspeed2

```sql
-- Vérifier que le domaine "Healthcare" existe
SHOW DOMAINS;

-- Vérifier que les tables sources existent
SHOW SCHEMAS FROM iceberg;
SHOW TABLES FROM iceberg.pmsi_raw;
```

> Si `iceberg.pmsi_raw` n'existe pas → adapter `definitionQuery` dans le YAML avec le bon catalog.schema source sur warpspeed2.

### 2. Adapter le YAML (3 valeurs cluster-spécifiques)

| Champ | Valeur actuelle (placeholder) | À remplacer par |
|---|---|---|
| `dataDomainName` | `Healthcare` | Nom exact du domaine sur warpspeed2 |
| `iceberg.pmsi_raw` | Source fictive | Catalog.schema réel des tables PMSI |
| `dim@hopital.fr` | Email générique | Ton email ou email demo |

### 3. Déployer le data product

```bash
curl --location \
  -X POST 'https://<warpspeed2-url>/api/v1/dataProduct/products/import?onDuplicate=overwrite' \
  -u '<username>:<password>' \
  -H 'Accept: application/json' \
  -H 'Content-Type: application/yaml' \
  -H 'X-Trino-Role: system=ROLE{sysadmin}' \
  --data-binary @pmsi-activite-hospitaliere-dp.yaml
```

---

## Script de démo — 5 minutes chrono

### Accroche (30 sec)

> "Votre problème n'est pas le manque de données — vous en avez trop, dans trop d'endroits. Le DPI, le PMSI, le labo, les archives. Avec Starburst, on crée un Data Product directement sur ces données, sans rien déplacer."

### Étape 1 — Montrer le Data Product (1 min)

- Ouvrir Starburst UI → **Data Products**
- Pointer : nom, résumé, owner, tags (`pmsi`, `t2a`, `ghm`)
- Lire la description → insister sur la section "Business use cases"
- Montrer les 3 vues : `sejour_pmsi_detail`, `activite_ghm_pole`, `valorisation_t2a`

### Étape 2 — AIDA (2 min)

Cliquer **"Ask AIDA"** et poser les questions dans l'ordre :

| Question | Ce que ça démontre |
|---|---|
| *"Quels sont les GHM avec le plus fort volume de séjours ?"* | SQL auto-généré sur la vue `valorisation_t2a` |
| *"Quel est le taux de réadmission à 30 jours par pôle ?"* | Calcul de KPI qualité sans écrire du SQL |
| *"Quelles sont les 10 pathologies les plus coûteuses en T2A ?"* | Jointure transparente GHM + valorisation |

**Insister sur :** le SQL généré par AIDA est visible → transparence, auditabilité, conformité HDS.

### Étape 3 — Sample Queries (1 min)

- Onglet "Sample Queries" → lancer **"Valorisation T2A par pôle"**
- Montrer les résultats en table → "ça, un directeur médical peut le faire lui-même"

### Clôture (30 sec)

> "Ce que vous venez de voir, c'est un Data Product déployé sur vos données existantes en moins d'une heure. Aucun ETL, aucun déplacement de données, AIDA répond en langage naturel. Pour un CHU ou un groupe comme Unicancer, ça change la relation entre la DSI et les équipes médicales."

---

## Questions fréquentes Santexpo

| Question | Réponse |
|---|---|
| "C'est compatible HDS ?" | Starburst peut tourner en environnement on-prem ou cloud HDS certifié — la donnée ne sort jamais. SEP = full self-managed. |
| "Et le RGPD / pseudonymisation ?" | La colonne `ipp` dans la vue est déjà pseudonymisée à la source. Starburst ajoute des politiques RBAC/ABAC — un infirmier ne verra pas les mêmes colonnes qu'un DIM. |
| "C'est quoi AIDA ?" | AI Data Assistant intégré à Starburst — LLM branché sur le schéma de vos données. Aucune donnée patient n'est envoyée à un LLM externe si déployé on-prem. |
| "Vous supportez FHIR / HL7 ?" | Via les connecteurs REST et JDBC — on peut interroger un serveur FHIR comme une table SQL. |
| "Databricks c'est mieux non ?" | Databricks suppose un lac centralisé. Vous avez du PMSI en SSII, du DPI chez l'éditeur, du labo ailleurs. Starburst fédère sans tout rapatrier. |

---

## Comptes à cibler à Santexpo

| Compte | Contexte | Angle |
|---|---|---|
| CHU Toulouse | Compte actif | Étendre au-delà de la DSI → DIM, pôles |
| INCA | Compte actif (onboarding) | Données cancer registry + PMSI |
| Unicancer | Compte actif | Fédération multi-établissements |
| CNAM / CNSA | Comptes cold | Parcours patient cross-sources |
| Nouveaux CHU/CH | Prospects | Pilotage activité PMSI + T2A |
