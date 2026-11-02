# Crédit Agricole Group — POV Starburst

Mis à jour : 6 mai 2026

---

## Vue d'ensemble

Crédit Agricole Group Infrastructure Platform (**CAGIP **) opère la plateforme **Flexible Lakehouse (FLH)** — une offre managée basée sur Starburst, MinIO et Kubernetes, proposée comme service aux entités du groupe. C'est le point d'entrée central de Starburst dans le groupe.

**30 clusters Kubernetes déployés** (24 FLH production, 6 MinIO), 20 en production active. Starburst est dans le stack technologique recommandé par le groupe (aux côtés de Spark, MinIO, Synapse).

La dynamique actuelle est forte : plusieurs entités stratégiques (EDFG, Assurance, Egypt, CACIB, CMI) arrivent simultanément à maturité en 2026. Le cycle de montée en puissance prévu est **juin → décembre 2026**.

---

## Contacts Clés

### CAGIP / Kajip (plateforme)

| Nom | Rôle | Contact |
|---|---|---|
| **Gilles Barthe** | Lead CAGIP / FLH — principal interlocuteur Starburst | — |
| **Mohamed Biyan** | Ingénieur FLH dédié Starburst (full-time) | — |
| **Tarek** | Nouveau renforts équipe — arrivée 11 mai 2026 | — |
| Benjamin XAMBO | CA-GIP Data Platform | — |
| Eric PETIT | CA-GIP | — |
| Jerome DOUSSOT | CA-GIP | — |
| Sonia DUPONT | CA-GIP (prestataire) | — |
| **Arnaud de Valois** | EDFG / CASA — Data Marketplace | — |

### Entités

| Nom | Entité | Rôle | Sujet |
|---|---|---|---|
| **François Painlong** | CACIB (CASA) | Responsable Programme ESG IT | ESG data federation |
| Didier Dédé | CACIB | Architecte Technique | ESG architecture |
| **Tamer Anna** | CA Egypt | CTO (ex-HSBC) | FLH déploiement |
| Mohamed Elnaga / Elganadar | CA Egypt | Architecte | RFP technique |
| Eslam Asfour | Infatechs | Partenaire intégrateur Egypt | Présentation RFP |
| Mostafa | Infatechs | Technique | Préparation démo |
| Benoît Lecadre | Compliance | — | Migration Trino → Starburst |
| Joël Descônes | Compliance | — | Migration Trino → Starburst |
| Jean Philippe Dallaire | CASSI | — | Cluster prêt à démarrer |
| Vincent Orban | CMI | — | Early stage |
| Aurélien Couder | CMI | — | Early stage |
| Angèle | CA Assurance | PS engagement | 10-20 jours PS demandés |

---

## Plateforme FLH — État Actuel

| Dimension | Détail |
|---|---|
| Produit | Starburst Enterprise Platform (SEP) + MinIO sur K8s |
| Clusters | 30 total : 24 FLH production, 6 MinIO, 4 internes CAGIP |
| Déploiement standard | 3 environnements par entité : Dev / Pre-prod / Prod |
| Licence actuelle | ~300 vCPU — Stargate inclus dans les 300 premiers |
| Évolution licence | Migration vers tier **Agentic** en cours (procurement) |
| Version cible | **4.8.0** (AIDA disponible) |
| Prochaine étape contractuelle | Amendement contrat en mai — formalisation périmètre + termes |
| Infrastructure | On-prem (Clichy, Marcoussi, Diderot DC) + GCP + AWS |
| Migration | Clusters Trino existants → Starburst au fil des priorités métier |

---

## Projets Actifs par Entité

### 1. EDFG / Data Marketplace (CASA) — 🔴 Stratégique

**Arnaud de Valois** pilote l'initiative EDFG : place de marché de données inter-entités du groupe basée sur des data products et contrats de données.

- Architecture : chaque entité déploie son cluster Starburst → expose des data products → consommés via le marketplace EDFG avec contrats formels et propagation automatique des droits
- Stargate : fédération cross-cluster (GCP, AWS, on-prem) avec souveraineté des données
- Workshops hebdomadaires en cours depuis avril 2026
- **Démo semaine du 11-13 mai** avec Arnaud
- Risque concurrent : Denodo évalué par Fortis pour un projet Data Marketplace similaire

### 2. CA Assurance — 🔴 Deadline fin 2026

- 50 domaines de données identifiés, structure organisationnelle complexe
- Accenture mène l'implémentation (risque de transfert de connaissance)
- **10-20 jours de PS Starburst demandés** par Gilles (à Gauthier) — phases mai-juin + déploiement complet septembre
- Déploiement GCP nécessaire pour la démo → **bloquant : accès GCP + licence LLM**
- LDAP/cert issue résolu (avril)
- Deadline go-live : fin 2026 avec pression executive forte

### 3. AI Demo — 🔴 29 mai 2026 (23 jours)

- **Mohamed** prépare une démo agent conversationnel / AIDA pour un événement interne CAGIP
- Audience : 100-200 stakeholders (architectes, chefs de projet, métiers)
- **Bloquant critique** : accès GCP + licence LLM interne non sécurisés à ce jour
- Framing : "expérimentation" (pas PoC) pour conformité licences
- Pascal doit coordonner avec Mohamed sur le contenu et l'infra

### 4. CA Egypt (CAE) — 🟡 Opportunité active

- **RFP data lake 2024-2026** : infrastructure, gouvernance, IFRS 9, décommissionnement legacy
- Stack groupe explicitement référencé dans l'appel d'offre : Spark, MinIO, **Starburst**, Synapse
- Partenaire intégrateur : **Infatechs** (Eslam, Mostafa)
- Compétiteurs : **Denodo** (principal), Dremio
- Volume : 25-30 TB aujourd'hui, +7 TB/an
- Sizing minimum : 1 coordinator + 3 workers (16-32 cores) ; scale possible jusqu'à 6 nodes
- Présentation CA Egypt 21 avril : 28 participants (DSI, CTO, CSO) — forte dynamique
- Suivi technique 29 avril avec Tamer Anna + Mohamed Elnaga
- Org structure non clarifiée : Egypt sous CASA, BPI ou autre ? Impact sur contrat et licences

### 5. CACIB — ESG Data — 🟡 Early stage

- **François Painlong** (Responsable Programme ESG IT) + Didier Dédé
- ESG data fragmentée : risk, finance, RSE — pas de gouvernance unifiée
- Fournisseurs externes (S&P, True Cost, Bloomberg) intégrés manuellement
- Positionnement : fédération ESG cross-sources via Starburst + EDFG marketplace
- Prochaine étape : synchronisation avec Gilles/EDFG → user club juin 9

### 6. Compliance — 🟡 Migration

- Cluster Trino existant → migration Starburst
- Contacts : **Benoît Lecadre**, **Joël Descônes**
- Réunion Pascal + Thierry avril 10

### 7. CATS — Data AI Studio — 🟡 Restart

- Intégration DataIQ + plateforme FLH
- Delivery fin mai / juin
- Pilot 2025 réussi, projet temporairement mis en pause, relancé

### 8. KSIB (Singapore) — 📋 Intérêt

- Demande de cluster confirmée
- Gilles à coordonner

### 9. CMI — 📋 Early stage

- Vincent Orban, Aurélien Couder — discussions très préliminaires

### 10. LCL — 📋 Interest

- Stratégie cloud, exigences de réversibilité — early stage

---

## Architecture Technique FLH

```
Entité A (GCP)          Entité B (On-prem)        Entité C (AWS)
  Starburst ←——————— Stargate ———————→ Starburst
  Data Products           ↕               Data Products
                    EDFG Marketplace
                  (Contrats + Droits)
                          ↕
              MinIO (stockage objet, Iceberg)
                          ↕
                   AIDA (NLQ / agent conversationnel)
```

- **Compute** : K8s (GKE ou IaaS+KDP) — OpenShift sur GCP écarté
- **Storage** : MinIO + Apache Iceberg (open formats)
- **Sécurité** : RBAC/ABAC, row-level security, data masking, LDAP, Ranger
- **AI** : AIDA (version 4.8.0+), agent conversationnel sur data products fédérés
- **Observabilité** : Splunk + Elastic

---

## Événements & Échéances

| Date | Événement | Owner | Statut |
|---|---|---|---|
| 11-13 mai 2026 | Démo EDFG/CASA avec Arnaud de Valois | Pascal + Gilles | À préparer |
| 11 mai 2026 | Arrivée Tarek dans l'équipe CAGIP | Gilles | Confirmé |
| 29 mai 2026 | **Démo AI interne CAGIP** (100-200 stakeholders) | Mohamed + Pascal | 🔴 GCP + LLM bloquants |
| 9 juin 2026 | **User Club** — Maison des Centraliens, Paris (après-midi) | Gilles + Thierry | Confirmation en cours |
| Juin 2026 | **PI Planning** CAGIP — roadmap juin → septembre | Gilles | Planifié |
| Sept. 2026 | Go-live CA Assurance (objectif) | Gilles + Accenture | Objectif |
| Sept. 2026 | Finalisation amendement contrat + évolution licences | Thierry + Gilles | En cours |

---

## Action Items Ouverts

| Owner | Action | Urgence |
|---|---|---|
| **Pascal + Mohamed** | Sécuriser accès GCP + licence LLM pour la démo du 29 mai | 🔴 Critique |
| **Pascal** | Contacter landing zone teams pour ouverture des flows réseau GCP | 🔴 Critique |
| **Pascal + Mohamed** | Préparer 2-3 architectures GCP (GKE vs IaaS+KDP) | 🔴 Avant 29 mai |
| **Thierry** | Confirmer participation Pascal à l'événement interne 29 mai avec Gilles | 🔴 Immédiat |
| **Pascal** | Préparer démo EDFG/CASA pour semaine 11-13 mai avec Arnaud | 🔴 Cette semaine |
| **Gilles** | Initier amendement contrat avec Starburst + Minayo (mai) | 🟡 Mai |
| **Gilles** | Lancer 2ème vague de collecte des besoins des entités | 🟡 Mai |
| **Gilles** | Suivre Angèle (CA Assurance) sur engagement PS (séniorité + livrables) | 🟡 Mai |
| **Gilles** | Confirmer présentation juin 9 à Thierry (user club) | 🟡 Mai |
| **Gilles** | Contacter Damien Payusson + Sabrina Briand (CATS/Caisse d'Épargne) | 🟡 En attente |
| **Thierry** | Suivre CA Egypt — post meeting 29 avril avec Tamer Anna | 🟡 En cours |
| **François Painlong** | Se synchroniser avec Gilles/EDFG sur le sujet ESG CACIB | 📋 À initier |

---

## Concurrents Identifiés

| Entité | Concurrent | Contexte |
|---|---|---|
| CA Egypt | **Denodo** (principal), Dremio | Infatechs présente plusieurs solutions |
| Fortis (BNPP) | **Denodo** | Data Marketplace — à surveiller comme signal marché |
| CA Assurance | **BigQuery** | Accenture pousse GCP/BigQuery |
| CA General (CMTP) | Migration 2027 | Timeline longue |
| Personal Finance | **Dremio** | Déjà déployé selon notes CA Egypt |

---

*Préparé par Pascal Gasp — SE South EMEA, Starburst Data*  
*Sources : notes de réunion CAGIP oct. 2025 → avr. 2026 (13 notes) + entités CACIB, CAE, CASA, CATS*
