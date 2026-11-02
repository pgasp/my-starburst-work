**Réunion :** CNAM - Starburst Point bi-mensuel — lundi 12 octobre 2026, 14h00 (Zoom)

_Source : transcription automatique FR/EN de mauvaise qualité ; l'attribution des locuteurs est souvent fausse (beaucoup de propos CNAM étiquetés « Pascal Gasp »). Les attributions ci-dessous ne sont retenues que quand elles sont évidentes. Note déposée par l'agent sr-solution-architect à la demande de Pascal._

**Attendees:**
- GRISEL Clément — CNAM (Évreux)
- Stéphane Monlibert — CNAM, Architecte Technique
- Alexandre Douillet — CNAM, Solution Architect (équipe de Christophe Bechemil)
- Pascal Gasp — Starburst, SA
- Thierry Salmon-Legagneur — Starburst, Account Executive
- Absent : Stephane Henry (sur un autre point)

**Action Items:**
- [ ] CNAM (Stéphane Monlibert / Clément Grisel) : message à Fabien Longeray (orthographe à confirmer, en formation du 12 au 15/10) et à Greta Caron pour débloquer le user Oracle Dijon ; si pas de retour positif, escalade à Christophe Bechemil
- [ ] Clément Boulay : transmettre serveur / schéma / user Oracle Dijon (user du type « starburst999 », à confirmer) pour la demande au DBA
- [ ] DBA Dijon : vérifier sur le user Starburst le nombre de connexions parallèles autorisées, la taille du tablespace et le profil de limites de ressources
- [ ] CNAM : ajouter Jean-Luc (architecte technique Matis) au point Starburst bi-mensuel
- [ ] Pascal + Alexandre Douillet + Émilie Le Tullier : point sur les vues sécurisées et les profils (schémas d'Alexandre) — d'abord sans Kader
- [ ] Stéphane Monlibert : faire monter à bord un architecte technique CoeurDATA (Arnauld Daniel cité) ; prévenir Christophe Bechemil
- [ ] Point POC de mercredi matin : évoquer le scénario d'architecture transitoire et la nécessité de trancher transition vs cible dans la conclusion du POC
- [ ] Stéphane Monlibert : se rapprocher d'Aziz Jahah (et Cécile Favre) sur le besoin Starburst du projet PIÈGE
- [ ] Thierry + Pascal : préparer la réunion avec le VP Europe Starburst (justification du temps passé sur CNAM)
- [ ] CNAM : réunion data office du 20 (octobre, à confirmer) — attendre le compte rendu

**Meeting Summary:**

### 1. Blocage Oracle EDS Dijon — POC CoeurDATA à l'arrêt
- Le user Oracle fourni par Dijon manque de ressources : nombre maximal de connexions atteint (Starburst ne peut pas paralléliser ; plusieurs utilisateurs ou une requête un peu complexe échouent), tablespace du user saturé (calcul de statistiques KO le vendredi précédent).
- `SELECT count(*)` sur la table `VACT` : environ 8 min 50.
- Le contournement par copie de la base vers S3 bute aussi sur le tablespace.
- Message à porter côté CNAM : le projet est en pause tant que ce point n'est pas réglé. Piste évoquée : le CTI de Rouen, qui gère l'attribution des ressources et des comptes.
- Jean-Luc Cervantes a été cité comme pouvant vérifier ; la transcription mentionne aussi une personne partie à la retraite (identité ambiguë).

### 2. Organisation
- Jean-Luc, architecte technique Matis (équipe de Mickaël Lechapelier ; et interlocuteur de la commande de matériel Matis), sera ajouté au point bi-mensuel.
- Pas d'architecte technique CoeurDATA qui suit le projet : Arnauld Daniel cité, « un peu loin en ce moment ». Mickaël est de retour depuis la semaine précédente.

### 3. Sécurité et profils dans Starburst (CoeurDATA)
- Alexandre Douillet a demandé à clarifier les échanges avec Kader Kassed sur la sécurité et la mise en œuvre des profils.
- Concept rappelé (cohérent avec la démo BIAC `poc_profil_libre` / `poc_profil_limite`) :
  - Émilie Le Tullier et Kader ont travaillé sur un Excel de règles par champ : jamais exposé au métier / à filtrer / à masquer ;
  - un schéma `coeurdata` regroupe des « vues sécurisées » qui redirigent vers les vues physiques (Erasme, SNIIRAM), quelle que soit leur localisation ; le métier est habilité sur ces vues ;
  - deux profils : un profil libre, qui voit tout ce qu'il est autorisé à voir et compose les vues sécurisées, et un profil limité qui les consomme.
- Le périmètre Passeport (sujet de Cécile Favre, Émilie, Fatima) pilotera les filtres automatiques — lien Matis ↔ CoeurDATA.
- Mise en garde de Stéphane : ne pas proposer d'emblée quelque chose de trop complexe.
- Point dur remonté (réunion avec Kader, Xavier Villarrois(?) et Aziz Jahah) : on ne peut rien faire aujourd'hui des données SNIIRAM faute de droits.

### 4. Architecture cible ou transitoire
- Constat : le POC actuel recopie quasiment toutes les données Erasme et SNIIRAM pour les sécuriser ensuite ; construire CoeurDATA ainsi n'est pas tenable.
- Piste « transitoire » (V1) : un Starburst placé juste devant Erasme et SNIIRAM applique les filtres de sécurité ; CoeurDATA consomme ce Starburst et ne collecte vraiment que les données des applications opérationnelles (Data Product Source iso-production). Duplication acceptée pendant la transition, jusqu'à la disparition d'Erasme au profit de CoeurDATA. Stéphane : cohérent avec ce qui était prévu.
- Questions ouvertes : hébergement (Strasbourg, où est Erasme ? VM ou conteneurs ? une plateforme IA conteneurisée existe à Strasbourg), volumétrie et fréquence de rafraîchissement (inconnues), stockage Exadata ou S3 (rien n'est décidé).
- S3 à Évreux sans PRA à Strasbourg ; migration Dell ECS → Hitachi HCP en cours dans la refonte de la plateforme data. S'il faut du Starburst + conteneurs + S3 à Strasbourg, l'intégrer dès maintenant à la refonte (point à faire avec Mickaël et Cédric).

### 5. Projet PIÈGE
- Première mention : Slack Pascal ↔ Thierry du 07/10 — Kader a parlé de deux nouveaux projets d'ici la fin de l'année : un SEP pour Erasme et un SEP pour le projet PIÈGE (en cours de décision, a priori 2026). Thierry n'en avait jamais entendu parler ; il veut savoir avec qui discuter de l'acquisition du cluster Erasme, ce qu'est PIÈGE et qui décide du besoin de SEP.
- Au call : PIÈGE serait lié à la police judiciaire et constitue une entité juridique propre (d'où l'idée d'un Starburst dédié, comme Matis). Porté par Aziz Jahah, Solution Architect dans l'équipe de Christophe Bechemil.
- Proposition d'Alexandre : faire passer PIÈGE par le Starburst global devant Erasme avec un profil dédié — ce qui supposerait une licence Stargate.
- Les deux questions de Thierry restent sans réponse.

### 6. Budget et enjeu commercial
- Budgets 2026 pas bouclés, 2027 pas commencés ; aucune expression de besoin de capacité Starburst supplémentaire côté plateforme data (Stargate compris). 2027 = année électorale, risque de gel : sans besoin exprimé maintenant, rien avant 2028.
- Parc connu : Starburst DEMEX/SNIIRAM (même instance, déjà commandé), Starburst de la plateforme Big Data, Matis attendu en commande avant la fin de l'année.
- Thierry : réunion avec le VP Europe dans deux jours pour justifier le temps passé par Pascal sur CNAM ; sans finalité ni engagement de licence au bout du POC, on arrête.
- Réunion de haut niveau envisagée avec Olivier Lafosse, Christophe Bechemil, Cédric Closier, Mickaël Lechapelier et Laurence Auvray. Alexandre ne souhaite pas être cité comme à l'origine de la demande.
