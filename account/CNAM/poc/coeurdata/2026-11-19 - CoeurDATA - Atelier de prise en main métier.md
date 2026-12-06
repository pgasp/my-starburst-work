**Réunion :** CoeurDATA, atelier de prise en main de Starburst par les testeurs métier, jeudi 19 novembre 2026, 10h02-12h08 (visio, coupure de 10h46 à 10h51 pour relancer la session et l'enregistrer)

_Source : transcription automatique fournie par Pascal, en deux parties (10h02-10h46, puis 10h51-12h08). Passages déformés corrigés quand le sens est sûr (« Érasme » pour ERASME, « Sniram / Cinerram / Cinéma » pour SNIIRAM, « Vact / Véat » pour VACT, « Miam » pour MIAM, « Starbucks / Starbust » pour Starburst, « roquette » pour requête, « Jason » pour JSON, « dague » pour DAG, « des Mex » pour DMEX). Les termes restés incertains sont signalés « (transcription incertaine) ». Démo faite écran partagé : certaines références (« ici », « là ») ne sont pas reconstituables. Les codes caisse cités en séance sont volontairement omis. Note déposée par l'agent secondbrain à la demande de Pascal. Les inférences sont marquées _(inférence)_._

**Attendees :**
- CNAM, testeurs et métier : Victor Bret (Paris, statisticien DSES, travaille avec le Data Office), Fabien Belloc (Paris, extractions de données pour les externes), Emilie Plessier (Paris, responsable du département de Victor, Fabien et Arnaud, présente au début), Yann Daniel (CPAM Artois, côté ERASME)
- CNAM, équipe projet : Emilie Letullier (Évreux, experte fonctionnelle, a écrit les requêtes des tests techniques), Inès Bouhassoune (C.I.C.O.A., analyste côté VDD), Alexandre Douillet (Évreux, architecte solutions)
- Sopra / SSG : Clément Boulay (Nantes)
- Starburst : Pascal Gasp
- Absent : Arnaud (testeur, excusé)

**Action Items:**
- [ ] Emilie Letullier : envoyer cette semaine les scripts des requêtes, avec les exemples de création de vue (vue simple, vue partagée en SECURITY INVOKER)
- [ ] Emilie Letullier : envoyer la liste des ajustements faits entre les requêtes Oracle d'origine et les requêtes Starburst (ex. remplacer BETWEEN par >= et <= sur les dates)
- [ ] Emilie Letullier : envoyer la vidéo de l'atelier (seconde partie enregistrée)
- [ ] Emilie Letullier : initialiser une matrice de tests au format Excel
- [ ] Emilie Letullier : envoyer l'invitation pour la prochaine session, mercredi 2 décembre, 10h30-11h00
- [ ] Clément Boulay : affecter des caisses (choix arbitraire, périmètre MIAM 42 de la recette) aux testeurs, qui n'en ont pas encore
- [ ] Testeurs : en cas de comportement suspect (erreur, refus, temps de réponse anormal), télécharger le JSON de la requête (plan d'exécution) et le transmettre avec le numéro du test de la matrice
- [ ] Victor : lister ses usages de sortie et de réutilisation des données pour qu'Alexandre et l'équipe étudient un scénario
- [ ] Alexandre : regarder la question du RAN gros volume (éviter la brique Cyclades) et l'état de l'offre Starburst + Airflow pour DMEX (Stéphane Henry)
- [ ] Testeurs : premiers retours d'usage pour la session du 2 décembre

**Meeting Summary:**
- Première séance de prise en main pour les testeurs métier (DSES, CPAM Artois). Pascal rappelle le principe de Starburst et le pattern du POC ; Emilie Letullier fait la démo.
- Victor lève deux alertes : (1) les transformations du POC (dates au mois, tranches de montants) ne permettent pas d'analyses internes opérationnelles, il faut des profils avec de la donnée précise, à définir avec la sécurité ; (2) une organisation par cas d'usage risque de devenir une « usine à gaz ». Réponses : le POC ne montrait que la capacité technique (Emilie), des ateliers sur les niveaux de sensibilité sont prévus ; l'approche par cas d'usage est la ligne actuelle de la CNAM en attendant des data products Foundation (Alexandre).
- Démo : changement de rôle, profil par défaut, catalogue CoeurDATA, différence de colonnes entre profils, Run et Run and Download (CSV), limite de 1 000 lignes, vue personnelle et vue partagée en SECURITY INVOKER.
- Les testeurs ne voient aucune donnée ERASME : aucune caisse ne leur est encore affectée (comportement de sécurité voulu). Clément Boulay va leur en affecter.
- Besoins exprimés : espaces projet partagés à 2-5 personnes, trois usages de sortie de données, retour nominatif via le RAN, accès depuis Python / R.
- Yann rappelle qu'une VACT nationale joignant tous les MIAM est interdite par la CNIL ; Alexandre et Pascal répondent que l'accès dépend du profil et du périmètre, et que la donnée reste physiquement séparée.
- Prochaine session : mercredi 2 décembre, 10h30-11h00.

---------

# Atelier de prise en main métier CoeurDATA

Jeudi 19 novembre 2026, 10h02-12h08. Contexte : suite de la restitution du 12/11 ([[2026-11-12 - CoeurDATA - Restitution POC et lancement des tests metier]]) et de la revue du support REX ([[2026-11-13 - CoeurDATA - Revue du support REX lot 1]]). Objectif annoncé par Pascal : que les testeurs prennent la solution en main et posent leurs questions, la majeure partie du temps écran partagé.

## Enregistrement

- Victor demande l'enregistrement (il a « beaucoup bénéficié » de celui de la session précédente, utile aussi pour Arnaud). Seul Christophe, organisateur, pouvait lancer l'enregistrement ; Emilie Letullier lui demande les droits.
- À 10h46, faute de réponse, la séance est coupée ; Emilie Letullier renvoie une invitation pour pouvoir enregistrer. Pascal précise qu'il a son propre transcript et peut envoyer un résumé.

## Présentations

- Pascal : solution architect côté éditeur, accompagne design et mise en œuvre de l'expérimentation, pas consultant à temps plein ; rôle : favoriser l'adoption.
- Clément Boulay : a participé au déploiement de Starburst (en remplacement de Joyce) et à la plateforme ; note les besoins pour la suite de la configuration.
- Emilie Letullier : a créé les requêtes des premiers tests techniques ERASME × SNIIRAM ; expérience utilisatrice de Starburst.
- Inès : a travaillé avec Emilie Letullier sur les tests de recette ERASME / SNIIRAM.
- Victor : statisticien DSES, travaille beaucoup avec le Data Office.
- Fabien : dans l'équipe d'Emilie Plessier, sur les extractions de données pour les externes et RESTIPS (transcription incertaine) depuis un an.
- Emilie Plessier : responsable du département, présente au début pour découvrir l'outil.
- Yann : côté ERASME, seul testeur ERASME ; trois testeurs côté SNIIRAM.
- Alexandre : architecte solutions ; a contribué à identifier Starburst avec le projet de refonte DMEX, puis la plateforme Big Data et Matis ; « certainement un avenir » sur SNIIRAM.

## Rappel de Pascal sur Starburst et le POC

- Starburst vu comme une passerelle d'accès à la donnée qui masque la complexité du SI data ; ne remplace pas les systèmes existants. À la CNAM, en dehors de la plateforme Big Data, usage de type virtualisation : point d'accès unique en SQL, jointures entre sources distantes sans extraire puis recharger.
- Le POC répond à la question : quel pattern pour que la plateforme ne devienne pas « la porte ouverte à tout » sur des données fortement sécurisées.
- Deux bases Exadata de recette : ERASME à Dijon, SNIIRAM à Évreux. Données d'extraction de prod, mais environnement de recette. ERASME a des contraintes techniques (volume, plateforme non dimensionnée pour ces usages, garde-fous mis en place avec l'équipe ERASME) : « ne vous souciez pas dans un premier temps de la performance ». Le rôle de Pascal : analyser les plans d'exécution pour repérer les pièges en extrapolant vers une production.
- Profils : chaque utilisateur a un profil qui fixe la profondeur (filtres automatiques, par exemple par caisse sur ERASME) et la largeur (colonnes visibles), avec des colonnes transformées (dates, etc.). Travail d'identification des champs fait par Emilie Letullier et Inès avec la sécurité.
- Pas d'accès direct aux bases : une couche de vues sécurisées regroupe, pour un cas d'usage, les tables des deux bases (ex. VACT côté ERASME, DA_PRA côté SNIIRAM) au même endroit. Les identifiants sont « chiffrés » dans le POC ; un deuxième chantier portera sur les mécanismes de chiffrement.
- Plus loin dans la séance, Pascal insiste sur le découplage entre l'endroit où la donnée est stockée et le consommateur : l'utilisateur demande la VACT sans savoir si elle est à Évreux ou à Dijon ; la VACT mise à disposition donne une représentation unique de tous les MIAM.

## Profils limité et libre (Emilie Letullier)

- Profil limité : uniquement les champs utilisés dans les requêtes présentées le 12/11 (environ 5 champs pour la première requête).
- Profil libre : les variables des tables interrogées (vues ERASME VPRN BDO, VPJ, etc., et référentiels SNIIRAM mis à disposition sur le Starburst de production), selon les niveaux de sensibilité définis : matricule, assuré, bénéficiaire non restitués ; montants restitués en plages de valeurs.
- Les transformations sont des exemples ; Pascal : on peut en ajouter autant que voulu. Emilie Letullier : « on est ouvert aux propositions ».

## Alerte 1 de Victor : transformations inutilisables pour l'analyse opérationnelle

- Victor est d'accord sur la notion de profil, mais lève un « gros warning métier » : dates de soins au mois, montants en tranches, c'est ce qu'on affiche en bout de chaîne (open data). Pour des projets internes, on ne peut pas sommer des tranches de 500 €, ni vérifier un soin le même jour qu'un transport sanitaire (exemple du projet transports).
- Il demande un travail avec la sécurité pour avoir aussi des profils qui travaillent sur de la donnée précise, sans que tout le monde ait accès à tout. Avec la présentation actuelle, « on pourra faire ce qu'on pourrait faire avec de la donnée open », pas de vrais projets opérationnels. Alexandre précise : « dans le profil qui nous est autorisé actuellement ».
- Pascal : c'était l'art du possible, pas un choix arrêté ; il faut un travail de spécification en amont.
- Emilie Letullier : l'objectif était de tester ce qui est techniquement possible sur toutes les données des vues ; la définition des niveaux de sensibilité et des profils se fera avec le métier. Des ateliers sont prévus sur la sensibilité et les transformations. Victor : la réponse lui va, mais il faut rester vigilant pour que l'expérimentation n'aille pas trop vite en production.

## Alerte 2 de Victor : organisation par cas d'usage

- Pascal évoque que, les vues étant des pointeurs, une même vue (ex. VACT) peut basculer dans un autre cas d'usage avec ses propres critères.
- Victor, « transition parfaite pour mon autre gros point bloquant » : penser la représentation Starburst par cas d'usage fonctionne au début, mais avec plus d'utilisateurs et des cas d'usage transverses ou proches, il craint une « usine à gaz » : beaucoup d'ETP pour créer des vues presque identiques, ajouter des utilisateurs, des colonnes utiles à un cas d'usage et pas à l'autre. Pour lui, CoeurDATA n'est pas porté par des cas d'usage ; la vision est à voir avec le Data Office qui porte le projet.
- Pascal : sur le marché, on fait des data products cœur puis des data products dérivés ; l'écueil observé est que les cas d'usage ne démarrent pas tant que les data products cœur ne sont pas définis.
- Alexandre : la CNAM a choisi de créer directement des data products valorisés, et en parallèle des data products source, mais pas encore les data products Foundation, qui demandent une gouvernance avec le métier (référent data, Data Product Owner, qualité, lignage) « et ça, on n'est pas encore en ordre de marche ». Travaux en cours sur fraude, transports et géolocalisation (exercice fait avec Aurélie pour transposer la géolocalisation à CoeurDATA, présentation communiquée récemment).
- Alexandre : aujourd'hui, tout changement d'infrastructure ou de paradigme est porté par des projets de cas d'usage, « c'est pas nous qui le décidons » ; des initiatives veulent porter la solution au niveau du socle (feuille de route d'infrastructure, approche data mesh). La vision silotée par cas d'usage « doit disparaître » quand les data products Foundation existeront ; d'ici là, des ajustements.
- Alexandre rapporte que la sécurité a parlé cette semaine de « libération de la donnée » comme but de l'architecture Starburst. La limite actuelle tient au profil : il faut travailler avec la sécurité et le Data Office pour créer de nouveaux profils pour des usages plus fins.
- Pascal : le séquencement permet au métier de consommer vite ; le découplage stockage / consommation permet ensuite de modifier ce qu'il y a derrière les vues sécurisées pour les rebrancher sur des data products Foundation, sans changer l'usage. L'objectif du moment : valider si c'est la bonne base d'architecture fonctionnelle et trouver les bloqueurs.
- Victor : « ce que tu dis me rassure », mais il restera vigilant « jusqu'à ce que j'aie la preuve face à moi ». Alexandre : la preuve revient au Data Office et à la sécurité ; « mon crayon pour le moment est posé ».

## Démo (Emilie Letullier)

- Connexion avec le compte ADM. Certains testeurs ont pu se connecter, d'autres non ; Fabien n'y arrive que hors VPN sur site (problème d'IP probable selon Emilie Letullier et Alexandre).
- Par défaut les testeurs arrivent avec un rôle public : il faut passer par l'étiquette de profil, Switch role, puis choisir profil libre ou profil limité, et peut le définir par défaut. Fabien et Victor ont pu le faire.
- Query editor, catalogue CoeurDATA, schéma du POC : trois tables référentielles SNIIRAM (DA_PRA, RFPR, RFPSCR, noms en transcription incertaine) et les vues ERASME régional (VACT, VPJ, VPRN BDO…).
- VPRN BDO : sur la recette fonctionnelle, données fictives sans correspondance avec le référentiel RFPR, donc aucune requête ne l'utilise, mais la table est accessible. Démo de la différence : 6 variables visibles en profil limité, 56 en profil libre.
- Aperçu limité aux 10 premières lignes, description de la table (variables et formats), copier-coller du chemin complet d'une table dans l'éditeur.
- Exécution : Run limité à 1 000 lignes (paramètre par défaut de l'outil, précise Pascal) ; Run and Download exécute la requête complète et télécharge un CSV.
- Création d'une vue simple dans espace_libre : strictement personnelle. Yann, en profil libre, voit qu'elle existe mais ne peut pas la consulter. Pour compter les lignes d'une vue, il faut une requête.
- Vue partagée : créée en SECURITY INVOKER, elle s'exécute avec les droits de celui qui l'appelle ; un autre utilisateur la consulte avec ses propres données accessibles.
- Explication de Pascal : une vue par défaut est en DEFINER (on prête ses droits) ; c'est interdit pour l'instant, faute d'autoriser quelqu'un à « se faire passer » pour le créateur. Avec INVOKER, les filtres caisse de chaque utilisateur s'appliquent sur les tables sous la vue. Victor : « très clair ».
- Requête sauvegardée : possible depuis le menu de création, avec choix du catalogue et du schéma.

## Caisses non affectées

- Pascal demande si des caisses sont affectées aux testeurs : non. Conséquence : sur les tables filtrées par caisse (ERASME), ils ne voient aucune ligne ; c'est une sécurité voulue. Yann confirme : données SNIIRAM visibles, rien côté ERASME.
- Recette limitée au MIAM 42. Victor : profils nationaux, pas de caisse de rattachement, ce qui l'intéresse est la volumétrie ; si un testeur doit être bridé à une caisse pour une vérification technique, c'est possible.
- Clément Boulay affecte des caisses arbitraires en parallèle ; Pascal propose toutes les caisses disponibles pour qu'ils aient la volumétrie.

## Espaces de travail et sortie des données

- Victor : espace_libre contient ce qu'ont fait les autres personnes du même profil. Côté SNDS, un profil définit ce qu'on voit, puis des espaces projet plus restreints réunissent quelques personnes du même profil. Besoin fréquent d'espaces partagés à 2-5 personnes ; Fabien : sur les projets internes, « on est au moins trois ».
- Pascal : oui, possible dans Starburst (par individu, par groupe), la question est la gouvernance pour rester en libre-service. Deux façons de partager : espaces physiques (vue partagée ou copie de table) ou partage de la requête seule, exécutée avec le profil de chacun. Il faut éviter de recréer des fuites de données ; les façons de travailler seront captées puis validées avec la sécurité.
- Victor demande le lien avec les autres outils (« les données ne sortent pas de Starburst » l'avait fait réagir). Pascal : on peut accéder à Starburst depuis Python, Jupyter Hub, DBeaver, etc. avec le bon utilisateur. Sortir la donnée vers un autre espace projet est en réflexion avec la sécurité (ex. via des buckets S3) pour garder la traçabilité. Le bouton Run and Download pourrait sauter à terme.
- Alexandre : le téléchargement pourrait dépendre du profil (données sensibles masquées ou agrégées), mais « la sécurité va grincer des dents » ; un téléchargement a une finalité et passe par un processus d'industrialisation sur la plateforme data.
- Alexandre s'étonne que Pascal discute avec la sécurité sans architecte technique ou solution de la DGT. Pascal : dans le cadre des ateliers, pas en direct. Alexandre souhaite qu'Arnaud, Daniel (transcription incertaine) ou lui soient dans les échanges ; à reprendre plus tard.
- Victor détaille trois usages : (1) des fichiers de synthèse agrégés et non sensibles (nombre d'individus, de caisses, de PS distincts) pour valider une requête ou alimenter des outils ; (2) des données individuelles détaillées produites pour un autre projet ou un tiers (type DMEX) ; (3) le plus fréquent : utiliser la puissance de calcul Starburst puis exploiter le résultat en Python, R ou autre dans son espace projet, y compris joindre une population d'intérêt stockée dans l'espace projet et y écrire le résultat.
- Alexandre distingue un espace projet avec date de début et de fin d'un usage d'analyse récurrent.
- Fabien : retour nominatif via le RAN, dépôt mensuel d'une table respectant un cahier des charges (15 indicateurs en une table) pour un affichage côté professionnels de santé ; souhait d'automatiser la création des indicateurs et de paralléliser avec Starburst. Alexandre : prévu dans le lot industrialisation de la plateforme Big Data et Dataviz ; Starburst exécute les requêtes, la logique est dans un DAG Airflow. Point ouvert : le RAN gros volume pour éviter la brique Cyclades (transcription incertaine), éventuellement suivi par Olivier Doucet. Pascal confirme : la logique métier dans le DAG, qui pousse des requêtes à Starburst ; Starburst n'est pas l'initiateur du processus.
- Victor (préparation mensuelle des données transports pour l'association avec les données de géolocalisation en Parquet) : est-ce un gain de passer certains traitements de PySpark à Starburst ? Alexandre : à poser à plat, cela dépasse Starburst ; offre de service envisagée avec Cédric Closier et Stéphane Henry : un conteneur avec Starburst, Airflow et les outils nécessaires, détruit à la fin, les traitements industrialisés restant en production. Pascal : d'accord, à étudier cas par cas ; possible aussi d'exposer par Starburst une table préparée, avec contrôle d'accès.
- Fabien (DMEX) : ciblage d'une cohorte (ex. diabétiques) puis extraction, tâche chronophage où seule la cohorte change. Alexandre : c'est précisément pour cela que le couple Starburst + Airflow a été identifié dans la refonte DMEX, pour alléger les tâches récurrentes et réduire l'empreinte SAS ; offre attendue côté DGT (Stéphane Henry), démonstrations faites sur la reprise de programmes SAS. Fabien : beaucoup de programmes déjà traduits en Python pour le Health Data Hub. Alexandre : ce serait le premier Starburst à consommer la restitution SNIIRAM.

## Fonctions et astuces SQL

- Fabien demande si les fonctions Oracle sont utilisables. Emilie Letullier : globalement oui, mais certaines sont à remplacer pour la performance ; exemple : BETWEEN sur les dates remplacé par >= et <=. Elle enverra la liste complète des adaptations.

## Suivi des tests

- Pascal : en cas de comportement bizarre, refus ou temps de réponse anormal, télécharger le JSON de la requête (bouton dans le détail de la requête) : il contient la requête et le plan d'exécution, sans les données. Pascal fera une synthèse et des explications. « Plus vous casserez, mieux ce sera. »
- Yann demande comment tracer ce qui est fait. Emilie Letullier initialise une matrice de tests Excel ; Pascal : y mettre le numéro de test avec le JSON quand un problème apparaît.

## Point CNIL sur la VACT de tous les MIAM (Yann)

- Yann est choqué d'entendre que la VACT joint tous les MIAM : c'est « totalement interdit par la CNIL » ; ERASME est régional et il n'est pas prévu d'ERASME national, reconstituer une VACT nationale va à l'encontre des accords passés.
- Alexandre : c'est l'objet des profils : certains n'auront que leurs vues régionales, d'autres la donnée décisionnelle nationale, d'autres des droits transverses avec pseudonymisation de la donnée sensible. « Le concept qu'on apporte est borderline » sur la création de CoeurDATA et sur un ERASME national. Avec dérogation, c'est faisable aujourd'hui. Il faudra repositionner les données ERASME par couloirs (périmètre par MIAM) gérés par profils ; horizon long (« plus de 10 ans »).
- Pascal : un artifice technique, pas fonctionnel ; les bases restent physiquement séparées, Starburst aiguille vers la bonne base selon le profil et le périmètre (la caisse), sans tout extraire.
- Victor : borderline, mais répond à de vrais besoins (traitements homogènes nationaux servant ensuite chaque caisse, détection d'abus facturés à deux caisses), à bien cadrer vis-à-vis de la CNIL.
- Yann : sur BO, le profil transverse existe mais sur de la donnée agrégée ; ici on est sur du nominatif détaillé. Alexandre : c'est pour cela que la sécurité travaille avec le métier et Starburst.

## Intérêt du croisement ERASME × SNIIRAM (Yann)

- Yann ne voit pas l'intérêt fonctionnel : la VACT (table de faits ERASME) croisée avec des référentiels PS SNIIRAM proches de la VPRA d'ERASME, même source au départ.
- Alexandre et Emilie Letullier : le POC voulait prouver que c'est possible, sur la recette fonctionnelle (données anciennes, 2017 selon Yann). Aux métiers de proposer des cas d'usage à valeur, par exemple croiser le datamart de consommation inter-régimes avec ERASME régional.
- Victor : le gain principal est de travailler sur toutes les sources avec un outil (SNIIRAM ou ERASME avec d'autres gisements, ex. géolocalisation, cartographie produite en avance sur SNIIRAM), plutôt que ce croisement précis. Alexandre : « éviter le silotage de la donnée ».

## Prochaine session

- Pascal propose de se revoir dans une semaine, une demi-heure, pour un premier bilan des usages. Jeudi 26/11 impossible (trois personnes indisponibles), 30/11 impossible pour Emilie Letullier, 3/12 impossible pour Yann (formation).
- Retenu : mercredi 2 décembre, 10h30-11h00 (Victor indisponible après 11h). Emilie Letullier envoie l'invitation.

## Impacts pour le REX et pour Starburst _(inférence)_

- La diapositive des résultats qui présente « 4 silos MIAM derrière une seule requête » peut être lue comme un ERASME national : à formuler comme un aiguillage par profil et périmètre, la donnée restant physiquement séparée, pour éviter la réaction de Yann côté CNIL.
- La crainte de Victor sur l'organisation par cas d'usage touche les diapositives 6 et 14 (schéma de vues sécurisées par cas d'usage) : préciser que c'est le pattern de départ, que les vues pointent des sources qui pourront devenir des data products Foundation, et que la réutilisation d'une vue n'implique pas de copie.
- Les transformations du POC (mois, tranches) sont présentées comme des exemples ; le REX gagnerait à dire que des profils sur données précises restent à définir avec la sécurité et le Data Office.
- Les besoins d'espaces projet partagés et de sortie de données (trois usages de Victor, RAN, DMEX) alimentent le lot 2 et la gouvernance des objets intermédiaires et des exports.
