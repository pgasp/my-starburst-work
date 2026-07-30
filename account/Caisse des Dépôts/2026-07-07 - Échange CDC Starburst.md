# Échange CDC <> Starburst

**Date :** 2026-07-07 · 16h–17h (CEST)
**Format :** Teams
**Chorus :** [Meeting insights](https://mail.google.com/mail/u/#inbox/19f3d2df2a8e5d16)

## Participants

| Nom | Société | Rôle |
|---|---|---|
| Guillaume Charrasse | Caisse des Dépôts | Sponsor / interlocuteur principal |
| Cyrus Farokhinia | Caisse des Dépôts | — |
| Djaffar Belaid | Caisse des Dépôts | Big Data Specialist |
| Pascal Gasp | Starburst | SA |
| Sacha Bertrand | Starburst | SDR |
| Thierry Salmon-Legagneur | Starburst | AE |

## Action Items

- [ ] **Sacha** — Envoyer la liste de points d'information pour l'analyse ROI
- [ ] **Sacha** — Coordonner le second meeting début septembre
- [ ] **CDC (Jafar + Thibaud)** — Fournir métriques CPU, RAM et usage services Cloudera
- [ ] **CDC (Jafar + Thibaud)** — Préparer données allocation ressources techniques et coûts infra
- [ ] **Starburst** — Préparer case studies clients + exemples ROI pour septembre

## Résumé

### Infrastructure actuelle
- 2 clusters Cloudera physiques avec **Impala** pour les requêtes interactives
- Upgrade en cours vers Cloudera **7.3.2 LTS**
- **Dataiku** pour l'AI/ML avec compute GPU sur **Outscale** (cloud souverain)
- Projet de natural language data assistant en développement
- Stack : Hadoop, Spark, MySQL, Tableau, Azure, Dremio

### Ce que Starburst a présenté
- **Trino** comme moteur SQL open source avec optimisations enterprise (cost-based optimizer, attribute-based access control)
- Data federation, cross-cloud analytics, data products, conversational AI avec propagation des droits
- Approche de migration **non-disruptive** : réutilisation du HDFS existant pour réduire l'empreinte compute Impala sans rupture
- Références citées : BNP, Arkéa, Crédit Agricole (migrations complexes, architectures hybrides)

### Intérêts exprimés par CDC
- Optimisation des coûts d'infrastructure
- Découplage compute / storage
- Stratégie de décommissionnement Cloudera potentiel
- Demande explicite d'une **analyse TCO complète** : coûts projet + maintenance + formation équipes
- Exploration en cours côté CDC : Trino testing + adoption Iceberg comme prérequis à la modernisation

### Prochaines étapes
- CDC fournit les métriques Cloudera (CPU, RAM, usage) pour permettre le sizing
- Second meeting début **septembre** : ROI/TCO concret, case studies, faisabilité
