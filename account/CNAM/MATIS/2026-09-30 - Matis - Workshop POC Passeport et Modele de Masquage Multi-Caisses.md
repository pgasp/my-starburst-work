**Attendees:**
- EL MOUNTASSER FATIMA — CNAM (Paris)
- FAVRE CECILE — CNAM (Grenoble)
- Jean Cervantes — CNAM, Architecte Base de Données
- ORSINI ELODIE — CNAM (Évreux)
- Pascal Gasp — Starburst, SA
- Stephane Henry — CNAM, Responsable Applications
- Stéphane Monlibert — CNAM, Architecte Technique
- Thierry Salmon-Legagneur — Starburst, Account Executive
- VIRGILI GEOFFROY — CNAM (Paris)

**Action Items:**
- Elodie Orsini à demander à Émilie Le Tullier le format de classification par couleur utilisé sur CoeurDATA, pour produire l'équivalent par vue côté Matis
- Elodie Orsini à produire une première version du fichier par vue (colonnes visibles/masquées par profil) en s'appuyant sur ce format
- Pascal à générer un script de simulation de masquage à partir de cette première version, puis le retourner à Stephane Henry pour test en conditions réelles
- Thierry à envoyer un email à Cédric (copie Stephane Henry) pour démarrer le processus d'achat de licence
- Pascal à voir avec Cédric les ressources administrateur disponibles pour le déploiement du POC (Diego et Christophe déjà sur DMEX et surchargés, Joyce surchargée) — Stephane Henry cherche également en interne une ressource à l'aise avec OCP
- Pascal et Stephane Henry à caler un point dédié avec Jean Cervantes et Cécile Favre une fois l'environnement de recette construit, pour définir le périmètre exact du prochain palier (accrochage API Passeport seul, ou approfondissement)

**Meeting Summary:**
- POC d'intégration Passeport ↔ Starburst : faisable sans base de données dédiée, via un "bouchon" sur lequel positionner les droits (même logique que sur d'autres sujets déjà traités) — infra légère suffisante, le facteur limitant est la disponibilité d'un administrateur pour les déploiements
- Commande d'infrastructure dédiée à la prod : horizon 2027 au plus tôt (process d'achat), donc le POC se fera d'abord sur l'environnement de recette/dev où les ressources sont disponibles dès maintenant ; côté prod, quasiment aucun CPU disponible actuellement
- Version cible pour le build : Starburst 480 (déjà en registre interne, pas de dépendance bloquante identifiée)
- Côté intégration applicative, l'équipe CNAM est autonome en recette pour créer un profil applicatif Passeport et pour le SSO (création clients/secrets), dès lors que l'URL de redirection est fournie
- Ce qui sera construit en mode POC/V1 est explicitement présenté comme temporaire — à refaire proprement (bons flux, etc.) pour la vraie solution de production
- Maintenance à long terme du plugin Java Passeport↔Starburst : dans un premier temps côté Starburst/Pascal ; question ouverte sur la bascule vers une ressource interne CNAM (Ravidhu évoqué, déjà connu de la CNAM sur la plateforme Big Data) — équipe applicative CNAM réduite (3 personnes pour 180 applications)
- Le plugin est pensé comme un composant transverse réutilisable par d'autres clusters Starburst, pas seulement Matis — packaging visé : artefact Maven livré par Pascal
- Point de vigilance évoqué (non résolu) : un projet CNAM d'identité unique (conservation de l'identité lors d'un changement d'organisme) pourrait à terme impacter le format des appels à l'API Passeport
- Processus d'achat de licence : pas de document interne identifié à ce stade côté CNAM pour cadrer la démarche — à clarifier

## Modèle multi-caisses (profils Passeport ↔ rôles Starburst)

- Besoin confirmé : supporter le multi-caisses dès cette itération plutôt que de le différer
- Le champ "périmètre" de Passeport portera une ou plusieurs caisses (profil "réseau"/multi-caisses) ; pour un profil national, le périmètre reste vide (pas de filtre appliqué)
- Décision de conception : ne pas coder la distinction national/local/réseau en dur côté Starburst. À la place, créer un rôle Starburst par profil applicatif Passeport (rôle national, rôle réseau, rôle local, etc.) — le rôle Starburst porte déjà le périmètre de données correspondant
- Correspondance attendue : à peu près un rôle Starburst par profil applicatif Passeport — remarque d'Elodie Orsini : une optimisation est possible plus tard dans la mesure où certains périmètres s'incluent les uns dans les autres
- Point ouvert, non tranché en séance : une règle d'historique de données différente selon le profil (exemple cité : profondeur d'historique différente entre profil local et national) sortirait du cadre d'un simple row filter dynamique — à retravailler

## Modèle de masquage par vue (pattern repris de CoeurDATA)

- Même architecture à deux niveaux que sur CoeurDATA : une vue technique qui n'expose que les colonnes nécessaires (exclut certaines colonnes dès ce niveau, y compris des colonnes utilisées uniquement pour des jointures côté jobs), puis une vue sécurisée construite par-dessus qui applique la politique de masquage/RLS par profil (BIAC)
- Les utilisateurs ne doivent jamais accéder directement aux vues brutes, seulement aux vues sécurisées ; ce pattern peut s'empiler (vue de vues) et ces vues sécurisées sont elles-mêmes des candidates à devenir des Data Products
- Deux colonnes identifiées comme devant être masquées pour tous les profils : IDT et N2 (N2 étant un identifiant déjà chiffré à la source) — pour N2, le besoin exprimé est de restituer une valeur chiffrée/dérivée plutôt qu'un masquage complet (logique proche du hash salé déjà utilisé sur `benidf_act` côté CoeurDATA)
- Approche de modélisation discutée : lister explicitement les colonnes à exposer (allow-list) plutôt que la liste des colonnes à masquer (deny-list) quand le nombre de colonnes exposées est restreint ; Pascal propose de pouvoir générer l'équivalent deny-list par delta (DESCRIBE complet de la table moins les colonnes listées) si le format deny-list est préféré côté CNAM
- Côté outillage : Pascal dispose déjà d'un pipeline (YAML en entrée, dérivé d'un fichier Excel) qui génère la configuration de masquage et l'applique sur les clusters — même mécanisme qu'utilisé sur CoeurDATA
- Modèle à enrichir : au-delà de la vue, le fichier par vue devrait aussi porter le nom du schéma/catalog (toutes les tables Matis sont actuellement dans un seul catalog EDSM), pour pouvoir génériser l'approche à d'autres usages

## Suite

- Cadence maintenue : atelier hebdomadaire le mercredi, prochaine séance réduite à 1h30
- Échanges intermédiaires par email pour la production du fichier par vue côté Elodie Orsini

---------

# Projet Matis / Starburst — Workshop POC Passeport et Modèle de Masquage Multi-Caisses

Mercredi 30 sept. 2026

## Contexte POC et ressources

Discussion sur la faisabilité d'un POC d'intégration Passeport-Starburst sans environnement dédié complet : un déploiement Starburst minimal sur l'environnement de recette, avec un "bouchon" simulant les appels Passeport, permettrait de valider le principe (droits appliqués correctement) avant tout investissement d'infrastructure prod. La contrainte identifiée n'est pas la taille de l'infra mais la disponibilité d'une ressource administrateur capable de faire les déploiements (OCP). Côté Starburst, Pascal évoque Diego et Christophe (déjà occupés sur DMEX) et Joyce (surchargée) comme ressources existantes mais non disponibles immédiatement ; côté CNAM, Stephane Henry doit vérifier en interne (notamment avec Cédric) qui pourrait être mobilisé.

La version Starburst visée pour ce build est la 480, déjà disponible dans le registre interne CNAM, sans dépendance bloquante identifiée avec cette version.

## Autonomie côté intégration

L'équipe CNAM indique être autonome en environnement de recette pour :
- créer un profil applicatif Passeport et définir les périmètres associés
- réaliser les opérations SSO nécessaires (création de clients, de secrets), à condition de disposer de l'URL de redirection

Le travail réalisé dans le cadre du POC (V1) est explicitement qualifié de temporaire — il devra être refait avec les bons flux et la bonne architecture pour la cible de production.

## Maintenance du plugin et portée transverse

Question posée sur le porteur de la maintenance long terme du plugin Java d'intégration Passeport-Starburst : dans un premier temps, cette responsabilité resterait côté Starburst/Pascal, le temps que la solution se stabilise. Un point de vigilance est soulevé : un projet CNAM en cours sur l'identité unique (conservation de l'identité d'un utilisateur lors d'un changement d'organisme) pourrait avoir un impact, non chiffré à ce stade, sur le format des appels à l'API Passeport.

Côté CNAM, l'équipe applicative dédiée est restreinte (3 personnes pour environ 180 applications). Cécile Favre mentionne que Ravidhu (déjà intervenant Starburst connu de la CNAM, notamment sur la plateforme Big Data) a les compétences pour reprendre cette maintenance si besoin. Pascal souligne que le travail de déploiement côté CNAM se limiterait à un build Maven qu'il fournirait, et que le composant est pensé comme transverse — réutilisable par d'autres clusters Starburst au-delà de Matis, qui en est le premier porteur.

## Modèle multi-caisses

Le besoin de gérer plusieurs caisses par profil (et non une seule) est confirmé comme devant être traité dès cette itération. Décision de conception actée en séance : ne pas porter la logique métier national/réseau/local dans le code Starburst, mais créer un rôle Starburst dédié par profil applicatif Passeport, chaque rôle portant déjà son propre périmètre de données. Pour un profil national, le périmètre Passeport reste vide (absence de filtre). Elodie Orsini note qu'une correspondance quasi 1:1 entre profils applicatifs et rôles Starburst est attendue au départ, avec une possibilité d'optimisation ultérieure si les périmètres s'avèrent emboîtés les uns dans les autres.

Un point reste ouvert et non tranché : une profondeur d'historique de données différente selon le type de profil (exemple mentionné : local vs national) ne relève pas d'un simple filtre dynamique et devra être retravaillé séparément.

## Modèle de masquage par vue

Reprise du pattern déjà validé sur CoeurDATA : une vue technique restreint déjà les colonnes exposées (exclusion de colonnes non nécessaires, y compris celles utilisées uniquement pour des jointures techniques), puis une vue sécurisée appliquée par-dessus porte la politique de masquage et de filtrage par profil (BIAC). Les vues sécurisées peuvent s'empiler et deviennent des candidates naturelles pour devenir des Data Products.

Deux colonnes sont identifiées comme à masquer pour l'ensemble des profils : IDT et N2. N2 correspond à un identifiant déjà chiffré à la source ; le besoin exprimé est de pouvoir restituer une valeur dérivée chiffrée de cette colonne plutôt qu'un masquage complet — logique proche du hash salé par utilisateur déjà en place sur `benidf_act` côté CoeurDATA.

Sur la méthode de modélisation du fichier de classification par vue, discussion entre approche allow-list (lister les colonnes à exposer) et deny-list (lister celles à masquer) : Pascal propose l'allow-list quand peu de colonnes sont exposées, avec la possibilité de reconstituer la deny-list équivalente par delta à partir d'un DESCRIBE complet de la table si ce format est préféré côté CNAM. Le pipeline existant de Pascal (Excel → YAML → configuration de masquage appliquée en pipeline sur les clusters), déjà utilisé sur CoeurDATA, sera réutilisé ici.

Évolution identifiée pour le fichier de classification : au-delà du nom de la vue, il devra aussi porter le schéma/catalog cible, dans l'optique de généraliser l'approche à d'autres cas d'usage que Matis.

## Prochaines étapes

Elodie Orsini produit une première version du fichier de classification par vue (sur la base du format couleur CoeurDATA que Pascal doit lui envoyer, réalisé initialement avec Émilie Le Tullier). Pascal en tirera un script de simulation pour validation avant extension à l'ensemble des tables/vues. Cadence hebdomadaire maintenue le mercredi, prochaine séance resserrée à 1h30. Pascal doit également initier par email le processus d'achat de licence auprès de Cédric (copie Stephane Henry).
