**Attendees:**
- Jean-Luc Cervantes — CNAM, Architecte technique Matis
- Christophe VALMIR — CNAM (prestataire externe), OpenShift
- Stephane Henry — CNAM, Responsable Applications (arrivé vers 15 h)
- Pascal Gasp — Starburst, SA

**Action Items:**
- Jean-Luc Cervantes / Stephane Henry à envoyer la liste complète des colonnes de toutes les tables du domaine MATIS concernées (pas seulement celles qui portent une règle)
- Jean-Luc Cervantes à interroger le projet (Élodie) et la sécurité (Kader, en congés) : pourquoi des colonnes bloquées pour tous les profils sont-elles présentes dans le schéma de publication, et validation sécurité du modèle « vues sécurisées dans Starburst »
- Jean-Luc Cervantes à vérifier si le périmètre est aujourd'hui renseigné dans Passeport pour les profils Matis
- Pascal à générer le fichier YAML BIAC à partir de la matrice (domaine MATIS) et à préparer le catalogue / schéma `matis` hébergeant les vues sécurisées, avec un profil data engineer plus large chargé de les construire
- Pascal à remonter le bug de changement de rôle de l'éditeur de requêtes (il faut exécuter deux fois)
- Pascal à repasser le dépôt GitHub du plugin en privé après le téléchargement de la 3.1 par la CNAM
- Christophe Valmir à réparer l'exposition du cluster (route / ingress, certificat) puis à proposer un créneau par mail : vendredi 30/10 ou lundi 02/11 au matin, sinon vendredi 06/11

**Meeting Summary:**
- **Base PostgreSQL accessible** : persistance, BIAC et catalogues dynamiques activés sur la recette ; plugin Passeport **3.1** installé (tar.gz poussé sur le Nexus CNAM)
- Démonstration sur le lab Starburst du modèle 3.1 (un rôle Starburst par profil Passeport, périmètre du seul profil actif, erreur si plusieurs profils actifs, national sans filtre) : « c'est tout ce qu'on voulait » (Stephane Henry)
- Jean-Luc Cervantes : aujourd'hui le périmètre **n'est pas** lu dans Passeport ; en production Oracle, chaque utilisateur interroge des synonymes `SM_xxx` pointant sur des vues régionales filtrées sur **`LSMCOD`** (codes des échelons locaux du service médical autorisés pour la région) ; 16 périmètres locaux
- Décision de principe : Starburst travaille sur les tables `SM_` (les `VSM_` de la matrice sont les vues nationales, sans filtre) et expose des **vues sécurisées** dans un schéma `matis`, sur lesquelles portent les droits BIAC ; accord de Jean-Luc Cervantes sous réserve de la sécurité
- Colonnes non listées dans la matrice : **restituées par défaut** pour tous les profils (Stephane Henry) ; Pascal préfère une liste explicite des colonnes autorisées, d'où la demande de la liste complète
- Tables de valeurs (suffixe `_V`) : non soumises à profil, restituées en entier pour tous
- Bug constaté dans l'éditeur de requêtes : un changement de rôle ne prend effet qu'à la deuxième exécution ; reproduit sur un autre environnement, donc pas lié au plugin
- TLS interne coordinator ↔ workers abandonné pour le POC ; la modification a fait disparaître la route OpenShift, problème de certificat du cluster en fin de séance : environnement indisponible

---------

# Session 5 POC Passeport Matis — Persistance, BIAC et modèle de vues sécurisées

Jeudi 29 oct. 2026 — après-midi, en deux parties (coupure en cours de séance), environ 2 h 20 au total

## Persistance, BIAC et plugin 3.1

Jean-Luc Cervantes avait fait créer la base PostgreSQL ; le réseau a confirmé l'ouverture du flux et Christophe Valmir a validé la connexion. Le cluster OpenShift accède déjà à l'instance Oracle des données fonctionnelles (flux ouvert pour d'autres projets).

En séance : catalogue statique Oracle commenté, catalogues dynamiques activés, coordinator redémarré et rattaché à PostgreSQL ; BIAC est actif. Conséquence immédiate : Christophe Valmir reçoit un refus d'accès au catalogue Oracle en rôle `public`, il doit passer en `sysadmin`. L'ordre `CREATE CATALOG` a été corrigé pour utiliser la variable d'environnement du mot de passe Oracle Matis.

Plugin Passeport 3.1 : archive tar.gz récupérée sur la release GitHub puis déposée sur le dépôt Nexus public Starburst de la CNAM, d'où l'initContainer la télécharge. Christophe Valmir a relevé que le dépôt GitHub était public ; Pascal l'avait rouvert pour le téléchargement et doit le repasser en privé.

## Modèle profils ↔ rôles et périmètre Passeport

Pascal a présenté à Jean-Luc Cervantes le principe retenu avec Stephane Henry : le nom du rôle Starburst est identique au nom du profil Passeport ; le plugin construit un dictionnaire profil → périmètre et applique le périmètre du profil actif. Démonstration sur le lab Starburst avec les comptes de test (local, réseau, national, double profil, aucun profil) :
- `SET ROLE` sur le profil local ou réseau : périmètre et lignes de ce seul profil ;
- plusieurs profils actifs : erreur explicite demandant de choisir un profil. Pascal préfère qu'en cas de doute la requête échoue plutôt que d'afficher des données non autorisées ; Stephane Henry valide ;
- profil national : aucun filtre.

Jean-Luc Cervantes a soulevé un point de fond : **aujourd'hui, le périmètre n'est pas stocké dans Passeport**. Les utilisateurs ont un profil Matis dans Passeport, mais le lien entre un compte et son périmètre est fait à la main côté Oracle. Pascal indique que le champ périmètre existe dans Passeport et que, d'après Stephane Henry, le métier est d'accord pour le renseigner. Jean-Luc Cervantes doit vérifier.

Il compte **16 périmètres locaux différents** (un par région, profils nommés d'après un code de nomenclature, par exemple 210). Pascal : le périmètre est une valeur lue dans Passeport ; seuls les profils (trois pour MATIS : local, réseau, national) doivent être créés dans Starburst.

## Fonctionnement actuel en production Oracle

D'après Jean-Luc Cervantes : chaque utilisateur interroge, dans son propre schéma Oracle, un synonyme portant le nom de la table (par exemple `SM_GDC_F`). Ce synonyme pointe sur une vue régionale (`VSM_GDC_F_<région>`) dont la clause `WHERE` restreint **`LSMCOD`** aux codes des échelons locaux du service médical autorisés pour la région. Ces listes ont été produites à partir de tables de correspondance et d'un fichier Excel, par un script généré (16 profils × nombre de tables, plus de 300 lignes). Il qualifie lui-même ce dispositif de « vieux » ; Starburst remplacera synonymes et vues régionales par un filtre appliqué dynamiquement à la connexion.

_(Déduction : le filtre Starburst porte donc sur `LSMCOD`, et le périmètre Passeport doit contenir des codes ELSM, ou être traduit en codes ELSM, et non des numéros de caisse.)_

## Matrice d'Élodie : vues ou tables

La matrice d'habilitations nomme des vues `VSM_…`. Jean-Luc Cervantes : ces objets correspondent à la **vue nationale**, sans clause de filtre, qui pointe directement sur la table ; les vues portant un `V` propre à la matrice n'existent pas en base. Les utilisateurs interrogent les tables `SM_…`.

Les tables dont le nom se termine par `_V` sont des **tables de valeurs** : non soumises à profil, restituées en entier quel que soit le profil.

## Décision : vues sécurisées dans Starburst

Proposition de Pascal, acceptée par Jean-Luc Cervantes et Stephane Henry :
- Starburst lit les tables `SM_` ;
- un schéma `matis` (catalogue métastore Starburst) héberge des **vues sécurisées** : une vue par table, sans les colonnes bloquées pour tous, avec les transformations éventuelles (fourchettes de valeurs, hachage, comme sur CoeurDATA) ;
- les droits BIAC des profils portent uniquement sur ces vues ; un profil data engineer plus large construit les vues (logique de self-service) ;
- les jointures entre données sensibles se font en clair dans la vue et le masquage s'applique à la restitution, ce qui évite d'appliquer une fonction de masquage ligne à ligne avant la jointure.

Pascal rappelle que ce modèle est celui de CoeurDATA, approuvé par la sécurité des données ; Jean-Luc Cervantes doit le confirmer auprès de la sécurité de Matis (Kader, en congés).

Point soulevé par Jean-Luc Cervantes : si des colonnes ne doivent être restituées à personne (les données « fortement sensibles à bloquer » de la matrice), pourquoi sont-elles présentes dans le schéma de publication ? Il préférerait qu'elles restent dans l'entrepôt et ne soient pas véhiculées jusqu'à la restitution. Il posera la question au projet (Élodie, Sopra) ; un futur cas d'usage pourrait les justifier.

## Colonnes non listées

Stephane Henry : la matrice ne liste que les colonnes qui portent une règle ; les autres sont restituées par défaut pour tous les profils. Pascal préfère éviter les refus explicites (risque de conflit entre règles) et décrire les colonnes autorisées, ce qui exige la liste complète des colonnes de toutes les tables concernées. Demande adressée à Jean-Luc Cervantes et Stephane Henry.

## Bug de changement de rôle dans l'éditeur de requêtes

En démonstration, après un changement de rôle dans l'éditeur, la première exécution reste sur l'ancien rôle et la seconde prend en compte le nouveau ; la première séquence après connexion fonctionne. Reproduit sur un autre environnement Starburst : non lié au plugin. Pascal le remontera.

## TLS interne et incident d'exposition

Tentative d'activer HTTPS entre coordinator et workers (TLS interne, keystore / truststore) : erreurs de certificat. Pascal propose de désactiver le TLS interne pour le POC (environnement de POC, l'installation finale sera traitée par les services professionnels) ; Christophe Valmir craint des problèmes de certificat récurrents. Après repassage en HTTP 8080, la route OpenShift a disparu ; retour à la configuration précédente via l'historique Git, sans effet. Christophe Valmir constate en fin de séance qu'un certificat du cluster n'existe plus et soupçonne des changements de firewall en cours. Environnement indisponible ; Christophe Valmir doit le réparer.

## Suite

- Pascal libère du temps vendredi 30/10 ou lundi 02/11 au matin ; il est ensuite à Londres trois jours, prochaine disponibilité vendredi 06/11. Christophe Valmir confirme par mail.
- Pascal prépare en parallèle le YAML BIAC et les scripts des vues sécurisées, dès réception de la liste des colonnes.
