**Réunion :** CoeurDATA — revue du support REX lot 1 proposé par Pascal — vendredi 13 novembre 2026, 16h02-17h22 (visio)

_Source : transcription automatique fournie par Pascal, avec des passages déformés (« Lorex » pour le REX, « Starbucks / Starbust » pour Starburst, « Sniram » pour SNIIRAM, « Curdata / cœur d'ata » pour CoeurDATA, « roquette » pour requête, « H » pour hash, lignes de remplissage en anglais) et des tours de parole parfois coupés. La séance s'est faite écran partagé, avec annotations de Pascal sur les diapositives : certaines références (« ici », « cette boîte ») ne sont pas reconstituables. Les échanges personnels de début de séance sont omis. Note déposée par l'agent secondbrain à la demande de Pascal. Les inférences sont marquées _(inférence)_._

**Attendees :**
- CNAM : Christophe Bechemil (Évreux, animateur), Laurence Auvray (Paris), Joyce Lambert (Évreux), Clément Grisel (Évreux), Kader Kassed (Évreux, sécurité, à partir de 16h47 environ), Aziz Jahah (Évreux, « invité surprise »), Olivier Calis (Évreux), Cécile Favre (Grenoble, intervention non audible)
- Sopra / SSG : Clément Boulay (Nantes), Alban Lermechain
- Starburst : Pascal Gasp

**Action Items:**
- [ ] Pascal : envoyer la version amendée du REX (V1) le 17/11, selon le compte-rendu de Christophe du 16/11 (annoncée en séance pour lundi 16/11 au soir), avant le CSP du mercredi 18/11
- [ ] Comité d'Architecture du 04/12 : une diapositive de communication (selon le compte-rendu de Christophe du 16/11)
- [ ] Christophe : mettre à l'ordre du jour du CSP du mercredi la mise à jour du REX par toutes les parties prenantes, sur la base du PowerPoint de Pascal ; annoter lui-même le support
- [ ] Alban, Clément Boulay, Yannick : première passe sur le support dès que possible (Yannick revient jeudi)
- [ ] Christophe sollicite aussi l'équipe Sopra et l'équipe d'Olivier pour contribuer
- [ ] CNAM (Christophe et autres) : fournir à Pascal les domaines fonctionnels et les données associées, pour sortir le schéma cible du couple ERASME / SNIIRAM
- [ ] Clément Grisel : relancer lundi la sécurité (retour de Stéphane Roussel) pour l'intégration des 4 testeurs dans le bon groupe Active Directory ; Christophe peut appuyer
- [ ] Christophe : diffuser la présentation de la restitution du 12/11 (bloqué par sa messagerie)

**Meeting Summary:**
- Séance prévue pour organiser le REX (qui fait quoi), finalement consacrée à la revue du support déjà préparé par Pascal.
- Retour sur la restitution du 12/11 : démo jugée à mieux préparer (Christophe, Clément Boulay), mais messages passés, notamment « ce n'est pas un sujet de perf » ; Clément Grisel note qu'elle a attisé la curiosité des utilisateurs.
- Corrections demandées sur le support : préciser l'environnement (cluster de production, données de recette), les sites (SNIIRAM à Évreux, ERASME à Dijon), rendre explicite la sécurité à la colonne, mettre en avant le coût du hash selon l'endroit où il est appliqué, la mise en cache par vues matérialisées, et la requête unique sur les 4 silos MIAM (oubli signalé par Kader).
- Chiffrement : une clé par cas d'usage (coffre externe), les vues sécurisées de chaque cas d'usage dans un schéma propre au cas d'usage ; deux cas d'usage ne se joignent pas, les croiser revient à créer un nouveau cas d'usage avec sa clé (vues reprises, pas copiées) ; les sources restent en clair et joignables (précision de Pascal après la réunion). Un premier niveau commun au socle a été évoqué en séance par Christophe et Laurence, ce n'est pas le modèle retenu.
- Périmètre : le REX porte sur le lot 1 tel que réalisé ; REX technique séparé du REX métier (attendre la fin des tests métier).
- Architecture cible : débat sur des Starburst de proximité par domaine fonctionnel ; Christophe craint une inflation de Starburst et de licences, Kader demande un comparatif avec un Starburst central unique.
- Le REX est une vraie présentation de restitution, à diffusion interne CNAM.

---------

# Revue du support REX lot 1 CoeurDATA

Vendredi 13 novembre 2026, 16h02-17h22. Contexte : lendemain de la restitution ([[2026-11-12 - CoeurDATA - Restitution POC et lancement des tests metier]]) et du point sécurité du matin ([[2026-11-13 - CoeurDATA - Point securite avec Kader (CoeurDATA et Matis)]]). Christophe avait calé la réunion pour lancer l'organisation du REX ; Pascal a présenté le jeu de diapositives qu'il avait préparé (« j'ai prémâché le travail ») et annoté en séance.

## Retour sur la restitution du 12/11

- Christophe : la partie démo « aurait pu être un peu plus léchée » et plus fluide ; la communication était claire et les participants ont eux-mêmes répété que ce n'était pas un sujet de perf. « Je pense que les messages sont passés sur ce lot. »
- Clément Boulay : d'accord, la démo aurait pu être plus efficace.
- Clément Grisel : réunion plutôt bien rodée, qui a « le mérite d'attiser la curiosité des utilisateurs » ; il faut les faire mettre les mains dedans « tant que c'est chaud ». Il demande à Christophe de diffuser la présentation.
- Pascal reconnaît un manque de préparation de la démo. Retour attendu des participants la semaine suivante.

## Comptes des 4 testeurs

- Joyce : comptes pas encore opérationnels ; ses ajouts manuels dans le LDAP sont supprimés peu après ; demande faite à la sécurité, sans retour. Deux des quatre personnes n'avaient pas de compte ADM.
- Clément Grisel : tout est prêt côté équipe ; reste l'intégration des utilisateurs dans le bon groupe Active Directory côté sécurité. Stéphane Roussel absent hier et aujourd'hui, retour lundi ; deux DDS refaites avec toutes les informations ; Guillaume Lenoble sollicité mais chargé.
- Christophe insiste : si les testeurs reçoivent leur compte dans deux semaines, « ça le fait pas ».

## Environnements et sites

- Christophe : distinguer les tests techniques (sur un Starburst de préprod, selon lui) et les tests métier (sur un Starburst de prod) ; peut-être deux architectures à présenter. Précision de Pascal après la réunion : tests techniques sur les Starburst hors production et de production, tests métier sur le Starburst de production.
- Laurence n'était pas claire sur l'environnement des tests Data Office / DSES. Pascal : c'est un cluster de production qui interroge les bases de recette ERASME et SNIIRAM, pour faciliter l'accès des utilisateurs. Laurence : Martin (identité à vérifier) pense que ce sera sur de la prod ; elle comprend la confusion. Pascal : il faudra corriger les diapositives présentées pour montrer où sont les silos.
- Volumes : Laurence pensait à des volumes simulés (un seul MIAM répliqué). Pascal précise que le POC a travaillé sur les volumes réels de recette (précision de Pascal après la réunion : rien de simulé n'a été montré aux autres équipes, il n'y a pas lieu d'en parler dans le REX). Clément Boulay : de l'ordre du milliard de lignes sur la plus grosse table ERASME (chiffre déformé par la transcription, à vérifier), les autres plus petites.
- Christophe veut faire apparaître les deux sites : SNIIRAM à Évreux, ERASME à Dijon, et lever toute ambiguïté : « tout ça, c'est des données hors prod ». Pascal ajoutera un cadre « environnement de recette ».
- Écueil technique oublié dans le support (Pascal) : une base a changé de version en cours de POC (le vendredi précédent). Christophe : les recetteurs suppriment des tables ; il a fait une DDS au responsable de la recette pour sécuriser la liste des tables utilisées par le POC.

## Couche sécurisée : une vue par cas d'usage

- Pascal rappelle le principe retenu : une vue sécurisée par cas d'usage, qui ramène dans un même ensemble les tables des deux silos ; profils limité (38 colonnes visibles sur 390), libre (314 sur 390) et data engineer (met en place les vues, accès à toutes les bases). Christophe confirme que c'est bien ce qui a été fait.
- Vues en mode DEFINER : le definer a accès à la base Oracle ; filtrage par caisse (Pascal a retiré la mention Passeport de ce niveau pour éviter la confusion).
- Transformations appliquées dans les vues : hash salé aujourd'hui, chiffrement à terme ; tranches, écarts, etc. Pascal inverserait les deux boîtes du schéma : on transforme d'abord, puis on expose dans la vue.
- Restitution (écrans, CSV ou CTAS) : la donnée copiée est forcément la donnée déjà filtrée et transformée ; pas de risque d'exporter une donnée en clair. Pascal souligne que ce point n'était pas clair pour Kader.
- Christophe a demandé si la case « Ce qui est acquis / Limites constatées » fait partie du REX. Pascal : oui ; il faut « imposer les vues sécurisées » pour faire la couche, et ne pas poser les droits directement sur les sources (formulation à reprendre).

## Chiffrement par cas d'usage

- Reporté au lot 2 : remplacer le hash par un chiffrement avec une clé, potentiellement dans un coffre. Question ouverte : gérer le secret par identifiant, par groupe d'utilisateurs ou par cas d'usage.
- Proposition de Pascal : une clé par cas d'usage. Les données d'un cas d'usage exportées ne peuvent pas être jointes à celles d'un autre cas d'usage, chiffrées avec une autre clé.
- Laurence : deux cas d'usage peuvent avoir besoin de se croiser, l'un voyant l'autre sans réciprocité. Pascal : c'est un troisième cas d'usage. Les vues n'étant pas des copies, on peut ramener les vues voulues dans un nouveau schéma (un cas d'usage = un schéma) qui porte sa propre clé. Laurence : « le cas d'usage 1 a le chiffrement 1, le 2 le chiffrement 2, et le 3 un chiffrement 3 qui n'a rien à voir ».
- Christophe : les données sources ne bougent pas et doivent rester joignables. Le socle CoeurDATA (boîte grise de gauche du schéma) pourrait porter un premier niveau de chiffrement, à condition que toutes ses données aient le même. Laurence : « ça répondrait à notre besoin […] chiffre 1 et chiffre 2, les deux niveaux de chiffre ». Christophe : « c'est vendu ».
- Précision de Pascal après la réunion : le modèle retenu n'est pas à deux niveaux. Une clé par cas d'usage, les vues sécurisées du cas d'usage positionnées dans un schéma propre au cas d'usage ; les sources ne sont pas chiffrées et restent joignables.
- Pascal : convergence avec le point sécurité du matin, où Kader a validé le chiffrement au rendu imposé dans la vue.

## Sécurité à la colonne et SELECT *

- Christophe : un acquis du lot 1 est la politique de sécurisation à la colonne (masque, hash, tranches par colonne), qui n'apparaît pas assez dans le support. Pascal : elle n'est visible qu'en filigrane (nombre de colonnes par profil) ; il refera une diapositive qui l'explicite (sécurité à la ligne et à la colonne, chaque colonne avec sa règle de transformation).
- Limite constatée et démontrée en séance par Pascal : en profil limité, un `SELECT *` sur la vue est refusé, car le moteur refuse l'accès à des colonnes non autorisées ; il faut nommer les colonnes (la complétion de l'éditeur liste celles autorisées). En profil libre, le même `SELECT *` passe.
- Laurence : « je veux mes 38 colonnes, il faut que je me les tape toutes ». Clément Boulay demande s'il existe une solution sans créer deux vues. Pascal : la seule serait une vue par profil, soit le produit du nombre de profils par le nombre de vues, vite ingérable même en génération automatique. À arbitrer selon le retour des métiers.

## Filtrage ERASME vs SNIIRAM

- Christophe : les règles d'accès diffèrent ; ERASME s'attaque par code caisse, SNIIRAM par dates (date de mandatement), sans code caisse. Les utilisateurs DSES ont pris l'habitude de filtrer par date de mandatement pour attaquer des tables très volumineuses ; ils garderont cette démarche face à Starburst.
- Pascal : distinguer le problème technique (stockage partitionné par date) du fonctionnel ; la lecture qu'il avait eue d'Émilie partait des assurés puis des praticiens. Il reconnaît une lecture biaisée : il faut capter l'angle d'attaque réel du métier, puis analyser les requêtes et ce que l'on peut proposer en filtrage. Christophe : « c'est l'intérêt du test ».
- Pascal : le code caisse n'est pas la clé de jointure, c'est le code de filtrage des utilisateurs ; sur les profils nationaux, il n'y en aura peut-être pas. Christophe : des sources sans code caisse pourront être jointes.
- Blocages rappelés : requêtes qui n'aboutissent pas toutes sur la base ERASME de Dijon (limite liée à la plateforme de recette) ; table Passeport provisoire créée pour gérer les périmètres (filtrage par caisse) en attendant l'intégration Passeport, chantier en cours côté Matis dont CoeurDATA bénéficiera (cohérence entre projets à faire remonter). Comptes Oracle à droits larges : solution POC, à rediscuter avec la sécurité.

## Coût du hash : au rendu plutôt qu'avant jointure

- Christophe regrette qu'aucune conclusion ne soit tirée sur le temps passé à hacher.
- Pascal a testé dans son environnement miniaturisé : hacher dans les vues sécurisées de base, puis construire des vues sur des données déjà hachées, a coûté environ 30 % sur la requête, car on hache des données dont on n'a pas besoin. Appliqué à la projection de la requête de la vue, après les filtres caisse et les jointures (si elles ne portent pas sur des colonnes chiffrées), le hash ne porte que sur les données restituées. Implémentation montrée : hash avec concaténation d'un grain de sel (l'utilisateur courant), à remplacer par une fonction qui ira chercher une clé de chiffrement.
- Christophe : « un enseignement super important qu'il faut qu'on mette en avant », utile pour les tactiques et stratégies de la CNAM.

## Vues matérialisées : constat ou solution ?

- Kader demande d'ajouter les éléments du matin : traitement de données intermédiaires (pas forcément chiffrées, pour l'efficacité) vs vue restituée chiffrée ; le lot 1 était un contexte particulier « je fais une requête, je restitue », pas une chaîne de requêtes. Pascal cite Philippe Blanc et l'usage des tables intermédiaires à capter.
- Christophe recadre : le REX porte sur le lot 1 tel que réalisé ; séparer REX technique et REX métier, ce dernier après la fin des tests métier. Pascal est d'accord et retire du support les éléments relevant de l'usage (dont la partie SAS).
- Christophe veut formaliser l'enseignement technique : en requêtant directement, on a atteint une limite (requêtes qui n'aboutissaient pas, liée aux infras de test de Dijon) ; la réponse a été un outil de la boîte à outils Starburst, la vue matérialisée (mise en cache), et les tests ont pu être faits. « Starburst, ce n'est pas qu'un truc qui fait des vues partout. » Laurence : cela apprend aussi comment construire CoeurDATA.
- Pascal : la limite est contextuelle ; « si ERASME était un Exadata, on n'aurait même pas vu le problème ».
- Kader : la formulation du support (« éviter les problèmes techniques sur la source ») est trop générique ; il faut parler de stockage de l'information sur S3. Il craint qu'on fasse d'un cas particulier une généralité et qu'on donne de faux espoirs : c'est un contournement, pas une solution, qui « ne sera pas acceptée dans tous les cas », et d'autres problèmes techniques ne sont pas corrigés. Christophe maintient que c'est un constat factuel (« j'avais une requête qui n'aboutissait pas, j'ai trouvé une solution et elle a abouti »). Pascal reformulera et laissera chacun commenter.

## Architecture cible

- Pascal présente sa proposition, basée sur l'expérience du POC : des Starburst au niveau des domaines qui exposent leurs données, et CoeurDATA qui fédère et met à disposition des cas d'usage avec chiffrement au rendu. CoeurDATA ne serait pas un silo unique mais l'ensemble de ces clusters. Chaque domaine peut faire ses propres vues matérialisées ; même si un consommateur stocke une vue, il ne stocke que des données chiffrées au rendu (« propagation de la sécurité tout au long de la chaîne ») ; chaque domaine est responsable de sa sécurité et de ce qu'il autorise à consommer. Gains attendus selon Pascal : perf, réseau (non encore mesuré), gouvernance.
- Christophe : parler de domaines de données, avec deux exemples (par exemple un domaine médical), plutôt que d'ERASME et SNIIRAM, peu vendeurs pour une vision cible. Pascal est d'accord : ne pas appeler le cluster « Starburst du domaine ERASME » mais « Starburst d'un domaine fonctionnel », et montrer que ce n'est pas du 1 pour 1 (un Starburst peut couvrir plusieurs bases ou plusieurs domaines). Il a besoin de la CNAM pour les domaines.
- Christophe craint la question d'une « inflation de Starburst disséminés partout » et des licences (il cite Olivier Lafosse comme interlocuteur possible). Pascal : licence au nombre de cœurs (vCPU) ; le but n'est pas un Starburst par base mais de libérer la donnée par domaine pour les cas d'usage cross-domaine.
- Kader demande un comparatif avec un seul gros Starburst central qui fait tout ; pour lui, il « va s'étouffer rapidement ». Il rapproche le principe des accesseurs de proximité déjà mis devant chaque base dans un autre projet : un Starburst de proximité fait les prétraitements et remonte une information minimisée.
- Aziz : des utilisateurs habilités uniquement sur un domaine (par exemple ERASME) pourraient-ils passer par le Starburst de domaine sans accès à CoeurDATA ? Pascal : oui, c'est le but ; le domaine ne publie vers CoeurDATA que ce qu'il accepte de partager. Aziz : aujourd'hui ces utilisateurs font du SQL direct et exportent sur leur PC ; un chantier de revue de ces accès existe indépendamment de CoeurDATA. Kader : « on aura que du préparé ».
- Kader : le Starburst de proximité ne concernerait que les gros systèmes à protéger et mutualisés ; une petite base (PostgreSQL) pourrait être vue directement par le Starburst central. Laurence avait compris qu'une petite base pourrait se passer de Starburst ; Kader précise qu'elle remonte quand même dans Starburst, sans relais intermédiaire.
- ERASME : 22 instances selon Kader ; un Starburst « en râteau » au-dessus de tous les MIAM exposerait un seul périmètre à CoeurDATA (union des 22). Pascal : cela résout le passage à l'échelle et porte la notion de propriétaire de domaine. Kader : sans cela, « quelques petits désagréments » de perf si tout est porté par le central.
- Pascal : « le moteur est local devant le lake ou devant l'Oracle pour faire du pushdown ». Il repensera le schéma en conséquence.

## Oubli signalé : une requête sur 4 silos MIAM

- Kader : le support n'évoque pas le travail pour passer la même requête sur quatre MIAM (ou quatre images de MIAM), avec un plan d'exécution qui cible la bonne caisse : si la requête ne vise que le silo 2, les autres ne sont pas sollicités. « C'est le gros truc intéressant. » Pascal l'ajoutera.

## Suite et diffusion

- Le support doit vivre ; Christophe veut des échéances pour qu'il « ne prenne pas la poussière ». Pascal envoie la version amendée lundi 16/11 au soir (V1 attendue le 17/11 selon le compte-rendu de Christophe du 16/11) ; mise à jour du REX au CSP du mercredi 18/11 par la DIDD, Sopra et l'équipe VDD (les CSP du mercredi sont maintenus) ; une diapositive de communication pour le Comité d'Architecture du 04/12. Le REX des tests métier est séparé et viendra plus tard.
- Kader demande la portée du REX : interne CNAM, pas externe, mais une vraie présentation de restitution, pas un simple document de travail (Christophe).

## Points d'attention (inférences)

- _(inférence)_ Le modèle de clés (une clé par cas d'usage, un schéma par cas d'usage, précisé par Pascal après la réunion) reste à confronter à la stratégie de clés discutée le matin avec Kader (coffre, cloisonnement entre zones).
- _(inférence)_ Le désaccord Christophe / Kader sur les vues matérialisées porte sur la formulation : le REX devra présenter la mise en cache comme un contournement contextuel, factuel, sans en faire une réponse générique.
- _(inférence)_ L'objection licences / prolifération des clusters devra être traitée dans le comparatif central vs proximité demandé par Kader.

## Suites

- [[2026-11-19 - CoeurDATA - Atelier de prise en main métier]]
- V1 du REX envoyée à Christophe (brouillon de réponse préparé le 19/11) ; le support ne sera pas révisé avant le retour des tests métier (décision de Pascal).

## Mises à jour

- 2026-11-19 : modèle de clés corrigé (une clé par cas d'usage, schéma propre au cas d'usage, au lieu de deux niveaux), V1 attendue le 17/11, Comité d'Architecture du 04/12, CSP du 18/11 (DIDD, Sopra, équipe VDD), table Passeport provisoire, environnements des tests, mention des données simulées retirée, points à vérifier signalés. Sources : précisions de Pascal ; compte-rendu de Christophe du 16/11.
