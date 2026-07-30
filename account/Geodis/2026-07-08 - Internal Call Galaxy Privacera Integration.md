# Internal Call — Geodis Galaxy Move / Privacera Integration
_2026-07-08_

## Attendees
- Pascal Gasp (SA South EMEA)
- Christophe Xavier (AE) — christophe.xavier@starburstdata.com
- David Azaria (PM) — david.azaria@starburstdata.com
- Korbi Zollner (Manager SA) — korbi.zollner@starburstdata.com
- Zachary Hanson (Senior PM, Product) — zachary.hanson@starburstdata.com

## Action Items

- [ ] **Pascal** — Confirmer la région Azure exacte requise par Geodis → [[_context.md]]
- [ ] **Pascal** — Initier avec Geodis la discussion sur l'API-based policy sync (pas d'intégration native Privacera) → [[_context.md]]
- [ ] **Pascal** — Engager Hicham Guelai (architecte) pour évaluer la faisabilité du pattern d'intégration API-based
- [ ] **Pascal** — Slack David séparément sur l'idée marketplace / multi-cluster policy push design
- [ ] **Pascal** — Follow up David sur le messaging à présenter au client
- [ ] **Christophe** — Poursuivre la discovery et structurer le motion Galaxy (expansion internationale + migration workloads comme business case)
- [ ] **David / PM** — Évaluer si le besoin est suffisamment fort pour justifier exploration approfondie ; penser à un modèle long terme policy-engine-agnostic sync

## Meeting Summary

- Geodis souhaite migrer vers Galaxy depuis plusieurs années — objectif : réduire la charge opérationnelle (SaaS-oriented)
- Architecture cible Geodis : Databricks (processing) + Iceberg + Starburst comme couche d'accès BI/consommation
- **Bloquant principal : Privacera** — standardisé après évaluation Ranger/Immuta, agit comme couche de sécurité centralisée cross-outils
- Pas d'intégration native Galaxy–Privacera aujourd'hui ; tendance produit = s'éloigner de Privacera, pas d'y investir davantage
- **Voie retenue** : intégration API-based (Privacera = system of record, sync vers BIAC API Galaxy) — comparable au travail exploré avec Immuta ; encore exploratoire, non productisé
- Footprint Azure Galaxy : limité — Europe = West Europe (NL) + Frankfurt — régions US Azure également disponibles ; région exacte Geodis à confirmer
- Timeline commerciale : Christophe veut conclure quelque chose dans l'année fiscale, pas dans 1-2 ans
- Conclusion : pas d'engagement native Privacera — oui à continuer la discussion sur l'API-based sync — pas d'overpromising au client

## Contexte technique détaillé

### Architecture Geodis actuelle
- On-prem Starburst sur Azure (migration depuis Cloudera en cours)
- Databricks pour le data engineering, Starburst pour la couche BI/consommation
- Déploiement multi-régions envisagé : Europe, US, potentiellement APAC — clusters régionaux, pas un cluster cross-région partagé

### Privacera — Pourquoi c'est structurant
- Choisi après évaluation Ranger/Immuta — s'intègre à l'ensemble de leur environnement, pas seulement Starburst
- Databricks Privacera connector : GA, certifié — argument concurrentiel direct si Starburst ne ferme pas le gap
- Risque : Geodis signé Privacera récemment — peu probable qu'ils changent de direction à court terme

### Option API-based policy sync
- Privacera reste system of record
- Sync/mapping des policies vers les APIs ABAC/RBAC Galaxy
- Comparable à l'approche explorée avec Immuta
- Pas encore productisé — voie la plus réaliste sans native integration
- Prérequis business case : ACV significatif + pipeline plus large + signal marché répété

### Galaxy Azure — Footprint
- Europe : West Europe (Amsterdam/NL), Frankfurt
- US : plusieurs régions Azure disponibles
- **Région exacte requise par Geodis : non confirmée — homework prioritaire**

## Risques et questions ouvertes
- Quelle région Azure exacte Geodis requiert-elle ?
- Quel ACV potentiel et valeur pipeline globale ?
- Geodis accepterait-il un modèle API-sync ou exige-t-il une intégration native ?
- Effort d'implémentation de la couche sync ?
- Probabilité que Geodis change de direction sur Privacera à court terme ?
