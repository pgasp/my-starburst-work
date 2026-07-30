# POC Starburst — IMSA
**Version :** 480-e.1 (LTS) · **Cluster :** `poc_imsa` · **Environnement :** on-prem Kubernetes

---

## Structure des fichiers

| Fichier | Chart | Rôle |
|---|---|---|
| `secrets.yaml` | K8s | Secrets `starburst-creds` + `starburst-ca-cert` — credentials + certificat CA MSA |
| `sep-poc-values.yaml` | `starburst-enterprise` | Cluster principal — image, auth, users, BIAC, initContainer Informix, import CA |
| `portal-values.yaml` | `starburst-portal` | Portal (Control Plane) — gateway, SDC Glue API, S3 credentials, ingress |
| `catalog-values.yaml` | `starburst-enterprise` | Catalogs de données (statiques) |
| `portal-s3-credentials.json` | K8s secret | Credentials S3 IMSA pour le filesystem Iceberg (monté en volume dans le Portal) |

---

## Prérequis

### 1. Secrets K8s

`secrets.yaml` contient **2 manifests** — remplir les valeurs vides avant d'appliquer :

```bash
kubectl apply -f secrets.yaml
```

**Secret `starburst-creds`** — credentials applicatifs

| Clé | Description | Statut |
|---|---|---|
| `POSTGRESQL_USER` | User PostgreSQL (backend Insights + Portal) | À renseigner |
| `POSTGRESQL_PASSWORD` | Password PostgreSQL | À renseigner |
| `INFORMIX_USER` | User Informix (source prioritaire POC) | À renseigner |
| `INFORMIX_PASSWORD` | Password Informix | À renseigner |
| `SHARED_SECRET` | Clé communication interne coordinator ↔ workers (pré-générée) | Prêt |
| `CLUSTERS_ENCRYPTION_SECRET` | Clé chiffrement Portal (pré-générée) | Prêt |
| `glue_aws_access_key` | Access key SDC Glue API (valeur libre — doit correspondre à `portal-values.yaml` → `catalogCredentials`) | À renseigner |
| `glue_aws_secret_key` | Secret key SDC Glue API (valeur libre — doit correspondre à `portal-values.yaml` → `catalogCredentials`) | À renseigner |

**Secret `portal-s3-credentials`** — credentials S3 IMSA (filesystem Iceberg)

Remplir les placeholders dans `portal-s3-credentials.json` puis créer le secret :

```bash
kubectl create secret generic portal-s3-credentials \
  --from-file=portal-s3-credentials.json=poc/portal-s3-credentials.json
```

| Placeholder | Description | Statut |
|---|---|---|
| `<bucket>` | Nom du bucket S3 IMSA | À renseigner |
| `<s3-endpoint>` | URL du service S3 (ex: `<s3-endpoint>`) | À renseigner |
| `<s3_access_key>` | Access key S3 | À renseigner |
| `<s3_secret_key>` | Secret key S3 | À renseigner |

**Secret `starburst-ca-cert`** — certificat CA MSA

```bash
# Encoder le certificat
base64 -w 0 ca-sha256.msa.fr.crt
# → coller la valeur dans secrets.yaml sous la clé ca-sha256.msa.fr.crt
```

| Clé | Description | Statut |
|---|---|---|
| `ca-sha256.msa.fr.crt` | Certificat CA racine MSA (`ca-sha256.msa.fr.crt`) | À renseigner |

Le certificat est importé automatiquement dans le truststore Java au démarrage de chaque pod (coordinator + workers) via l'`initFile` :

```bash
keytool -import -trustcacerts -noprompt -storepass changeit \
  -alias ca-msa-fr \
  -file /mnt/ca-cert/ca-sha256.msa.fr.crt \
  -keystore /tmp/cacerts
# JVM configurée via jvm.config pour utiliser ce truststore
```

### 2. Licence Starburst

```bash
kubectl create secret generic starburstdata-license \
  --from-file=starburstdata.license=<path-vers-le-fichier-licence>
```

### 3. Certificats TLS

```bash
# SEP
kubectl create secret tls starburst-tls \
  --cert=<cert.pem> --key=<key.pem>

# Portal
kubectl create secret tls starburst-portal-tls \
  --cert=<cert.pem> --key=<key.pem>
```

---

## Déploiement

```bash
# 1. Appliquer le secret
kubectl apply -f secrets.yaml

# 2. Déployer SEP
helm install starburst starburst/starburst-enterprise \
  -f sep-poc-values.yaml \
  -f catalog-values.yaml

# 3. Déployer le Portal (chart séparé)
helm install starburst-portal starburst/starburst-portal \
  -f portal-values.yaml

# Mise à jour (après modification d'un fichier)
helm upgrade starburst starburst/starburst-enterprise \
  -f sep-poc-values.yaml \
  -f catalog-values.yaml

helm upgrade starburst-portal starburst/starburst-portal \
  -f portal-values.yaml
```

---

## Infrastructure

| Paramètre | Valeur |
|---|---|
| Nœuds | 6 (partagés avec service S3) |
| Coordinator | 8 Gi RAM / 2–4 vCPU |
| Workers | 2 × 12 Gi RAM / 3–4 vCPU |
| Spilling | Activé (emptyDir) |

---

## Accès

| Service | URL | Notes |
|---|---|---|
| SEP (UI + JDBC) | `https://sep.poc.imsa.fr` | ← à adapter DNS IMSA |
| Portal | `https://portal.poc.imsa.fr` | ← à adapter DNS IMSA |

---

## Utilisateurs

Authentification par fichier (basefile). Mot de passe = username (à changer après déploiement initial).

| Username | Groupes |
|---|---|
| clement | admin, data_scientist |
| nicolas | admin, data_analyst |
| lionel | business |
| paul | data_scientist, business |

---

## Portal — Starburst Data Catalog (SDC)

Le Portal expose une **API Glue-compatible** utilisée par le catalog Iceberg comme metastore. Les credentials d'accès à cette API (`glue_aws_access_key` / `glue_aws_secret_key`) sont définis à deux endroits qui doivent être identiques :

- `secrets.yaml` → clés `glue_aws_access_key` / `glue_aws_secret_key` (injectées dans les pods via `envFrom`)
- `portal-values.yaml` → `etcFiles.catalogCredentials` → bloc `"emulated"` (autorise les appels entrants au Glue API)

Les credentials S3 (filesystem) sont gérés séparément via `portal-s3-credentials.json`, monté en volume dans le pod Portal sous `/opt/starburst/etc/custom/`.

---

## Catalogs

| Catalog | Connector | Statut |
|---|---|---|
| `tpch` | tpch | Actif — données synthétiques TPC-H |
| `postgresql` | postgresql | Actif — base `starburst`, schéma `insights` |
| `informix` | generic-jdbc-informix | Actif — à compléter (host/port/database/INFORMIXSERVER) |
| `iceberg` | iceberg (glue_v2 + S3) | Actif — metastore SDC, filesystem S3 IMSA — à compléter (placeholders) |
| `cloudera` | hive + Kerberos | **Commenté** — en attente configs Kerberos (Nicolas Radija) |

### Informix — placeholders à remplir dans `catalog-values.yaml`

```
connection-url=jdbc:informix-sqli://<host>:<port>/<database>:INFORMIXSERVER=<server_name>
```

### Driver Informix — injection automatique au démarrage

	Le driver JDBC (`ifxjdbc-4.10-JC5.jar`) est injecté via un **initContainer** sur coordinator et workers :

1. **initContainer** (`alpine-imsa:3.22.0`) télécharge le JAR depuis l'Artifactory IMSA :
   `http://artefact.ul.agora.msanet:80/artifactory/agora-3rd-party-legacy/com/ibm/informix/ifxjdbc/4.10-JC5/ifxjdbc-4.10-JC5.jar`
2. **initFile** copie le JAR dans `/usr/lib/starburst/plugin/generic-jdbc-informix/` et démarre Starburst

---

## TODO — Points ouverts

| # | Sujet | Responsable | Prérequis |
|---|---|---|---|
| 1 | Renseigner host/port/database Informix dans `catalog-values.yaml` | Clément | Infos équipe BDD IMSA |
| 2 | Renseigner credentials Informix dans `secrets.yaml` | Clément | Compte service Informix |
| 3 | Activer catalog `cloudera` (décommenter + compléter Kerberos) | Pascal + Nicolas Radija | Configs Kerberos DigDash |
| 4 | Monter keytab Kerberos (secret K8s + additionalVolume) | Clément + Nicolas Radija | Keytab Starburst créé |
| 5 | Adapter DNS (`sep.poc.imsa.fr`, `portal.poc.imsa.fr`) | Clément / équipe infra IMSA | DNS interne IMSA |
| 6 | Confirmer nom image Portal dans Artifactory IMSA | Clément | — |
| 7 | Changer les mots de passe utilisateurs après déploiement initial | Pascal | Cluster démarré |
| 8 | Renseigner bucket + endpoint S3 dans `portal-s3-credentials.json` | Clément / équipe infra IMSA | Accès service S3 |
| 9 | Renseigner access/secret key S3 dans `portal-s3-credentials.json` | Clément / équipe infra IMSA | Compte service S3 |
| 10 | Définir et aligner `glue_aws_access_key` / `glue_aws_secret_key` dans `secrets.yaml` et `portal-values.yaml` | Pascal | Valeurs libres à choisir |
| 11 | Renseigner `catalog.default.location.uri` (bucket S3) dans `portal-values.yaml` | Clément | Bucket S3 disponible |
| 12 | Adapter hostname `portal.poc.imsa.fr` dans `portal-values.yaml` | Clément / équipe infra IMSA | DNS interne IMSA |
