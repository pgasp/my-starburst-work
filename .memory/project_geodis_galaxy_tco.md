---
name: project-geodis-galaxy-tco
description: "[CLOS — compte transféré à Philippe Boukaka] Geodis — Move to Galaxy TCO + révision contrat vCPU (An 2+3) en cours — proposition Christophe 31 juillet"
metadata: 
  node_type: memory
  type: project
  originSessionId: 13b42c46-0030-424c-acfd-832c6c6294be
  modified: 2026-07-31T00:00:00.000Z
---

> **Clos** — Compte Geodis transféré le 2026-11-01 à Philippe Boukaka (SA). Ne plus traiter comme projet en cours de Pascal ; contenu conservé pour la passation.

Compte Geodis — deux sujets actifs en parallèle : révision contrat vCPU (urgent) + motion Galaxy (long terme).

**Why:** Geodis dépasse le contrat An 2 de +11.7% avec la nouvelle config. Christophe a envoyé une proposition de révision volume le 31 juillet, en attente de validation Delio Amato (CAO).

**How to apply:** Priorité court terme = révision contrat. Motion Galaxy reste en fond tant que la décision Privacera n'est pas tranchée.

## Révision contrat — Proposition Christophe (31 juillet 2026)

Basée sur les données Hicham (email 31 juillet) + 5% marge capacité.

| Période | Volume proposé (vCPU·h) | Montant proposé |
|---|---|---|
| An 1 (inchangé) | 3 374 400 | $162 376 |
| An 2 (mars 2026–2027) | **4 353 501** | **$209 490** |
| An 3 (mars 2027–2028) | **5 250 000** | **$252 630** |
| Total | 12 977 901 | $624 497 |

- An 2 = projection totale (4 146 191 vCPU-h) × 1.05 — inclut PRD02-DE
- An 3 = 5.25M (légèrement au-dessus fourchette Hicham 4.5–5M)
- Prix unitaire $0.04812 inchangé

**ARR impact :** $179K actuel → **$209K An 2** (+$30K/an) → $253K An 3

## Consommation actuelle (31 juillet 2026)

Total projeté : **4 146 191 vCPU·h/an** (79 516 h/semaine)
- PRD01 : 1 401 496 — PRD01-DE : 883 300
- PRD02 (AMS) : 561 579 — PRD02-DE : 560 901 (candidat à l'arrêt temporaire)
- UAT + UAT-DE : 500K — DEV/QUA : 239K

Hicham propose d'**arrêter PRD02-DE** (−560K vCPU·h) pour rester sous le plafond An 2 en attendant la montée en charge AMS.

## TCO Galaxy — deux versions

### Version slide actuelle (conservatrice)
- On-prem 3Y : $1,808K — Galaxy 3Y : $1,959K — Écart : −$151K (on-prem gagne)
- Argument : FTE libérés 1.5 × $110K × 3 = +$495K de valeur

### Version révisée (challengée BVA + Sr SA)
Coûts on-prem manquants : support SEP +$30K/an, Azure infra +$75K/an, Privacera +$80K/an, DR +$25K/an → +$210K/an

- On-prem 3Y révisé : ~$2,387K — Galaxy 3Y révisé : ~$2,034K
- **Écart révisé : +$353K en faveur Galaxy**

PPTX : `account/Geodis/Geodis - Move to Galaxy - Delio Amato.pptx`

## Motion Galaxy — Bloquants

- Privacera : pas d'intégration native Galaxy — workaround API-based BIAC sync (exploratoire)
- East US 2 Azure : disponibilité Galaxy à vérifier
- Business case requis (ACV + pipeline signal) avant engagement PM Starburst
- Timeline AE : conclure dans l'année fiscale
