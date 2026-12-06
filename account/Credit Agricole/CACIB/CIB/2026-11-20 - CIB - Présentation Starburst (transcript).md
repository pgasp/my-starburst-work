**Attendees:**
- Pascal Gasp — Starburst, Solutions Architect (présentateur)
- Thierry Salmon-Legagneur — Starburst, Account Executive (présent d'après [[2026-11-20 - CIB - Découverte et présentation Starburst]] ; non identifiable dans le transcript)
- Stéphane Krikorian — CACIB, organisateur (a lancé la transcription)
- Frédéric Chassard — CACIB
- Fethi Bounaas — CACIB
- Vincent Colombani — CACIB
- Pascal Stern — CACIB
- Nouha Bargaoui — CACIB
- Nora Vasapolli — CACIB (travaille sur l'application concernée par la fédération d'identité, d'après Nouha Bargaoui)
- Jean-Robert Gruser — CACIB
- Vivien Ouairy — CACIB, prestataire (présent lors d'une réunion antérieure CACIB / CA-GIP, d'après Vincent Colombani)
- Sandra Da Silva — CACIB (a arrêté la transcription)
- Autres personnes en salle : non identifiables. Les intervenants de la salle sont tous transcrits sous un seul micro, « CAMPUS EVG EO 2C Pelican ».

**Action Items:**
- Pascal : envoyer une slide de comparatif Starburst Enterprise vs Trino (engagement pris en séance via le micro de salle ; attribution à Pascal = inférence)
- Pascal : refaire la démo de fédération multi-clusters avec les clusters distants démarrés (« La prochaine démo je le ferai avec les clusters démarrés »)
- Starburst : inviter Gilles (transcrit « Gilles Bart », inférence : Gilles Barthe, CA-GIP) à la prochaine session. Pascal Stern suggère plutôt Julien (inférence : Julien Legrand, CA-GIP, sponsor de l'offre FLH)
- Stéphane Krikorian : rassembler les points notés pour la session suivante. Fait le 24/11 par email (CR IA + transcript + 5 attentes)
- Starburst / CACIB : planifier une session V2 de 1h30 à 2h, découpée en ateliers (date non fixée)
- Thierry / Pascal : répondre à la question de Stéphane « Aviez-vous noté d'autres attentes ? » (source : email du 24/11, pas le transcript)

**Meeting Summary:**
- Présentation de Starburst comme couche d'accès fédérée dans l'offre FLH de CA-GIP, pour répondre aux questions d'hybridation cloud public / on-prem de CACIB
- Questions CACIB sur la double couche de droits, le push down, les limites de la virtualisation, Power BI, les métadonnées et l'interconnexion avec l'écosystème (dictionnaire, ontologie, Collibra)
- Pascal Stern soulève le positionnement de Starburst dans Stratus. Plusieurs participants CACIB se souviennent que CA-GIP avait positionné Starburst côté on-prem et côté GCP
- Démo courte vers la fin (environ 39:30 à 45:00) : cluster AWS relié à des clusters GCP et Azure, mais les clusters distants n'étaient pas démarrés ; requête fédérée S3 / SQL Server / Oracle ; vue sur jointure en environ 12 s, puis vue matérialisée en moins d'une seconde
- Fédération d'identité : CA-GIP (Dex) et CACIB n'ont pas le même IdP. Pascal indique que c'est un sujet d'intégration, hors du périmètre de Starburst
- Accord pour une session V2 plus longue (1h30-2h), en ateliers

*(Enregistrement Teams CACIB, non transmis. Transcript et CR générés par l'IA CACIB, reçus par email de Stéphane Krikorian le 24/11)*

---------

# Présentation Starburst à CACIB (note issue du transcript)

Vendredi 20 novembre 2026, 14h, CACIB (salle « Campus EVG ») et Teams

> **Source :** transcript Teams envoyé par Stéphane Krikorian le 24/11. Il couvre de 0:04 à 52:11, alors que l'en-tête de l'enregistrement indique 1h47. L'enregistrement a démarré après le début de la présentation (« juste pour reprendre »), donc le début n'est pas couvert.
>
> Tous les intervenants en salle sont transcrits sous le même micro, ce qui empêche d'attribuer certaines phrases. Quand le présentateur parle de lui à la troisième personne, il s'agit de Pascal Gasp.
>
> Note complémentaire de [[2026-11-20 - CIB - Découverte et présentation Starburst]], rédigée à partir des notes partielles de Thierry. Cette note-ci ne la modifie pas.

## Positionnement présenté

- Starburst fait partie de l'offre FLH de CA-GIP, qui comprend aussi orchestration, déploiement, S3 et Python. Starburst y couvre la partie requête.
- Pour l'hybridation, l'offre doit pouvoir se déployer chez un cloud provider ou on-prem, pour fédérer sans recopier la donnée.
- Starburst est présenté comme une « gateway » ou un proxy sur la donnée. Il offre un point d'accès unique en SQL, quel que soit l'outil consommateur (BI, dbt, Python), et des profils utilisateurs limitent ce que chacun peut voir, en tables comme en lignes (exemple : les données Asie).
- Starburst n'est ni un data catalog ni un outil de lignage. Il est une source de métadonnées pour le catalogue et émet des événements OpenLineage, qu'un collecteur doit consolider.
- La fédération multi-cloud se fait par maillage : chaque plateforme garde sa gouvernance, un Starburst est posé sur chacune, les clusters communiquent entre eux et le calcul reste près des données grâce au push down (BigQuery, Teradata, Exadata).
- Pour la méthode, Pascal recommande de construire des objets métier sous forme de vues sécurisées, puis des Data Products, qui peuvent alimenter une data marketplace. La marketplace et le catalogue sont des outils tiers, pas Starburst.
- Les Data Products peuvent être exposés en MCP. Un agent IA interroge alors Starburst avec l'identité de l'utilisateur et en suit les droits.

## Questions CACIB et réponses données

| # | Qui | Question | Réponse donnée en séance |
|---|---|---|---|
| 1 | Fethi Bounaas | Accès non intrusif : lecture seule ou modification possible ? | Starburst utilise les API des systèmes sources. Le droit d'écrire dépend des comptes d'accès configurés. Propagation d'identité possible sur certains connecteurs |
| 2 | Fethi Bounaas | Peut-on couper la requête et optimiser le traitement à la source ? | Oui, par push down. Le détail est renvoyé à une session technique |
| 3 | Frédéric Chassard | Les sources ont déjà leur sécurité : faut-il la reconduire dans Starburst (deux couches de droits) ? Obligatoire ou au choix ? Quelle bonne pratique ? | Au choix de CACIB : soit impersonation (la sécurité reste à la source), soit regroupement de profils dans Starburst. Bonne pratique Starburst : remonter la sécurité au niveau des objets métier. Frédéric Chassard objecte que l'effort n'est pas le même. Le sujet est renvoyé à une session contextualisée sur les cas d'usage CACIB |
| 4 | Nouha Bargaoui | Fédération d'identité | Reportée en fin de séance puis à la session suivante (voir § Fédération d'identité) |
| 5 | Frédéric Chassard | Limites de la virtualisation : faut-il du stockage ou de la puissance intermédiaire ? | Vues matérialisées Iceberg sur S3, rafraîchies de façon planifiée, pour soulager la source et accélérer. Frédéric Chassard demande que ce soit détaillé dans une V2 |
| 6 | Pascal Stern | Starburst sur GCP a-t-il été vu avec Stratus ? | Pascal ne connaît pas Stratus. Son interlocuteur est Gilles (CA-GIP), avec qui il travaille sur le déploiement FLH sur GCP (Terraform). Côté Starburst, il est dit que Stratus ne couvre aujourd'hui que l'entité assurance, sur GCP. Vincent Colombani et Nora Vasapolli se souviennent que CA-GIP positionnait Starburst comme accès unique, y compris au-dessus de GCP. Vivien Ouairy remontre une slide d'il y a plus d'un an, peut-être dépassée, avec Starburst des deux côtés (on-prem et GCP) |
| 7 | Fethi Bounaas | Indexation et vues matérialisées pour l'analytique : peut-on utiliser Power BI directement sur Starburst pour des cas complexes ? | Pascal ne veut pas préjuger de la complexité. Des vues matérialisées partitionnées sur des millions de lignes sont courantes, et des clients utilisent Power BI en DirectQuery sur Starburst. Des cubes SSAS peuvent être nécessaires selon l'architecture |
| 8 | Fethi Bounaas | Peut-on combiner les métadonnées de Starburst et celles d'une autre plateforme (GCP) dans une vue unifiée ? | Oui. Starburst donne accès aux metastores des sources (BigQuery, etc.). Pascal distingue metastore (technique) et data catalog (description métier) |
| 9 | Frédéric Chassard | Comment Starburst s'interconnecte-t-il avec l'écosystème : dictionnaire d'entreprise, ontologie, couche sémantique, catalogues ? | Pascal évoque Context Layer Studio, annoncé « hier » (le 19/11) : il récupère des définitions (dbt, catalogue, ontologie) pour les centraliser. Frédéric Chassard répond que c'est un autre sujet : il parle d'interconnexion. Échange non conclu, renvoyé à une session suivante |
| 10 | Vincent Colombani | Même sujet | Pour lui, le dictionnaire et les concepts relèvent d'autres outils (Collibra est cité). Il demande une réunion dédiée à l'interconnexion, indispensable pour une marketplace complète |
| 11 | Jean-Robert Gruser | Comment Starburst s'intègre-t-il dans l'écosystème CA-GIP : ce qui existe aujourd'hui, ce qui viendra ? | Pas de réponse en séance. Noté comme thème pour la V2. Nouha Bargaoui précise que ce serait une brique FLH |
| 12 | Pascal Stern | Il faut contextualiser par rapport aux travaux Stratus | Côté Starburst (micro de salle, inférence : Pascal), proposition d'inviter « Gilles Bart » (inférence : Gilles Barthe). Pascal Stern suggère plutôt Julien |

## Démo (environ 39:30 à 45:00)

- Elle a eu lieu, mais courte, et à la demande de Vincent Colombani (« quelques minutes »). Un participant en salle (non identifiable) cadre « 8 min de démo ».
- Cluster Starburst sur AWS en sysadmin, relié via Stargate à des clusters GCP (BigQuery) et Azure (SQL Server). **Les clusters distants n'étaient pas démarrés** : leurs catalogues ne se sont pas affichés.
- Restriction de la visibilité des catalogues selon le profil utilisateur.
- Requête fédérée S3 / SQL Server / Oracle, avec le plan d'exécution (24 millions de lignes traitées). Push down visible sur SQL Server, qui filtre à la source.
- Vue sur une jointure (objet métier) : environ 12 s, 27 millions de lignes.
- Même requête en vue matérialisée sur S3, rafraîchie toutes les heures : « un peu moins d'une seconde », avec la réserve « mon network il est pas bon ».
- Non montrés : Data Products et IA. Pascal dit avoir préparé une démo IA mais ne pas l'avoir faite, faute de temps.

## Fédération d'identité

- Contexte donné par Nouha Bargaoui : Starburst est installé dans FLH, sur l'infrastructure CA-GIP. CA-GIP n'a pas le même IdP que CACIB : il passe par Dex avec saisie d'un login et mot de passe AD. Les Active Directory diffèrent aussi.
- Le besoin vient d'une application CACIB à venir, sur laquelle travaille Nora Vasapolli. Option préférée : fédération inter-IdP. Option de repli : impersonation d'un compte technique.
- Réponse de Pascal : la fédération d'identité est un sujet d'intégration, pas une fonction de Starburst. Il demande de ne pas s'attendre à voir la fédération d'identité « dans Starburst », et juge importante l'intervention de CA-GIP.
- Pascal Stern estime qu'on ne peut pas y répondre en séance et que plusieurs réflexions sont en cours de part et d'autre.

## Engagements et suite

- Comparatif Starburst Enterprise vs Trino : une slide sera envoyée (phrase du micro de salle, inférence : Pascal).
- Démo cross-cloud à refaire avec les clusters démarrés.
- Session V2 : 1h30 à 2h, en ateliers. Thèmes cités : intégration à l'écosystème au sens large, fédération d'identité et habilitations (soulevé par Pascal Stern), contexte Stratus, métadonnées et partage (Collibra, démos d'exposition et de collecte), IA.
- Côté Starburst, il est dit en séance : « nous on voit Julien, Gauthier et Gilles mardi prochain », pour parler de Stratus. Inférence : mardi 24/11.
- Fin de séance : une personne en salle (non identifiable, possiblement Stéphane Krikorian) dit qu'elle enverra les points notés et qu'un tour de table sera fait.

### Attentes listées par Stéphane Krikorian (email du 24/11)

1. La démo « qui n'a pu se tenir »
2. Explication « pédagogique » du mode hybride, et comparatif Starburst / Trino
3. Lien avec l'écosystème data : ce qui relève du cœur de Starburst et ce qui « peut » s'y faire, bénéfice face au risque de lock-in
4. Fédération d'identité et habilitations : cas d'usage précis (IdP distincts, impersonation ou regroupement de profils), avec les équipes identité. Faire intervenir « GB » pour CA-GIP et FLH (inférence : Gilles Barthe). À traiter à part avec le data office ?
5. Intégration dans l'écosystème data : dictionnaire d'entreprise, ontologie, data catalogues (Collibra et autres), métadonnées, avec démonstration

### Autres questions ouvertes (transcript)

- Double couche de droits (source + Starburst) : la position de CACIB reste à arrêter
- Limites de la virtualisation : quand du stockage ou du calcul intermédiaire devient nécessaire
- Power BI en DirectQuery sur des cas complexes, besoin éventuel de cubes SSAS
- Intégration de Starburst dans l'écosystème CA-GIP, aujourd'hui et à venir (Jean-Robert Gruser)

## Écarts compte rendu CACIB vs transcript

- **Démo.** Stéphane parle d'une « démo qui n'a pu se tenir ». D'après le transcript, une démo courte a eu lieu ; la partie multi-cloud a échoué car les clusters distants étaient éteints, et la démo Data Products / IA n'a pas été faite. Le CR IA, lui, cite bien un résultat de démo.
- **« 12 s → moins d'une seconde ».** Le chiffre vient bien de la démo en direct (vue sur jointure, puis vue matérialisée). Le CR omet la réserve de Pascal sur le réseau, et la vue matérialisée « rafraîchissement planifié » était horaire.
- **Liste de la note du 20/11.** Elle décrit une démo PostgreSQL/Iceberg avec time travel et masquage par rôle. Le transcript montre S3 / SQL Server / Oracle, sans time travel ni masquage de colonnes (seulement une restriction de visibilité par profil). Ces éléments ont pu être montrés avant le début de l'enregistrement : non vérifiable.
- **Stratus.** Le CR ne retient que « positionnement non établi ». Il omet que plusieurs participants CACIB se souviennent d'un positionnement de Starburst par CA-GIP sur on-prem et GCP, et la slide remontée par Vivien Ouairy.
- **Fédération d'identité.** Le CR omet le détail technique : Dex avec login et mot de passe AD côté CA-GIP, AD différents, une application CACIB concernée, la préférence pour l'inter-IdP et le repli sur un compte technique.
- **Context Layer Studio.** Le CR dit « annoncé récemment ». Le transcript dit « hier » ; Frédéric Chassard a précisé que ce n'était pas sa question.
- **Omissions.** La question de Jean-Robert Gruser sur l'intégration CA-GIP, la question sur les métadonnées multi-plateformes (réponse : oui), l'invitation de Gilles Barthe ou de Julien, la durée prévue de la V2 (1h30 à 2h, en ateliers) et la démo IA préparée mais non faite.
- **Ajout de Stéphane absent du transcript.** « À traiter à part avec le data office ? »
- **Durée.** Le CR ne le signale pas : le transcript couvre environ 52 minutes sur les 1h47 indiquées dans l'en-tête.
