# Geodis — Context
_Consolidé : 2026-07-31 — email Hicham consommation + proposition révision Christophe_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[Geodis.md]]
- **ARR** : $179,155 → [[Geodis.md]] *(An 2 proposé : $209,490)*
- **Fin contrat** : 12 mars 2028 → [[Geodis.md]]
- **SFDC** : [Geodis Renewal FY26 Q1](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000006DXXWYA4/view) → [[Geodis.md]]

## Dernière interaction
- 2026-07-31 — Email Hicham (9h58) : consommation consolidée + proposition révision Christophe (PDF `Geodis_Proposition_Revision_Volume.pdf`)
- 2026-07-27 — Feature Requests ClickHouse (Case #23382 → PI-1912) https://starburstdata.atlassian.net/jira/polaris/projects/PI/ideas/view/337664ca-bab7-4433-be0c-5c4fb5c83a66?selectedIssue=PI-1912
- 2026-07-09 — [[2026-07-09 - Call Hicham Guelai - Azure Regions et BIAC API Strategy.md]]

## Consommation vCPU — État 31 juillet 2026

| Env | Hebdo (h) | Proj. annuelle (h) |
|---|---|---|
| DEV | 1 501 | 78 266 |
| DEV-DE | 1 355 | 70 654 |
| QUA | 862 | 44 947 |
| QUA-DE | 867 | 45 208 |
| UAT | 4 492 | 234 226 |
| UAT-DE | 5 094 | 265 616 |
| PRD01 | 26 878 | 1 401 496 |
| PRD01-DE | 16 940 | 883 300 |
| PRD02 | 10 770 | 561 579 |
| PRD02-DE | 10 757 | 560 901 |
| **Total** | **79 516** | **4 146 191** |

- Contrat An 2 : 3 711 840 → **dépassement +434K (+11.7%) sans action**
- Si PRD02-DE arrêté : 3 585 290 → sous le plafond An 2 ✅
- **Migration KEDA → HPA faite en non-prod** (DEV/QUA le 10 juillet, UAT le 13 juillet) — coordinateurs dédiés plus petits, limite 70%
- PRD01 au taquet — Hicham envisage +1 node + VMs 256 GB RAM

## Proposition révision volume — Christophe (31 juillet)

| Période | Volume actuel | Volume proposé | Montant proposé |
|---|---|---|---|
| An 1 | 3 374 400 | 3 374 400 | $162 376 |
| An 2 | 3 711 840 | **4 353 501** | **$209 490** |
| An 3 | 4 083 024 | **5 250 000** | **$252 630** |
| **Total** | 11 169 264 | **12 977 901** | **$624 497** |

- An 2 = projection totale × 1.05 — inclut PRD02-DE
- An 3 = 5.25M (légèrement au-dessus fourchette Hicham 4.5–5M)
- Prix unitaire $0.04812 inchangé — en attente validation Delio

## Open Action Items

### Révision contrat (PRIORITÉ)
- [ ] **Delio** — Valider la proposition de révision volume (email Christophe 31 juillet) → décision PRD02-DE
- [ ] **Hicham** — Décider : arrêter PRD02-DE ou conserver (impact An 2)
- [ ] **Christophe** — Formaliser l'avenant An 2+3 après validation Delio

### ClickHouse / Feature Requests
- [ ] **Pascal** — Suivre PI-1912 (ReplacingMergeTree + FINAL) + informer Hicham timeline
- [ ] **Pascal** — Informer Hicham que les 2 FRs sont loggées (Case #23382) + workarounds

### Galaxy / Privacera
- [ ] **Pascal** — Vérifier disponibilité Galaxy sur East US 2 (Azure)
- [ ] **Pascal** — Slack David sur multi-cluster policy push design (BIAC API)
- [ ] **Christophe** — Structurer business case Galaxy (expansion internationale)

### Licence / Infrastructure
- [ ] **Pascal** — Générer nouvelle licence Geodis avec features portal activées 🔴
- [ ] **Pascal** — Re-ouvrir ticket Keda Scaler prod avec Hicham (non-prod migré HPA ✅, prod à faire)

### Support
- [ ] **Christophe** — Répondre à Delio sur support Premium vs Business (5 users portail — soulevé 8 juillet, sans suite)

## Contexte technique
- 60 Data Products en production → [[Geodis.md]]
- PRD01 (Europe) : 4 nœuds + coordinator, au taquet — +1 node envisagé + VMs 256 GB
- PRD02 (AMS) : ~561K vCPU-h/an — montée en charge progressive (Palantir atterrissage)
- PRD02-DE : ~561K vCPU-h/an — sous-utilisé, Hicham propose de l'arrêter en attendant
- Migration Palantir → Starburst (Transoflex, Allemagne) en cours
- An 3 attendu : 4.5–5M vCPU-h (Palantir PRD EU + PRD01 +1 node + AMS croissance)
- KEDA→HPA non-prod : ✅ done — prod à migrer

## Motion Galaxy
- Objectif : migrer vers Galaxy (réduction charge opérationnelle)
- Bloquant : Privacera — pas d'intégration native Galaxy — workaround API BIAC en cours d'étude
- Régions Azure Geodis : West Europe (disponible Galaxy ✅) + East US 2 (à vérifier)
- TCO révisé : Galaxy gagnant +$353K sur 3 ans vs on-prem → [[Geodis - Move to Galaxy - Delio Amato.pptx]]

## Fichiers récents (30j)
[[Geodis_Proposition_Revision_Volume.pdf]], [[2026-07-09 - Call Hicham Guelai - Azure Regions et BIAC API Strategy.md]], [[2026-07-08 - Internal Call Galaxy Privacera Integration.md]], [[2026-07-02 - Geodis - Point Consommation vCPU et Licence Portal.md]]
