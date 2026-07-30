# FLH — Suivi Consommation vCPU
> Squad Kompute · Offre Flexible LakeHouse (Starburst)
> Dernière mise à jour : 2026-06-16

> **Règle vCPU :** PoC livré = 16 · Dev livré = 32 · Prod livrée = 64
> Colonnes HP et Prod = clusters Hors-Prod et Production.

| Entité    | Projet                    | Use case                                                  | Cluster   | HP vCPU | Prod vCPU | Statut                                      |
| --------- | ------------------------- | --------------------------------------------------------- | --------- | ------- | --------- | ------------------------------------------- |
| AVEM      | Data Platform             | PowerBI Online → Gateway → ODBC → Starburst (agrégation)  | CLP       | ?       | 64        | 🟡 HP à livrer · Prod ✅                     |
| CAA       | Modernisation Analytics   | Fédération GCP/on-prem données C4                         | GEA       | ?       | —         | 🟡 Bascule Trino→SB juin/juil (cluster Dev) |
| CACI      | Fédération C3/C4          | Requêtage C4 on-prem sans monter dans le cloud            | FLH/GEA ? | ?       | ?         | 🔵 Découverte                               |
| CACIB     | CDH                       | Compliance data hub                                       | CIB       | ?       | ?         | 🟠 Cluster en livraison                     |
| CACIB     | Data Factory              | Migration PBI — rapports métier                           | CIB       | ?       | ?         | 🟡 Livraison mi-juillet                     |
| CACIB     | CM IT                     | Réversibilité GCP                                         | CIB       | ?       | ?         | ⏸️                                          |
| CACIB     | CMTP                      | —                                                         | CIB       | ?       | ?         | ⏸️ En pause                                 |
| CACIB     | FCP                       | Data plateforme trading (fast coding)                     | CIB       | ?       | —         | ⏸️ En pause                                 |
| CACIB     | Optimus                   | —                                                         | CIB       | —       | —         | ❌ Clos                                      |
| CA Egypte | Data Platform / LakeHouse | —                                                         | BCP       | ?       | ?         | 🟡 Archi soumise au groupe                  |
| CAGIP     | Data Platform CMDB        | Collecte données techniques infra → CMDB                  | CAGIP     | 32      | ?         | 🟡 HP (Dev) livré · Prod à identifier       |
| CALF      | Réversibilité             | —                                                         | CFS/SFS   | ?       | ?         | ⏸️ En veille                                |
| CAPFM     | Réversibilité Snowflake   | —                                                         | CFS/SFS   | ?       | ?         | ⚠️ Snowflake en place                       |
| CAPS      | Data Platform             | Construction data plateforme (Accenture)                  | CLP       | ?       | ?         | 🔵 En cours                                 |
| CASA      | BALE IV                   | Réglementaire Bâle IV                                     | CXI       | ?       | 64        | 🟡 Prod livrée · bascule progressive        |
| CASA      | System Risk (SR)          | —                                                         | CXI       | ?       | 64        | 🟡 Prod livrée                              |
| CASA      | Maestro                   | —                                                         | CXI       | ?       | 64        | 🟡 Prod livrée                              |
| CASA      | EDFG                      | —                                                         | CXI       | ?       | ?         | 🔵 Démarrage                                |
| CASA      | CORTEX                    | —                                                         | CXI       | ?       | ?         | 🔵 Démarrage                                |
| CATS      | AI Studio                 | —                                                         | BCR/BPCR  | 32      | —         | 🟡 Dev livré                                |
| CATS      | Halo                      | —                                                         | BCR/BPCR  | 16      | —         | 🟡 PoC livré                                |
| CATS      | TA Data                   | Tour Applicative                                          | BCR/BPCR  | 16      | —         | 🟡 PoC livré                                |
| CATS      | Sortie Cloudera           | —                                                         | BCR/BPCR  | ?       | ?         | ❓ Sans statut                               |
| LCL       | POC IMMO                  | —                                                         | BPC       | 16      | —         | 🔵 PoC redémarre                            |
| LCL       | EasyPart                  | —                                                         | BPC       | ?       | —         | ⏸️ → migration GCP                          |
| LCL       | EasyPro                   | —                                                         | BPC       | ?       | —         | ⏸️ → migration GCP                          |
| **TOTAL connu** | | | | **112 vCPU** | **256 vCPU** | **= 368 vCPU · + clusters ? à quantifier** |
