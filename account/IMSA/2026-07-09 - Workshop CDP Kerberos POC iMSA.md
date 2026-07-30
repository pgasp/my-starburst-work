**Attendees:**
- Pascal Gasp — Starburst, Solutions Engineer
- Saravanan Prasadh (SP) — Starburst, Senior Consultant Kerberos (Inde)
- Clément Boulay — Sopra Steria, Technical Lead POC
- Khadija Boumahdi — IMSA, Ingénieure Infrastructure / Cloudera Admin
- Lionel Naessens — IMSA
- Nicolas Lesueur — IMSA, Infra

**Action Items:**
- **Nicolas** — Demande d'ouverture de flux : ports HMS et HDFS data nodes depuis K8s prod vers Cloudera prod
- **Nicolas** — Uploader `jdbc-4.10.13.jar` sur l'Artifactory accessible depuis K8s prod (remplacer ancienne version driver IBM)
- **Clément** — Ajouter `hdfs-site.xml` dans la config Starburst pour résoudre le hostname HA Cloudera (`RTCDB5059R-HA`)
- **Clément** — Résoudre l'accès Artifactory pour le téléchargement du wrapper JAR Informix (ancienne URL MSANET80 fermée)
- **Khadija** — Vérifier que la policy Ranger HDFS SASVA est propagée sur tous les paths `/data/` nécessaires
- **Pascal** — Clarifier la stratégie d'accès données CDP : impersonation users AD vs service account dédié Starburst
- **Pascal** — Suivre la résolution du driver IBM Informix avec Clément (version 4.10.13 à déployer)
- **Lionel / Nicolas** — Définir la stratégie d'accès CDP : impersonation (propagation Kerberos par user) ou service account dédié

**Meeting Summary:**
- Session de 2h avec SP (expert Kerberos Starburst, Inde) pour connecter Starburst à Cloudera CDP (HMS + HDFS)
- Fichiers Cloudera prod collectés et montés en K8s secrets : `core-site.xml`, `hive-site.xml`, keytab (user SASVA), `krb5.conf`
- Problème initial : HMS refusait la connexion → pas un problème réseau mais Thrift SASL (HMS attend du Kerberos chiffré, pas du plain)
- Fix : décommentage config Kerberos dans catalog-values (service principal, client principal, keytab path)
- **Milestone atteint : premier SELECT sur données CDP exécuté avec succès**
- Problème Ranger HDFS : user SASVA avait READ mais pas EXECUTE → Khadija a ajouté la policy HDFS
- Problème restant : hostname HA Cloudera (`RTCDB5059R-HA`) non résolvable depuis le container K8s → besoin `hdfs-site.xml`
- Point Informix en fin de session : erreur `IfxDatabaseMetaData.getSchemas(String, String)` non supportée → driver IBM trop ancien en Artifactory, besoin de la v4.10.13

*(No Chorus recording — session Teams interne)*

---------

# Workshop CDP Kerberos — POC iMSA

Mercredi, 09 Jul 26

## Contexte et point Informix

Pascal a briefé l'équipe sur l'état du connecteur Informix :
- Driver CData abandonné (protocole DRDA non supporté côté serveur IMSA)
- Wrapper JDBC IBM développé — instructions envoyées à Clément la veille
- Clément a un petit problème à résoudre sur la config wrapper
- SP (Saravanan Prasadh) invité spécifiquement pour la partie Kerberos/CDP — l'appel est maintenu sur CDP plutôt que d'attendre la résolution Informix pour ne pas perdre le créneau avec SP

## Collecte des fichiers de configuration Cloudera

SP a demandé à l'équipe IMSA si elle utilisait déjà CDP avec un moteur (Spark/Hive). Réponse : oui, Spark + Hive intégrés à la plateforme.

Fichiers récupérés directement depuis les serveurs Cloudera prod par Khadija :
- `core-site.xml` — configuration HDFS (nameservices, HA)
- `hive-site.xml` — configuration HMS (endpoint Thrift, authentification)
- `krb5.conf` — configuration Kerberos (realms, KDC)
- Keytab user **SASVA** (compte inactif récupéré pour le POC)

> L'endpoint HMS utilisé est celui de la **prod** (Rancher Prod / C59…), pas l'intégration — Lionel a confirmé que Starburst est déployé sur le cluster K8s de prod.

## Déploiement K8s et configuration Starburst

SP a guidé Clément sur :
1. Création d'un K8s secret pour chacun des 4 fichiers
2. Mount des secrets en volumes dans le pod Starburst (`/tmp/dmv/`)
3. initFile : copie vers `/etc/starburst/`
4. `jvm.config` : ajout de la propriété Kerberos (via Teams chat)
5. Catalog `catalog-values.yaml` : mise à jour endpoint HMS, activation filesystem Hadoop

## Diagnostic réseau et Thrift SASL

Première tentative de connexion : timeout / "connection closed by peer".

Tests réseau depuis le sidecar (netcat) :
- Port HMS 9083 : **fermé** depuis K8s → Nicolas doit faire une demande d'ouverture de flux
- Le port PostgreSQL (utilisé en référence) répond normalement → le sidecar fonctionne

SP a analysé les logs : l'erreur n'est pas un problème réseau pur mais **Thrift SASL** — le HMS rejette les connexions non-Kerberos (plain text). Il attendait une connexion chiffrée Kerberos.

**Fix** : décommentage des lignes 81–84 dans `catalog-values.yaml` :
```yaml
hive.metastore.authentication.type=KERBEROS
hive.metastore.service.principal=hive/_HOST@REALM
hive.metastore.client.principal=sasva@REALM
hive.metastore.client.keytab=/etc/starburst/sasva.keytab
```

Après déploiement : **HMS accessible, métadonnées disponibles** (show schemas / show tables fonctionnels).

## Problème Ranger HDFS — permissions EXECUTE

Premier `SELECT *` sur une table : `Permission denied` côté HDFS.

Analyse : user SASVA avait une policy Ranger avec droit **READ** uniquement sur les paths `/data/`. HDFS requiert aussi **EXECUTE** pour traverser les répertoires.

Khadija a ajouté la policy HDFS manquante pour SASVA sur `/data/dem/...`.

**Résultat : premier SELECT sur données CDP exécuté avec succès.** (Table `dev_ref_par_regle_norme` — une seule colonne, normal, c'est une table de paramètres.)

## Problème restant : résolution hostname HA Cloudera

L'erreur `unknown host: RTCDB5059R-HA` indique que le nom logique du cluster HDFS HA n'est pas résolvable depuis les containers K8s.

Le `core-site.xml` contient la déclaration du nameservice HA (`fs.defaultFS=hdfs://RTCDB5059R-HA`) mais le mapping vers les namenodes physiques est dans `hdfs-site.xml` (non encore fourni).

**Action** : Khadija doit transférer `hdfs-site.xml` à Clément qui le montera en K8s secret et le référencera dans la config Starburst.

## Informix — analyse en fin de session

Clément a partagé la stack trace de l'erreur Informix :
```
java.sql.SQLException: Method not supported : IfxDatabaseMetaData.getSchemas(String, String)
```

Pascal a analysé : cette méthode est **correctement implémentée dans la version 4.10.13** du driver IBM — elle n'existe pas dans les versions antérieures. Le driver présent dans Artifactory est trop ancien.

Problème supplémentaire : l'URL Artifactory `agora-3rd-party-legacy` utilisée par DBeaver (MSANET80, ancienne URL) n'est pas la même que celle accessible depuis le K8s de prod. Nicolas doit uploader le driver 4.10.13 sur le dépôt prod Artifactory.

Lien Maven Central driver IBM 4.10.13 :
`https://repo1.maven.org/maven2/com/ibm/informix/jdbc/4.10.13/jdbc-4.10.13.jar`

## Stratégie accès CDP — point ouvert

Pascal a posé la question sur la stratégie d'accès aux données CDP :
- **Impersonation** : propagation du user authentifié (AD/LDAP) jusqu'au HDFS via Kerberos delegation token — chaque user a ses droits propres
- **Service account** : Starburst utilise le keytab SASVA (ou dédié) pour tous les accès — gestion des droits côté Starburst

Pas de réponse tranchée de l'équipe IMSA — à définir avec Lionel et Nicolas.
