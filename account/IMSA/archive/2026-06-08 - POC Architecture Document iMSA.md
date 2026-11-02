# Starburst Enterprise — POC Architecture Document
## iMSA / Sopra Steria

*Version 1.0 — June 2026*
*Contact Starburst : Pascal Gasp (pascal.gasp@starburstdata.com)*

---

## 1. Architecture Overview

Reference: https://docs.starburst.io/get-started/architecture.html

Starburst Enterprise Platform (SEP) runs on Kubernetes as a coordinator/worker cluster. For this POC, the deployment targets the existing K8s infrastructure at iMSA with the following topology:

```
                        ┌──────────────────────┐
                        │   LDAP / Active Dir.  │
                        │   (iMSA annuaire)     │
                        └──────────┬───────────┘
                                   │ port 389/636
┌──────────────────────────────────▼────────────────────────┐
│                    Kubernetes Cluster (iMSA)                │
│                                                            │
│  ┌──────────────────┐    ┌───────────────────────────┐    │
│  │   Coordinator    │◄───┤  Workers (×3)             │    │
│  │  12 vCPU / 64 GB │    │  12 vCPU / 64 GB each     │    │
│  └────────┬─────────┘    └───────────────┬───────────┘    │
│           │                              │                  │
│  ┌────────▼──────────────────────────────▼───────────┐    │
│  │         Starburst Data Catalog (SDC)               │    │
│  │         2 vCPU / 8 GB RAM  — Iceberg REST API      │    │
│  └────────────────────────────────────────────────────┘    │
└────────────────────────────────────────────────────────────┘
         │              │              │             │
    ┌────▼───┐    ┌─────▼──┐    ┌─────▼──┐   ┌─────▼──┐
    │ Oracle │    │  HDFS/ │    │  Post- │   │Informix│
    │ 12-19  │    │  Ozone │    │  greSQL│   │        │
    └────────┘    └────────┘    └────────┘   └────────┘

         ▲              ▲
    ┌────┴────┐    ┌────┴───┐
    │ DigDash │    │ SAS BI │
    │  JDBC   │    │  JDBC  │
    └─────────┘    └────────┘
```

**Starburst version:** SEP 480-e.1 LTS — Helm chart `480.1.0` (29 May 2026)

---

## 2. Infrastructure Requirements

### 2.1 Pod Sizing

| Pod                          | Count | vCPU | RAM   | Notes                                                |
| ---------------------------- | ----- | ---- | ----- | ---------------------------------------------------- |
| SEP Coordinator              | 1     | 12   | 64 GB | Query planning, UI, JDBC endpoint                    |
| SEP Worker                   | 3     | 12   | 64 GB | Query execution (no spill-to-disk for this POC)      |
| Starburst Data Catalog (SDC) | 1     | 2    | 8 GB  | Iceberg REST API metastore for Iceberg/object storage |

**Total compute: 1 coordinator + 3 workers + 1 SDC = 5 pods, 50 vCPU, 264 GB RAM**

### 2.2 Storage

- **CephFS** exposes an **S3-compatible endpoint** via Ceph Object Gateway (RGW) — used as object storage backend for the Iceberg catalog (replaces S3 in a standard Starburst deployment)
- No PVC attached to SEP pods (no spill-to-disk configured for this POC)
- SDC metadata stored in external PostgreSQL (`catalog` schema) — no pod-local storage required

### 2.3 Kubernetes Requirements

- Kubernetes 1.24+ (recommended)
- Namespace: `starburst` (or as defined by iMSA infra team)
- `kubectl` access for Starburst SE during installation support
- Ceph Object Gateway (RGW) accessible from SEP pods — S3-compatible endpoint (URL + access key + secret key) required for Iceberg catalog configuration
- Service type: `ClusterIP` + Ingress, or `LoadBalancer` (to confirm with network team)

---

## 3. Air Gap — Artifactory Repository

iMSA operates in an **air-gapped environment**. All images and Helm charts must be promoted through the internal Artifactory before deployment.

### 3.1 Source Registry

```
Harbor Endpoint : https://harbor.starburstdata.net/
User            : <provided by Starburst>
Password        : <provided by Starburst>
```

> Starburst will provide Harbor credentials to the Sopra Steria team. Images must be pulled from Harbor and pushed to the iMSA Artifactory proxy.

### 3.2 Docker Images to Pull

| Image                                                         | Tag       | Purpose                           |
| ------------------------------------------------------------- | --------- | --------------------------------- |
| `harbor.starburstdata.net/starburstdata/starburst-enterprise` | `480-e.1` | SEP coordinator + workers         |
| `harbor.starburstdata.net/starburstdata/starburst-portal`     | `480-e.1` | Starburst Data Catalog (SDC)      |

> Exact tags will be confirmed by Starburst at time of delivery. Contact pascal.gasp@starburstdata.com.

### 3.3 Helm Charts to Pull

| Chart | Repository | Purpose |
|---|---|---|
| `starburst-enterprise` | `https://harbor.starburstdata.net/chartrepo/starburstdata` | SEP cluster |
| `starburst-portal` | `https://harbor.starburstdata.net/chartrepo/starburstdata` | Starburst Data Catalog (SDC) |

**Pull commands (to run on a machine with outbound internet access):**

```bash
helm repo add starburstdata https://harbor.starburstdata.net/chartrepo/starburstdata \
  --username <user> --password <password>
helm repo update
helm pull starburstdata/starburst-enterprise --version 480.1.0
helm pull starburstdata/starburst-portal     --version 480.1.0
```

Then push the `.tgz` files and Docker images to the iMSA Artifactory.

---

## 4. Service Database Requirements

SEP requires two external databases for internal services. iMSA must provision these before installation.

### 4.1 SEP Internal Database (Query Logger + Cache Service)

| Parameter | Value |
|---|---|
| Engine | PostgreSQL ≥ 13 (recommended) or MySQL 8 |
| Instance | Dedicated or shared (separate schemas) |
| Schema 1 | `insights` (query history, audit) |
| Schema 2 | `cache_service` (materialized view metadata) |
| User | `starburst` with CREATE / INSERT / UPDATE / DELETE on both schemas |
| Connectivity | Reachable from SEP coordinator pod |

### 4.2 Starburst Data Catalog Database

| Parameter | Value |
|---|---|
| Engine | PostgreSQL ≥ 13 |
| Schema | `catalog` (or as defined in `starburst-portal` Helm values) |
| User | `sdc` with CREATE / INSERT / UPDATE / DELETE on the `catalog` schema |
| Connectivity | Reachable from the SDC pod |

> All three schemas (`insights`, `cache_service`, `catalog`) can live on the same PostgreSQL instance with separate users.

---

## 5. Communications and Security

Reference: https://docs.starburst.io/get-started/security.html

### 5.1 TLS / HTTPS

BI clients (DigDash, SAS) se connectent sur le port **443** via un load balancer ou un Ingress K8s qui termine le TLS et forward vers le coordinator (port interne 8443).

**Recommended:** Place a load balancer or reverse proxy in front of the coordinator to terminate TLS.

| Option | Description |
|---|---|
| **Load balancer (recommended)** | iMSA provides a certificate on the LB; SEP exposed on internal hostname e.g. `starburst.msainterne.fr` |
| **Direct TLS on SEP** | iMSA provides a valid TLS certificate (`.pem` + private key) to the Starburst team for direct configuration on the coordinator |

### 5.2 Authentication — LDAP / Active Directory

SEP s'authentifie via **LDAP/Active Directory** (recommandé) ou **password file** (fallback POC).

| Method | Config required from iMSA |
|---|---|
| **LDAP (recommended)** | URL serveur LDAP, bind DN, bind password, user DN pattern, group base DN |
| Password file | Liste utilisateurs/mots de passe (POC uniquement) |

**Paramètres LDAP requis de iMSA :**

| Paramètre SEP | Description | Exemple |
|---|---|---|
| `ldap.url` | URL du serveur LDAP | `ldaps://ldap.msainterne.fr:636` |
| `ldap.user-bind-pattern` | Pattern de bind utilisateur | `uid=${USER},ou=users,dc=msa,dc=fr` |
| `ldap.bind-dn` | DN du compte de service (lecture annuaire) | `cn=starburst-svc,ou=service,dc=msa,dc=fr` |
| `ldap.bind-password` | Mot de passe du compte de service | *(fourni par iMSA — ne pas inclure dans le doc)* |
| `ldap.group-base-dn` | Base DN de recherche des groupes | `ou=groups,dc=msa,dc=fr` |
| `ldap.group-search-filter` | Filtre de recherche groupe→membre | `(member=${USER_DN})` ou `(memberOf=${USER_DN})` |
| `ldap.ssl.truststore` | Truststore JKS si LDAPS avec cert. auto-signé | *(fourni par iMSA si LDAPS interne)* |

> **Note :** si iMSA utilise Active Directory, le `user-bind-pattern` sera `${USER}@msa.fr` et le `group-search-filter` sera `(member=${USER_DN})`.

### 5.3 Gestion des Groupes et Rôles (LDAP Group → Starburst Role)

SEP permet de mapper des **groupes LDAP** à des **rôles Starburst**, et d'associer des privilèges (accès catalog, schéma, table) à ces rôles via le système de contrôle d'accès basé sur les fichiers (`file-based-system-access-control`) ou via **Ranger** (Phase 2).

#### Flux d'authentification avec groupes

```
Utilisateur iMSA                 SEP Coordinator                LDAP/AD
     │                                │                              │
     │── login (user/password) ───────►                              │
     │                                │── bind + search groups ─────►│
     │                                │◄── groupes LDAP retournés ───│
     │                                │── mapping groupe → rôle      │
     │                                │── vérification privilèges    │
     │◄── accès accordé ─────────────│                              │
```

#### Configuration des rôles (Phase 1 POC — file-based)

Pour le POC, les mappings sont définis dans le fichier `rules.json` du `file-based-system-access-control` :

```json
{
  "catalogs": [
    {
      "group": "starburst-admins",
      "catalog": ".*",
      "allow": "all"
    },
    {
      "group": "starburst-analysts",
      "catalog": "oracle|postgresql|iceberg",
      "allow": "read-only"
    },
    {
      "group": "starburst-readers",
      "catalog": "oracle",
      "allow": "read-only"
    }
  ]
}
```

**Groupes LDAP à créer/confirmer avec iMSA :**

| Groupe LDAP | Accès Starburst | Utilisateurs |
|---|---|---|
| `starburst-admins` | Tous les catalogs — lecture/écriture | Équipe Data iMSA + Sopra Steria |
| `starburst-analysts` | Oracle, PostgreSQL, Iceberg — lecture | Analystes métier |
| `starburst-readers` | Oracle — lecture seule | Utilisateurs BI (DigDash, SAS) |

> Ces groupes doivent être créés dans l'annuaire LDAP iMSA **avant** le démarrage du POC. Les noms sont indicatifs — à adapter avec l'équipe iMSA.

### 5.4 Kerberos — HDFS/Ozone CDP Integration

L'accès à **HDFS/Ozone (CDP)** nécessite une authentification Kerberos. SEP s'authentifie directement auprès du KDC CDP via un principal de service dédié.

iMSA doit fournir :

| Item | Description |
|---|---|
| `krb5.conf` | Configuration Kerberos (adresse KDC, realm CDP) |
| Principal de service | Ex. `starburst/<coordinator-hostname>@REALM` — créé par l'admin CDP |
| Keytab | Fichier keytab associé au principal, déposé sur le pod coordinator |
| `core-site.xml` | Adresse du NameNode HDFS ou de l'Ozone Manager (`fs.defaultFS`) |
| `hdfs-site.xml` | Configuration des DataNodes / réplication HDFS |
| `hive-site.xml` | URL du HMS CDP (`hive.metastore.uris`) pour les métadonnées des tables |

> Si CDP utilise **Ozone**, fournir en plus `ozone-site.xml` avec l'adresse de l'Ozone Manager (`ozone.om.address`).

---

## 6. Network Flows

All flows are **outbound from SEP pods** to data sources, and **inbound from BI clients** to the coordinator.

### 6.1 Inbound (BI → SEP)

| Source        | Destination                           | Port | Protocol   | Notes                        |
| ------------- | ------------------------------------- | ---- | ---------- | ---------------------------- |
| DigDash       | LB / Ingress → SEP Coordinator        | 443  | HTTPS/JDBC | TLS terminé sur LB ou Ingress |
| SAS BI        | LB / Ingress → SEP Coordinator        | 443  | HTTPS/JDBC | TLS terminé sur LB ou Ingress |
| Admin browser | LB / Ingress → SEP Coordinator Web UI | 443  | HTTPS      | TLS terminé sur LB ou Ingress |

### 6.2 Outbound (SEP → Data Sources)

| Source | Destination | Port | Protocol | Notes |
|---|---|---|---|---|
| SEP Workers | Oracle 12-19 | 1521 | JDBC/TCP | All worker pods |
| SEP Workers | PostgreSQL | 5432 | JDBC/TCP | All worker pods |
| SEP Workers | Ceph RGW (S3) | 443 or 8080 | HTTPS/HTTP | Iceberg object storage — port to confirm with iMSA infra |
| SEP Workers | HDFS NameNode (CDP) | 8020 | HDFS/RPC | Kerberos secured |
| SEP Workers | HDFS DataNodes (CDP) | 50010 (or dynamic) | HDFS | Port range to confirm |
| SEP Workers | Ozone Manager (CDP) | 9862 | RPC | Si Ozone activé — port à confirmer |
| SEP Workers | CDP Hive Metastore (HMS) | 9083 | Thrift | Métadonnées tables Hive (Kerberos) |
| SEP Workers | Informix | 9088 (default) | JDBC/TCP | Port to confirm |
| SEP Coordinator | SEP Internal DB | 5432 | TCP | insights + cache_service schemas |
| SEP Workers/Coordinator | SDC | 8080 (HTTP) | HTTP | Iceberg REST API |
| SDC Pod | SDC DB | 5432 | TCP | catalog schema |
| SEP Coordinator | LDAP / Active Directory | 389 (LDAP) ou 636 (LDAPS) | TCP/TLS | Authentification utilisateurs + recherche groupes |

> ⚠️ HDFS DataNode ports can be dynamic. Network team must open the DataNode port range or configure a static port (`dfs.datanode.address`).

---

## 7. Data Source Connectors — Phase 1 Scope

Phase 1 focuses on **connectivity validation** only. No performance or functional use cases required at this stage.

| Source | Connector | Authentication | Notes |
|---|---|---|---|
| **Oracle 12-19** | `oracle` (JDBC) | DB user/password | Test: SELECT on 1 table per DB |
| **PostgreSQL** | `postgresql` (JDBC) | DB user/password | Test: SELECT on 1 table |
| **HDFS/Ozone (CDP)** | `hive` | Kerberos | Lecture des tables Hive sur HDFS/Ozone via HMS CDP (Thrift 9083) |
| **Informix** | `informix` (JDBC) | DB user/password | Port to confirm with infra team |

**Out of scope for Phase 1:** push-down optimization, workload management, multi-source federation, performance testing.

### 7.1 Connector Configuration — Information Required from iMSA

| Source | Required |
|---|---|
| Oracle | JDBC URL (`jdbc:oracle:thin:@host:port:SID`), DB user/password with SELECT |
| PostgreSQL | Host, port, DB name, user/password with SELECT |
| HDFS/Ozone (CDP) | HMS Thrift URL, HDFS NameNode address (ou Ozone Manager URL), `krb5.conf`, keytab, `hive-site.xml`, `core-site.xml`, `hdfs-site.xml` |
| Informix | JDBC URL, DB user/password with SELECT |

---

## 8. BI Client Connectivity

| BI Tool | Connection Type | Driver |
|---|---|---|
| **DigDash** | JDBC / ODBC | Starburst JDBC driver (provided by Starburst) |
| **SAS BI** | JDBC | Starburst JDBC driver (provided by Starburst) |

JDBC driver available at: https://docs.starburst.io/latest/client/jdbc.html
The JDBC JAR must be pushed to Artifactory for air-gapped distribution to DigDash/SAS servers.

---

## 9. POC Phases

| Phase | Scope | Dependency |
|---|---|---|
| **Phase 1 — Connectivity** | Install SEP on K8s; connect Oracle, PostgreSQL, Hive, Informix; validate DigDash + SAS BI queries | Air gap artefacts delivered; K8s cluster ready; service DB provisioned |
| **Phase 2 — Functional** | Multi-source federation queries; workload management; push-down validation | Business use cases defined by MSA teams (in progress with Sopra Steria) |

**Durée Phase 1 : ~4 à 5 semaines** (installation + connectivité + validation clients BI — semaines 0 à 4, juin–mi-juillet 2026)

---

## 10. Scénarios de Test et Critères de Succès

### 10.1 Phase 1 — Connectivité

#### T01 — Santé du cluster SEP

| Champ | Détail |
|---|---|
| **Prérequis** | SEP déployé via Helm, namespace `starburst` actif |
| **Étapes** | 1. `kubectl get pods -n starburst` — vérifier l'état de tous les pods<br>2. Accéder à l'UI SEP (`https://starburst.msainterne.fr`) |
| **Critère de succès** | Coordinator + 3 Workers + SDC en état `Running` ; UI accessible et affiche le tableau de bord |

---

#### T02 — Connectivité Oracle

| Champ | Détail |
|---|---|
| **Prérequis** | Connecteur Oracle configuré dans Helm values ; flux réseau port 1521 ouvert |
| **Étapes** | 1. Dans l'UI SEP ou via JDBC : `SHOW SCHEMAS IN oracle`<br>2. `SELECT * FROM oracle.<schema>.<table> LIMIT 10` |
| **Critère de succès** | Les schémas Oracle sont listés sans erreur ; la requête retourne des lignes dans un délai < 30 s |

---

#### T03 — Connectivité PostgreSQL

| Champ | Détail |
|---|---|
| **Prérequis** | Connecteur PostgreSQL configuré ; flux réseau port 5432 ouvert |
| **Étapes** | 1. `SHOW SCHEMAS IN postgresql`<br>2. `SELECT * FROM postgresql.<schema>.<table> LIMIT 10` |
| **Critère de succès** | Les schémas sont listés ; la requête retourne des lignes sans erreur |

---

#### T04 — Connectivité HDFS/Ozone (CDP) via Kerberos

| Champ | Détail |
|---|---|
| **Prérequis** | Connecteur Hive configuré ; `krb5.conf`, keytab, `hive-site.xml`, `core-site.xml` déployés sur le pod coordinator ; flux réseau ports 8020 / 9083 ouverts |
| **Étapes** | 1. `SHOW SCHEMAS IN hive`<br>2. `SHOW TABLES IN hive.<database>`<br>3. `SELECT * FROM hive.<database>.<table> LIMIT 10` |
| **Critère de succès** | Authentification Kerberos transparente (pas d'erreur KRB5) ; les tables Hive sur HDFS/Ozone sont accessibles ; la requête retourne des lignes |

---

#### T05 — Connectivité Informix

| Champ | Détail |
|---|---|
| **Prérequis** | Connecteur Informix configuré ; flux réseau port confirmé ouvert |
| **Étapes** | 1. `SHOW SCHEMAS IN informix`<br>2. `SELECT * FROM informix.<schema>.<table> LIMIT 10` |
| **Critère de succès** | Les schémas sont listés ; la requête retourne des lignes sans erreur |

---

#### T06 — Iceberg sur CephFS (Starburst Data Catalog)

| Champ | Détail |
|---|---|
| **Prérequis** | SDC déployé et connecté au PostgreSQL (`catalog` schema) ; Ceph RGW accessible depuis les workers |
| **Étapes** | 1. `CREATE SCHEMA iceberg.poc_test WITH (location = 's3://...')`<br>2. `CREATE TABLE iceberg.poc_test.test_table (id INTEGER, label VARCHAR) WITH (format = 'PARQUET')`<br>3. `INSERT INTO iceberg.poc_test.test_table VALUES (1, 'ok')`<br>4. `SELECT * FROM iceberg.poc_test.test_table` |
| **Critère de succès** | Table créée sans erreur ; INSERT committed ; SELECT retourne la ligne insérée ; fichier Parquet visible sur Ceph RGW |

---

#### T07 — Authentification LDAP

| Champ | Détail |
|---|---|
| **Prérequis** | LDAP/AD configuré dans SEP (`ldap.url`, `ldap.user-bind-pattern`) ; réseau port 389/636 ouvert vers l'annuaire iMSA ; au moins 2 comptes de test créés dans l'annuaire |
| **Étapes** | 1. Se connecter à l'UI SEP avec les credentials d'un utilisateur LDAP valide<br>2. Exécuter `SELECT current_user`<br>3. Tenter une connexion avec un utilisateur invalide → vérifier le refus |
| **Critère de succès** | Connexion réussie avec l'utilisateur LDAP ; `current_user` retourne l'identité correcte ; utilisateur invalide reçoit une erreur d'authentification |

---

#### T08 — Gestion des groupes LDAP et rôles Starburst

| Champ | Détail |
|---|---|
| **Prérequis** | T07 validé ; groupes LDAP POC créés dans l'annuaire (`starburst-admins`, `starburst-analysts`) ; fichier `rules.json` déployé dans SEP |
| **Étapes** | 1. Connecter un utilisateur membre du groupe `starburst-admins` → exécuter `SHOW CATALOGS` → vérifier accès complet<br>2. Connecter un utilisateur membre du groupe `starburst-analysts` → exécuter `SHOW CATALOGS` → vérifier accès restreint<br>3. Connecter un utilisateur sans groupe Starburst → vérifier refus d'accès aux catalogs |
| **Critère de succès** | `starburst-admins` : accès à tous les catalogs ; `starburst-analysts` : accès aux catalogs autorisés uniquement ; utilisateur sans groupe : accès refusé |

---

#### T09 — Connectivité BI — DigDash via JDBC

| Champ | Détail |
|---|---|
| **Prérequis** | Driver JDBC Starburst déployé sur le serveur DigDash depuis Artifactory ; réseau port 443 ouvert ; utilisateur LDAP DigDash membre d'un groupe Starburst autorisé |
| **Étapes** | 1. Configurer une datasource JDBC dans DigDash pointant vers `jdbc:trino://starburst.msainterne.fr:443`<br>2. Tester la connexion depuis l'interface DigDash<br>3. Exécuter une requête simple `SELECT 1` |
| **Critère de succès** | Test de connexion DigDash = succès ; requête retourne un résultat |

---

#### T10 — Connectivité BI — SAS BI via JDBC

| Champ | Détail |
|---|---|
| **Prérequis** | Driver JDBC Starburst déployé sur le serveur SAS depuis Artifactory ; utilisateur LDAP SAS membre d'un groupe Starburst autorisé |
| **Étapes** | 1. Configurer la connexion JDBC SAS vers SEP<br>2. Exécuter `SELECT 1` depuis SAS |
| **Critère de succès** | Connexion SAS = succès ; requête retourne un résultat |

---

### 10.2 Phase 2 — Tests Fonctionnels (indicatif, dépend des use cases métier)

#### T11 — Fédération multi-sources

| Champ | Détail |
|---|---|
| **Prérequis** | Phase 1 validée sur au moins 2 sources |
| **Étapes** | `SELECT o.col1, p.col2 FROM oracle.<s>.<t1> o JOIN postgresql.<s>.<t2> p ON o.id = p.id LIMIT 100` |
| **Critère de succès** | La requête cross-source s'exécute et retourne des résultats cohérents ; pas de timeout |

---

#### T12 — Push-down Oracle

| Champ | Détail |
|---|---|
| **Prérequis** | T02 validé |
| **Étapes** | `EXPLAIN SELECT * FROM oracle.<s>.<t> WHERE date_col > DATE '2024-01-01'` |
| **Critère de succès** | Le plan d'exécution `EXPLAIN` montre un opérateur `TableScan` avec prédicat poussé vers Oracle (pas de full scan dans SEP) |

---

#### T13 — Workload Management — priorisation

| Champ | Détail |
|---|---|
| **Prérequis** | Règles de workload management configurées (ex. groupe `interactive` vs `batch`) |
| **Étapes** | 1. Lancer une requête longue en groupe `batch`<br>2. Lancer une requête courte en groupe `interactive`<br>3. Vérifier dans l'UI SEP la file d'attente |
| **Critère de succès** | La requête `interactive` passe devant la requête `batch` ; comportement conforme aux règles définies |

---

### 10.3 Critères de Validation — Phase 1 (Go / No-Go)

| Critère | Obligatoire | Test associé |
|---|---|---|
| Tous les pods SEP en état `Running` | ✅ Oui | T01 |
| Connectivité Oracle validée | ✅ Oui | T02 |
| Connectivité PostgreSQL validée | ✅ Oui | T03 |
| Connectivité HDFS/Ozone (CDP) validée avec Kerberos | ✅ Oui | T04 |
| Connectivité Informix validée | ✅ Oui | T05 |
| Iceberg sur CephFS opérationnel | ✅ Oui | T06 |
| Authentification LDAP opérationnelle | ✅ Oui | T07 |
| Groupes LDAP → rôles Starburst fonctionnels | ✅ Oui | T08 |
| DigDash connecté via JDBC | ✅ Oui | T09 |
| SAS BI connecté via JDBC | ✅ Oui | T10 |
| Fédération multi-sources | ❌ Phase 2 | T11 |

> **Go/No-Go Phase 1** : tous les critères marqués ✅ doivent être validés avant de passer en Phase 2.

---

## 11. Prerequisites Checklist — iMSA / Sopra Steria

- [ ] K8s namespace `starburst` created with appropriate RBAC
- [ ] Ceph Object Gateway (RGW) endpoint accessible depuis K8s — URL S3, access key, secret key fournis à Pascal
- [ ] Artifactory populated with SEP + HMS Docker images and Helm charts (see §3)
- [ ] PostgreSQL instance provisioned with schemas `insights`, `cache_service`, `catalog`
- [ ] TLS certificate provided (or LB configured) for `starburst.msainterne.fr` (or equivalent)
- [ ] Network flows opened (see §6)
- [ ] Oracle JDBC URL + credentials (SELECT) provided to Pascal
- [ ] PostgreSQL JDBC URL + credentials provided to Pascal
- [ ] Hive/CDP: `krb5.conf`, keytab, `hive-site.xml`, `hdfs-site.xml` provided to Pascal
- [ ] Informix JDBC URL + port + credentials provided to Pascal
- [ ] LDAP parameters provided: URL, bind DN, bind password, user DN pattern, group base DN, group search filter (or password list for fallback)
- [ ] LDAP groups created in annuaire: `starburst-admins`, `starburst-analysts`, `starburst-readers` (noms à confirmer)
- [ ] At least 2 test user accounts assigned to LDAP groups
- [ ] Network flow opened: SEP Coordinator → LDAP/AD port 389 or 636
- [ ] Contact K8s iMSA identifié pour le support à l'installation (à confirmer avec Sopra Steria)

---

## 12. Contacts

| Role                      | Name                     | Contact                              |
| ------------------------- | ------------------------ | ------------------------------------ |
| Starburst SE              | Pascal Gasp              | pascal.gasp@starburstdata.com        |
| Starburst AE              | Thierry Salmon-Legagneur | thierry.salmonlegagneur@starburstdata.com |
| Sopra Steria (intégrateur)| Paul Huynh               | paul.huynh@soprasteria.com           |
| iMSA — TBD                | Arnaud Baudoin           | baudoin.arnaud@imsa.msa.fr           |
| iMSA — TBD                | Brahim Bennour           | bennour.brahim@imsa.msa.fr           |
| iMSA — TBD                | Adrian Carretero         | carretero.adrian@imsa.msa.fr         |
| iMSA — TBD                | Nicolas Legrand          | legrand.nicolas@imsa.msa.fr          |
| iMSA — TBD                | Nicolas Lesueur          | lesueur.nicolas@imsa.msa.fr          |
| iMSA — TBD                | Lionel Naessens          | naessens.lionel@imsa.msa.fr          |

---

*Document généré le 8 juin 2026 — à compléter avec les informations réseau/LDAP/JDBC fournies par iMSA*
