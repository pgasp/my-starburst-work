
# Dimensionnement proposé – Cluster Starburst pour ADP

## Contexte

- Client : ADP
- Plateforme actuelle : Azure Synapse utilisé comme moteur de préparation batch, puis Power BI en mode Import (pas de DirectQuery).
- Flux actuel : ~10 jobs batch en parallèle dans une fenêtre de 6h, traitant environ 1 To de données opérationnelles **par jour**, puis chargement des datasets Power BI.
- Consommation : Power BI importe les données dans ses propres jeux de données, ce qui multiplie stockage et coûts côté Synapse / Power BI.

## Objectifs de l’architecture cible

- Conserver la préparation batch (mêmes volumétries, même fenêtre de 6h) mais l’exécuter via Starburst.
- Remplacer les datasets Power BI en Import par des rapports/datasets en **DirectQuery** s’appuyant sur Starburst.
- Supporter un parc d’environ **1000 utilisateurs Power BI**, dont ~**100** concernés par des rapports/datasets en **DirectQuery**, avec une concurrence estimée à ~**20 utilisateurs simultanés** (≈20 % de ces 100), et des temps de réponse interactifs acceptables pour les dashboards.
- Réduire la duplication des données et mieux maîtriser les coûts de compute en centralisant le moteur SQL sur Starburst.

Ce document récapitule le sizing proposé pour les trois environnements (DEV, UAT, PROD). L’AE pourra compléter les colonnes **Coût horaire** et **Coût mensuel estimé** selon le cloud/provider retenu.

## Hypothèses générales

- Même type de nœud pour tous les environnements (coordinator et workers) pour simplifier l’exploitation.
- Aucune auto‑scaling : nombre de nœuds fixe par environnement.
- Type de nœud cible (à adapter aux SKUs du fournisseur) : **16 vCPU, 64 Go RAM**.

---

## Vue d’ensemble par environnement

| Environnement | Rôle         | Nb de nœuds | vCPU / nœud | RAM / nœud | vCPU totaux | Commentaire principal                                   | Coût horaire (AE) | Coût mensuel estimé (AE) |
|--------------|--------------|------------:|------------:|-----------:|------------:|--------------------------------------------------------|--------------------|--------------------------|
| PROD         | Coordinator  |           1 |         16  |      64 Go |         16  | Planification + coordination requêtes ETL + Power BI  |                    |                          |
| PROD         | Workers      |           4 |         16  |      64 Go |         64  | Exécution ETL (10 jobs parallèles) + DirectQuery PBI  |                    |                          |
| **PROD**     | **Total**    |       **5** |      —      |       —    |     **80**  | Capacité de référence pour SLA batch + PBI DirectQuery |                    |                          |
| UAT          | Coordinator  |           1 |         16  |      64 Go |         16  | Tests de perf + modèles PBI proches de PROD           |                    |                          |
| UAT          | Workers      |           3 |         16  |      64 Go |         48  | Campagnes de tests complètes (batch + PBI)            |                    |                          |
| **UAT**      | **Total**    |       **4** |      —      |       —    |     **64**  | ≈ 80% de la capacité PROD                             |                    |                          |
| DEV          | Coordinator  |           1 |         16  |      64 Go |         16  | Développement, tests fonctionnels                     |                    |                          |
| DEV          | Workers      |           2 |         16  |      64 Go |         32  | Jeux de données réduits, POC de modèles PBI           |                    |                          |
| **DEV**      | **Total**    |       **3** |      —      |       —    |     **48**  | ≈ 60% de la capacité UAT                              |                    |                          |

---

## Récap global (tous environnements)

| Environnement | vCPU totaux | Nb de nœuds | Commentaire pour le coût global            |
|--------------|------------:|------------:|--------------------------------------------|
| PROD         |          80 |           5 | Environnement critique (SLA métier)        |
| UAT          |          64 |           4 | Tests de non‑régression et perf            |
| DEV          |          48 |           3 | Dev / intégration                          |
| **TOTAL**    |     **192** |      **12** | Base de calcul pour envelope de licence    |

L’AE peut utiliser ces vCPU totaux et le nombre de nœuds pour dériver les coûts selon le modèle choisi (on‑prem vs cloud, CAPEX/OPEX, réservations, etc.).
