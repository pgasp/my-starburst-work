	# Questionnaire Discovery Cloudera — Caisse des Dépôts
_Préparé le 2026-07-10 · Objectif : cartographier les services Cloudera, la taille des clusters et la répartition des workloads_

---

## 1 — Inventaire des services Cloudera

**Pour chacun des 2 clusters, indiquer les services déployés et leur statut d'utilisation.**

| Service | Cluster 1 | Cluster 2 | Statut |
|---|---|---|---|
| HDFS (NameNode / DataNode) | | | actif / installé non utilisé |
| YARN (ResourceManager) | | | actif / installé non utilisé |
| Impala (Daemon + Coordinator) | | | actif / installé non utilisé |
| Hive (HiveServer2 + Metastore) | | | actif / installé non utilisé |
| Spark (on YARN / Standalone) | | | actif / installé non utilisé |
| HBase | | | actif / installé non utilisé |
| Kafka | | | actif / installé non utilisé |
| NiFi | | | actif / installé non utilisé |
| Kudu | | | actif / installé non utilisé |
| Oozie / Airflow | | | actif / installé non utilisé |
| Ranger | | | actif / installé non utilisé |
| Autres (préciser) | | | |

> **Objectif :** identifier exactement ce qui tourne vs ce qui est installé par défaut — seuls les services actifs entrent dans l'analyse de remplacement.

---

## 2 — Dimensionnement des clusters

**Pour chacun des 2 clusters, remplir le tableau ci-dessous par type de nœud.**

| Type de nœud | Nombre de nœuds | vCPUs / nœud | RAM / nœud (GB) | Stockage local / nœud |
|---|---|---|---|---|
| Master (NameNode, ResourceManager) | | | | |
| Worker / DataNode (HDFS + YARN) | | | | |
| Impala Daemon | | | | |
| Impala Coordinator | | | | |
| Edge / Gateway | | | | |

> **Note :** si les nœuds sont hétérogènes (configurations différentes au sein d'un même rôle), indiquer les deux configurations.

---

## 3 — Répartition du workload par service

**Objectif : comprendre quelle part du CPU et de la RAM chaque service consomme réellement.**

La meilleure source est un **export Cloudera Manager → Charts Library**, section "Cluster CPU Usage by Service" et "Memory Usage by Service", sur les **30 derniers jours**.

### 3a — Export Cloudera Manager (préféré)

Exporter depuis Cloudera Manager :
- CPU moyen (%) et CPU peak (%) par service
- RAM utilisée (GB) moyenne et peak par service
- Période : 30 derniers jours

Services à couvrir a minima : Impala Daemon, Spark, YARN NodeManager, HDFS DataNode, HBase RegionServer (si actif).

### 3b — Si l'export n'est pas disponible, estimation manuelle

| Service | % CPU moyen (estimation) | % CPU peak (estimation) | RAM utilisée (GB, estimation) |
|---|---|---|---|
| Impala (Daemon + Coordinator) | | | |
| Spark (jobs batch + streaming) | | | |
| YARN (NodeManager overhead) | | | |
| HDFS (DataNode) | | | |
| HBase | | | |
| Autres | | | |

> **Note :** une estimation approximative est utile — l'objectif n'est pas la précision à 1 % mais d'identifier si Impala représente 20 % ou 70 % du compute total.

---

## 4 — Profil des workloads Impala

Ces questions permettent de dimensionner le remplacement Trino.

| Question | Réponse |
|---|---|
| Nombre de requêtes Impala exécutées par jour (ordre de grandeur) | |
| Nombre maximum de requêtes simultanées observées (concurrence peak) | |
| Plage horaire du pic d'activité | |
| Durée typique d'une requête interactive BI (Tableau) | |
| Y a-t-il des requêtes longues (> 5 min) ? Fréquentes ? | |
| L'admission control Impala est-il activé ? | |

---

## 5 — Profil des workloads Spark

| Question | Réponse |
|---|---|
| Types de jobs Spark en production (batch / streaming Kafka / ML) | |
| Nombre de jobs Spark actifs (ordre de grandeur) | |
| Fenêtre d'exécution principale (nocturne batch / temps réel / mixte) | |
| Les jobs Spark écrivent-ils dans des tables Hive lues ensuite par Impala ? | |

---

## Données prioritaires à obtenir avant le workshop

| Priorité | Donnée | Qui chez CDC | Pourquoi c'est bloquant |
|---|---|---|---|
| 🔴 1 | Export Cloudera Manager CPU/RAM par service — 30 jours | Jafar + Thibaud | Source principale pour le sizing Trino — sans ça, tout est estimé |
| 🔴 2 | Topologie des clusters (nb nœuds, vCPUs, RAM par rôle) | Djaffar Belaid + Jafar | Dimensionnement infrastructure SEP |
| 🔴 3 | Liste des services actifs vs installés (tableau section 1) | Djaffar Belaid | Délimite le périmètre de remplacement |
| 🟡 4 | Métriques Impala (requêtes/jour, concurrence peak) | Djaffar Belaid | Sizing concurrence Trino |
