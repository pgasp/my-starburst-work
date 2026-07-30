---
name: project-geodis-galaxy-tco
description: "Geodis — Move to Galaxy TCO + présentation Delio Amato (CAO+CDO) : TCO révisé Galaxy gagnant +$353K sur 3 ans"
metadata: 
  node_type: memory
  type: project
  originSessionId: 13b42c46-0030-424c-acfd-832c6c6294be
  modified: 2026-07-23T10:20:47.558Z
---

Travail effectué en juillet 2026 avec Christophe (AE). Présentation stratégique pour Delio Amato (CAO+CDO Geodis).

**Why:** Geodis souhaite migrer vers Galaxy (réduire charge opérationnelle). Bloquant principal : intégration Privacera (pas de support natif Galaxy). Business case à construire avec Delio pour justifier la migration.

**How to apply:** Utiliser le TCO révisé (corrigé) comme base de discussion. Le slide actuel utilise le TCO initial (plus conservateur). Proposer à Christophe/Pascal de présenter le TCO révisé si Delio challenge les chiffres.

## Fichiers

- PPTX : `account/Geodis/Geodis - Move to Galaxy - Delio Amato.pptx` (8 slides)
- Générateur Python (tmp, à régénérer si besoin) : pattern similaire aux autres PPTX Starburst

## TCO — deux versions

### Version slide actuelle (conservatrice)
- On-prem 3Y : $1,808K
- Galaxy 3Y : $1,959K
- Écart : −$151K (on-prem gagne légèrement)
- Argument clé : FTE libérés 1.5 FTE × $110K × 3 = +$495K de valeur

### Version révisée (challengée par BVA + Sr SA)
Coûts on-prem manquants : support SEP +$30K/an, Azure infra révisée +$75K/an ($185→$260K), Privacera licence +$80K/an, DR +$25K/an → +$210K/an

- On-prem 3Y révisé : ~$2,387K
- Galaxy 3Y révisé : ~$2,034K (migration $75→$150K avec Privacera)
- **Écart révisé : +$353K en faveur Galaxy**

## Validation vCPU → Galaxy

- 1 Galaxy worker = 32 vCPUs, 1 worker-hour = 6 credits
- Azure West Europe Enterprise : $0.87/credit = $5.40/worker-hour
- $179K ARR SEP à $0.035/vCPU-h → ~5.1M vCPU-h/an → ~159K worker-hours → $859K list → ~$600K avec 30% discount commit
- **$600K Galaxy Y1 validé comme scénario pessimiste correct**

## Points clés pour Delio

- Privacera : pas d'intégration native Galaxy — workaround API-based BIAC sync (exploratoire). Risque show-stopper si CISO exige certification native. À adresser séparément avec Hicham Guelai.
- APAC en Galaxy : 1 jour vs 3-6 mois K8s → argument CAO fort pour Delio
- FTE libérés : 0.5 Sr Architect + 1 DevOps = $165K/an → réaffectés sur autres projets Geodis
- Galaxy : autoscaling pour pics logistiques (Black Friday, etc.)

## Hypothèses fragiles à préparer

1. FTE 0.5 libéré — qui exactement, réaffecté sur quoi ?
2. 30% discount Galaxy — pas contractuel, hypothèse estimate
3. CISO Privacera — workaround API-sync accepté ou bloquant ?
