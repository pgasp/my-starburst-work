# Questionnaire Discovery — Offload Teradata vers Starburst

_Pascal Gasp · Starburst Data · [MOIS ANNÉE]_
_À compléter par [Nom] — BNP Paribas PA3i_

---

[Prénom],

Suite à notre échange du [DATE], voici le questionnaire de discovery pour cadrer le Business Value Assessment (BVA). L'objectif : comprendre votre environnement Teradata actuel pour (1) identifier les workloads que Starburst peut prendre en charge, (2) dimensionner l'architecture cible on-premise et (3) construire un TCO comparatif chiffré — dans le cadre de votre mandat de réduction des coûts data de -30% d'ici 2030.

Pas d'inquiétude si certaines réponses sont approximatives — une fourchette vaut mieux qu'un blanc. Retournez-le à pascal.gasp@starburstdata.com quand vous avez les éléments.

---

## 1. Infrastructure Teradata actuelle

**1a. Version Teradata déployée ?**
- [ ] Teradata 14.x
- [ ] Teradata 15.x
- [ ] Teradata 16.x
- [ ] Teradata 17.x
- [ ] Teradata 20.x (Vantage)
- [ ] Autre / incertain : _______________

**1b. Modèle de déploiement :**
- [ ] On-premises — appliance physique Teradata (modèle : _______)
- [ ] On-premises — serveurs x86 commodity (Teradata on VMware / baremetal)
- ~~[ ] Cloud — Teradata Vantage on AWS / Azure / GCP~~ — _N/A (BNPP on-prem exclusivement)_
- ~~[ ] Vantage as a Service (ClearScape Analytics Cloud)~~ — _N/A (BNPP on-prem exclusivement)_
- [ ] Hybride (préciser) : _______________

**1c. Topologie du système — renseigner par type de nœud :**

_(Si plusieurs systèmes Teradata, dupliquer ce tableau par système.)_

| Composant | Détail |
|---|---|
| Nombre de nœuds (AMPs) | |
| vCPUs / nœud (ou nombre d'AMPs total) | |
| RAM / nœud (GB) | |
| Capacité disque totale (To brut) | |
| Espace effectivement utilisé (To) | |
| Modèle appliance (ex. TD-6800, TD-2800, Intelliflex) | |

**1d. Fin de support contractuelle Teradata (si connue) :**

> Date : _______________

---

## 2. Modèle de licensing et coûts

_Ces informations sont la donnée ROI #1. Une fourchette suffit — l'objectif est d'évaluer le potentiel d'économie, pas un audit comptable._

**2a. Modèle de licensing actuel :**
- [ ] Licence perpétuelle (achat one-shot + maintenance annuelle)
- ~~[ ] BYOL (Bring Your Own License) sur cloud~~ — _N/A (BNPP on-prem exclusivement)_
- [ ] TCORE (licences à la consommation par cœur)
- ~~[ ] Vantage as a Service (abonnement SaaS)~~ — _N/A_
- [ ] Inclus dans un contrat global / difficile à isoler
- [ ] Incertain : _______________

**2b. Coût de licence / subscription Teradata annuel :**
- [ ] Moins de 200 k€ / an
- [ ] 200 k€ à 500 k€ / an
- [ ] 500 k€ à 1 M€ / an
- [ ] 1 M€ à 3 M€ / an
- [ ] Plus de 3 M€ / an
- [ ] Difficile à isoler (contrat groupe)

**2c. Coût d'infrastructure annuel dédié au système Teradata :**

| Poste | Coût annuel estimé (k€) |
|---|---|
| Serveurs / appliance (amortissement ou location) | |
| Stockage (SAN, baies dédiées) | |
| Réseau (interconnexion, bande passante) | |
| Datacenter (rack, énergie, refroidissement) | |
| **Total infra** | |

**2d. Charge interne de maintenance / exploitation Teradata :**

> _______ ETP (ou _______ % du temps d'un profil DBA/data)
> Coût ETP moyen annuel chargé : _______ k€

**2e. Coût de support Teradata (contrat support annuel) :**

> _______ k€ / an

**2f. Autres coûts associés (outils Teradata Viewpoint, Data Mover, licences additionnelles…) :**

> _______ k€ / an

---

## 3. Inventaire et segmentation des workloads

_C'est la section de qualification critique : Starburst prend en charge la BI et l'exploration analytique — il ne remplace pas les transactions core banking ultra-latence._

**3a. Quelle est la répartition estimée des workloads dans Teradata ?**

| Type de workload | % des requêtes (estimation) | % du CPU consommé (estimation) |
|---|---|---|
| OLTP / transactions ultra-latence (< 10 ms, core banking) | | |
| BI standard — reporting, dashboards | | |
| Exploration analytique — ad hoc, data analysts | | |
| Batch / ETL — transformations, alimentation | | |
| Data Science / ML | | |
| Autres | | |

**3b. Y a-t-il des workloads transactionnels critiques (core banking, paiements, temps réel) dans Teradata ?**
- [ ] Oui — ces workloads représentent _______ % du total
- [ ] Non — Teradata est utilisé exclusivement pour le décisionnel / analytique
- [ ] Incertain

> ℹ️ *Note PA3i : BCEF (autre entité BNPP) a confirmé que son Teradata contient une copie des données mainframe — c'est-à-dire un layer purement décisionnel, sans workload OLTP core banking. Si PA3i suit un schéma similaire, la quasi-totalité des workloads Teradata seraient offloadables sur Starburst. À valider ici.*

**3c. Teradata est-il utilisé comme système de référence (golden record) pour des données critiques ?**
- [ ] Oui (préciser) : _______________
- [ ] Non
- [ ] Partiellement

---

## 4. Métriques Viewpoint — performance et usage

_Source recommandée : Teradata Viewpoint → Workload Analyzer + Query Monitor. Exporter les métriques sur les 30 derniers jours._

**4a. Métriques de charge quotidienne :**

| Métrique | Valeur (estimation) |
|---|---|
| Nombre de requêtes exécutées par jour (total) | |
| Nombre de requêtes BI / analytiques par jour | |
| Concurrence peak (requêtes simultanées au maximum) | |
| Plage horaire du pic d'activité | |
| Durée typique d'une requête interactive BI | |
| % de requêtes longues (> 5 min) | |

**4b. Export Viewpoint disponible ?**
- [ ] Oui — je peux exporter le résumé Workload Analyzer (30 jours)
- [ ] Oui — je peux exporter les logs DBQL (DBC.DBQLSummaryTbl)
- [ ] Non disponible — j'utiliserai les estimations de la section 4a

**4c. Top workloads par consommation CPU (si disponible via DBQL) :**

> Décrire les 3 à 5 requêtes ou jobs les plus consommateurs :

| Rang | Description du job / requête | Fréquence | CPU approx. |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

---

## 5. Connecteurs et dépendances aval

**5a. Quels systèmes lisent directement depuis Teradata ?**

| Système consommateur | Mode de connexion | Criticité |
|---|---|---|
| Outils BI (Tableau, MicroStrategy, Business Objects…) | JDBC / ODBC / natif | |
| ETL (Informatica, DataStage, Talend…) | TPT / JDBC / FastExport | |
| Python / R / Jupyter | JDBC / teradatasql | |
| Autres applications métier | | |

**5b. Teradata alimente-t-il d'autres systèmes en sortie (exports, réplication) ?**
- [ ] Oui — via FastExport / TPT vers : _______________
- [ ] Oui — via Data Mover / QueryGrid vers : _______________
- [ ] Oui — réplication vers un autre DWH / stockage objet
- [ ] Non

**5c. Y a-t-il des procédures stockées critiques (BTEQ, SPL) en production ?**
- [ ] Oui — _______ procédures actives (estimation)
- [ ] Non / marginal

---

## 6. Couplage systèmes critiques

_Ces questions permettent d'identifier les points de stickiness Teradata non évidents — ils conditionnent le périmètre de migration réel._

**6a. Couplage Mainframe :**
- [ ] Teradata contient une **copie des données mainframe** (pattern décisionnel sans impact MIPS)
  - Mécanisme d'extraction : _______________
  - Utilitaire Teradata utilisé (ex. Teradata Parallel Transporter, canal IBM) : _______________
- [ ] Teradata reçoit des flux mainframe en temps réel
- [ ] Pas de couplage mainframe

_→ Si Teradata est une copie du mainframe via un utilitaire d'extraction MIPS-free, ce point est à traiter séparément dans l'analyse de migration._

> ℹ️ *Note PA3i : BCEF (entité BNPP) a confirmé un pattern mainframe → Teradata décisionnel via un utilitaire d'extraction MIPS-free. Le Core Banking BCEF tourne sur mainframe ; Teradata contient une copie de ces données — ce qui constitue le vrai point de stickiness (l'utilitaire d'extraction). À valider pour PA3i : avez-vous un schéma similaire ? Si oui, quel utilitaire assure l'extraction mainframe sans surcoût MIPS ?*

**6b. Teradata QueryGrid ou connecteurs fédérés vers d'autres sources ?**
- [ ] Oui — connecté à : _______________
- [ ] Non

**6c. Existe-t-il déjà des données exposées sur un stockage objet (IBM COS, MinIO…) au format Iceberg / Parquet / ORC ?**
- [ ] Oui — volume : _______ To — format : _______________
- [ ] En cours de mise en place
- [ ] Non

---

## 7. Utilisateurs et consommation analytique

**7a. Combien d'utilisateurs consomment des données depuis Teradata ?**

> Utilisateurs BI / analytiques (business) : _______
> Utilisateurs techniques (DBA, data engineers, ETL) : _______
> Utilisateurs data science / ML : _______

**7b. Quels outils BI sont connectés à Teradata aujourd'hui ?**
- [ ] Tableau
- [ ] MicroStrategy
- [ ] Business Objects / SAP BO
- [ ] Power BI
- [ ] Requêtes SQL directes (BTEQ / SQL Assistant)
- [ ] Autre : _______________

**7c. Type de workload analytique dominant :**
- [ ] Tableaux de bord interactifs (latence < 10 s attendue)
- [ ] Rapports batch / extractions planifiées
- [ ] Analyse ad hoc (data analysts)
- [ ] Pipelines ETL / transformation
- [ ] Mix (préciser) : _______________

---

## 8. Volume de données et croissance

**8a. Volume total de données stockées dans Teradata (données utilisateur, hors index) :**
- [ ] Moins de 5 To
- [ ] 5 à 20 To
- [ ] 20 à 100 To
- [ ] 100 To à 1 Po
- [ ] Plus de 1 Po

**8b. Volume de données ingérées par mois :**

> _______ Go / To par mois

**8c. Taux de croissance estimé :**

> _______ % / an

**8d. Nombre de bases de données / schémas actifs (ordre de grandeur) :**

> _______

**8e. Nombre de tables actives (ordre de grandeur) :**
- [ ] Moins de 500
- [ ] 500 à 2 000
- [ ] 2 000 à 10 000
- [ ] Plus de 10 000

**8f. Y a-t-il des tables de grande taille (> 1 To) ? Lesquelles ?**

> Réponse :

---

## 9. Planning et contraintes de migration

**9a. Horizon de décommissionnement ou réduction significative de Teradata :**
- [ ] Moins de 2 ans (mandat coût / fin de contrat)
- [ ] 2 à 3 ans
- [ ] 3 à 5 ans
- [ ] Au-delà de 5 ans / pas encore décidé

**9b. Y a-t-il un mandat de réduction de coûts data formalisé ?**
- [x] Oui — objectif : **-30%** de réduction d'ici **2030**
- [ ] En cours de définition
- [ ] Non

**9c. Des migrations ou offloads sont-ils déjà en cours ou planifiés ?**

> Réponse :

**9d. Quel est le composant Teradata le plus difficile à migrer selon vous, et pourquoi ?**

> Réponse :

**9e. Avez-vous une cible de stockage objet pour accueillir les données migrées ?**
- ~~[ ] S3 (AWS)~~ — _N/A (BNPP on-prem exclusivement)_
- ~~[ ] Azure ADLS / Blob~~ — _N/A (BNPP on-prem exclusivement)_
- [ ] **IBM Cloud Object Storage (COS)** ← _option privilégiée BNPP_
- [ ] MinIO on-prem ← _alternative on-prem viable_
- [ ] Pas encore décidé

**9f. Contraintes réglementaires ou sécurité (RGPD, données personnelles, LDAP/AD, chiffrement, localisation des données) ?**

> Réponse :

---

## 10. Données prioritaires avant le workshop ROI

| Priorité | Donnée | Pourquoi c'est bloquant |
|---|---|---|
| 🔴 1 | Coût licence Teradata annuel (section 2b) | Donnée ROI #1 — sans elle, pas de business case |
| 🔴 2 | Répartition workloads OLTP / BI / exploration (section 3a) | Détermine le périmètre migratable réel |
| 🔴 3 | Topologie système (nœuds, vCPUs, RAM) — section 1c | Sizing architecture cible Starburst |
| 🟡 4 | Export Viewpoint / DBQL — requêtes/jour + concurrence peak (section 4) | Dimensionnement Trino |
| 🟡 5 | Couplage mainframe — section 6a | Identifie les dépendances non-migrables (point de stickiness Teradata) |
| 🟡 6 | Coûts infrastructure + ETP (section 2c–2d) | TCO comparatif complet |
| 🟢 7 | Volume données + nombre tables (section 8) | Estimation effort migration |
| 🟢 8 | Horizon de migration + mandat coût (section 9a–9b) | Qualification urgence et budget |

---

## Informations complémentaires

**Ce que vous souhaitez conserver / reproduire depuis Teradata :**

> Réponse :

**Ce que vous souhaitez impérativement ne pas reproduire (dette technique, complexité, coûts cachés…) :**

> Réponse :

**Autres contextes ou contraintes non couverts ci-dessus :**

> Réponse :

---

_Retournez ce questionnaire complété à [pascal.gasp@starburstdata.com](mailto:pascal.gasp@starburstdata.com). Ces données alimenteront directement l'assessment ROI Teradata → Starburst et le Business Value Assessment PA3i._
