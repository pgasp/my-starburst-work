le poi# Geodis — POV Starburst

Mis à jour : 6 mai 2026

---

## Contexte & Opportunité

Geodis est un client existant Starburst (SEP on-prem). Leader mondial du transport et de la logistique. Pascal est le SE référent depuis 2024, Thierry l'AE.

L'entreprise a un déploiement Starburst actif sur lequel plusieurs sujets techniques sont en cours, et une dynamique AI forte après le succès de l'AI Day du 4 novembre 2025.

## Project GDrive Location 
see [[https://drive.google.com/drive/folders/1-2bOagEVRejzKPKr7b8UPGXbUEigLC2A]]


---

## Plateforme Starburst chez Geodis

| Dimension | Détail |
|---|---|
| Produit | Starburst Enterprise Platform (SEP) — on-prem |
| Sécurité | Ranger Cloudera (pas l'image Ranger Starburst) |
| Stack data | Kafka + Confluent Cloud, NiFi, DataHub, DataLake, MongoDB Atlas, Spark, Hive, Flink, Dataiku |
| BI | Power BI, Qlik Sense |
| Connexion | Privacera (Ranger externe) en cours d'intégration — case 21489 |
| Data Products | ~60 développées sur la plateforme (mars 2024) |

---

## Sujets Techniques Ouverts

### 1. KEDA Auto-scaling 🔴 — REJETÉ PAR PRODUCT
- **Problème** : Geodis ne peut pas scaler dynamiquement en production → les requêtes en cours sont killées quand la file est vide
- **Statut** : [PI-1466](https://starburstdata.atlassian.net/browse/PI-1466) — **"For Later Consideration" P4** (5 mai 2026). Daniel Codeluppi (PM) confirme que le cas n'est pas couvert par le roadmap actuel.
- **FTE** : rejeté comme workaround — overhead inacceptable sur les requêtes BI (confirmé par Pascal)
- **Workaround restant à tester** : augmenter `gracefulShutdownExpirationTime` (proposé par Engineering, non encore évalué par Geodis)
- **Action** : Communiquer la décision à Hicham + proposer le workaround `gracefulShutdownExpirationTime`

### 2. Iceberg REST / Unity Catalog — CREATE TABLE bloqué (Case #22318) 🟡
- **Problème** : `CREATE TABLE` via Iceberg REST contre Databricks Unity Catalog échoue — Starburst/Trino injecte `write.parquet.compression-codec` même quand non spécifié ; Unity Catalog le rejette
- **Statut** : [ENG-3816](https://starburstdata.atlassian.net/browse/ENG-3816) — *"Engineering Spike: Test out Unity Iceberg REST Catalog for writes"* — **In Review**, sprint Connectors 2026-04-29, assigné Yuya Ebihara. Epic parent : ENG-5534 *"Write support for Unity Catalog Iceberg REST API"* — **H1 FY27**
- **Important** : INSERT/DELETE sur tables existantes fonctionnent ✅ — seul CREATE TABLE est bloqué
- **Workaround** : créer les tables depuis Databricks, écrire depuis Starburst
- **Pas de FR à créer** — déjà tracké en interne
- **À faire** : poster note interne sur case #22318 + informer Hicham + reporter à Korbi au prochain 1:1

### 3. Iceberg V3 ✅
- **Statut** : Livré — disponible depuis novembre 2025

### 3. Privacera (Ranger Externe) 🟡
- **Case** : 21489 ouvert par Hicham (fév. 2026)
- **Contexte** : Problème déjà rencontré sur version précédente, complexité ajoutée par connexion Ranger externe (Privacera)
- **Suivi** : Wojciech Biela (Engineering) en copie

### 4. Portal Query Editor UI 🟡
- **Problème** : Logout immédiat du Query Editor dans le portal (Basic et NoAuth)
- **Signalé par** : Saravanan Prasadh (onboarding engineer Starburst) — avr. 2026, cc Pascal
- **Workaround** : DBeaver fonctionne

---

## Événements & Historique Clés

| Date | Événement |
|---|---|
| Mars 2024 | Sur site HQ Levallois — 60 Data Products sur la plateforme, conversion équipes BI vers Big Data |
| Mars 2024 | Retour d'expérience Geodis / SNCF Connect — partage de best practices |
| Janv. 2025 | Weekly Catchup — benchmarks sizing workers (D16s / E16ds / D32ds avec FTE) |
| Janv. 2025 | Discussion Warpspeed + Galaxy — tests envisagés avant renouvellement mars 2025 |
| Mars 2025 | Renouvellement licence |
| Juil. 2025 | Thread Keda & Iceberg V3 — escalade Produit |
| **4 nov. 2025** | **AI Day Geodis** — Pascal présente "Data without borders: Distributed analytics for high-performance AI" à ~100 collaborateurs (GM, Business Line owners). Succès. Follow-up avec WW VP Architecture sur roadmap + nouveaux use cases |
| Fév. 2026 | Case 21489 Privacera ouvert par Hicham |
| Mars 2026 | Hicham relance sur KEDA — sans réponse |
| Avr. 2026 | Bug Portal Query Editor signalé (Saravanan) |

---

## Contacts

| Nom | Rôle | Email |
|---|---|---|
| **Hicham GUELAI** | Data/IT Tech Lead | hicham.guelai.ext@geodis.com |
| **Delio AMATO** | Data (présent lors des sessions sur site) | delio.amato@geodis.com |
| **WW VP Architecture** | Sponsor stratégique post-AI Day | À identifier |
| **Thierry Salmon-Legagneur** | AE Starburst | thierry.salmonlegagneur@starburstdata.com |
| **Wojciech Biela** | Engineering Starburst (support Privacera) | — |
| **Saravanan Prasadh** | Onboarding Engineer Starburst | saravanan.prasadh@starburstdata.com |

---

## Opportunités

### Expansion post-AI Day
- Depuis novembre 2025, la direction Geodis a un intérêt clair pour les use cases AI sur Starburst
- Nouveaux use cases identifiés avec le WW VP Architecture — à concrétiser
- Piste : AIDA (agent conversationnel) sur les Data Products existants

### Warpspeed / Galaxy
- Tests discutés en janv. 2025 avant le renouvellement — statut inconnu
- À remettre sur la table si la direction AI pousse vers le cloud

---

## Action Items

| Owner | Action | Urgence |
|---|---|---|
| **Pascal** | Relancer Engineering/Product sur KEDA — donner ETA concret à Hicham | 🔴 En retard |
| **Pascal** | Confirmer ETA Iceberg V3 à jour | 🟡 |
| **Pascal** | Suivre case 21489 (Privacera) avec Wojciech | 🟡 |
| **Thierry** | Identifier et recontacter WW VP Architecture post-AI Day — concrétiser les use cases AI | 🟡 |
| **Pascal + Thierry** | Qualifier opportunité AIDA sur les 60 Data Products Geodis | 🟡 |

---

## Consommation Licence (L-3263 + L-3537)

_Données extraites le 2026-06-02_

### Consommation mensuelle combinée

| Mois | L-3263 (h) | L-3537 (h) | Total (h) |
|---|---|---|---|
| 2025-03 | 22,238 | — | 22,238 |
| 2025-04 | 98,761 | — | 98,761 |
| 2025-05 à 09 | *n/d* | — | *manquant* |
| 2025-10 | 24,711 | 37,013 | 61,724 |
| 2025-11 | 123,821 | 107,908 | 231,730 |
| 2025-12 | 186,824 | 124,521 | 311,346 |
| 2026-01 | 168,726 | 122,599 | 291,326 |
| 2026-02 | 154,052 | 113,673 | 267,726 |
| 2026-03 | 171,521 | 134,436 | 305,957 |
| 2026-04 | 168,926 | 124,134 | 293,061 |
| 2026-05 | 219,664 | 131,130 | **350,794** |

### Analyse An 1 (mars 2025 → mars 2026)

- **Contracté** : 3,374,400 h
- **Consommé** (données visibles, hors mai–sep 2025) : ~1,590,000 h — **~47%**
- Les 5 mois manquants (mai–sep 2025) semblent nuls ou très faibles
- → Large sous-consommation — vérifier clause rollover (13–20% selon contrat)

### Projection An 2 (mars 2026 → mars 2027)

- **Contracté** : 3,711,840 h → besoin de ~309,000 h/mois
- **Taux actuel** (avr. + mai 2026) : ~322,000 h/mois
- → Tendance légèrement **au-dessus** du contracté — risque d'overage si mai se confirme
- Mai 2026 à 350,794 h = **record de consommation** — à surveiller

---

## Sources

| Source | Lien |
|---|---|
| Thread Keda & Iceberg V3 (juil. 2025 → mars 2026) | [Gmail](https://mail.google.com/mail/u/#inbox/19830f572cd9a7eb) |
| Meet R&D - Starburst Deployment (déc. 2025 / fév. 2026) | [Gmail](https://mail.google.com/mail/u/#inbox/19c76bf1c23de861) |
| Notes sur site HQ Levallois mars 2024 | [Google Drive](https://docs.google.com/document/d/1-V_3jWYY1S9jDTlXAC4yoLV_hWpfXzCsfXaqOxsUKZg) |
| Weekly Catchup janv. 2025 | [Google Drive](https://docs.google.com/document/d/1e1P9d1OVLtfGFZYxP4lMEkOETjPHTcCCip90-fXN-Ek) |
| Slack AI Day (allstars-emea, 4 nov. 2025) | [Slack](https://starburstdata.slack.com/archives/C01B8KY0997/p1762273626256329) |

---

*Pascal Gasp — SE South EMEA, Starburst Data*
