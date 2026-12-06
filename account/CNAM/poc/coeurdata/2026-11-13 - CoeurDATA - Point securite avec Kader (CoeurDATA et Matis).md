**Réunion :** Point sécurité Starburst avec la sécurité CNAM (CoeurDATA et Matis) — vendredi 13 novembre 2026, 11h06-12h20 (visio)

_Source : transcription automatique fournie par Pascal, avec de nombreux passages déformés (« Starbucks », « Starbust », « Mattis », « Cœur latin », « Sniram », « roquette » pour requête, lignes de remplissage en anglais) et des tours de parole parfois coupés ou mal attribués. La démonstration sur le lab a été retardée : le cluster a mis du temps à démarrer. La transcription s'arrête vers 12h20, en cours d'échange. Note déposée par l'agent secondbrain à la demande de Pascal. Les inférences sont marquées _(inférence)_ ; les affirmations produit de Pascal sont rapportées comme telles, non vérifiées._

**Attendees :**
- CNAM (sécurité, Évreux) : Kader Kassed, Guillaume Lenoble (ingénieur sécurité, travaille aussi côté DIDD)
- Starburst : Pascal Gasp, Thierry Salmon-Legagneur (à partir de 11h35 environ)

**Action Items:**
- [ ] Pascal : regarder pourquoi le plan d'exécution montré n'applique pas d'abord le filtre Passeport avant la lecture (« il fait pas ce que je voudrais […] je veux regarder pourquoi »)
- [ ] Pascal : revérifier si la désactivation du téléchargement CSV désactive aussi l'affichage du résultat, et si la limite d'affichage (1 000 lignes) peut être abaissée (demande Kader / Guillaume : 20 ou top 50)
- [ ] Pascal : confirmer où arrivera l'outil d'analyse de requêtes annoncé dans la roadmap (SEP ou Starburst Portal) (« quand je serai sûr à 100 % »)
- [ ] Pascal : réfléchir à la stratégie de compte Oracle (compte technique avec pool de connexions vs un compte Oracle par utilisateur, comme pour SAP BO) ; pas de réponse attendue tout de suite selon Kader
- [ ] Kader / Pascal : définir la stratégie de clés (clé par cluster, par projet ou par cas d'usage ; référence de clé dans le coffre) et un modèle de politique générique déclinable _(inférence : action implicite, pas d'échéance)_
- [ ] Kader : associer Guillaume Lenoble au futur POC n°2 « avec plus de sécurité » évoqué par Christophe (comptes, habilitations côté Oracle) _(inférence : formulé comme intention, sans date)_
- [ ] Pascal : workshop avec Philippe Blanc pour comprendre son mode de travail (tables intermédiaires) — déjà annoncé par Pascal, rappelé ici

**Meeting Summary:**
- Objectif : faire un point global sur la sécurité des différents projets Starburst à la CNAM, pour anticiper les exigences non couvertes avant l'atterrissage des projets. Kader veut une vision 360 pour Guillaume, qui reprend le sujet Starburst (il avait travaillé sur l'écosystème portail fait avec Trino).
- Projets cités : DEMEX (selon Pascal : Kerberos de bout en bout, Starburst en passe-plat vers Oracle, sans fédération, Airflow branché dessus ; fonctionnel non creusé), Matis (soulager une solution actuelle qui ne tiendra pas la charge, d'après Kader _(transcription peu claire)_), CoeurDATA, PIEGE (pas pour maintenant : solution évoquée avec le métier, pas de financement, selon Kader).
- Pascal présente le modèle de couche sécurisée de CoeurDATA (vues sécurisées quasi 1 pour 1, profils limité / libre / data engineer, filtre caisse via Passeport, espace de travail). Kader valide le principe de consultation sans stockage pour le profil limité ; il juge le terme « libre » mal choisi (plutôt un profil « expert ») et voit le data engineer comme un « préparateur ».
- Chiffrement au rendu (après filtres et jointures) plutôt que sur les colonnes des bases sources : Kader confirme que c'est la bonne pratique, à condition que ce soit imposé dans la vue par le data engineer et jamais laissé à l'utilisateur. Les données en clair ne sont qu'en mémoire, le temps de la requête.
- Gestion des clés : coffre externe (Kader : « on utilisera celui de Toulouse ») ; clé locale pour le POC ; une clé unique pour Matis, plusieurs clés (par projet ou cas d'usage) pour CoeurDATA. Contrainte de Kader : cloisonnement strict entre zones pour un utilisateur habilité sur plusieurs zones.
- Volumétrie et disponibilité : Kader et Guillaume craignent les requêtes réelles des utilisateurs (programmes SAS de 2 000 lignes, produits cartésiens, jointure référentiel bénéficiaires × DCIR). « La disponibilité fait partie de la sécurité. » Pascal : groupes de ressources, limites mémoire et temps, rejet de la requête plutôt que plantage du cluster.
- Travail par tables intermédiaires (Philippe Blanc) : Kader distingue tables de travail et tables de restitution, et pose la question de la gouvernance des objets créés. Pascal propose un espace de travail sur la plateforme ou un Starburst au plus près de la source, avec fédération de clusters ; Kader évoque un Starburst de pilotage en cascade.
- Compte technique Oracle : solution du POC uniquement. La cible doit s'appuyer sur la sécurité et la traçabilité des bases sources. Limite de sessions Oracle sur un compte partagé. Sujet renvoyé à un POC n°2.
- Export : la limite d'affichage et le copier-coller posent problème pour la traçabilité SNDS des extractions massives.

---------

# Point sécurité Starburst avec Kader Kassed — CoeurDATA et Matis

Vendredi 13 novembre 2026, 11h06-12h20. Contexte : restitution du POC CoeurDATA de la veille ([[2026-11-12 - CoeurDATA - Restitution POC et lancement des tests metier]]). Pascal a partagé les diapositives de la présentation CoeurDATA, puis a fait une démonstration sur son lab.

## Périmètre du point

- Pascal : faire un point global pour vérifier la cohérence de l'ensemble et repérer les exigences non couvertes, « de telle sorte à ce qu'on n'ait pas de surprises […] quand les projets atterrissent ».
- Kader : anticiper les différentes implémentations de Starburst « pour des finalités différentes, avec certainement des architectures différentes ». Il souhaite que Guillaume Lenoble se mette à niveau : Guillaume n'est pas sur les expérimentations pour l'instant, sera sur Matis, et a « baigné » dans l'écosystème portail fait avec Trino à l'époque.
- Pascal travaille sur Matis et CoeurDATA ; DEMEX était déjà en implémentation.
- DEMEX, selon Pascal : Starburst utilisé pour la « kerberisation de bout en bout », routage vers les bases Oracle, pas de fédération (« juste du passe-plat »), Airflow connecté pour les traitements. Expérimentation technique faite il y a deux ans ; usage fonctionnel non creusé.
- PIEGE : « c'est pas pour maintenant » (Kader) ; solution évoquée avec le métier, pas de financement.
- Kader : « je ne comprends toujours pas le concept de CoeurDATA, mais ça, c'est une autre question » ; il demande à Pascal les possibilités et contraintes vues.

## Modèle de couche sécurisée (CoeurDATA)

- Besoin : fédérer deux bases sur des sites distants, dans des périmètres fonctionnels et des data centers différents (ERASME et SNIIRAM pour le POC, « plus large à terme »).
- Choix : pas d'accès direct des utilisateurs finaux aux bases ERASME / SNIIRAM depuis Starburst. Raisons données par Pascal : comptes de service aux droits potentiellement larges, propagation d'identité entre les deux bases, homogénéité du filtrage, et surtout « qui gère la cohérence quand on fait la jointure ». Kader, plus généralement : « pas d'accès direct aux sources sans application des politiques d'habilitation de l'outil ».
- Vues sécurisées quasi 1 pour 1 avec les tables sources, organisées par cas d'usage ; une même vue logique peut être reprise dans un autre cas d'usage sans copie de données.
- Profils : limité (par exemple 6 colonnes sur 108 pour VACT) et libre (93 sur 108) ; calculs issus des spécifications travaillées par Kader avec Émilie. Filtre des lignes par caisse de l'agent via Passeport.
- Espace de travail : aucun pour le profil limité (consultation seule). Kader : « c'est bien ça » ; ce qui l'intéresse est de savoir ce que l'outil permet par profil. Profil libre : Kader le voit comme un profil « plus expert », le terme « libre » n'est pas le bon. Pascal : « faudra renommer les éléments ».
- Profil data engineer : profil technique qui a accès aux deux silos et prépare les vues sécurisées selon la spécification. Kader : « c'est le préparateur », celui qui manipulait les fichiers de configuration en séance.
- Transformations anti-réidentification : troncature, fourchettes de valeurs ; la pseudonymisation / le chiffrement sera probablement traité en lot 2.

## Chiffrement : au rendu plutôt que sur les sources

- Pascal : Starburst peut chiffrer pendant l'exécution (extraction, chiffrement, puis jointure). Le pattern qu'il recommande : laisser les sources telles quelles et chiffrer au rendu de la vue, après filtre et jointure (exemple : 5 millions de lignes lues, 2 millions rendues : on chiffre les 2 millions). Selon lui, cela ne change rien à la visibilité ni à la sécurité, c'est un choix technique.
- Kader : d'accord, c'est ce qu'il avait proposé et « c'est dans les bonnes pratiques » : faire les jointures, puis appliquer le chiffrement en dernière étape, « si votre outil permet de le faire ». Condition : la règle doit être positionnée dans la vue par le data engineer ; « si c'est l'utilisateur qui doit taper une requête avec [le chiffrement], c'est pas bon, parce que l'utilisateur, il le fera pas ». Pascal confirme : c'est la vue générée par l'outil, pas la requête de l'utilisateur.
- Guillaume : où se trouvent les données en clair pendant le traitement, sont-elles stockées temporairement dans Starburst ? Réponse de Pascal : vue logique, pas de stockage ; les données sont en mémoire et évacuées à la fin de la requête. Guillaume reformule : « c'est présent, mais en mémoire uniquement ».
- Pascal sur l'exécution : pushdown (Oracle fait le traitement sur ses données en clair), seul le résiduel remonte ; dans une jointure entre deux bases, seuls les identifiants de jointure utiles sont poussés vers la seconde base, par vagues (filtrage dynamique), sauf si l'identifiant est lui-même la donnée à restituer en clair.
- Kader (profil sans stockage) : les règles s'appliquent dans tous les cas. Profil avec droit de créer des objets : Pascal répond qu'une copie (table créée à partir de la vue) contient ce que la vue rend, donc la colonne chiffrée. Kader : « c'est bien une pré-étape avant la mise en restitution, soit de fichiers, soit visuel dans l'outil ».
- Démonstration (lab, données fictives) : en profil data engineer comme en profil libre, la colonne sensible ressort chiffrée, y compris pour le créateur de la vue ; en profil limité, moins de colonnes visibles. Pascal précise que ce sont des algorithmes simples, « pas vraiment du chiffrement ».

## Gestion des clés

- Guillaume : comment sont gérées les clés, peut-on coupler un coffre (vault) ? Pascal : oui, l'algorithme va chercher la clé dans le coffre.
- POC : clé stockée localement, pas de coffre. Cible (Kader) : coffre externe ; des coffres sont mis en place à proximité, « on utilisera celui de Toulouse ». Kader rattache ce sujet au « POC numéro deux » évoqué par Christophe.
- Granularité à décider : clé propre au cluster, par projet ou par cas d'usage. Matis : une seule clé. CoeurDATA : « plusieurs petits Matis », chacun sa clé projet (Pascal) ; plusieurs vues sécurisées selon des « templates » de cas d'usage, par exemple une clé pour la fraude (Kader).
- Kader : un modèle de politique général, déclinable. Contrainte forte : les processus de l'outil doivent être cloisonnés ; un utilisateur habilité sur deux zones ne doit pas pouvoir interroger l'une depuis l'autre. Au changement de profil dans l'outil, les attributions de clés changent.
- Pascal : Starburst n'a pas aujourd'hui de gestion des clés ni d'habilitation sur les clés ; piste : une table indiquant, pour tel profil / groupe / projet, la référence de la clé dans le coffre (on ne stocke pas la clé). Kader : « mon groupe de vues sécurisées 1 aura la clé 1 dans le coffre, la vue sécurisée 2 aura la clé 2 ».
- Kader demande si les transformations peuvent provenir de l'outil de gouvernance de la donnée ; Pascal commence à répondre (« c'est là où je voulais t'emmener ») mais l'échange est interrompu par l'arrivée de Thierry. Non tranché.

## Volumétrie, disponibilité et requêtes lourdes

- Kader reste « perplexe » : des requêtes de plusieurs milliers de lignes, avant même le chiffrement, demanderont un cluster « méga costaud », pas « la petite machine avec 64 CPU » ; « plus ce sera petit au niveau résultat, mieux ce sera » ; gros travail d'architecture puisque tout se fait en mémoire.
- Guillaume : c'est aussi un travail d'accompagnement de la maîtrise d'ouvrage, sinon les utilisateurs feront « deux produits cartésiens étoile, étoile ». Exemple : référentiel bénéficiaires (« 70 » millions environ, chiffre peu audible) joint à une table DCIR de 10 milliards de lignes, même sur trois colonnes : plusieurs dizaines de Go de mémoire. « La disponibilité fait partie de la sécurité » ; un utilisateur ne doit pas « péter les 500 autres ».
- Kader : les requêtes présentées par Émilie sont « policées » ; il a vu un programme SAS de 2 000 lignes qui croise de gros volumes à la volée. Contrainte utilisateur proposée : le maximum de croisements doit être fait par le moteur Oracle. Alternative qu'il avait proposée : imposer une base pivot, sélectionner d'abord dans la première, passer le résultat à la seconde (Exadata), puis mettre en forme.
- Pascal :
  - Starburst rejette une requête qu'il ne peut pas traiter faute de mémoire, plutôt que de tomber.
  - Les groupes de ressources permettent de limiter mémoire et temps d'exécution par utilisateur ou par groupe, à régler finement.
  - Le cas le pire (10 milliards de lignes de chaque côté) reste un besoin métier qu'il faut dimensionner.
  - Il décrit le filtrage dynamique : envoi des clés de jointure à la seconde base par vagues, en flux.
- Outil d'analyse de requêtes (question de Kader : l'outil sait-il détecter un parcours mal construit ?) : Pascal dit disposer d'un outil d'analyse, prévu dans la roadmap pour arriver dans SEP ; il ne sait plus s'il arrivera dans SEP ou dans Starburst Portal et reviendra quand il sera sûr. À défaut, le plan d'exécution est disponible et peut être analysé, y compris par une IA (il le fait avec des modèles internes sécurisés).

## `SELECT *` et choix d'une vue unique avec politiques par profil

- Avec des colonnes restreintes par profil, `SELECT *` est refusé : l'utilisateur doit nommer les colonnes. Kader : c'est bien une règle qui s'impose à l'utilisateur ; avec une vue de 60 colonnes, il faudra les nommer.
- Alternative : une vue par profil (où `SELECT *` fonctionne). Choix de Pascal : une seule vue sécurisée avec des politiques par profil, pour ne pas dupliquer les règles (chiffrement, algorithme, autorisations) quand une politique change.
- Kader : c'est le travail du data engineer, pas de l'utilisateur ; comparable aux univers SAP BO, où l'utilisateur consomme ce qui a été préparé.
- Pascal observe que la CNAM fonctionne déjà ainsi côté Oracle : vues sécurisées exposées au métier, bascule de vues selon le profil à la connexion. Kader confirme.

## Tables intermédiaires et mode de travail (Philippe Blanc)

- Pascal rappelle l'objection de Philippe Blanc la veille : il veut travailler comme aujourd'hui, avec des tables intermédiaires, pas des requêtes ponctuelles. Workshop prévu avec lui.
- Options de Pascal : continuer dans Oracle ; ou un espace de stockage dans l'espace de travail de la plateforme ; ou un Starburst « derrière » la source (par exemple derrière ERASME) qui stocke côté source, puis fédération de clusters Starburst, sans déplacement global de données vers S3.
- Kader : c'est ce qu'il proposait, des espaces utilisateurs dans la base pour les résultats intermédiaires ; seul le résultat final remonte. Ses traitements peuvent durer longtemps (« sept heures »), d'où des étapes sécurisées.
- Question de Kader : comment appliquer une règle de gestion à un objet intermédiaire créé dans Oracle, inconnu du catalogue et du référentiel ? Héritage des règles de la source ? Mode « batch » avec des modèles de traitement fournis, et création d'un lien dans le référentiel au moment de la création de l'objet ; les objets intermédiaires peuvent disparaître une fois le traitement terminé.
- Kader distingue les données intermédiaires de travail et de restitution. Tronquer trop tôt casse les calculs (durées, délais : on perd les jours) ; stratégie : calculer les écarts dès la première étape, comme proposé dans la matrice. Il serait d'avis que les étapes intermédiaires ne soient pas visibles par l'utilisateur à travers Starburst (un exploitant Oracle peut les voir), les politiques s'appliquant à la restitution finale.
- Kader : c'est de l'accompagnement au changement ; « Philippe, tu ne travailleras plus comme maintenant […] », sinon « on pourra jamais faire une politique de sécurité fiable ».
- Pascal : en multi-sources, on doit partir de ce qui est exposé par chaque source, là où sont les règles de sécurité ; un besoin non couvert passe par une demande de dérogation à la source qui expose.
- Pascal : à plus grande échelle, poser des Starburst au plus près des domaines qui exposent la donnée ; toute donnée exposée à un consommateur externe passe par un filtre de sécurité piloté par l'entité qui la possède (exemple : SNIIRAM et ERASME autorisent l'export vers CoeurDATA).
- Kader : « c'est le Starburst du domaine qui fera les applications des règles du domaine », mais il faudra un Starburst de pilotage au-dessus, en cascade. Pascal (affirmation produit à vérifier) : possible via un « control plane » Starburst qui pilote plusieurs clusters ; chaque domaine garde la main sur la politique de sécurité de son cluster.

## Compte technique Oracle et habilitations côté source

- Guillaume : quel identifiant exécute les requêtes sur Oracle ? Pascal : un compte technique de service, aux droits larges sur les schémas ERASME ; d'où l'accès aux silos réservé au data engineer.
- Kader : c'est propre au POC (« ils ont créé un compte à l'arrache », comptes de type trigramme). La cible prévue est de s'appuyer sur les solutions des bases sources pour garder leurs politiques et leur traçabilité (Kader cite un mécanisme par base, mal transcrit : « Dgp » pour SNIIRAM, un autre pour ERASME).
- Kader : limite de connexions sur Oracle ; avec un compte technique partagé (exemple : 30 connexions), le compte se bloque ; « pas la bonne solution pour 2 000 utilisateurs ». Pascal : un compte technique avec pool de connexions et une limite de concurrence côté Starburst alignée sur la protection Oracle ; les requêtes en trop attendent.
- Alternative de Kader : un compte Oracle par utilisateur, comme pour SAP BO (même utilisateur dans SAP et dans Oracle, mêmes droits), Starburst restreignant encore : « double garantie, ceinture et bretelles ». Pascal : « il faut que je réfléchisse ». Kader : pas de réponse attendue maintenant ; le POC n°1 était « technico-fonctionnel » ; un POC n°2 avec plus de sécurité, proposé par Christophe, associera Guillaume.

## Plan d'exécution montré

- Pascal montre le plan : recherche d'abord dans Passeport de l'identité de l'utilisateur (3 lignes), puis application du filtre. Il note que le plan « n'est pas top » : le filtre devrait être appliqué avant ; il veut regarder pourquoi.
- Démonstration sur données fictives du lab (base renommée « pour faire le même séquencement ») ; Pascal précise que la vue lit une table du lab mais pourrait pointer sur une base Oracle.

## Export et affichage des résultats

- Kader : où est le bouton d'export ? Le copier-coller depuis la grille de résultats vers Excel fonctionne (proposé par le navigateur). Le téléchargement CSV (exécution et création d'un fichier) peut être désactivé, selon Pascal. Kader : à donner « avec parcimonie ».
- Guillaume : désactiver le téléchargement n'a pas de sens si l'affichage permet de copier-coller. L'affichage est limité à 1 000 lignes ; Guillaume voudrait pouvoir le limiter, par exemple à 20 (ou top 50). Pascal ne sait pas si ce réglage existe et va revérifier.
- Kader : l'enjeu est la traçabilité SNDS : voir un utilisateur repasser frénétiquement la même requête avec des décalages permet de détecter une sortie massive par copier-coller ; avec un affichage large d'office, rien n'est détectable. L'utilisateur n'a besoin que de vérifier que sa requête et ses chiffres sont corrects. La transcription s'arrête sur ce point.

## Points d'attention _(inférence)_

- Le filtre caisse du POC repose sur le compte technique Oracle et sur Passeport ; la sécurité attend en cible une identité propagée ou au moins des comptes respectant la traçabilité des bases sources.
- Le chiffrement au rendu et la stratégie de clés n'existent pas nativement dans Starburst selon Pascal : la table de correspondance profil → référence de clé est une proposition à concevoir et à faire valider par Kader.
- Les sujets de dimensionnement, de groupes de ressources et de limitation d'affichage sont des exigences de sécurité (disponibilité, traçabilité) à intégrer au REX du lot 1 et au périmètre d'un POC n°2.
