**Attendees:**
- Christophe VALMIR — CNAM (prestataire externe), OpenShift
- Stephane Henry — CNAM, Responsable Applications
- Pascal Gasp — Starburst, SA (absences ponctuelles pour d'autres appels)

**Action Items:**
- Pascal à préparer le fichier YAML BIAC (rôles, grants, masques, filtres, assignations) à partir de la dernière matrice d'habilitations, **domaine MATIS uniquement**
- Pascal à livrer l'alignement profils ↔ rôles : rôles Starburst = profils Passeport, un `SELECT` ne renvoie que le périmètre du profil actif
- Stephane Henry à relancer l'ouverture de l'accès à la base PostgreSQL de persistance
- Stephane Henry à voir avec Jean-Luc Cervantes si le POC doit aller jusqu'au bucket S3 (répertoires par utilisateur, tables Iceberg), et à lui transférer le compte rendu
- Stephane Henry à préparer ses requêtes de test sur le catalogue Oracle
- Christophe Valmir à repasser le catalogue Oracle en catalogue dynamique dès que la base PostgreSQL est accessible (réutiliser l'ordre `CREATE CATALOG` préparé en séance)
- Prochaine séance : jeudi 29/10 après-midi

**Meeting Summary:**
- Base PostgreSQL de persistance **toujours inaccessible** : persistance, BIAC et catalogues dynamiques restent désactivés
- Flux vers l'Oracle de recette ouvert ; compte de service en lecture seule créé par Diego Baron pour les données
- Identifiants des sources sortis de la configuration : un secret OpenShift unique (utilisateurs et mots de passe), chargé par `envFrom` sur le coordinator **et** les workers, référencé dans le catalogue par variable d'environnement
- Activation des catalogues dynamiques en échec au démarrage du coordinator ; repli sur un **catalogue Oracle statique** dans les values de déploiement
- Catalogue Oracle opérationnel en fin de séance : `SHOW SCHEMAS` liste les schémas, Stephane Henry voit les tables et vues du schéma Matis
- Périmètre du POC précisé : **domaine MATIS uniquement**, sur les vues créées par Diego Baron ; les autres domaines arriveront plus tard sous forme de nouvelles tables
- Pas de vues matérialisées ni d'optimisation prévues pour l'instant : exploration seulement ; le besoin S3 reste à confirmer

---------

# Session 4 POC Passeport Matis — Catalogue Oracle et gestion des secrets

Mardi 27 oct. 2026 — environ 2 h

## Base PostgreSQL et flux Oracle

En ouverture, Stephane Henry a vérifié l'état des flux : la base PostgreSQL de persistance **ne semble toujours pas accessible**, alors que le flux vers la base Oracle de recette l'est. Sans PostgreSQL, la persistance, BIAC et les catalogues dynamiques ne peuvent pas être activés.

Accès Oracle : un compte de service en lecture seule a été créé par Diego Baron. La base de recette contient l'ensemble des données de l'environnement, pas seulement Matis ; d'après Stephane Henry, les données de recette sont dépersonnalisées, et l'instance est la même que celle utilisée par ailleurs (CoeurDATA). Stephane Henry considère le flux comme ouvert puisqu'un autre projet se connecte déjà à cette instance.

## Secrets et identifiants des sources

Pascal a présenté la méthode retenue sur le lab Starburst : un secret Kubernetes unique contenant tous les utilisateurs et mots de passe des sources, chargé dans les pods par `envFrom`, puis référencé dans la définition des catalogues par variable d'environnement. Sur le projet précédent, les identifiants étaient écrits en dur dans la configuration. Christophe Valmir a créé un secret OpenShift standard (type Opaque, valeurs encodées en base64), avec un nom de variable distinct par base pour prévoir plusieurs sources.

Démonstration faite par partage d'écran sans afficher de mot de passe. Les manipulations ont été ralenties par la VDI de Christophe Valmir (copier-coller peu fiable, terminal limité, coupure quotidienne des flux à 10 h).

## Catalogues dynamiques puis catalogue statique

L'activation des catalogues dynamiques dans la configuration du coordinator a provoqué une erreur de configuration au démarrage. Pascal a conclu que ce mode n'était pas utilisable à ce stade. _(Déduction : les catalogues dynamiques s'appuient sur la base de persistance, encore inaccessible.)_

Repli : déclaration d'un catalogue `oracle` statique à la racine du fichier de values, à partir des propriétés de l'ordre `CREATE CATALOG` préparé. Erreurs corrigées successivement :
- guillemets et virgules hérités du SQL / JSON à retirer ;
- propriété `connector.name=oracle` manquante ;
- mauvaise variable d'environnement pour le mot de passe (celle d'une autre base au lieu de celle d'Oracle Matis) ;
- `envFrom` absent sur les workers : le coordinator démarrait mais les workers échouaient sur la variable du mot de passe.

Résultat : `SHOW SCHEMAS FROM oracle` liste les schémas des utilisateurs ; Stephane Henry voit ses tables et ses vues dans le schéma Matis. L'auto-complétion de l'éditeur de requêtes n'est pas disponible tant que la persistance n'est pas active.

## Performance Oracle (information de Pascal)

À la suite d'un appel avec l'équipe Oracle sur les données ERASME / SNIIRAM, Pascal a indiqué que la table des actes porte une limite de parallélisme de 4 : au plus quatre processus travaillent sur la table, quelle que soit la charge envoyée. Stephane Henry confirme un réglage hérité d'environ 15 ans, conservé lors du passage à Exadata.

## Périmètre du POC et suite

- Matrice d'habilitations : repartir de la dernière version d'Élodie, qui nomme déjà les vues ; Stephane Henry n'a pas d'objection sur les profils, il doit les aligner dans Passeport.
- **Domaine MATIS uniquement** : les autres domaines correspondent à des tables pas encore reçues.
- Objets : les vues (préfixe `V`) créées par Diego Baron.
- Pas de vues matérialisées ni d'optimisation de requêtes pour l'instant ; l'usage visé est l'exploration. Stephane Henry évoque toutefois un besoin S3 (tables Iceberg, répertoire personnel par utilisateur) dont la faisabilité et l'inclusion dans le POC restent à confirmer avec Jean-Luc Cervantes. Pascal rappelle que S3 comme catalogues dynamiques dépendent de la base PostgreSQL.
- Pascal prépare les fichiers YAML de déploiement BIAC et l'alignement profils ↔ périmètre (spécification du vendredi 23/10) ; tests d'intégration à la prochaine séance, jeudi 29/10 après-midi.
