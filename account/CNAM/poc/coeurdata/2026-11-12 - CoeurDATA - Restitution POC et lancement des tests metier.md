**Réunion :** Démonstrateur Starburst lot 1 — restitution et lancement des tests métier — jeudi 12 novembre 2026, 10h05-11h25 (visio)

_Source : transcription automatique de mauvaise qualité. Environ la moitié de la séance est perdue (sous-titres parasites à la place du texte) : en particulier 00:04-00:11 (présentation de Starburst par Pascal et questions associées), 00:13-00:27 (suite de la présentation, dont probablement les configurations et habilitations), 00:28-00:35, 00:59-01:06 et 01:10-01:14. Locuteurs côté CNAM / Sopra non identifiés (« Remote ») ; les attributions ne sont retenues que quand elles sont évidentes. Note déposée par l'agent sr-solution-architect à la demande de Pascal. Les inférences sont marquées _(inférence)_._

**Attendees (invités) :**
- CNAM : Christophe Bechemil, Émilie Letullier, Inès Bouhassoune, Laurence Auvray, Arnaud Souche, Cédric Closier, Clémence Martin, Émilie Plessier, Fabien Belloc, Jérôme Ransquin (ext.), Martin Courault, Olivier Calis, Philippe Blanc, Victor Bret, Yann Daniel
- Sopra Steria : Alban Lermechain, Yannick Rousset, François-Xavier Heng (Sopra Steria Next)
- Starburst : Pascal Gasp
- Présents identifiés dans la transcription : Pascal, Inès (démo), Clément Boulay (Sopra, non invité sur la liste mais intervient sur les comptes), Christophe Bechemil _(inférence : organise l'atelier, enverra l'invitation)_ ; Arnaud, Yann et Philippe sont interpellés par leur prénom. Présence d'Émilie Letullier non confirmée (elle était annoncée incertaine le 10/11).

**Action Items:**
- [ ] Christophe Bechemil : envoyer l'invitation à l'atelier testeurs du **jeudi 19/11, 10h-12h** (il n'y participera pas) ; l'ouvrir aussi aux personnes qui veulent passer 10 minutes en fin de créneau pour une « micro-démo »
- [ ] Pascal + Clément Boulay : animer l'atelier du 19/11 (questions, objections, faisabilité, limites ; alimenter la liste lot 2 de Christophe)
- [ ] Clément Boulay / Sopra : fournir les comptes d'accès (4 comptes demandés ; comptes ADM) — aujourd'hui, au pire lundi 16/11, « tout sera prêt pour l'atelier »
- [ ] Testeurs : prise en main de la plateforme et « rapport d'étonnement » ; comparatifs couche native Oracle / couche Starburst acceptés (« vous emmenez tout ce que vous faites »)
- [ ] Testeurs : lister les fonctions analytiques utilisées dans leurs requêtes, pour vérifier avec Pascal si elles sont déléguées à Oracle ou à adapter
- [ ] Pascal / Sopra : reprendre en atelier ou en lot 2 la question de la restriction par caisse côté SNIIRAM (voir Détails) ; préparer la réponse
- [ ] Tous : définir avec les testeurs l'usage de l'espace de travail (`espace_libre`) : vues logiques, vues matérialisées, CREATE TABLE AS SELECT, partitionnement, organisation du travail
- [ ] Sopra / CNAM : REX lot 1 visé au 18/12, intégrant les tests techniques et les retours des tests métier

**Meeting Summary:**
- Objectif : lancer les tests métier du lot 1 du démonstrateur Starburst. Philosophie rappelée : croiser une base régionale (ERASME) et une base nationale (SNIIRAM) dans l'interface Starburst ; toute solution de dataviz est exclue du lot 1. L'objectif n'est **pas** la performance (précision répétée par l'animateur après débat).
- Lot 2 prévu à horizon janvier 2027, périmètre en cours de travail avec l'équipe de Clémence ; une proposition est sur la table et sera amendée.
- Pascal (questions dont l'énoncé est perdu) : les requêtes sur un seul silo sont déléguées à Oracle (« passe-plat ») ; seule la jointure entre silos remonte une partie des données dans Starburst ; le périmètre caisse de l'utilisateur est envoyé à Oracle avec la requête. Les vues sécurisées de `coeur_data` rebondissent sur les vues sources : l'utilisateur n'a pas à savoir où sont les données ; cela évite de passer par la sécurité pour chaque table ou schéma d'ERASME / SNIIRAM.
- Débat sur le rôle de Starburst : un participant demande s'il faut porter dans Starburst des objets métier (ex. classe d'âge) ; réponse d'un intervenant CNAM : Starburst doit rester sur sa mission première (fédérer les données en sécurisant l'accès), y porter des règles métier « serait dangereux » ; la classe d'âge vient d'une exigence de sécurité de Kader.
- Objection d'un expert SNIIRAM : les bases Oracle SNIIRAM sont partitionnées par date de flux, pas par organisme / caisse ; une restriction Passeport faite côté ERASME ne se transpose pas à SNIIRAM, ce qui pose un problème **d'accès aux données** (données d'autres départements visibles), pas seulement de performance. Selon lui, en usage actuel, rien n'est plus rapide qu'Oracle (R, SAS, Parquet). Réponse : sujet à recapturer en atelier et candidat pour le lot 2.
- Support : BAL générique, une demande = un mail avec réponse factuelle, alimentation du REX, point de synchro interne ; un atelier pratique avec les testeurs.
- Planning : recette métier de 4 semaines à partir du 12/11, jusqu'à mi-décembre ; REX visé au 18/12.
- Démo en production par Inès : requête en 2 s ayant lu 37 millions de lignes (montrée par Pascal dans le détail de la requête) ; espace libre en profil libre, vue matérialisée rafraîchie puis interrogée (stockage Parquet / Iceberg).

---------

# Démonstrateur Starburst lot 1 — restitution et lancement des tests métier

Jeudi 12 novembre 2026, 10h05-11h25. Présentation préparée par Sopra avec les contributions de Pascal (présentation générale de Starburst), Clément Boulay (configurations et habilitations), Émilie Letullier (requêtes types) et Christophe Bechemil (dispositif de support) — voir [[2026-11-06 - CoeurDATA - Prepa Restitution POC du 12-11]].

## Périmètre et philosophie du lot 1

- Croisement d'une base régionale (SID régional, ERASME) et d'une base nationale (SID national, SNIIRAM) : voir les données « du terrain » et les données nationales, les requêter et les croiser dans l'interface Starburst.
- Pas de dataviz : le lot 1 se limite à l'interface Starburst, d'où la présentation de l'interface par Pascal.
- Le lot est destiné à permettre aux métiers de s'approprier l'outil (« s'amuser avec l'interface »).
- Lot 2 : horizon janvier 2027 ; le futur périmètre est travaillé avec l'équipe de Clémence (CIDIO dans la transcription) ; une proposition existe et sera amendée.

## Réponses de Pascal sur l'exécution des requêtes

La question posée est perdue dans la transcription ; d'après la réponse, elle portait sur la charge côté Oracle, le volume extrait et les fonctions analytiques _(inférence)_.
- Requêtes sur un seul silo : déléguées à Oracle, c'est Oracle qui travaille.
- Rapprochement des deux silos : Oracle traite la partie qui le concerne, l'extrait remonte dans Starburst, puis Starburst interroge le second silo et fait la jointure.
- Filtre de caisse : à la connexion, Starburst récupère le périmètre de l'utilisateur et l'envoie à Oracle, ce qui évite d'extraire toute la donnée.
  - _Point à corriger en atelier (inférence, d'après la configuration livrée) : le filtre de caisse ne s'applique qu'aux vues ERASME ; les référentiels SNIIRAM ne sont pas filtrés. C'est précisément l'objection soulevée plus loin. Par ailleurs, la table Passeport de production n'était pas alimentée au 06/11._
- Fonctions analytiques : la plupart sont déléguées ; Pascal ne peut pas répondre en séance pour chaque fonction ; à revoir en atelier sur les requêtes réelles des testeurs, pour éviter tout écart par rapport à l'existant. « L'idée, ce n'est pas de faire un big bang. »

## Pourquoi des vues sécurisées (précision de Pascal, 00:27)

- Schéma : bases sources → vues sécurisées (silo `coeur_data`) → utilisateurs.
- Donner un accès direct à ERASME et SNIIRAM aurait soulevé de grosses questions de sécurité (passer par la sécurité pour chaque table ou schéma).
- Choix : partir des cas d'usage et créer des vues sécurisées ; l'utilisateur voit VACT, VPIJ, etc. sans savoir si elles pointent vers ERASME ou un réplica : c'est le rôle de Starburst.

## Débat : que faire porter à Starburst ?

- Question d'un participant : quand il n'y a pas de contrainte de sécurité, faut-il faire travailler Oracle ou Starburst ? Faut-il porter dans Starburst des objets fonctionnels (ex. classe d'âge, absente d'ERASME) pour faciliter l'accès à la donnée ?
- Inès _(inférence sur le locuteur)_ : avec Émilie, elles n'avaient pas accès à tout ; il y a toujours une part de sécurité ; côté rapidité, Starburst lui paraît mieux qu'Oracle.
- Intervenant CNAM : aucun intérêt à déporter des règles métier dans Starburst ; la classe d'âge a été imposée par une exigence de sécurité de Kader ; Starburst doit s'en tenir à fédérer et sécuriser l'accès, au-delà « ce serait dangereux ».

## Objection SNIIRAM : partitionnement et sécurité

- Un participant (expert SNIIRAM ; Philippe est cité ensuite pour « cette approche » _(inférence : Philippe Blanc)_) conteste la mise de côté de la performance et l'affirmation « Starburst plus rapide qu'Oracle ».
- Les bases Oracle SNIIRAM sont partitionnées par date de flux, pas par organisme / caisse de rattachement. Une restriction de profil via Passeport côté ERASME ne pourra pas être reproduite de la même façon côté SNIIRAM.
- Conséquence selon lui : problème d'accès aux données (données d'autres départements accessibles), pas seulement de performance. Dans SNIIRAM, plusieurs traitements préalables sont nécessaires avant de croiser avec ERASME.
- Il valide que, dans ce POC, les données ne permettent pas de recoupement ni de réidentification, et qu'on va vérifier qu'on peut croiser ERASME et SNIIRAM dans Starburst.
- En usage actuel, rien n'est plus rapide qu'Oracle (R, SAS, tables Parquet) ; à vérifier lors du « scénario 1 ». Pascal le confirme.
- L'animateur reprécise : le lot 1 n'a pas d'objectif de performance, et on n'affirme pas que Starburst est plus rapide qu'Oracle. Le sujet sécurité SNIIRAM est jugé très intéressant, à recapturer en atelier et candidat pour le lot 2.

## Données sensibles et profils (présentation)

- Extrait du fichier des données sensibles (table des paiements) avec l'accès par profil et le code couleur : rouge (plus sensible, ex. identifiant du bénéficiaire), puis orange, jaune, vert.
- Certaines colonnes restent « à définir » par la MOA, notamment les plages de valeurs.
- Le document sert aussi de référence pour requêter : liste des données accessibles, et sous quelle forme, selon le profil.

## Dispositif d'accompagnement

- BAL générique ; les comptes d'accès seront envoyés aux testeurs.
- En cas de problème : solliciter l'équipe via la BAL ; chaque mail reçoit une réponse factuelle et alimente le REX de la phase de test métier.
- Point de synchro interne pour débloquer les sujets.
- Un atelier pratique (au moins un, plus si besoin) pour un échange « one-to-one » après la première prise en main.

## Atelier testeurs

- Date retenue : **jeudi 19/11, 10h-12h** (le mardi était trop tôt : accès reçus le 12/11, deux testeurs rentrent de congés). Animé par Pascal et Clément Boulay ; Christophe envoie l'invitation sans y participer.
- Plusieurs participants souhaitent recevoir le créneau pour passer en fin de séance voir une micro-démo.
- Objectifs de test (échange avec Pascal) :
  - premier objectif : prise en main et « rapport d'étonnement » (remonter les écueils, comme les questions de sécurité de la séance) ;
  - toutes les manipulations ne seront pas possibles du fait des contraintes de la plateforme ; Pascal dira ce qui est possible ou non ; ce qui manque alimente la liste lot 2 de Christophe ; démarche itérative ;
  - les comparatifs couche native / couche Starburst sont les bienvenus ; l'objectif n'est pas un service dégradé ; en cas d'écart, rapport avantages / inconvénients et concessions.

## Planning

- Hypothèse : phase de recette métier de 4 semaines, top départ le 12/11, jusqu'à mi-décembre.
- REX visé pour le 18/12 : capitalisation des tests techniques déjà faits et des REX des testeurs (dont l'approche évoquée par Philippe).
- Comptes : demandes faites pour les 4 comptes ; deux comptes ADM en cours de finalisation ; accès fournis le 12/11 ou au pire le lundi 16/11. Prérequis évoqué : adresse IP fixe.

## Démonstration en production (Inès, guidée par Pascal)

- Environnement de production (les tests précédents étaient sur le hors-production). Le profil data engineering n'est pas configuré pour les testeurs en production : réservé à l'équipe Sopra.
- Requête de 2 s : dans le détail de la requête (onglet Advanced), 37 millions de lignes lues en 2 s. Pascal précise qu'il y a « des artifices derrière » _(inférence : vue matérialisée)_, mais que Starburst n'a pas peur des gros volumes.
- Espace de travail : en profil libre, schéma `espace_libre` dans `coeur_data`. Réponse à une question (perdue) sur les traitements en plusieurs étapes avec tables temporaires : oui. Ce qui reste à définir avec les testeurs est organisationnel (comment ils travaillent aujourd'hui et souhaitent travailler).
- Modes possibles : vues logiques (rebond sur d'autres tables), vues matérialisées (résultat stocké, rafraîchi par REFRESH), CREATE TABLE AS SELECT comme sur Oracle ; tables et vues matérialisées partitionnables. Stockage Parquet / Iceberg, compacté, avec possibilité de traitements incrémentaux (mise à jour de lots).
- Démo : REFRESH d'une vue matérialisée (volume annoncé « 3 millions, 3 milliards de lignes », transcription ambiguë), puis COUNT(*) et DISTINCT sur `prsnat_act` pour forcer la lecture complète ; « ça calcule assez vite ».
- Pascal : « on n'a pas réinventé la roue », on reprend ce qui marchait sur Oracle ; « je vous encourage à venir avec plein de questions, plein d'objections ».

## Points d'attention (inférences)

- L'objection SNIIRAM rejoint une limite connue de la configuration livrée : pas de filtre de caisse sur les référentiels SNIIRAM. Préparer pour l'atelier du 19/11 une réponse sur ce qui est faisable (filtre sur une colonne caisse lorsqu'elle existe, coût en l'absence de partitionnement par caisse) et ce qui relève du lot 2.
- L'affirmation de séance « il y aura toujours un filtre de caisse » est à nuancer auprès des testeurs (ERASME uniquement ; table Passeport de production à alimenter).
- L'espace de travail partagé fige les données avec le périmètre de son créateur (règle documentée dans la livraison recfonc) : à expliquer en atelier, avec la question organisationnelle soulevée.
