
## Projets connexes actifs

### MarTech / Adobe Analytics (🔴 Actif)

Projet groupe sponsorisé par **Thierry Laborde** (C-suite BNPP) : déploiement d'Adobe Analytics SaaS sur Azure pour la gestion de campagnes marketing à travers les entités.

- **Rôle de Starburst** : data gateway entre Adobe (Azure externe) et les données internes BNPP via JDBC over HTTPS avec mTLS
- **Architecture validée** : Starburst coordinator → Apigee (reverse proxy mTLS) → Adobe via Private Link
- **Entités ciblées** : Fortis, BNL, BCNA, BCEF, Cardif, Personal Finance
- **Volumes** : 2M clients (Fortis), 8-10M (BCEF), + BNL/BCNA ; campagnes 10K à 10M lignes
- **Contrainte sécurité** : CDF (cybersec BNPP) exige mTLS — aucun accès direct DB depuis système externe autorisé
- **Statut** : Documentation mTLS/Apigee envoyée le 28 avril ; validation sécurité CDF + revue architecture ITJ en cours chez Dominique DO

### Professional Services BCEF IT

Pierre BAJAC (BCEF IT, Squad Socles Data) a confirmé 2 SOW en mars 2026 :

| SOW | Objectif |
|---|---|
| SOW 1 — Architecture Assessment + Perf. Optimization | Sécuriser migration DH V1 → DH V2 ; audit usages BCEF QaaS ; recommandations + accompagnement |
| SOW 2 — Data Product Advisory | Stratégie Data Products + Self Service BI/IA ; isolation des workloads ; rôle DBA Starburst ; Starburst + Tableau |

### Fortis — Risque Denodo (⚠️ À surveiller)

Fortis (entité BNPP) évalue **Denodo** pour un projet Data Marketplace, alors qu'ils ont déjà Starburst (migration Hadoop). Thierry a alerté les équipes PA3i pour contre-attaquer via le positionnement AI/Data Products. Interlocuteurs : **Dominique DO** et **Xuan-Son NGUYEN** (CTO AI & IT Innovations, +336 81 68 16 12).

### Migration BNP Paribas Pologne

Migration Hadoop → Object Storage + Starburst + Airflow. Coordination via PA3i. Cyrille DUPUYDAUBY en attente de clarification sur l'accès DMZR.