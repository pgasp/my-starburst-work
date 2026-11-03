# Geodis — Context

> [!warning] Compte transféré
> Compte repris par **Philippe Boukaka** (Solution Architect) — transféré le 2026-11-01. Pascal ne suit plus ce compte ; note conservée pour historique.

_Consolidé : 2026-09-28 — 5 fichiers traités_

## Résumé Exécutif
Geodis est un compte actif (Abonnement actif, $179,155 ARR, contrat jusqu'à mars 2028), avec une révision de volume en cours de validation (proposition Christophe du 31 juillet : An 2 à $209,490, An 3 à $252,630). Un point technique récent (07/09) confirme une limitation réelle du connecteur ClickHouse sur les types Int128/256, avec un workaround (vues CAST) déjà identifié. La motion Galaxy reste bloquée par l'absence d'intégration native Privacera. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[Geodis.md]]
- **ARR** : $179,155 → [[Geodis.md]] *(An 2 proposé : $209,490)*
- **Fin contrat** : 12 mars 2028 → [[Geodis.md]]
- **SFDC** : [Geodis Renewal FY26 Q1](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000006DXXWYA4/view) → [[Geodis.md]]

## Dernière interaction
- 2026-09-07 — [[2026-09-07 - Analyse Support Types ClickHouse.md]]
- "Point technique soulevé par Hicham concernant l'impossibilité de requêter les tables ClickHouse contenant des colonnes de type Int128, Int256, UInt128 et UInt256 via le connecteur Starburst/Trino."

## Open Action Items
- [ ] Confirmer techniquement le point à Hicham en validant son diagnostic (ClickHouse Int128/256) → [[2026-09-07 - Analyse Support Types ClickHouse.md]]
- [ ] Recommander la mise en place de vues côté ClickHouse avec un CAST(... AS String) comme standard de design → [[2026-09-07 - Analyse Support Types ClickHouse.md]]
- [ ] **Delio** — Valider la proposition de révision volume (email Christophe 31 juillet) → décision PRD02-DE → [[Geodis.md]]
- [ ] **Hicham** — Décider : arrêter PRD02-DE ou conserver (impact An 2) → [[Geodis.md]]
- [ ] **Christophe** — Formaliser l'avenant An 2+3 après validation Delio → [[Geodis.md]]
- [ ] **Pascal** — Générer nouvelle licence Geodis avec features portal activées 🔴 → [[Geodis.md]]
- [ ] **Pascal** — Re-ouvrir ticket Keda Scaler prod avec Hicham (non-prod migré HPA ✅, prod à faire) → [[Geodis.md]]
- _(+ 3 items non affichés — voir _context.md précédent / fichiers sources : ClickHouse FRs, Galaxy Azure East US 2, support Premium vs Business)_

## Points de blocage
- Bloquant : Privacera — pas d'intégration native Galaxy — workaround API BIAC en cours d'étude → [[2026-07-08 - Internal Call Galaxy Privacera Integration.md]]
- Le connecteur ClickHouse actuel ne supporte pas Int128/UInt128/Int256/UInt256 — limite architecturale Trino (BIGINT max 64 bits, DECIMAL(38,0) max ~126 bits) → [[2026-09-07 - Analyse Support Types ClickHouse.md]]

## Milestones
- Renouvellement : Mars 2028 → [[Geodis.md]]
- An 3 attendu : 4.5–5M vCPU-h (Palantir PRD EU + PRD01 +1 node + AMS croissance) → [[Geodis.md]]

## Stack Technique
- 60 Data Products en production — fort candidat expansion AIDA → [[Geodis.md]]
- Déploiement on-prem avec Cloudera Ranger pour la sécurité → [[Geodis.md]]
- Consommation vCPU (31/07) : total hebdo 79 516h, projection annuelle 4 146 191h — dépassement +434K (+11.7%) vs plafond An 2 (3 711 840) sans action → [[Geodis.md]]
- Si PRD02-DE arrêté : projection 3 585 290 → sous le plafond An 2 → [[Geodis.md]]
- Migration KEDA → HPA faite en non-prod (DEV/QUA 10 juillet, UAT 13 juillet) — prod à migrer → [[Geodis.md]]
- PRD01 (Europe) au taquet — Hicham envisage +1 node + VMs 256 GB RAM → [[Geodis.md]]
- Migration Palantir → Starburst (Transoflex, Allemagne) en cours → [[Geodis.md]]
- Objectif motion Galaxy : réduction charge opérationnelle ; régions Azure Geodis : West Europe (Galaxy ✅) + East US 2 (à vérifier) → [[2026-07-09 - Call Hicham Guelai - Azure Regions et BIAC API Strategy.md]]
- TCO révisé : Galaxy gagnant +$353K sur 3 ans vs on-prem → [[Geodis - Move to Galaxy - Delio Amato.pptx]]
- Solution recommandée ClickHouse : vues dédiées avec CAST(col AS String) — 100% compatible, aucune perte d'info → [[2026-09-07 - Analyse Support Types ClickHouse.md]]
- Alternative testée : option JDBC `unsupported-type-handling=CONVERT_TO_VARCHAR` (fiabilité dépendante du driver) → [[2026-09-07 - Analyse Support Types ClickHouse.md]]

## Matrice RACI locale
- Contact principal (hicham.guelai.ext@geodis.com) : Hicham GUELAI → [[Geodis.md]]
- Décideur validation révision contrat : Delio → [[Geodis.md]]
- Formalisation avenant / support Premium-Business : Christophe → [[Geodis.md]]
- AE Starburst : Thierry Salmon-Legagneur → [[Geodis.md]]
- SA Starburst : Pascal Gasp → [[Geodis.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
[[2026-09-07 - Analyse Support Types ClickHouse.md]]
