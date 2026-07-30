# POC Starburst — CData Informix Driver Setup

**Date :** 2026-07-07
**Contexte :** Le driver natif IBM (`ifxjdbc-4.10-JC5.jar`) est inutilisable avec SEP — tiret dans le sous-protocole `informix-sqli` rejeté par le regex `BaseJdbcConfig`. Solution : driver CData JDBC pour Informix. Starburst est partenaire CData → pas de coût additionnel pour le POC.

---

## Étape 1 — Télécharger le driver

```
https://www.cdata.com/download/download.aspx?sku=JIRN-V&type=demo&file=demo/JIRN-V/setup.zip
```

---

## Étape 2 — Générer la licence trial (une seule fois, hors cluster)

```bash
java -jar cdata.jdbc.informix.jar -license
# Entrer : TRIAL
# → génère : cdata.jdbc.informix.lic
```

---

## Étape 3 — Uploader JAR + licence dans Artifactory IMSA

Même dépôt que le driver IBM (`agora-3rd-party-legacy`), chemin dédié CData :

```
http://artefact.ul.agora.msanet:80/artifactory/agora-3rd-party-legacy/com/cdata/informix/cdata.jdbc.informix.jar
http://artefact.ul.agora.msanet:80/artifactory/agora-3rd-party-legacy/com/cdata/informix/cdata.jdbc.informix.lic
```

---

## Étape 4 — Mettre à jour les initContainers (`sep-poc-values.yaml`)

Remplacer `init-informix-driver` dans `coordinator` **et** `worker` :

```yaml
initContainers:
  - name: init-informix-driver
    image: "artefact-prod.sigmap.msanet:8082/msatech-docker-prod-intnord/alpine:latest"
    command: ["/bin/sh", "-c"]
    args:
      - >-
        wget -O /mnt/InContainer/cdata.jdbc.informix.jar
        "http://artefact.ul.agora.msanet:80/artifactory/agora-3rd-party-legacy/com/cdata/informix/cdata.jdbc.informix.jar"
        && wget -O /mnt/InContainer/cdata.jdbc.informix.lic
        "http://artefact.ul.agora.msanet:80/artifactory/agora-3rd-party-legacy/com/cdata/informix/cdata.jdbc.informix.lic"
        && chmod 644 /mnt/InContainer/cdata.jdbc.informix.*
```

---

## Étape 5 — Mettre à jour l'`initFile` (`sep-poc-values.yaml`)

Remplacer le bloc copie IBM :

```bash
# AVANT
cp /mnt/InContainer/ifxjdbc.jar /usr/lib/starburst/plugin/generic-jdbc/ifxjdbc.jar
chmod 644 /usr/lib/starburst/plugin/generic-jdbc/ifxjdbc.jar
```

par :

```bash
# APRÈS
cp /mnt/InContainer/cdata.jdbc.informix.jar /usr/lib/starburst/plugin/generic-jdbc/
cp /mnt/InContainer/cdata.jdbc.informix.lic  /usr/lib/starburst/plugin/generic-jdbc/
chmod 644 /usr/lib/starburst/plugin/generic-jdbc/cdata.jdbc.informix.*
```

Le reste de l'`initFile` (import CA MSA, `jvm.config`) est inchangé.

---

## Étape 6 — Activer le catalog Informix (`catalog-values.yaml`)

Remplacer le bloc commenté par :

```yaml
informix: |
  connector.name=generic-jdbc
  generic-jdbc.driver-class=cdata.jdbc.informix.InformixDriver
  connection-url=jdbc:informix:Server=<host>;Port=<port>;Database=<database>
  connection-user=${ENV:INFORMIX_USER}
  connection-password=${ENV:INFORMIX_PASSWORD}
  metadata.cache-ttl=30m
  metadata.cache-missing=true
  case-insensitive-name-matching=true
```

Renseigner `<host>`, `<port>`, `<database>` (équipe BDD IMSA).
`INFORMIX_USER` / `INFORMIX_PASSWORD` déjà prévus dans `secrets.yaml`.

---

## Déploiement

```bash
helm upgrade starburst starburst/starburst-enterprise \
  -f sep-poc-values.yaml \
  -f catalog-values.yaml
```

---

## Références

- Thread Slack engineering : https://starburstdata.slack.com/archives/C01393YD2D6/p1783072867654179
- Doc CData Confluent interne : [How to connect Starburst via Generic JDBC + CData](https://starburstdata.atlassian.net/wiki/spaces/STARBURST/pages/4930994193/How+to+connect+Starburst+Catalog+to+a+data+source+via+Generic+JDBC+Connector+and+CDATA+JDBC+Driver)
- Note locale driver : [[2026-07-07 - Informix CData Driver Configuration]]
