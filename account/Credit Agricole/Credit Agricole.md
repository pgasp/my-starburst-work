# Crédit Agricole — Fiche compte
_Mise à jour : 2026-05-20_

## Contrat actif

| Champ | Valeur |
|---|---|
| **Statut** | ✅ Abonnement actif |
| **Type de licence** | Starburst Enterprise Platform (SEP) |
| **ARR** | $147,168 |
| **TCV** | $441,504 |
| **Durée** | 36 mois |
| **Début** | 1 déc. 2025 |
| **Fin** | 30 nov. 2028 |
| **Renouvellement** | Nov. 2028 |
| **SFDC** | [CAGIP / Lakehouse](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000006ZglhYAC/view) |

**Amendement en cours** (mai 2026) — migration vers tier Agentic (procurement).
**Pipeline** : $185k EDFG + $23,998 PS. AE : Thierry Salmon-Legagneur.

---

## Architecture plateforme FLH (source : Gilles Barthe, 31 mars 2026)

### État actuel
| Type | Nombre | Détail |
|---|---|---|
| **Total clusters Kubernetes** | ~30 | Ensemble de la plateforme |
| **Clusters FLH** | 24 | 4 internes CA-GIP + 20 métier |
| **Clusters MinIO** | 5-6 | Séparés du FLH |

- **Starburst est embarqué dans FLH** — partage les ressources Kubernetes avec Spark et MinIO. Pas encore de cluster Starburst dédié.
- Clusters existants : majoritairement Trino. Migration progressive vers Starburst business par business. Nouveaux clusters livrés avec Starburst dès maintenant.
- SI CA réparti sur **3 zones** : AWS, GCP, OnPrem.
- Migration MinIO → IStore obligatoire (MinIO open source abandonné).

### Cible stratégique
- **Stargate en 3 points de présence** : 1 AWS + 1 GCP + 1 OnPrem — socle fédération cross-cluster pour EDFG et les entités
- **Cluster Starburst dédié** par entité majeure (ex. CASA) quand les usages Stargate montent — séparation ressources Kubernetes pour éviter compétition Spark/Starburst
- Objectif : fédération = no data movement, éviter triplication de la donnée entre les 3 zones
- Gilles : *"À un moment ou à un autre il va falloir acheter des licences... il faut qu'on répète ce contrat, il est limite"*
- **Rush build juin → décembre 2026** — moment clé pour les nouvelles licences

---

## Entités actives

### CAGIP (plateforme centrale)
- Phase : Data Products + AIDA (v4.8.0 sandbox)
- Champion : **Gilles Barthe** (lead FLH). Opérationnel : **Mohamed Biyan** (full-time Starburst). Renfort : **Tarek** (depuis mai 2026)
- Urgence : démo AIDA 29 mai (100-200 stakeholders) — bloquants GCP + LLM non levés
- Prochain jalon : [2026-05-29] démo AIDA agent conversationnel

### EDFG / CASA (data marketplace)
- Phase : workshops hebdomadaires depuis avril 2026
- Champion : **Arnaud de Valois** (Data Marketplace, CASA)
- Stargate cross-cluster = différenciateur clé vs Denodo
- Prochain jalon : [2026-06-09] User Club — Maison des Centraliens, Paris

### CA Egypt (RFP actif)
- Phase : RFP data lake plateforme 8 ans (IFRS 9, gouvernance, legacy)
- Champion : **Tamer Hanna** (CTO). Intégrateur favori : **Infatechs** (Eslam, Mostafa)
- Compétiteurs : Boussma (Denodo + Informatica, toujours en lice), Cloudera (éliminé)
- Sizing : 3 workers. T-shirt sizing + scénarios 3 ans à produire
- Prochain jalon : [2026-06-08] revue conjointe. Décision procurement juin-juillet 2026

### CA Assurance
- Phase : implémentation — 50 domaines, go-live fin 2026
- Risque : Accenture pousse BigQuery/GCP
- Bloquant partagé GCP + LLM (transverse avec CAGIP)
- 10-20 jours PS demandés (phases mai-juin + sept)

### CACIB (ESG)
- Phase : early stage — ESG data fédération cross-sources
- Contact : **François Painlong** (Responsable Programme ESG IT)
- Prochain jalon : User Club 9 juin via Gilles/EDFG

---

## Contacts clés

| Nom | Rôle | Entité |
|---|---|---|
| **Gilles Barthe** | Champion — PO Flexible Lakehouse | CAGIP |
| **Mohamed Biyan** | Data Architect — opérationnel Starburst | CAGIP |
| **Tarek** | Renfort FLH (depuis mai 2026) | CAGIP |
| **Arnaud de Valois** | Data Marketplace | EDFG / CASA |
| **Tamer Hanna** | CTO | CA Egypt |
| **Ahmed Talaat** | ahmed.talaat@ca-egypt.com | CA Egypt |
| **François Painlong** | Responsable Programme ESG IT | CACIB |
| **Thierry Salmon-Legagneur** | AE Starburst | Starburst |
| **Pascal Gasp** | SA Starburst | Starburst |

---

## Documents Google Drive

- [Credit-Agricole-AO-Starburst Presentation](https://docs.google.com/presentation/d/19gBT7U3otZwzwm66ehXXNNF7RNpnZQvEOLs4GYsJ_mE) — Réponse Appel d'Offre
- [Starburst Presentation - CA](https://docs.google.com/presentation/d/1x3iy_MumwWKM5OTd0EvstSqcjzPYdmKv2uHbgLKRJKg) — Présentation technique CA
- [RFP Starburst Presentation](https://docs.google.com/presentation/d/1Bj9DJNQdYuiQrurF_uRNmR1JOSET2XViEgRWl7lrTWs) — Version transmise avr. 2026
- [2026-09-02 - POC Validation CACIB RADAR](https://drive.google.com/file/d/1oxKXQsO8UJRVhboeazJqSZJKa-vT4zaR/view) — Restitution POC RADAR (Drive : Clients/Credit Agricole/CACIB/RADAR)
- [2026-05-20 - Account Plan - Credit Agricole](https://drive.google.com/file/d/1UcdOoFHbbvklR0n-QiSFtdcqV9QoOicZ/view) — Account plan (Drive : secondbrain/account/Credit Agricole)
