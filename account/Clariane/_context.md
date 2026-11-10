# Clariane — Context
_Consolidé : 2026-11-10 — sources : 1 note vault, fiche partenaire Claranet, 3 fils email, opportunité SFDC, repo `starburst-sa-agents`_
_Projet : **Data Platform** (« data plateforme » côté Clariane ; « projet Lakehouse Groupe » côté Claranet) — notes : `AAAA-MM-JJ - Data Platform - <Sujet>.md`_
_Pas encore de fiche `Clariane.md` : Pipeline reconstitué depuis l'email « New Logo Win for Clariane » (RevOps, 23/07/2026) et SFDC_

## Résumé Exécutif
Clariane (secteur santé, groupe présent dans plusieurs pays via des filiales) est client Starburst depuis juillet 2026 : deal **new logo 3 ans, SEP Direct**, apporté et accompagné par le partenaire **Claranet** (intégrateur/hébergeur, « projet Lakehouse Groupe »). Objectif client : sortir de silos coûteux (plusieurs data lakes + Palantir Foundry) vers un lakehouse groupe unique, dans le cadre du plan stratégique « Succeed Together » 2025-2028. Au 10/11/2026, Clariane **n'a pas encore son environnement Starburst** (attendu avant fin d'année) ; la session du 09/11 a couvert Data Products, gouvernance et lineage. Questions structurantes ouvertes : Starburst pour le bronze seul ou aussi silver/gold (vs Foundry), instance partagée multi-pays, AD. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Client — Closed Won, annoncé le 23/07/2026 → email RevOps « New Logo Win for Clariane »
- **Opportunité** : [Clariane Lakehouse by Claranet](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000LqFN7YAN/view) — [compte SFDC](https://starburstdata.lightning.force.com/lightning/r/Account/0014w00003lDdba/view)
- **Montants** : Net ACV 96 k$ ; TCV 288 k$ (3 ans) ; PS 0 $ (onboarding / jours de services retirés de la proposition finale → [[../Partner/Claranet/Claranet.md]])
- **Produit** : SEP Direct — **sans** fonctions IA ni serveur MCP (licence différente, confirmé en séance par Thierry) → [[2026-11-09 - Data Platform - Session Starburst Data Products Gouvernance Lineage.md]]
- **Source** : Alliances (Claranet) ; AE : Thierry Salmon-Legagneur ; SA : Pascal Gasp
- **Historique commercial** : en juin 2026 le deal était en Commit, approuvé CIO + Finance, en attente du general management → [Analyse QBR 2026-06-02](https://docs.google.com/document/d/1wVqjva8dFOEJw4UIu8RCLtqU-kjNkdBfdv7D1OEr_xA)

## Dernière interaction
- 2026-11-09 — Session Starburst (visio, 1 h) : Data Products, gouvernance (filtre de lignes, masques), lineage OpenLineage, ingestion, environnements → [[2026-11-09 - Data Platform - Session Starburst Data Products Gouvernance Lineage.md]]
- « en attendant, j'espère avoir l'outil avant la fin de l'année qu'on nous a promis » (Oussama Badaoui) → [[2026-11-09 - Data Platform - Session Starburst Data Products Gouvernance Lineage.md]]

## Open Action Items
- Pascal : envoyer les références de collecteurs OpenLineage (Marquez…) → [[2026-11-09 - Data Platform - Session Starburst Data Products Gouvernance Lineage.md]]
- Pascal : transmettre à Claranet l'outillage BIAC as code (politiques de sécurité en YAML) → idem
- Pascal : proposer une session « couche Gold en vues sécurisées » et choix DEFINER / INVOKER → idem
- Clariane (Oussama) : vérifier un collecteur OpenLineage côté Foundry → idem
- Thierry : réponse sur le serveur MCP seul (licence) → idem
- Clariane / Claranet : mise à disposition de l'environnement Starburst Clariane → idem

## Points de blocage
- Clariane n'a pas encore accès à Starburst : « ça reste un peu abstrait pour nous, il faut vraiment qu'on le manipule » → [[2026-11-09 - Data Platform - Session Starburst Data Products Gouvernance Lineage.md]]
- Décision d'architecture non tranchée : Starburst pour le bronze seul, silver/gold dans Foundry, ou silver (et gold en vues) dans Starburst → idem
- Instance unique partagée par toutes les filiales (non tranché, équipe d'architecture Clariane) : isolation entre entités à concevoir → idem
- Groupes aujourd'hui locaux à Foundry (référentiel employés + manuel) ; cible AD non encore en place → idem
- Le 23/10, la démo Claranet n'a pas pu montrer Data Products / gouvernance / lineage (licences ou droits insuffisants sur leur environnement de démo) → email Justine Delabre « Organisation session Starburst », 23/10/2026

## Milestones
- 2026-07-23 — Closed Won (new logo, 3 ans)
- 2026-09-29 — Clariane demande à Claranet une démo de la stack complète (Airflow, dbt, n8n, Starburst) → fil « [CLARIANE] Demo »
- 2026-10-08 — Claranet monte un environnement de démo interne ; licence partenaire fournie le 15/10, valable jusqu'au 30/01/2027 → fil « [CLARIANE] Demo »
- 2026-10-23 — Présentation Starburst par Claranet à Clariane (partie Data Products / gouvernance / lineage non montrée)
- 2026-11-09 — Session Starburst Data Products, gouvernance, lineage (Thierry, Pascal)
- Fin 2026 (attendu) — environnement Starburst Clariane disponible ; workshops en présentiel ensuite (Lyon ou Paris)

## Stack Technique
- Existant : plusieurs data lakes + Palantir Foundry (outil de restitution : applications, dashboards, agents IA) ; base Oracle centrale (schéma d'entrée « SAS » alimenté chaque nuit par un ETL en delta, puis transformations jusqu'au gold) → email RevOps ; [[2026-11-09 - Data Platform - Session Starburst Data Products Gouvernance Lineage.md]]
- Cible « Lakehouse Groupe » : S3 + Iceberg, Starburst SEP comme moteur de requête fédéré, orchestration Airflow + dbt (+ n8n), hébergement et intégration Claranet ; l'ETL actuel sera décommissionné → idem ; fil « [CLARIANE] Demo »
- Recommandations SA (09/11) : migrer l'Oracle en Iceberg (zone brute) ; silver persistée ; gold en vues métiers matérialisées au besoin ; vues sécurisées DEFINER ; lineage OpenLineage via un collecteur commun Starburst + Airflow + dbt ; Starburst hors prod + prod, tout en script (CREATE CATALOG, vues SQL, Data Products YAML, BIAC YAML) → [[2026-11-09 - Data Platform - Session Starburst Data Products Gouvernance Lineage.md]]
- Volumétrie : pas de table au milliard de lignes ; l'ensemble des systèmes peut l'atteindre → idem
- Environnements actuels : environ 13, livraison manuelle → idem
- Conformité : données de santé → hébergement HDS (certification sectorielle visée par Claranet) → [[../Partner/Claranet/Claranet.md]]
- Démonstrateur sur le lab Starburst (`fr-ai-workshop`) : données 100 % synthétiques, 3 Data Products (`clariane-qualite-des-soins`, `clariane-pilotage-etablissements`, `clariane-residents`), BIAC (profils analyste région filtré FR + masques, data steward) → repo `starburst-sa-agents`, `customers/clariane/fr-ai-workshop/`

## Matrice RACI locale
- Clariane — Badaoui Oussama : équipe data, porte la vision et les questions d'architecture (basé à Lyon)
- Clariane — Simon Dame : environnements, livraison, bascule AD
- Clariane — Farid Slaim (externe) : lineage / Airflow
- Clariane — invités du 09/11, rôle non connu : Michael Woods, Michaël Burtin, Alexandre Montgomery (externe)
- Claranet — Clément Mary (Data & AI practice leader, contact partenaire principal), Justine Delabre (cheffe de projet Lakehouse Groupe), Vincent Damiens (Data & AI Solution Architect), Quentin Mase (build de l'environnement), Jean-Christophe Rouillier, Mathieu Delon, Mathieu Demousselle ; cités sur le deal : Valentin Pauchet, Sylvain Masset, Johan Le Bars → [[../Partner/Claranet/Claranet.md]], invitation du 09/11
- Starburst — AE : Thierry Salmon-Legagneur ; SA : Pascal Gasp ; Olivia (gestion des Order Forms)
- Canal : Claranet est l'interlocuteur privilégié de Clariane ; les demandes à Starburst passent par Claranet
_(synthèse générée — à vérifier)_

## Documents
- [Starburst Presentation - Clariane](https://docs.google.com/presentation/d/1o0KSP1ueTUY6Ziu1KXn_DTBUgsywU9eBdMpn5fCAMVg/edit) — deck de la session du 09/11 (dossier Drive « Clariane »)
- Déroulé de démo : repo `starburst-sa-agents`, `customers/clariane/fr-ai-workshop/demo-runbook-2026-11-09.md`

## Fichiers récents (30j)
- `2026-11-09 - Data Platform - Session Starburst Data Products Gouvernance Lineage.md` (2026-11-10)
