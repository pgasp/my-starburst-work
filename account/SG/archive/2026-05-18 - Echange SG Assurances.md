# Échange SG Assurances <> Starburst

**Date :** 2026-05-18 15h30–16h00
**Format :** Teams

## Participants

| Nom | Société | Rôle |
|---|---|---|
| Taki-Eddine Kadiri | SG Assurance | Data Scientist & Engineer — Chef de tribu Data (depuis fin 2024) |
| Damien Petithory | SG Assurance | Product Owner — squad technique Lucide & DWH (AssuResDsiSicDbd) |
| Marc Juillard | SG Assurance | AssuDbdDatLab |
| Sacha Bertrand | Starburst | Business Development Representative |
| Christophe Xavier | Starburst | Senior Enterprise Account Executive (reprise du compte depuis Thierry, jan. 2025) |
| Pascal Gasp | Starburst | SE |

---

## Actions

- **Damien Petithory** : Préparer description détaillée des flux d'ingestion (600 jobs/jour) + périmètre POC pour sizing
- **Damien Petithory** : Informer Mathieu Bolloré + Venkata (GTE) lors du point mercredi prochain → planifier réunion de cadrage semaine 2 juin
- **Christophe Xavier** : Vérifier utilisation vCPU actuelle via télémétrie (marge disponible dans le contrat)
- **Pascal Gasp + Christophe Xavier** : Préparer proposition d'accompagnement basée sur sizing fourni par Damien
- **Équipe élargie** : Clarifier prérequis techniques (ouvertures réseau, paramétrages, autorisations) pour lancement POC

---

## Résumé

Réunion de relance après les échanges de fin 2024, avec introduction de Christophe Xavier comme nouvel AE. Discussion centrée sur la migration Snowflake en cours chez SG Assurances et les cas d'usage potentiels de Starburst dans ce contexte.

---

## Contexte Historique

- **SG Assurance est déjà client Starburst** (POC actif depuis fin 2023) : utilisation de SEP via l'API UQE de GTS, accès à Lucide — très peu d'utilisateurs (Kevin + Xavier côté SG Assurance). Dernier contact enregistré : novembre 2023 — dossier marqué "A relancer"
- **UQE** (Universal Query Engine) = plateforme interne SG pour déployer des clusters Trino/Starburst à la demande. POC Trino en 2019, MVP juillet 2020, bascule SEP en 2021 pour les apps critiques
- **Lucide** = datalake on-prem Cloudera de SG (sources Oracle, S/400, HDFS)
- **GTS COE** = équipe infrastructure en charge de Starburst groupe (~800 vCPU, ~64 clusters)
- **DDS** (Digital & Data Services) = architectes en charge de la stratégie Move to Cloud — Sebastien Brasseur (Distinguished Engineer)
- **Marc Perrin** = contact politique côté UQE/GTS
- L'usage "hyperbasique" de Starburst chez SG Assurance (via API GTS uniquement) explique la frustration de Pascal : le potentiel de la plateforme est largement sous-exploité

---

## Contraintes et Incertitudes

- **Gouvernance Snowflake** : Administration globale gérée par les équipes GTE ; niveau d'autonomie de la tribu encore à définir
- **Gestion des droits d'accès** : Incertitude sur la capacité à rapprocher les utilisateurs finaux de Snowflake et sur le modèle de comptes (techniques vs personnels)
- **Sources sensibles** : Certaines données ne peuvent pas migrer vers le cloud et resteront on-premise → besoin permanent de fédération
- **Diversité des systèmes** : Multiples sources opérationnelles (Oracle, S/400, etc.) nécessitant une alimentation quotidienne

---

## Opportunités Identifiées avec Starburst

### Sécurisation de la Migration

Pascal a proposé d'utiliser Starburst comme **gateway de découplage** pour casser les dépendances entre systèmes source et cible pendant la migration :
- Starburst en frontal → transfert progressif des tables de Lucide vers Snowflake
- Fédération simultanée Snowflake + Lucide pendant la période de transition
- Élimination des dépendances cross-use-case (données partagées entre plusieurs cas d'usage)
- Bascule use case par use case sans "Big Bang"

### Architecture de Fédération Souveraine

**Cluster-to-cluster** — environnements souverains, sécurité hautement positionnée. Deux options architecturales :
1. Deux clusters (un on-prem, un dans le cloud Azure avec Snowflake)
2. Un seul cluster si le flux réseau via Private Link est suffisamment performant

### Gestion des Habilitations

- **Impersonation** : Starburst peut propager les tokens d'authentification vers les systèmes cibles (Snowflake, Lucide) sans porter lui-même tous les droits
- **Agrégation nécessaire** : couche d'agrégation inévitable avec des systèmes hétérogènes
- **Vue unifiée** : vue d'ensemble de toutes les tables Lucide + Snowflake avec leurs groupes d'habilitation respectifs

---

## Cas d'Usage Prioritaire : Ingestion vers Snowflake

### Besoin Exprimé (Damien Petithory)

- ~600 ingestions/jour depuis diverses sources (Oracle, S/400, etc.)
- ETL existant : problèmes de performance et de coûts
- Objectif : remplacer l'ETL par Starburst/Trino pour pousser les données vers Snowflake

### Faisabilité Technique

Pascal a confirmé la viabilité via l'exemple **Orange** (migration Teradata → BigQuery via Starburst) :
- Déploiement Starburst sur le lake (fichiers HDFS)
- Orchestration de requêtes `CREATE TABLE AS SELECT` pour transfert
- `SELECT` depuis n'importe quel système opérationnel + `CREATE TABLE` côté Snowflake

### Questions Ouvertes

- **One-shot vs run continu** : la copie initiale n'est pas le problème ; c'est l'alimentation quotidienne en run qui nécessite une solution pérenne
- **Valeur ajoutée** : Damien s'interroge sur le gain réel vs développement d'un job maison (compte tenu de l'effort de mise en place)

---

## Besoins de Fédération Permanents

Taki-Eddine Kadiri a souligné que la fédération sera un besoin permanent même après la migration :
- Certaines données resteront on-premise (réglementaire)
- Usage analytique mixte : Power BI + code (Python, DuckDB)
- Les analystes auront toujours un "moteur local" croisant plusieurs sources

**Stockage complémentaire anticipé** à Snowflake pour :
- Applications industrialisées nécessitant flexibilité et autonomie des équipes
- Mix analytique + lecture/écriture simultanées
- Workloads hors scope Snowflake

---

## En Attente de Confirmation

### Architecture Technique

- Flux réseau : validation routes ouvertes vers Snowflake via Private Link + capacité volume
- Modèle de gouvernance Snowflake : autonomie tribu vs administration centralisée GTE
- Gestion des utilisateurs : comptes techniques uniquement ou comptes personnels pour les analystes
- Instance Starburst : cluster prod existant vs instance dédiée pour le POC

### Dimensionnement et Budget

- Consommation actuelle : vérification utilisation vCPU via télémétrie
- Estimation footprint : besoin description détaillée des 600 flux d'ingestion
- Budget migration : estimation en cours pour fin juillet — risque de sous-estimation si détails architecturaux manquants

### Validation Use Case

- **Qualification GTE** : Mathieu Bolloré + Venkata (architecture groupe) doivent valider la pertinence et l'alignement avec la stratégie groupe
- **Mutualisation** : évaluation de la réplicabilité du POC pour d'autres entités SG

---

## Décisions Prises

- **Intégration GTE** : Mathieu Bolloré et Venkata inclus dans la prochaine réunion de cadrage
- **Approche POC** : préférence pour l'infrastructure existante (cluster Starburst déjà déployé) si compatible
- **Modèle d'accompagnement** : gratuit si le POC démontre un potentiel d'augmentation du footprint ; sinon facturation PS

---

## Prochaines Étapes

| Échéance | Étape |
|---|---|
| Début juin | Réunion de cadrage — Taki Kadiri, Damien Petithory, Pascal, Christophe Xavier, Mathieu Bolloré, Venkata |
| Mi-juin | Lancement potentiel du POC (après réception proposition Starburst) |
| Juillet 2026 | Finalisation chiffrage pour budgétisation migration Snowflake |
| Sept–Nov 2026 | Clarification détails architecture technique (gouvernance, droits, flux réseau) |

---

## Risques et Points d'Attention

### Sous-Exploitation de Starburst

La plateforme est actuellement utilisée sur des usages "hyperbasiques" alors qu'elle offre des capacités avancées (fédération, sécurisation de migration, gestion des habilitations) non encore valorisées.

### Complexité de la Migration

- **Dépendances cachées** : risque de découvrir tardivement des dépendances cross-use-case
- **Données non migrables** : problème des données sensibles repoussé jusqu'à ce qu'il soit "trop tard"
- **Budget vs réalité** : budget défini sur architecture "grosses mailles" avant de connaître les détails techniques

### Gouvernance et Autonomie

- Dépendance forte aux équipes GTE pour toute évolution
- Risque de rigidité si le POC nécessite des configurations non standard
- Validation multi-niveaux nécessaire si solution intrusive sur les systèmes opérationnels

---

## Contexte Relationnel

- Christophe Xavier a rejoint Starburst en **janvier 2025** et reprend le compte SG suite au départ de Thierry
- Pascal Gasp déjà connu de l'équipe SG Assurance (expert solution technique)
- Taki-Eddine Kadiri : chef de tribu Data depuis **fin 2024**
- Damien Petithory : PO squad technique Lucide + DWH
- Dernière rencontre : **novembre 2024**
- Échanges récents (1–1,5 mois) entre Starburst et les équipes architecture groupe (Mathieu Bolloré)
