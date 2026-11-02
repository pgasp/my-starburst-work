# Lecture de Parquet chiffré par colonne dans Starburst Enterprise — spécification de configuration

## Objectif

Permettre à Starburst Enterprise Platform (SEP) de lire des fichiers Parquet dans lesquels une ou plusieurs colonnes sont chiffrées avec Parquet Modular Encryption (PME), la clé étant fournie depuis un Secret Kubernetes aujourd'hui, puis depuis HashiCorp Vault.

SEP est en lecture seule sur ces données. L'écriture des fichiers chiffrés est réalisée en amont par un autre moteur (Spark par exemple).

## Décision d'architecture

Utiliser le connecteur Hive, et non le connecteur Iceberg.

Justification :

* Le connecteur Hive supporte la lecture de Parquet chiffré PME avec des clés par colonne, fournies localement. Voir [Hive connector — Starburst Enterprise](https://docs.starburst.io/latest/connector/hive.html).
* Le connecteur Iceberg supporte désormais la lecture du chiffrement Parquet natif, mais avec un modèle différent : chiffrement d'enveloppe au niveau fichier, adossé à un KMS cloud (AWS, Azure, GCP), sans clés par colonne ni clé locale. Voir [Trino PR #29882](https://github.com/trinodb/trino/pull/29882).
* PME permet nativement des clés différentes par colonne et pour le footer. Voir [Parquet Modular Encryption](https://parquet.apache.org/docs/file-format/data-pages/encryption/).

Conséquence à acter avec le client : le format de table Iceberg et le chiffrement par colonne avec clé locale sont mutuellement exclusifs dans SEP aujourd'hui.

## Configuration du catalogue

Fichier `etc/catalog/<nom_catalogue>.properties`

```properties
connector.name=hive

# Metastore : Starburst Metastore, compatible Glue
hive.metastore=glue
hive.metastore.glue.endpoint-url=http://starburst-portal:8080/api/v1/glue
hive.metastore.glue.region=us-east-1
hive.metastore.glue.catalogid=<catalog-namespace>
hive.metastore.glue.aws-access-key=${vault:secret/sep-metastore:access_key}
hive.metastore.glue.aws-secret-key=${vault:secret/sep-metastore:secret_key}

# Obligatoire avec Starburst Metastore
hive.metastore.glue.partitions-segments=1

# Système de fichiers
fs.s3.enabled=true
s3.region=<region>

# Parquet Modular Encryption — lecture
# Ces trois propriétés sont les SEULES propriétés de catalogue PME.
# Les clés ne sont PAS des propriétés de catalogue, voir section dédiée.
pme.environment-key-retriever.enabled=true
pme.aad-prefix=<prefixe_utilise_a_l_ecriture_ou_vide>
pme.check-footer-integrity=true
```

### Propriétés PME

| Propriété | Rôle | Défaut |
|---|---|---|
| `pme.environment-key-retriever.enabled` | Active le key retriever lisant les clés de déchiffrement | `false` |
| `pme.aad-prefix` | Préfixe AAD, doit correspondre à celui utilisé à l'écriture | vide |
| `pme.check-footer-integrity` | Valide la signature des fichiers à footer en clair | `true` |

### Clés de déchiffrement

Point critique confirmé par la documentation : lorsque `pme.environment-key-retriever.enabled` est activé, les clés se fournissent par des **variables d'environnement**, et non par des propriétés de catalogue. Les deux variables sont nommées littéralement :

* `pme.environment-key-retriever.footer-keys`
* `pme.environment-key-retriever.column-keys`

Ne pas les placer dans le fichier de catalogue ni dans une instruction `CREATE CATALOG`.

Format accepté pour chacune : soit une clé unique encodée en base64, soit une liste de paires `id:key` séparées par des virgules, où les clés sont encodées en base64 et où `id` doit correspondre au key metadata embarqué dans le fichier Parquet.

Exemple pour une colonne unique chiffrée avec l'identifiant de clé `kc1` :

```
pme.environment-key-retriever.column-keys=kc1:<CLE_BASE64>
```

Exemple pour plusieurs colonnes :

```
pme.environment-key-retriever.column-keys=kc1:<CLE_BASE64_1>,kc2:<CLE_BASE64_2>
```

## Gestion de la clé

La gestion des secrets SEP s'applique à n'importe quelle propriété de configuration, y compris les fichiers de catalogue. Voir [Secrets — Starburst Enterprise](https://docs.starburst.io/latest/security/secrets.html).

### Étape 1 — Secret Kubernetes, situation actuelle

Exposer les clés en variables d'environnement sur le coordinateur et tous les workers. Le nom de la variable doit être exactement celui attendu par SEP, points inclus :

```yaml
env:
  - name: pme.environment-key-retriever.column-keys
    valueFrom:
      secretKeyRef:
        name: pme-keys
        key: column-keys
  - name: pme.environment-key-retriever.footer-keys
    valueFrom:
      secretKeyRef:
        name: pme-keys
        key: footer-keys
```

Aucune référence à ajouter dans le catalogue pour les clés.

À vérifier au déploiement : les noms de variables contenant des points sont acceptés par Kubernetes dans la section `env`, mais ne sont pas exportables depuis un shell POSIX classique. Cela exclut de fait les déploiements non conteneurisés utilisant un simple `export`.

### Étape 2 — Vault, cible

Fichier `secrets.toml`, par défaut dans `/etc` :

```toml
secrets-plugins-dir="/usr/lib/starburst/secrets-plugins"

[vault]
secrets-provider.name = "vault"
address = "https://vault:8200"
auth-method = "KUBERNETES"
auth.kubernetes.role = "starburst"
```

L'authentification Kubernetes utilise par défaut le token de service account monté par Kubernetes sur `/var/run/secrets/kubernetes.io/serviceaccount/token`, ce qui évite tout token statique en configuration.

La syntaxe `${vault:path:key}` s'applique aux propriétés de catalogue, donc aux identifiants du metastore, mais **pas aux clés PME** puisque celles-ci sont des variables d'environnement du processus.

Pour les clés PME, la cible Vault passe donc par une matérialisation en variables d'environnement, au choix :

* Vault Agent Injector, avec un template écrivant un fichier sourcé au démarrage du conteneur
* External Secrets Operator, synchronisant Vault vers un Secret Kubernetes consommé comme ci-dessus

La seconde option est la plus simple ici, car elle conserve exactement le bloc `env` de l'étape 1 et ne change que l'alimentation du Secret.

## Points à valider en test

Ces éléments ne sont pas couverts explicitement par la documentation et doivent être confirmés sur le cluster cible.

1. Acceptation par Kubernetes des noms de variables d'environnement contenant des points, sur le coordinateur et les workers.
2. Combinaison PME et Starburst Metastore. Les propriétés PME sont des propriétés de catalogue du connecteur Hive, donc a priori indépendantes du type de metastore, mais la combinaison n'est pas documentée.
3. Valeur exacte de `pme.aad-prefix`, à récupérer auprès de l'équipe qui écrit les fichiers.
4. Correspondance des identifiants de clé entre le writer et la configuration SEP, les `id` devant correspondre au key metadata des fichiers.
5. Propagation de la clé sur tous les nœuds, coordinateur et workers.

## Limitations à communiquer

* SEP ne peut pas écrire de fichiers Parquet chiffrés. La lecture seule est supportée.
* Le connecteur Iceberg ne convient pas à ce besoin : pas de clés par colonne, pas de clé locale, KMS cloud requis, et écriture bloquée sur les tables chiffrées.
* Starburst Metastore n'expose pas le protocole Hive Thrift. Il expose une API compatible Glue en SigV4 et, optionnellement, l'API Iceberg REST. Un HMS Thrift reste nécessaire si le protocole Thrift est une exigence.
* L'image HMS packagée par Starburst est dépréciée et supprimée après 480-e. À partir de la LTS d'août 2026, SEP ne l'inclut plus. Voir [Metastores — Starburst Enterprise](https://docs.starburst.io/latest/object-storage/metastores.html).

## Procédure de validation

1. Déployer le catalogue sans les propriétés PME et vérifier l'accès au metastore avec `SHOW SCHEMAS`.
2. Créer ou enregistrer la table pointant sur les fichiers Parquet chiffrés.
3. Vérifier qu'une requête sur les colonnes en clair fonctionne.
4. Activer les propriétés PME et redémarrer le cluster.
5. Vérifier qu'un `SELECT` sur la colonne chiffrée retourne les valeurs déchiffrées.
6. Vérifier qu'une lecture sans la clé échoue, afin de confirmer que le chiffrement est réellement actif.
7. Tester un prédicat et une projection sur la colonne chiffrée, PME permettant les lectures sélectives.

## Sources

* [Hive connector — Starburst Enterprise](https://docs.starburst.io/latest/connector/hive.html)
* [Metastores — Starburst Enterprise](https://docs.starburst.io/latest/object-storage/metastores.html)
* [Secrets — Starburst Enterprise](https://docs.starburst.io/latest/security/secrets.html)
* [Object storage file formats — Starburst Enterprise](https://docs.starburst.io/latest/object-storage/file-formats.html)
* [Parquet Modular Encryption](https://parquet.apache.org/docs/file-format/data-pages/encryption/)
* [Trino PR #29882 — Add read support for Parquet encryption in the Iceberg connector](https://github.com/trinodb/trino/pull/29882)
