# Crédit Agricole — Context
_Consolidé : 2026-07-29 — 7 fichiers traités_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[Credit Agricole.md]]
- **ARR** : $147,168 → [[Credit Agricole.md]]
- **Fin contrat** : 30 nov. 2028 → [[Credit Agricole.md]]
- **SFDC** : [CAGIP / Lakehouse](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000006ZglhYAC/view) → [[Credit Agricole.md]]
- **Pipeline** : $185k EDFG + $23,998 PS. Amendement Agentic tier en cours → [[Credit Agricole.md]]

## Dernière interaction
- 2026-07-29 — [[2026-07-29 - Demo Starburst RADAR CACIB ISAP.md]] (CACIB)
- Demo hot/cold RADAR pour architectes ISAP Singapore — reçue très positivement. Q&A dense : vues matérialisées, concurrence, fault tolerance, small files. Data Product + AIDA démontrés. Next step : hands-on → sandbox → POV, à intégrer au PI planning CAGIP fin septembre/début octobre 2026.
- 2026-07-02 — [[2026-07-02 - CA Egypt OF Comparatif IDC vs InfaTech.md]] (CAE)
- 2026-07-01 — [[2026-07-01 - REX PoV AIDA CAGIP - Tech.md]]

## Open Action Items

### CACIB ISAP
- [ ] **Thierry** — Reprendre contact début septembre avec Gilles + CACIB/ISAP pour planifier POC dans le prochain PI CAGIP (fin sept / début oct 2026) → [[2026-07-29 - Demo Starburst RADAR CACIB ISAP.md]]
- [ ] **Gilles** — Connecter Jean-Philippe Dallaire (Data Factory CAGIP) au processus de planification POC → [[2026-07-29 - Demo Starburst RADAR CACIB ISAP.md]]
- [ ] **Thierry / Pascal** — Proposer session hands-on / sandbox pour CACIB (Christophe + Singapore) avant démarrage POV → [[2026-07-29 - Demo Starburst RADAR CACIB ISAP.md]]
- [ ] **Pascal** — Stabiliser la démo AIDA (problèmes réseau warpspeed2 en fin de session) → [[2026-07-29 - Demo Starburst RADAR CACIB ISAP.md]]

### CA Egypt
- [ ] CAE — Run `ANALYZE` on all test tables → [[2026-06-22 - Cluster Sizing Recommendation (EN).md]]
- [ ] CAE — Raise QPS limit above 40 (SEP default) → [[2026-06-22 - Cluster Sizing Recommendation (EN).md]]
- [ ] CAE — Verify average file size : target 64–512 MB → [[2026-06-22 - Cluster Sizing Recommendation (EN).md]]
- [ ] CAE — Set coordinator K8s pod to 32 vCPU / 128 GB RAM → [[2026-06-22 - Cluster Sizing Recommendation (EN).md]]
- [ ] **Thierry** — Confirmer choix partenaire CA Egypt (IDC vs InfaTech) — OFs expirés 31 juillet 2026 → [[2026-07-02 - CA Egypt OF Comparatif IDC vs InfaTech.md]]
- [ ] **Thierry** — Relancer Mohamed Gad Elnaggar (ca-egypt.com) sur timeline décision comité achat → [[2026-07-02 - CA Egypt OF Comparatif IDC vs InfaTech.md]]

### CAGIP
- [ ] **Gilles** — Initier amendement contrat + évolution licences 🟡 → [[2026-05-11 - Research Brief.md]]

## Contacts CACIB

| Nom | Rôle | Email |
|---|---|---|
| Christophe Jourdan | Enterprise Data Architect (CACIB Paris) | christophe.jourdan@ca-cib.com |
| Siva (SIVAPRAKASAM Sivakumar) | Lead technique ISAP Singapore | SIVAPRAKASAM.Sivakumar@cacib.com |
| Jean-Philippe Dallaire | Data Factory (CAGIP) — contact POC | — |

## Contexte technique
- Starburst embarqué dans FLH — partage ressources Kubernetes avec Spark et MinIO → [[Credit Agricole.md]]
- CAGIP : 40 clusters K8s (AFLASH), MinIO S3-compatible, DCs : Diderot de Lambert + Normandy 2 → [[2026-07-29 - Demo Starburst RADAR CACIB ISAP.md]]
- CACIB ISAP : SQL Server RADAR hébergé à "Clichy Markosic" (DC CACIB) — latence inter-DC à mesurer dans le POC → [[2026-07-29 - Demo Starburst RADAR CACIB ISAP.md]]
- CACIB ISAP : POC RADAR — pattern hot/cold validé (SQL Server hot + Iceberg cold + Starburst UNION ALL view) ; next step : POC sur infra CAGIP post PI planning oct 2026 → [[2026-07-29 - Demo Starburst RADAR CACIB ISAP.md]]
- Cible Stargate : 3 points de présence (AWS + GCP + OnPrem) — fédération cross-cluster → [[Credit Agricole.md]]
- Rush build juin → décembre 2026 — moment clé pour nouvelles licences → [[Credit Agricole.md]]
- CAGIP : POV AIDA v4.8.0 sandbox — Data Products Basel IV déployés → [[2026-05-21 - POV AIDA CAGIP - Note d'avancement.md]]
- CA Egypt : RFP data lake 8 ans — compétiteurs Boussma (Denodo) éliminé Cloudera → [[Credit Agricole.md]]
- CAE : cluster sizing — 3 workers recommandés, QPS limite à relever → [[2026-06-22 - Cluster Sizing Recommendation (EN).md]]
- CAE : deux OFs envoyés 25 juin 2026 — InfaTech (Q-17255, $520/vCPU, $878,360 total) vs IDC (Q-17254, $560/vCPU, $941,080 total) — expiration 31 juillet 2026 → [[2026-07-02 - CA Egypt OF Comparatif IDC vs InfaTech.md]]
- CAE : croissance vCPU contractualisée : 448 → 512 → 608 sur 3 ans (Jul 2026 → Jul 2029) → [[2026-07-02 - CA Egypt OF Comparatif IDC vs InfaTech.md]]

## Fichiers récents (30j)
[[2026-07-29 - Demo Starburst RADAR CACIB ISAP.md]], [[2026-07-02 - CA Egypt OF Comparatif IDC vs InfaTech.md]], [[2026-07-01 - REX PoV AIDA CAGIP - Tech.md]], [[2026-06-22 - Cluster Sizing Recommendation (EN).md]], [[2026-06-16 - FLH Suivi Projets.md]]
