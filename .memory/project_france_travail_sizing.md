---
name: project-france-travail-sizing
description: "France Travail — sizing cluster Starburst 2026-07-22 : T-shirt L, 15 workers prod, 736 vCPUs licensed, proposition Warp Speed BI"
metadata: 
  node_type: memory
  type: project
  originSessionId: 13b42c46-0030-424c-acfd-832c6c6294be
  modified: 2026-07-23T10:20:26.475Z
---

Sizing produit le 2026-07-22 suite au call sizing avec Guillaume Brisard.

**Why:** Préparer une estimation de dimensionnement pour la phase 2027 (Starburst commercial après MVP open source fin 2026). Budget à confirmer — cycle incertain (n'est plus octobre).

**How to apply:** Utiliser ces chiffres comme base pour toute discussion sizing ou commerciale avec France Travail. Les questions ouvertes ci-dessous bloquent la précision — à collecter avant de présenter formellement.

## Chiffres clés

| Paramètre | Valeur |
|---|---|
| T-shirt | L (score 7) |
| Workers prod | 15 × 32 vCPU / 128 Go RAM |
| vCPUs prod | 512 |
| UAT | 5 workers → 192 vCPUs |
| DR Cold | 1 coordinator → 32 vCPUs |
| **Total licensed** | **736 vCPUs** |
| POC start | 1 coordinator + 8 workers |

## Warp Speed BI (cluster dédié)

Si option 2 clusters (recommandée) : cluster BI avec Warp Speed = 11 workers NVMe (32 vCPU / 128 Go + NVMe ≥ 2 To). Bénéfice principal : −85% débit FlashBlade (133 → 20 Gbps), latence cache hit <1ms. Pas de réduction du nombre de workers.

## Questions ouvertes à poser à Guillaume

- Volume hot data BI (3-12 derniers mois) → 5/10/15 To → pilote le nb workers NVMe
- France Travail peut-il provisionner NVMe local ≥ 2 To sur leurs workers on-prem ?
- PRA DINUM obligation légale ? → si oui : Active/Passive Warm = +192 vCPUs (736 → 928)
- Netezza : dans le périmètre POC ? → +10-20% concurrence ETL

## Fichiers

- Note call : `account/France Travail/2026-07-22 - Call Sizing France Travail.md`
- Recommandation sizing : `account/France Travail/2026-07-22 - Cluster Sizing Recommendation.md`
- Artifact HTML : https://claude.ai/code/artifact/f62df5b6-cb09-475a-8202-509b21ebf705

## Contexte Cloudera actuel

18-20 workers × 64 vCPU × 512 Go = ~1 280 vCPUs. Réduction vers Starburst : ×2.5 (~480 vCPUs prod). Guillaume anticipait "significativement moins" — validé.

## Actions ouvertes

- [ ] Guillaume → renvoyer questionnaire sizing (via Sacha)
- [ ] Pascal → envoyer questionnaire cartographie Cloudera
- [ ] Pascal → envoyer slides + note technique SAS connector
- [ ] Pascal → confirmer calendrier budgétaire avec Agathe
