# Questionnaire Discovery — Remplacement Cloudera

_Pascal Gasp · Starburst Data · [MOIS ANNÉE]_
_À compléter par [Nom] — BNP Paribas PA3i_

---

[Prénom],

Suite à notre échange du [DATE], voici le questionnaire de discovery pour cadrer le Business Value Assessment (BVA). L'objectif : comprendre votre empreinte Cloudera actuelle pour (1) identifier les workloads que Starburst peut remplacer, (2) dimensionner l'architecture cible on-premise et (3) construire un TCO comparatif chiffré — dans le cadre de votre mandat de réduction des coûts data de -30% d'ici 2030.

> ℹ️ *Note PA3i : BNPP déployant exclusivement on-premise, les options CDP Public Cloud (AWS, Azure, GCP) ne sont pas applicables. Ce questionnaire cible un périmètre CDP Private Cloud (Kubernetes) ou CDH/HDP on-prem existant.*

Pas d'inquiétude si certaines réponses sont approximatives — une fourchette vaut mieux qu'un blanc. Retournez-le à pascal.gasp@starburstdata.com quand vous avez les éléments.

---

## 1. Infrastructure Cloudera actuelle

**1a. Version Cloudera déployée ?**
- [ ] CDH 5.x
- [ ] CDH 6.x
- [ ] CDP Private Cloud Base
- [ ] CDP Data Center
- [ ] Autre / incertain : _______________

**1b. Topologie du cluster — renseigner par type de nœud :**

_(Si les nœuds sont hétérogènes au sein d'un même rôle, indiquer les deux configurations. Si plusieurs clusters, dupliquer ce tableau par cluster.)_

| Type de nœud | Nb nœuds | vCPUs / nœud | RAM / nœud (GB) | Stockage local / nœud |
|---|---|---|---|---|
| Master (NameNode, ResourceManager) | | | | |
| Worker / DataNode (HDFS + YARN) | | | | |
| Impala Daemon (si applicable) | | | | |
| Impala Coordinator (si applicable) | | | | |
| Edge / Gateway | | | | |
| Autre (préciser) | | | | |
| **Total vCPUs / RAM** | | | | |

**1c. Capacité HDFS :**

> Capacité totale : _______ To — Volume effectivement utilisé : _______ To

**1d. Type d'hébergement :**
- [ ] On-premises — serveurs physiques (baremetal) ← _option standard BNPP_
- [ ] On-premises — VMs ESX/VMware ← _option standard BNPP_
- [ ] CDP Private Cloud (Kubernetes / IBM Cloud Private) ← _option standard BNPP_
- ~~[ ] Cloud public (AWS, Azure, GCP)~~ — _N/A (BNPP on-prem exclusivement)_
- ~~[ ] Hybride (on-prem + cloud public)~~ — _N/A (BNPP on-prem exclusivement)_

---

## 2. Services Cloudera — inventaire et criticité

**2a. Cochez les services Cloudera actifs et leur criticité :**

| Service | Statut (actif / installé / désactivé) | Criticité (critique / secondaire) |
|---|---|---|
| HDFS (NameNode / DataNode) | | |
| YARN (ResourceManager / NodeManager) | | |
| Hive (HiveServer2 + Metastore) | | |
| Impala (Daemon + Coordinator + Catalog) | | |
| Spark (on YARN / Standalone) | | |
| HBase | | |
| Kafka | | |
| NiFi | | |
| Kudu | | |
| Oozie / Airflow | | |
| Ranger (sécurité) | | |
| Atlas (catalogue) | | |
| Autres (préciser) | | |

→ Seuls les services avec statut « actif » entrent dans l'analyse de remplacement Starburst.

---

## 3. Répartition du workload par service

**Objectif** : identifier quelle part du CPU et de la RAM chaque service consomme réellement — c'est la donnée la plus importante pour calculer le compute remplaçable.

**Source recommandée — Export Cloudera Manager :**
> Cloudera Manager → Charts Library → « Cluster CPU Usage by Service » et « Memory Usage by Service ». Exporter les métriques sur les **30 derniers jours** pour : Hive/Impala Daemon, Spark, YARN NodeManager, HDFS DataNode, HBase RegionServer (si actif).

**Estimation manuelle (si export non disponible) :**

| Service | % CPU moyen (estimation) | % CPU peak (estimation) | RAM utilisée — GB (estimation) |
|---|---|---|---|
| Hive / Impala (requêtes analytiques) | | | |
| Spark (jobs batch + streaming) | | | |
| YARN (NodeManager overhead) | | | |
| HDFS (DataNode) | | | |
| HBase | | | |
| Autres | | | |

→ Une estimation à ±10 % est suffisante. L'objectif est de savoir si Hive/Impala représente 20 % ou 70 % du compute total.

---

## 4. Profil des workloads analytiques (Hive / Impala)

Ces données permettent de dimensionner le cluster Trino de remplacement.

| Question | Réponse |
|---|---|
| Nombre de requêtes analytiques exécutées par jour (ordre de grandeur) | |
| Nombre maximum de requêtes simultanées observées (concurrence peak) | |
| Plage horaire du pic d'activité | |
| Durée typique d'une requête interactive BI | |
| Y a-t-il des requêtes longues (> 5 min) ? Fréquentes ? | |
| Quels outils BI se connectent à Hive/Impala ? Via quel driver ? | |
| L'admission control est-il activé ? Taux de requêtes rejetées / en queue ? | |

---

## 5. Profil des workloads Spark

Permet de distinguer les workloads remplaçables par Trino de ceux qui resteront sur Spark.

| Question | Réponse |
|---|---|
| Types de jobs Spark en production (batch / streaming Kafka / ML — SparkML) | |
| Nombre de jobs Spark actifs (ordre de grandeur) | |
| Fenêtre d'exécution principale (batch nocturne / temps réel / mixte) | |
| Les jobs Spark écrivent-ils dans des tables Hive lues ensuite par un moteur analytique ? | |
| Orchestrateur utilisé (Oozie / Airflow / Control-M / autre) | |

---

## 6. Utilisateurs et consommation analytique

**6a. Combien d'utilisateurs consomment des données depuis Cloudera ?**

> Nombre d'utilisateurs BI / analytiques : _______
> Nombre d'utilisateurs techniques (data engineers, ETL) : _______

**6b. Quels outils BI sont connectés à Cloudera aujourd'hui ?**
- [ ] Tableau
- [ ] Power BI
- [ ] Business Objects / SAP BO
- [ ] MicroStrategy
- [ ] Requêtes JDBC/SQL directes
- [ ] Autre : _______________

**6c. Type de workloads dominant :**
- [ ] Tableaux de bord interactifs (latence < 10 s attendue)
- [ ] Rapports batch / extractions planifiées
- [ ] Pipelines ETL / transformation
- [ ] Analyse ad hoc (data analysts)
- [ ] Mix (préciser) : _______________

---

## 7. Volume de données et croissance

**7a. Volume de données brutes ingérées par mois :**
- [ ] Moins de 50 Go / mois
- [ ] 50 Go à 500 Go / mois
- [ ] 500 Go à 5 To / mois
- [ ] Plus de 5 To / mois

**7b. Taux de croissance estimé de vos données :**

> _______ % / an (ou _______ Go/To par an)

**7c. Nombre de tables Hive (ordre de grandeur) :**
- [ ] Moins de 100
- [ ] 100 à 500
- [ ] 500 à 2 000
- [ ] Plus de 2 000

**7d. Format de stockage dominant des données Hive :**
- [ ] ORC
- [ ] Parquet
- [ ] CSV / texte
- [ ] Mix

---

## 8. Coûts Cloudera — éléments TCO

_Ces informations servent uniquement à construire le comparatif TCO Cloudera vs Starburst. Une fourchette suffit._

**8a. Coût de licence / subscription Cloudera annuel :**
- [ ] Moins de 50 k€ / an
- [ ] 50 à 150 k€ / an
- [ ] 150 à 400 k€ / an
- [ ] Plus de 400 k€ / an
- [ ] Difficile à isoler (inclus dans un contrat global)

**8b. Coût d'infrastructure annuel dédié au cluster Cloudera :**

| Poste | Coût annuel estimé (k€) |
|---|---|
| Serveurs (amortissement ou location) | |
| Stockage (baies, SAN, etc.) | |
| Réseau (commutation, bande passante) | |
| **Total infra** | |

**8c. Charge interne de maintenance / exploitation Cloudera :**

> _______ ETP (ou _______ % du temps d'un profil DevOps/Data)
> Coût ETP moyen annuel chargé : _______ k€

**8d. Coût de support Cloudera (contrat support annuel) :**

> _______ k€ / an

**8e. Autres coûts cachés (formations, consultants externes, outillage monitoring…) :**

> _______ k€ / an

---

## 9. Planning et contraintes de migration

**9a. Horizon de décommissionnement complet de Cloudera :**
- [ ] Moins de 2 ans
- [ ] 2 à 3 ans
- [ ] 3 à 5 ans
- [ ] Au-delà de 5 ans / pas encore décidé

**9b. Y a-t-il un mandat de réduction de coûts data formalisé ?**
- [x] Oui — objectif : **-30%** de réduction d'ici **2030**
- [ ] En cours de définition
- [ ] Non

**9c. Des migrations sont-elles déjà en cours ou planifiées ?**

> Réponse :

**9d. Quel est le composant Cloudera le plus difficile à remplacer selon vous, et pourquoi ?**

> Réponse :

**9e. Avez-vous une cible de stockage objet pour remplacer HDFS ?**
- ~~[ ] S3 (AWS)~~ — _N/A (BNPP on-prem exclusivement)_
- ~~[ ] Azure Blob / ADLS~~ — _N/A (BNPP on-prem exclusivement)_
- [ ] MinIO on-prem ← _option on-prem viable_
- [ ] **IBM Cloud Object Storage (COS)** ← _option privilégiée BNPP_
- [ ] Ozone (Cloudera)
- [ ] Pas encore décidé

**9f. Contraintes réglementaires ou sécurité (RGPD, données personnelles, LDAP/AD, Kerberos…) ?**

> Réponse :

---

## 10. Données prioritaires avant le workshop ROI

| Priorité | Donnée | Pourquoi c'est bloquant |
|---|---|---|
| 🔴 1 | Export CM CPU/RAM par service (30 derniers jours) | Calcul du compute remplaçable |
| 🔴 2 | Topologie cluster (nb nœuds, vCPUs, RAM) — section 1b | Sizing architecture cible |
| 🔴 3 | Coûts licence + infra Cloudera — section 8 | TCO comparatif |
| 🟡 4 | Concurrence peak requêtes analytiques — section 4 | Dimensionnement Trino |
| 🟡 5 | Nombre d'ETP dédiés Cloudera — section 8c | Gains opérationnels |
| 🟢 6 | Profil Spark (section 5) + volume données (section 7) | Scope remplacement |

---

## Informations complémentaires

**Ce que vous souhaitez conserver / reproduire depuis Cloudera :**

> Réponse :

**Ce que vous souhaitez impérativement ne pas reproduire (dette technique, complexité opérationnelle…) :**

> Réponse :

**Autres contextes ou contraintes non couverts ci-dessus :**

> Réponse :

---

_Retournez ce questionnaire complété à [pascal.gasp@starburstdata.com](mailto:pascal.gasp@starburstdata.com). Ces données alimenteront directement l'assessment ROI Cloudera → Starburst et le Business Value Assessment PA3i._
