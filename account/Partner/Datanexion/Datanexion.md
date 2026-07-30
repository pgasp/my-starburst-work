# Datanexion

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Statut** | 🤝 Partenaire |
| **Type** | Partenaire — SI / intégrateur (à confirmer dans SFDC) |
| **Opportunité** | Client bancaire (sizing en cours — pas d'opp SFDC ouverte connue) |
| **ARR** | — |
| **Abonnement actif** | — |
| **Produit** | SEP on-premises |
| **AE** | Thierry Salmon-Legagneur |
| **SFDC** | [à compléter] |

## Contexte

- Partenaire Starburst — SI / intégrateur data, zone Afrique/EMEA (Guy Tsanga opère depuis le Cameroun)
- Projet actif : migration BI pour un client bancaire (650 utilisateurs Tableau)
- Architecture cible : SAP IQ → MinIO (Iceberg) → Starburst Enterprise (SEP on-prem)
- Sizing Phase 1 livré 2026-07-03 : 576 vCPUs (Option 1 Balanced) / 240 vCPUs (Option 2 Lean)
- Phase 2 : DR + ad-hoc SQL (non scopés Phase 1)
- Compétition identifiée : Trino OSS (Guy avait envisagé Starburst Prod + Trino Dev — déconseillé par Thierry)

## Contacts clés

| Nom | Rôle | Notes |
|---|---|---|
| Guy Tsanga | Architecte / responsable projet — Datanexion | Cameroun (UTC+1) — interlocuteur technique principal |
| Thierry Salmon-Legagneur | AE Starburst | Partenaire de compte |
| Pascal Gasp | SA Starburst | pascal.gasp@starburstdata.com |
