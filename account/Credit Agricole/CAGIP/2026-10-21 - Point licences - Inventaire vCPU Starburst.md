**Sujet :** Point licences — inventaire vCPU Starburst CAGIP + point CA Egypt
**Source :** fil mail « Point licences » (Thierry → Gilles, 20/10 et relance 21/10 ; réponse de Gilles Barthe le 21/10/2026 avec PJ `starburst.txt`)

**Contacts :**
- Gilles Barthe — CA-GIP, PO Flexible Lakehouse (champion)
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SA (cc)

**Action Items :**
- Thierry — exploiter l'inventaire pour la commande de vCPU supplémentaires (échéance 31/10/2026)
- _À clarifier : le total licencié de référence (Thierry parle de « 300 vCPUs » dans sa relance ; le vault mentionnait jusqu'ici « +200 vCPUs avant le 31/10 »)_

---

## Demande de Thierry
- Nombre de licences utilisées dans les entités et chez CAGIP — « à quel niveau d'utilisation sont les 300 vCPUs ? »
- Retour de la réunion de Gilles avec CA Egypt

## Inventaire Starburst CAGIP au 21/10/2026 (PJ de Gilles)
Comptage = CPU demandés par pod (coordinateur + workers) par cluster.

| Cluster | Coord (rép. × CPU) | Workers (rép. × CPU) | Total vCPU |
|---|---|---|---|
| ptfdata | 1 × 16 | 3 × 16 | **64** |
| ptfdata-hp | 1 × 8 | 3 × 8 | **32** |
| datafactory-poc | 1 × 8 | 2 × 8 | **24** |
| b4-dev | 1 × 4 | 3 × 4 | 16 |
| maestro-dev | 1 × 4 | 3 × 4 | 16 |
| cacib-mutu-hp | 1 × 4 | 2 × 2 | 8 |
| flh-app-test | 1 × 4 | 1 × 4 | 8 |
| ma-dev | 1 × 4 | 2 × 2 | 8 |
| ma-preprod | 1 × 4 | 2 × 2 | 8 |
| ma-prod | 1 × 4 | 2 × 2 | 8 |
| mutu-hp | 1 × 4 | 1 × 4 | 8 |
| **Total** | | | **200** |

**Lecture :**
- **200 vCPU consommés sur 11 clusters**, soit ~67 % si la base licenciée est de 300 vCPU (à confirmer).
- La plateforme data mutualisée (`ptfdata` + `ptfdata-hp`) pèse 96 vCPU, presque la moitié du total.
- `datafactory-poc` (24 vCPU) : un POC qui consomme des licences.
- Les environnements `ma-*` (dev / preprod / prod) sont à la taille minimale (8 vCPU chacun). La prod est encore au même niveau que le dev.
- Le découpage par entité (CAGIP, CACIB, LCL, Assurance…) n'est pas fourni : seul `cacib-mutu-hp` est explicitement rattaché à CACIB.
- L'inventaire ne couvre que les clusters en place. Les besoins des projets à venir (collecte demandée à Gilles pour fin septembre) ne sont pas inclus.

## CA Egypt (réponse de Gilles)
- CAGIP a fait une première revue ; un retour doit être fait par **CASA**.
- Il manque **les hypothèses des métiers** pour que les soumissionnaires puissent dimensionner les infrastructures.
- **Phase de RFP en cours** : Gilles ne peut pas en dire plus.

*(Source : mail de Gilles Barthe du 21/10/2026 + PJ `starburst.txt`)*
