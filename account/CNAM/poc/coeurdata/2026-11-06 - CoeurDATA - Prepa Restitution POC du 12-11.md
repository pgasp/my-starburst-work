**Réunion :** Prépa Restitution POC Starburst du 12/11 — vendredi 6 novembre 2026, 11h00-12h00 (Teams)

_Source : transcription automatique FR de qualité moyenne (plusieurs locuteurs non identifiés : « Speaker 6/7/8 », « Unknown » ; noms propres déformés : « Matisse » = Matis, « Rex » = REX, « Csp » = CSP, « balle / bague » = BAL, « roquettes » = requêtes, « Air fond » = RFONC). Les attributions ne sont retenues que quand elles sont évidentes. Trame de présentation jointe au mail de Yannick Rousset du 06/11 (« 261112 - DO DIDD - Présentation POC starburst Travail.pptx »). Note déposée par l'agent sr-solution-architect à la demande de Pascal. Les inférences sont marquées _(inférence)_._

**Attendees:**
- Christophe Bechemil — CNAM (DIDD)
- Clément Boulay — Sopra Steria
- Yannick Rousset — Sopra Steria (en congé à partir du 06/11 au soir, retour le 19/11)
- François-Xavier Heng — Sopra Steria Next
- Émilie Letullier — CNAM (testeuse, requêtes types)
- Pascal Gasp — Starburst, SA
- Locuteurs non identifiés (dont probablement Laurence Auvray, invitée _(inférence)_). Invités non confirmés présents : Inès Bouhassoune. Absent : Alban Lermechain (sur un autre point).

**Action Items:**
- [ ] Pascal : partie « Présentation générale de Starburst » (diapo 2 de la trame) + proposition de diagramme de type lineage (d'où vient la donnée, ce qu'on en fait, comment on l'interroge) → par mail à Alban, avant le CSP du mardi 10/11 9h
- [ ] Clément Boulay : partie « Configurations et habilitations » (bases branchées, profils, ce qui est visible en production), en s'appuyant sur les rappels de la trame ; envoi par mail à Alban (pas d'accès au SharePoint CNAM)
- [ ] Émilie Letullier : partie « Requêtes types » présentée sous forme de boîtes (requête + objectif), avec renvoi vers la démo où une requête type est jouée en direct ; retirer la diapo 9 (version initiale d'une requête, adaptée depuis pour Starburst)
- [ ] Christophe Bechemil : partie « Dispositif de support » (envoyée à Alban le 06/11) ; création de la BAL générique (liste de diffusion) ; fichier Excel de suivi des demandes ; évoquer mardi la phase de nettoyage post-tests métier
- [ ] Sopra (Alban) : consolider les contributions sur le SharePoint de Laurence ; diapo planning avec 4 semaines de tests (12/11 → 11/12) et un jalon REX lot 1 fin décembre
- [ ] Clément Boulay : terminer la copie de VACT en production et redéployer (correction en cours au moment du point) ; envoyer à Émilie l'adresse de connexion à la production
- [ ] Clément Boulay / Pascal / Émilie : séance de peaufinage le 06/11 après-midi, puis communication vers Laurence Auvray indiquant que la solution est ouverte aux utilisateurs (au plus tard lundi 09/11)
- [ ] Clément Grisel : retrouver les informations de périmètre pour alimenter la table Passeport de production (non remplie)
- [ ] Tous : proposer un atelier découverte réservé aux testeurs et le planifier en séance le 12/11

**Meeting Summary:**
- Restitution métier le jeudi 12/11, 10h-12h (2 h, planifiée par Christophe Bechemil). Revue du support finalisé au CSP du mardi 10/11 à 9h ; le mercredi 11/11 est férié.
- Répartition : Présentation de Starburst = Pascal ; Configurations et habilitations = Clément Boulay (avec Pascal) ; Requêtes types = Émilie ; Dispositif de support = Christophe ; Planning = Sopra.
- Support utilisateurs : BAL générique (liste de diffusion), 1 problème = 1 demande = 1 mail, point de synchro hebdomadaire interne (DIDD, Starburst, Sopra), fichier Excel de suivi. Pascal insiste sur un atelier découverte entre opérationnels, sans management, pour accompagner les testeurs.
- Données : le Starburst de production est branché sur les données de recette fonctionnelle (RFONC), pas sur la production. Émilie alerte sur un risque de frustration : périmètre réduit (une requête type sur quatre sans données, VPRN_BDO sans donnée exploitable). Position retenue : insister sur la philosophie du lot 1 (prise en main de Starburst, croisement de deux sources disjointes).
- REX performance : la lenteur de VACT vient d'une limitation historique de la base de recette ; le contournement par copie dans Starburst doit être présenté clairement, car le comité d'architecture avait privilégié de consommer la donnée là où elle est.

---------

# Prépa Restitution POC Starburst du 12/11

Vendredi 6 novembre 2026 — 11h00-12h00, Teams. Objectif : se répartir les parties de la présentation aux métiers du jeudi 12/11.

## Trame et répartition

La trame initialisée par Sopra (mail de Yannick Rousset du 06/11) comprend : couverture « Présentation du Démonstrateur Starburst — 12 Novembre 2026 », puis cinq chapitres avec un responsable :

| # | Chapitre | Responsable |
|---|---|---|
| 1 | Présentation générale de Starburst | Pascal |
| 2 | Configurations et habilitations | Clément Boulay |
| 3 | Requêtes types | Émilie |
| 4 | Présentation du dispositif de support et d'accompagnement | Christophe |
| 5 | Planning prévisionnel | Sopra (SSG) |

Suivent des diapositives « Rappel » reprises du point d'avancement de septembre : couverture du besoin Data Office (scénarios 1 à 4), couverture fonctionnelle du lot 1 (bases ERASME et SNIIRAM, 4 requêtes types, sensibilité des données, 2 profils, plan de test), exemple de requête VPIJ × RF_PSC_R, fichier des données sensibles, vision administrateur vs vision statisticien, axes du plan de test DDSI.

- Clément Boulay propose que Pascal ouvre la présentation, « vu que tu connais le mieux l'outil ». Clément enchaîne sur les configurations : habilitations, profils, ce qui sera visible en production ; Pascal et lui ont mis en place ces configurations.
- Émilie demande si elle joue les requêtes en direct. Proposition de Pascal, acceptée : dans les slides, lister en boîtes les requêtes et leurs objectifs, puis renvoyer vers la démo (une requête type jouée en direct) pour éviter les changements d'écran.
- Diapositive de rappel « Couverture du besoin Data Office » : Yannick propose de la mettre en introduction, car tous les participants du 12/11 n'étaient pas au point de septembre ; les autres rappels pourraient passer en annexe.
- Christophe, se mettant à la place du testeur : il faut présenter les bases, les données, la volumétrie et les profils, car les testeurs voudront faire leurs propres requêtes. Clément reprendra une partie de ces éléments dans la configuration.
- Pascal fera une proposition de diagramme : « une sorte de lineage » montrant d'où vient la donnée, ce qu'on en fait et comment on l'interroge.
- Émilie : retirer la diapositive 9 (version initiale d'une requête, adaptée depuis pour être jouée sous Starburst).
- Sensibilité des données : Clément confirme que la nouvelle version (V0.10) est en place en production, pas tout à fait terminée ; Émilie peut commencer à regarder.

## Dispositif de support

Proposition de Christophe Bechemil (également envoyée par mail) :
- **BAL générique** (liste de diffusion, adresses externes possibles) pour formaliser les demandes. Contributeurs proposés : Christophe, Olivier (confirmé), Laurence, Alban (pilotage), Yannick (ajouté à sa demande), Kader, Clément Grisel (ok), Pascal et Clément Boulay (sujets techniques et utilisation de la solution, ok tous les deux), Émilie et Inès (utilisation de la solution et données mises à disposition).
- **1 problème = 1 demande = 1 mail** ; côté réponse, 1 problème = 1 réponse. Pas d'aiguillage formel : chacun se saisit des sujets qui le concernent.
- **Point de synchro hebdomadaire interne** pour les points durs, les réponses en attente et l'alimentation du REX ; **fichier Excel de suivi** tenu par Christophe (demande, date, prise en charge, première réponse).
- Utilisation d'une demi-heure de l'atelier du mercredi de Laurence pour vérifier les demandes.
- Charge difficile à anticiper (Yannick) : on se réajustera après les premières semaines.

Accompagnement des testeurs :
- Pascal : le 12/11, les testeurs vont « subir » la présentation ; il faut un atelier plus restreint, technique et sans management, où l'on prend les testeurs par la main (« on libère la parole »), plutôt que de les laisser seuls face à la BAL.
- Yannick soutient l'idée d'un créneau utilisateur hebdomadaire optionnel ; un participant non identifié juge l'atelier hebdomadaire « une fausse bonne idée » et défend le fichier Excel, réutilisable pour construire un guide de bonnes pratiques / une FAQ.
- Décision : proposer un **atelier découverte** et le planifier en séance le 12/11, avec de la souplesse (deux sessions si les cinq testeurs sont difficiles à réunir). Pascal : « il faut qu'on donne envie ». Alignement nécessaire côté Data Office (présence possible de Clémence Martin ou de Joël).
- Testeurs : quatre comptes demandés par Christophe (noms à confirmer, transcription : Victor, Arnaud Souche, Yann Daniel, Fabien Belloc), sur plusieurs sites (Paris, Lens/Arras cités), peut-être une personne côté DROS.

## Planning

- Hypothèse : **4 semaines de tests métier, du 12/11 au 11/12**, à présenter comme une proposition, à valider avec les métiers en séance (disponibilités, extension possible de la recette).
- **Jalon REX lot 1 fin décembre** (avant le 18/12 ou première semaine de janvier), affiché de façon volontariste ; sortir un REX technique pour le comité d'architecture.
- Premier atelier REX technique : Christophe a capitalisé sur un atelier existant (point de Clément Grisel / atelier Starburst), environ une demi-heure pour répartir les rôles.
- Rester focalisé sur le lot 1 ; le lot 2 suit sa propre comitologie (atelier avec Clémence et son équipe prévu en novembre).

## Données et risque de frustration

- Le Starburst de production est branché sur les **données de RFONC**, pas sur la production (convenu jusqu'ici).
- Émilie : sur les quatre requêtes types, une ne renvoie pas de données en environnement de recette, d'où trois requêtes. VPRN_BDO n'a que des données fictives non croisables avec un référentiel SNIIRAM : en pratique trois tables ERASME et trois référentiels SNIIRAM. Elle craint que les utilisateurs ne trouvent pas d'intérêt fonctionnel.
- Christophe : le périmètre de données ne sera pas revu ; il faut positiver et rappeler la philosophie du lot 1 — appréhender Starburst et son interface, croiser deux sources totalement disjointes ; c'est un POC, pas une production. Émilie prendra la parole pour montrer ce qu'elle a pu faire (types de recettes et de contrôles), et ouvrir l'horizon sur ce qui sera possible avec un périmètre plus large.
- Pascal : la frustration sera captée dans les ateliers avec les seuls fonctionnels, et pourra nourrir le lot 2.

## REX performance et vues matérialisées

- Lenteur de VACT sur la base Oracle de recette : Pascal rapporte l'explication de Stephane Henry — contrainte historique, le nombre de processeurs alloués aux requêtes sur cette table a été volontairement limité parce que trop d'utilisateurs l'interrogeaient. Ce n'est donc pas intrinsèquement un problème du passage à l'échelle.
- Christophe veut valoriser la solution mise en place : rapprocher la donnée dans Starburst, ce qui a permis de passer « de j'aboutis à rien à un vingtième de seconde ». Il évoque aussi une seconde piste non testée : un Starburst proche d'ERASME.
- Pascal précise : ce sont des équivalents de vues matérialisées, pas de vraies vues matérialisées, à cause de deux contraintes — la lenteur, et l'extraction complète de la table qui saturait le tablespace côté Oracle, d'où la copie par blocs réalisée par Clément Boulay. Sur un environnement non limité, une vue matérialisée ferait la même chose.
- François-Xavier Heng : le comité d'architecture avait construit un consensus autour de « consommer la donnée là où elle est » (sans interdiction formelle) ; il faut communiquer clairement ce qui a été fait et pourquoi, pour ne pas buter sur un mur à l'industrialisation. Christophe : l'usage de l'outillage Starburst pour optimiser n'a jamais été formellement écarté ; sujets de sécurité et d'architecture à étudier.
- Christophe : Kader n'est pas favorable à des vues matérialisées avec des données ERASME dans le Starburst de production.
- **Phase de nettoyage post-tests métier** à prévoir (Christophe en parlera mardi) : supprimer toutes les données autour de Starburst à la fin des tests ; Clément : tout est regroupé au même endroit (bucket).
- Choix du Starburst de production : l'accès depuis l'extérieur passe par la bulle de production ; la recette aurait nécessité un serveur de rebond donnant accès à d'autres ressources à un profil data engineer (Yannick).

## Périmètre Passeport et convergence des projets

- La table de périmètre Passeport n'est pas remplie en production ; Clément Grisel cherche la source de ces informations. Le filtrage par périmètre n'est donc pas effectif.
- Pascal : c'est de l'émulation, ne pas y passer trop de temps. Le multi-ERASME (copies par caisse, testé dans le POC) n'est pas déployé en production et n'est pas nécessaire pour les métiers (Clément Boulay : inutile de copier les 108 caisses pour en utiliser quatre).
- Pascal : Passeport est désormais qualifié côté Matis (intégration attendue la semaine du 09/11 ou la suivante) ; il aligne les habilitations de CoeurDATA, Matis et DEMEX pour qu'elles convergent. Réunion avec Élodie (Matis) le 06/11 après-midi ; Émilie et Élodie sont en contact.
- Yannick rappelle les demandes de Laurence : alignement des projets, sujet Datavise (chaîne de préparation de données pour construire des datasets).

## État de la production et ouverture du service

- La copie de VACT tourne sur Jupyter (environ la moitié au moment du point, fin estimée le lendemain matin). Un redéploiement est nécessaire (erreur de propriété des vues), ce qui impose d'arrêter et de relancer la copie.
- Émilie se connecte avec son compte ADM à la même adresse qu'en recette ; elle est déjà dans le bon groupe ; tests possibles lundi ou mardi.
- Christophe demande une communication vers Laurence Auvray indiquant que la solution est ouverte aux utilisateurs — idéalement le 06/11 au soir, au plus tard lundi 09/11 ; un simple `SELECT *` réussi par Émilie lui suffit.
- Pascal propose une séance de peaufinage le 06/11 après-midi (Clément Boulay, Émilie, Pascal, François-Xavier en option), suivie de la communication.

## Assemblage du support

- Contributions par mail à Alban, qui consolide sur le SharePoint de Laurence (Yannick en congé). Christophe a envoyé sa contribution le 06/11.
- Support prêt pour la revue du CSP du mardi 10/11 à 9h, pour ajustements éventuels avant jeudi.
