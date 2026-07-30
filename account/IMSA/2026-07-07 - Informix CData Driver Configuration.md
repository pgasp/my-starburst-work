# Informix — CData JDBC Driver Configuration

**Contexte :** Le driver JDBC natif Informix (`informix-sqli`) contient un tiret dans le sous-protocole qui n'est pas accepté par le regex d'URL de SEP. Le driver CData résout ce problème en utilisant un format d'URL entièrement différent.

**Téléchargement :** https://www.cdata.com/download/download.aspx?sku=JIRN-V&type=demo&file=demo/JIRN-V/setup.zip
**Partenariat :** Starburst partenaire CData → pas de coût additionnel pour le POC.

---

## Fichiers du driver

| Fichier | Rôle |
|---|---|
| `cdata.jdbc.informix.jar` | Driver JDBC pur Java (Type 4/5, JDK 1.8) |
| `cdata.jdbc.informix.lic` | Licence — **doit être dans le même dossier que le JAR** |

---

## Activation de la licence (Linux/Mac)

```bash
java -jar cdata.jdbc.informix.jar --license
```

Génère `cdata.jdbc.informix.lic` à placer à côté du JAR (ou dans `~/.cdata/`).

---

## Classe du driver

```
cdata.jdbc.informix.InformixDriver
```

---

## Format de la chaîne de connexion

```
jdbc:informix:Server=<host>;Port=<port>;User=<user>;Password=<password>;Database=<database>
```

Forme alternative (si conflit avec d'autres drivers) :
```
jdbc:cdata:informix:Server=<host>;Port=<port>;User=<user>;Password=<password>;Database=<database>
```

### Exemple IMSA (à adapter)

```
jdbc:informix:Server=<informix-host>;Port=50000;User=<service-account>;Password=<password>;Database=<db-name>
```

> **Note :** Ce format remplace entièrement `jdbc:informix-sqli://host:port/database:INFORMIXSERVER=server` — le problème du tiret dans le sous-protocole disparaît.

---

## Outil de test de connexion (GUI)

```bash
java -jar cdata.jdbc.informix.jar
```

Ouvre une interface graphique "Connection Properties" pour builder et tester la chaîne de connexion. Bouton **Test Connection** pour valider, **Copy to Clipboard** pour récupérer la chaîne finale.

---

## Installation du driver dans SEP (K8s)

Le JAR doit être présent sur **tous les nœuds** dans `/usr/lib/starburst/plugin/generic-jdbc/`.

### Approche recommandée — PVC + initFile (copie JAR + .lic)

1. **Générer la licence trial une seule fois** sur une machine locale :
   ```bash
   java -jar cdata.jdbc.informix.jar -license
   # Entrer : TRIAL
   # → génère : cdata.jdbc.informix.lic
   ```
2. **Uploader JAR + .lic** sur un PVC accessible aux pods Starburst.
3. **Déclarer le volume dans les values Helm** :
   ```yaml
   additionalVolumes:
     - path: /tmp/cdata
       volume:
         persistentVolumeClaim:
           claimName: <nom-du-pvc>
   ```
4. **initFile** — copie JAR + licence au démarrage de chaque pod :
   ```bash
   initFile: |
     #!/bin/bash
     cp /tmp/cdata/cdata.jdbc.informix.jar /usr/lib/starburst/plugin/generic-jdbc/
     cp /tmp/cdata/cdata.jdbc.informix.lic  /usr/lib/starburst/plugin/generic-jdbc/
     chmod 755 /usr/lib/starburst/plugin/generic-jdbc/cdata.jdbc.informix.*
     echo "CData Informix driver installed"
     exec /usr/lib/starburst/bin/run-starburst
   ```

> ⚠️ Sans PVC, le fichier `.lic` ne persiste pas au redémarrage des pods. La génération dans l'initFile via `echo TRIAL | java -jar ... -license` est possible mais crée une nouvelle licence trial à chaque redémarrage — à éviter. Privilégier le PVC.
> Pour le POC (30 jours trial) → approche PVC ci-dessus.
> Pour la production → Phase 2 OEM (`generic-jdbc.cdata-oem-authentication.enabled=true`).

---

## Licencing — Deux phases

### Phase 1 — POC / Trial (approche immédiate pour IMSA)

Activer la licence trial sur chaque nœud :

```bash
sudo java -jar /usr/lib/starburst/plugin/generic-jdbc/cdata.jdbc.informix.jar -license
# Entrer "TRIAL" quand demandé → génère cdata.jdbc.informix.lic dans le même dossier
```

> ⚠️ En K8s, le fichier `.lic` ne persiste pas au redémarrage des pods — il faut le régénérer ou l'inclure dans l'image / le PVC.

### Phase 2 — Production / OEM (sans clé manuelle)

Une fois le POC validé, activer la licence OEM Starburst/CData via la propriété catalog :

```
generic-jdbc.cdata-oem-authentication.enabled=true
```

La clé OEM est appliquée automatiquement à l'URL de connexion — **aucun achat nécessaire, aucune clé à gérer**.

> Versions SEP compatibles : `474-e.22`, `476-e.18`, `477-e.10`, `479-e.5`, `480-e` et supérieures.
> IMSA POC tourne sur **480-e.1 LTS** ✅

> Référence interne : [How to connect Starburst Catalog via Generic JDBC + CData JDBC Driver](https://starburstdata.atlassian.net/wiki/spaces/STARBURST/pages/4930994193/How+to+connect+Starburst+Catalog+to+a+data+source+via+Generic+JDBC+Connector+and+CDATA+JDBC+Driver)

---

## Configuration du catalog SEP

```properties
# AVANT (driver natif — KO : tiret dans le sous-protocole)
# connection-url=jdbc:informix-sqli://<host>:<port>/<database>:INFORMIXSERVER=<server>
# generic-jdbc.driver-class=com.informix.jdbc.IfxDriver

# APRÈS (CData — OK)
connector.name=generic_jdbc
generic-jdbc.driver-class=cdata.jdbc.informix.InformixDriver
connection-url=jdbc:informix:Server=<host>;Port=<port>;User=<user>;Password=<password>;Database=<database>
case-insensitive-name-matching=true

# Pour production (Phase 2) — remplace la licence trial :
# generic-jdbc.cdata-oem-authentication.enabled=true
```

### Contexte thread Slack

- **Bug confirmé** : regex `^jdbc:[a-z0-9]+:(?s:.*)$` dans `BaseJdbcConfig` rejette `informix-sqli` (tiret interdit)
- **Solution retenue** : CData driver (option 1 de Maksym Fomenko) — URL `jdbc:informix:...` passe la validation
- **Option 2** (fix produit SEP) en parallèle — correction du regex dans `BaseJdbcConfig`, nécessite recompilation
- Thread : https://starburstdata.slack.com/archives/C01393YD2D6/p1783072867654179

---

## Références

- Doc locale : `file:///Users/pascal.gasp/Downloads/IBMInformixJDBCDriver/help/help.htm`
- Sections clés : `#pg_jdbcconnstring` (Building the JDBC URL), `#pg_JDBCconnectcode` (Connecting from Code)
