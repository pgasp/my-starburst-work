**Attendees:**
- Gilles Barthe — Crédit Agricole CA-GIP, Responsable FLH / Architecture Data
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SA

**Action Items:**
- Gilles to confirm Angel has added the MSA reference paragraph in the Bon de Commande
- Thierry to meet Angel vendredi (2026-07-11) — order form signature + extension commerciale (300 Elite + 1500 vCPU)
- Pascal to check OpenMetadata ↔ Data Products Starburst integration
- Pascal to ask Product Management for data contracts roadmap horizon
- Pascal to prepare SAS connector demo for CASA/GEA (Gilles routing the topic to GEA)

**Meeting Summary:**
- Bon de Commande PS en voie de finalisation : Angel doit soit faire signer l'OF par Stéphane, soit ajouter un paragraphe de référence au MSA dans leur BdC — Gilles a validé avec Angel, pas de blocage
- Gilles a redemandé un budget interne pour déployer Starburst + Stargate sur GCP — réponse attendue cette semaine ou la suivante, objectif atterrir fin 2026 pour servir Assurances et EDFG
- Plan commercial H2 : démarrage mi-juillet, relance forte septembre, clôture extension fin octobre — volume cible 300 licences Elite (avec Stargate + agentic layer) + 1500 vCPU additionnels (modèle BNP)
- Stargate est LA réponse de Gilles à tous ses problèmes d'intégration : Power BI Gateway médiocre (on-prem → GCP), fédération inter-entités, data domains — "I don't have a choice, I'm going to Stargate"
- OpenMetadata Data Contracts : Gilles a regardé la nouvelle feature publiée récemment, Pascal va vérifier l'intégration avec les Data Products + horizon roadmap Starburst
- 3 grands chantiers techniques Gilles pour H2/2027 : (1) Data Contracts, (2) Fédération des Data Catalogues, (3) Service d'autorisation centralisé (BIAC trop silot, Ranger refusé, Active Directory catastrophique)
- SAS migration : Pascal a présenté la stratégie connecteur SAS (80-90% couverture, déjà en prod BNP Cardif + Covea) — Gilles route vers GEA
- CATS et LCL en sortie Cloudera : veulent ISO Cloudera (HBase, Yarn) mais philosophie FLH incompatible — évangélisation data mesh / fédération nécessaire
- Mohamed Vian : sans contact depuis l'été — normal (période ralentie), reprise prévue septembre
- Rendez-vous planifié la semaine prochaine pour démarrer l'intervention PS

*(No Chorus recording — appel interne Starburst-CAGIP sans enregistrement Chorus)*

---------

# Point de Synchro CAGIP Starburst — Roadmap H2 2026

Lundi, 07 Jul 26

## Bon de Commande PS — statut

Deux options proposées à Angel (acheteur CA) par Thierry après consultation US :
1. Faire signer l'Order Form par Stéphane
2. Ajouter dans leur Bon de Commande un paragraphe référençant le MSA (conditions standard Starburst)

Gilles a eu un point avec Angel — pas de blocage. Angel doit modifier le BdC et le renvoyer.
Gilles n'a rien à faire de son côté, juste vérifier qu'Angel a bien compris.
Dès que la commande est confirmée, Thierry préviendra Gilles — démarrage prévu mi-juillet.

## Budget Stargate sur GCP — en attente

Gilles a redemandé un budget interne pour porter Starburst + Stargate sur GCP.
Réponse attendue cette semaine ou la suivante.
Objectif : démarrer le sujet pour atterrir **fin 2026**.
Cibles prioritaires : **CA Assurances** et **EDFG** (qui n'ont encore rien de concret malgré les workshops).

## Stargate comme solution structurante

Gilles voit Stargate comme LA réponse universelle à ses problèmes d'architecture :

- **Power BI Gateway** : Power BI est sur GCP cloud public, les données sont on-prem — la Gateway est "merdique" (sécurité, fiabilité). Stargate résout l'intégration cloud ↔ on-prem.
- **Fédération inter-entités** : data domains CAGIP, EDFG, Assurances — Stargate permet de fédérer sans déplacer la donnée, à toutes les échelles.
- **Data domains** : la notion de data domain (cloisonnement + partage contrôlé) trouve sa réponse dans Stargate, y compris intra-entité.

> "I don't have a choice, I'm going to Stargate." — Gilles

Important : Stargate est inclus dans les 300 licences **Elite**, pas dans les licences actuelles (CEP). Il faudra passer en Elite pour l'activer.

## Plan commercial H2 2026 — extension contrat

| Étape | Timeline |
|---|---|
| Démarrage PS + premiers travaux | Mi-juillet |
| Période ralentie | Août |
| Relance forte — accélération déploiements | Septembre |
| Alignement volume + clôture commande extension | Fin octobre (fenêtre interne Thierry) |

Volume cible négocié avec Angel vendredi (2026-07-11) :
- **300 licences Elite** (Stargate + agentic layer inclus)
- **+1500 vCPU additionnels** (modèle BNP : premier round de déploiement, montée en charge 2027)

Gilles : "En 2027, avec l'accélération de septembre, il y aura de plus en plus d'usage." — besoin de prévoir les licences en avance.

## OpenMetadata — Data Contracts

Gilles a découvert la feature Data Contract d'OpenMetadata (publiée récemment).
Intérêt : pourrait résoudre le problème des Data Contracts côté EDFG (remplacer le custom actuel).

Pascal : Starburst est contributeur dans **OpenSemantic** (le standard data contract commun avec Databricks, Snowflake, dbt, etc.) — Starburst suivra le standard.
Intégration OpenMetadata ↔ Data Products Starburst : Pascal va vérifier l'état de l'intégration et l'horizon roadmap data contracts côté Product Management.

## 3 grands chantiers techniques identifiés par Gilles (H2 2026 → 2027)

1. **Data Contracts** — standard marché à définir (OpenSemantic / OpenMetadata)
2. **Fédération des Data Catalogues** — unification de la vision catalogue cross-entités
3. **Service d'autorisation centralisé** — situation actuelle inacceptable :
   - BIAC : chaque produit son propre système (silots)
   - Ranger : Gilles refuse catégoriquement
   - Active Directory / group membership : "une catastrophe"
   - Besoin d'un vrai service d'autorisation découplé des produits

## SAS Migration — présentation à Gilles

Pascal a présenté la stratégie de sortie SAS :
- **Phase 1** : Starburst en frontal du Data Warehouse + SAS files (via connecteur SAS) → sécurise le shadow IT, pas de changement pour les programmes SAS existants
- **Phase 2** : migration des SAS files vers S3, rationalisation en tables, data products + couche sémantique

Connecteur SAS : 80-90% de couverture, déjà en prod chez **BNP Cardif** et **Covea** (connecteur développé par Johan, repris par Starburst).

Gilles route le sujet vers **GEA**. Entités CA avec SAS identifiées : Assurances, CATS, CASA.

## Cloudera — CATS & LCL

Gilles était l'ancien PO Cloudera chez CAGIP. Deux clients en sortie Cloudera : **CATS** et **LCL**.
Problème : ils veulent un ISO Cloudera (HBase, Yarn, stockage massif) mais FLH n'est pas un Data Lake — c'est un Lakehouse avec une philosophie orthogonale (fédération, data mesh, modularité).
Évangélisation nécessaire : expliquer que la sortie Cloudera implique de changer de philosophie, pas de reproduire l'existant.

## CASA — Damien Paillusson / EDFG

Point fait avec Damien Paillusson pour expliquer le positionnement FLH à 7S (interne).
Fédération : dans le radar CASA mais pas encore mature côté use cases.
Notion de data domain en cours de maturation — Stargate et Federation sont une réponse possible à terme.

Arnaud (CASA/EDFG) : mouvement de sortie SAS identifié. Gilles suggère d'inclure les gens de CASA sur EDFG pour accélérer la réflexion architecturale (risque qu'ils repartent sur leurs propres standards sans challenger le marché).
