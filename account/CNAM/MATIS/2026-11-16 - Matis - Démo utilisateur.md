**Attendees:**
- Stéphanie Delépine — CNAM (Paris), cheffe de projet maîtrise d'ouvrage, décisionnel de pilotage, commanditaire du besoin
- Personne de l'équipe MOA de Stéphanie Delépine — CNAM, nom non audible dans la transcription
- Geoffroy Virgili — CNAM, chef de projet décisionnel, suivra le projet et probablement le déploiement (« at Evreux » dans la transcription, CNAM / Paris dans l'invitation : à confirmer)
- Cécile Favre — CNAM (Grenoble), architecte solution
- Élodie Orsini — CNAM (Évreux), experte fonctionnelle
- Virginie Arnoult — CPAM de l'Eure, centre de recette d'Évreux, recette fonctionnelle
- Mohamed — CDR d'Évreux, recette fonctionnelle
- Karine Trévisan, Lila — mentionnées, rôle non précisé (à confirmer)
- Pascal Gasp — Starburst, Sr Solution Architect
- Thierry Salmon-Legagneur — Starburst, Account Executive

Personnes citées, non présentes : Jean-Luc (Cervantes, d'après les notes précédentes), Guillaume Lenoble (sécurité), Stéphane, Fatima.

**Action Items:**
- Pascal à étudier une solution pour restituer sous le nom `MAC_BEN` la colonne `MAC_REG` aux comptes locaux (refusé la semaine précédente car deux vues seraient nécessaires ; « j'ai une petite idée »)
- Pascal à renommer les vues selon la convention CNAM (préfixe V, ex. `VSM_GAS_F`), à partir du nom de vue présent dans la matrice
- Pascal à corriger le compte de test T05 (présenté comme « réseau », ce qu'il n'est pas) et à tester ce cas, non couvert en démo
- Pascal à analyser l'incohérence de comptage constatée sur T06 au passage au rôle national
- Pascal à tester le périmètre local multi-caisses (question ouverte)
- Pascal à automatiser l'habilitation des profils Passeport sur les domaines de data products (fait à la main pendant la démo)
- Pascal à refaire une démo data products / diffusion de la donnée, et à proposer des ateliers (tableau blanc)
- Pascal, Cécile Favre et Jean-Luc à définir la zone de travail et son dimensionnement
- Pascal à voir avec Guillaume Lenoble (sécurité) l'ouverture de Python ; en attendant, SQL uniquement (porteur à confirmer)
- Stéphanie Delépine à faire une présentation plus générale du projet à l'équipe de recette (architecture du produit, périmètre à tester)
- Stéphanie Delépine et l'équipe CNAM à travailler sur l'espace temporaire, le besoin de data products et l'export via le bucket S3
- Cécile Favre à organiser un point avec Guillaume Lenoble sur la consommation, et un point avec l'ensemble des acteurs
- Jean-Luc à initier le DAV2, possible maintenant que le DAV1 est validé
- Envoi d'un document à Cécile Favre (DAV1 ou document « à rediriger ») : expéditeur à confirmer (Pascal ou Stéphane)
- Avis de la sécurité à recueillir sur l'association Starburst / Bluefiles (porteur non désigné)
- Thierry Salmon-Legagneur : jours de prestation supplémentaires pour structurer l'usage des data products, et implication éventuelle de la personne qui accompagne déjà la CNAM sur DEMEX, à voir

**Meeting Summary:**
- Démo de Matis sur Starburst à la maîtrise d'ouvrage et à l'équipe de recette d'Évreux, sur le lab Starburst avec données simulées (simulateur Oracle EDSM et simulateur Passeport), comptes de test T01 à T07
- Principe présenté : point d'accès SQL unique, connexion SSO, périmètre Passeport appliqué à chaque requête ; accès uniquement par des vues sécurisées (pas de copie de données), 326 colonnes sur 355 pour le profil local, 347 pour le national
- Vues et politiques de sécurité générées automatiquement à partir de la matrice par un profil préparateur (« Matis Data Eng »), qui peut être un compte technique
- Cas montrés : local (T01, 6 lignes sur 30), national (T04), double profil (T06, choix du rôle obligatoire) et sans profil (T07, rien de visible) ; colonnes non autorisées refusées et tracées dans l'audit, `SELECT *` refusé
- Écarts en démo : T05 non testé ; comptage incohérent au passage au rôle national sur T06 ; démo data products incomplète
- Demandes CNAM : `MAC_BEN` / `MAC_REG` pour les comptes locaux, nommage des vues avec préfixe V, test du multi-caisses en local ; restriction des fonctions de l'interface par profil possible
- Lien confirmé par Stéphanie Delépine avec la LDR 2026 1162 (gestion et accès EDSM) ; la recette portera sur les comptes locaux et nationaux et les vues attendues pour Matis décisionnel
- Besoins à instruire côté CNAM : zone de travail temporaire (démontrée en CREATE TABLE AS), data products comme zone de diffusion, export via bucket S3 (jamais d'accès direct au bucket, passage par Passeport, règle CNAM rappelée par Cécile Favre)
- Python et IA bloqués pour l'instant : SQL uniquement
- DAV1 validé, ce qui permet à Jean-Luc d'initier le DAV2 ; association Starburst / Bluefiles non tranchée

*(Pas d'enregistrement Chorus fourni : transcription automatique fournie par Pascal)*

---------

# Matis — Démo utilisateur

Lundi 16 nov. 2026, 1 h 30. Démo de la plateforme à la maîtrise d'ouvrage décisionnel et à l'équipe de recette d'Évreux, pour les aider à se projeter. Support : « 261116 - POC Starburst Matis - Demo MOA V7.pptx ».

Contexte de la démo (fourni par Pascal) : lab Starburst sur internet, données simulées (catalogue `ora_simul` simulant Oracle EDSM, vues sécurisées `matis.matis.*`, simulateur Passeport). Comptes de test : `matis_t01` (local, périmètre 271), `t04` (national), `t05` (réseau), `t06` (national + local), `t07` (sans profil Matis). Pascal a précisé en séance que le cluster de la CNAM est distinct, d'où les données simulées.

## Tour de table

Stéphanie Delépine se présente comme commanditaire du besoin et du produit, côté maîtrise d'ouvrage du décisionnel de pilotage ; son équipe sera utilisatrice. Geoffroy Virgili suivra le projet et probablement le déploiement. Cécile Favre est l'architecte solution qui met en place Starburst pour Matis. Virginie Arnoult et Mohamed (centre de recette d'Évreux) font la recette fonctionnelle et ont déjà travaillé sur les bases Matis du décisionnel ; ils sont conviés pour voir l'outil de requêtage. Élodie Orsini, experte fonctionnelle, a rejoint avec un problème de son.

Pascal indique avoir intégré dans la démo le travail mené avec Élodie Orsini, Jean-Luc et Stéphane.

## Présentation de Starburst

- Starburst sert de point d'accès unique aux données, une sorte de proxy sur les systèmes : pour Matis, la base Matis / EDSM, plus un data lake pour les données temporaires ou à diffuser.
- Interface SQL ; les outils actuels (SQL Developer notamment) changent peu. Les synonymes en base seront supprimés.
- Connexion en SSO ; la plateforme lit le profil Passeport de l'utilisateur et applique son périmètre aux données requêtées, ce qui rend la chaîne cohérente de bout en bout.
- Les utilisateurs n'interrogent que des vues sécurisées, jamais les tables. Une vue n'est pas un stockage : elle porte les contraintes de sécurité (colonnes visibles, transformation ou masquage, jointures autorisées) selon le type de profil.
- Objectif mis en avant : freiner la prolifération de fichiers ; la donnée ne sort pas du silo.

### Python et R

Stéphanie Delépine : la maîtrise d'ouvrage est centrée sur le SQL, y compris pour les tests. Pascal : en Python, bibliothèque `trino` ou PyStarburst ; en R, connexion JDBC classique. Cécile Favre : les bibliothèques passent par l'analyse de la sécurité, ce n'est pas la main de l'utilisateur ; JupyterHub a été installé pour R, Python doit passer par des solutions d'analyse ; à voir avec Guillaume Lenoble, ouverture plus tard. Stéphanie Delépine : bloqué pour l'instant. Pour le moment, tout est ouvert en SQL uniquement.

Pascal demande si le niveau de sécurité est le même que sur la plateforme data (DEMEX, CoeurDATA), où l'exercice a déjà été fait. La réponse de Cécile Favre est peu audible (« c'est médical ») ; sujet à rediscuter avec ces équipes (à confirmer).

### Data lake

Stéphanie Delépine demande si le « lake » est le bucket S3 évoqué précédemment : oui. Ce n'est pas un produit intégré à Starburst, qui est le moteur de requête et se connecte au S3. Cécile Favre précisera plus tard que le bucket est « à la DGT » (sigle à confirmer).

## Vues sécurisées et matrice

- Approche identique à CoeurDATA. Dans un premier temps, une vue par table (« 1 pour 1 ») avec la sécurité posée dessus ; à terme, une vue pourrait regrouper deux tables formant un objet métier.
- Colonnes affichées par type de profil définies avec Cécile Favre, Élodie Orsini et Jean-Luc. Sur 355 colonnes : 326 pour le profil local, 347 pour l'autre profil (national).
- Filtre de sécurité appliqué selon le profil.
- Un profil préparateur (« Matis Data Eng »), également sur la base Oracle, crée les vues. Un fichier Excel décrivant les actifs permet de mettre en place les attributions.

Stéphanie Delépine demande si quelqu'un de la maîtrise d'ouvrage aura ce rôle et fera un CREATE VIEW pour chaque nouvel utilisateur. Pascal : non, la vue est créée par fonction, puis le rattachement aux utilisateurs suit. Tout peut être automatisé : les vues et les politiques de sécurité sont générées à partir de la matrice, ce qui évite les erreurs humaines. Le profil data engineer peut être un compte technique.

Pascal explique que le choix d'une habilitation par colonne sur une vue unique, plutôt qu'une vue par profil, est voulu pour limiter le nombre de vues.

## Démo par compte de test

### Connexion et choix du profil

Élodie Orsini remarque la saisie d'un identifiant et d'un mot de passe. Pascal : c'est propre au simulateur, hors WebSSO ; la plateforme sera intégrée au SSO de la CNAM. À la connexion, l'utilisateur arrive en `public`, sans profil, et ne voit rien ; il choisit ensuite son profil Matis. L'utilisateur n'a pas à taper de SET ROLE dans l'interface Starburst.

### Périmètre local multi-caisses

Stéphanie Delépine pose le cas d'un profil local portant plusieurs caisses. Pascal : à tester, il ne sait pas encore ; question ouverte.

Dans le simulateur Passeport, le profil local donne accès à certaines vues, le national à davantage de tables, et un compte sans profil Passeport ne voit rien.

### T05 (« réseau »)

Pascal : T05 est présenté comme réseau, mais ce n'est pas un profil réseau ; il fera le nécessaire. En sélectionnant le rôle réseau, aucun accès : cas non testé, à reprendre.

_(Déduction, à partir de [[2026-11-06 - Matis - Point Elodie - Regles Matrice et Chiffrement]] : les profils réseau ont été supprimés par la maîtrise d'ouvrage, un profil local pouvant porter plusieurs caisses.)_

### T01 (local, périmètre 271)

- La plateforme connaît seule le profil et le périmètre (271) de l'utilisateur connecté.
- `SM_GDO_F` : 30 lignes sans filtre, 6 avec ce profil, sans que l'utilisateur précise 271. Idem sur les autres tables, automatiquement.
- Une colonne absente de la définition du profil local, ou présente dans la vue mais non accordée au profil, est refusée. Élodie Orsini note que les colonnes visibles s'affichent dans le panneau de gauche ; Cécile Favre résume le cas testé : quelqu'un qui connaît la table et cherche les colonnes cachées.
- Traçabilité (question de Cécile Favre, pour qui un refus peut être une erreur ou une tentative de contournement, et la trace est importante) : Pascal montre, en administrateur, l'audit avec le refus (« Denied ») du compte T01 sur un SELECT de la colonne.
- `SELECT *` refusé dès que le profil n'a pas toutes les colonnes ; l'audit enregistre le refus.
- Accès direct à la table bloqué.

### Demande `MAC_BEN` / `MAC_REG`

Stéphanie Delépine : en compte local, la vue expose `MAC_REG`, alors que la restitution attendue est sous le nom `MAC_BEN`, de façon transparente pour l'utilisateur (le contenu de `MAC_REG` restitué en `MAC_BEN`). Élodie Orsini confirme en avoir déjà parlé avec Pascal. Pascal : il a refusé la semaine précédente, faute de solution simple (deux vues différentes seraient nécessaires), mais il a une idée et va y travailler. Stéphanie Delépine prend le point.

### Nommage des vues

Stéphanie Delépine : `matis.matis.sm_gas_f` est une vue, alors que le dictionnaire de restitution la nomme `VSM_GAS_F` ; risque de confusion entre table et vue. Convention CNAM : préfixe V. Pascal : le nommage peut suivre une table de correspondance. Élodie Orsini : le nom de la vue figure dans la matrice. Pascal l'intègre.

### T04 (national)

- Pas de périmètre dans Passeport pour le national : aucun filtre de caisse, toutes les lignes de `SM_GDO_F` (30, chiffre reconstitué, à confirmer).
- `SELECT *` possible sur `SM_GAS_F` ; comptage de 36 lignes.
- Une colonne de la table non exposée par la vue reste inaccessible.

### Autres fonctions de l'interface

Requêtes sauvegardées, partageables avec un autre utilisateur ou en public ; Élodie Orsini note qu'on peut aussi copier la requête dans un mail. Pascal : ce n'est ni versionné ni un contrôle de source, seulement un espace de travail.

### T06 (national et local)

- Deux profils : l'utilisateur doit choisir l'un ou l'autre. Prendre les deux à la fois (« * ») est bloqué, pour éviter la confusion et l'usage des avantages du national depuis un profil local.
- En profil local : 6 lignes.
- Appel d'une fonction refusé à l'utilisateur, volontairement, pour éviter les risques de sécurité (la fonction de diagnostic Passeport, mot reconstitué dans la transcription, à confirmer).
- Au passage sur le rôle national, comptage incohérent (« 20 / 30 » dans la transcription, à confirmer) : petit bug sur le rôle, que Pascal doit regarder.

### Révocation (question de Stéphanie Delépine)

Si un profil est retiré dans Passeport, il est révoqué automatiquement. Passeport est interrogé à la connexion (tous les groupes du profil), pas à chaque requête ; les groupes sont rafraîchis après un délai, par exemple 15 minutes, réglable.

### T07 (sans profil Matis)

Aucune donnée visible, aucun accès.

## Restriction de l'interface par profil

Stéphanie Delépine demande si tous les éléments du panneau de gauche seront accessibles, par exemple au profil Matis national. Pascal : on peut les restreindre, y compris retirer les data products, jusqu'à ne laisser que l'écriture de requêtes et l'exploration des données. Ce travail sur l'interface n'a pas encore été fait, l'effort ayant porté sur l'expression des besoins.

## Zone de travail et zone de diffusion

Pascal distingue deux besoins : une zone de travail temporaire, et une zone de diffusion relevant des data products. Stéphanie Delépine confirme le besoin de tables temporaires pour les scripts complexes ; la diffusion viendra une fois le produit approprié par les utilisateurs.

Démo de zone de travail : création d'un schéma localisé sur le bucket, puis CREATE TABLE AS SELECT. Fait en administrateur pour la démo ; dans la cible, les utilisateurs travaillent dans leur propre zone, sans passer par l'administrateur. Dimensionnement (question de Stéphanie Delépine) : à déterminer avec Cécile Favre et Jean-Luc.

### Export

Stéphanie Delépine pose la question de l'espace de travail sur le bucket S3 et du copier-coller vers le poste de travail, auquel elle répond elle-même non. Pascal : sujet pas encore traité ; une fonction « Run and Download », qu'il dit vouloir activer, permet un export CSV (périmètre de l'activation à confirmer). Stéphanie Delépine : une requête peut être partagée avec des collègues, mais le résultat destiné aux commanditaires doit être stocké, à l'intérieur du bucket a priori ; comment le transmettre ?

Pascal : la donnée peut être recopiée dans un fichier ou une table, sans jamais sortir de la zone du cluster ni du stockage de la CNAM. Des fonctions de type unload écrivent le résultat d'une requête SQL dans un bucket (CSV, zip), mais il faut définir qui a le droit de le faire. Un fichier diffusé fait perdre la trace de qui a consommé la donnée, alors que tout accès via Starburst est tracé. Cécile Favre : la sécurité a accès aux requêtes et peut supprimer une requête non conforme (sens exact à confirmer).

Stéphanie Delépine demande si le bucket est une extension ajoutée à Starburst. Cécile Favre : non, il est à la DGT et Starburst y accède. Stéphanie Delépine : la question de l'extension bucket sera vue plus tard.

### Data products

- Cécile Favre : intérêt pour la diffusion aux commanditaires, avec un profil Passeport sur les data products ; seules des données agrégées seraient exportables, sans modification possible.
- Pascal : un data product regroupe des jeux de données par fonction. Il stocke des requêtes SQL (des vues sur la requête), pas leurs résultats ; pour conserver un résultat, on le copie dans une zone et le data product pointe dessus. Cécile Favre : la requête prend moins de place que la table, elle est rejouée à la connexion.
- Plusieurs consommateurs aux droits différents consomment la même donnée avec les mêmes règles de sécurité (filtre par région appliqué automatiquement, ou par colonne). Le consommateur n'accède pas au silo sous-jacent. Rôles possibles : analyste senior, junior, sectorisé.
- Documentation associée au data product ; interrogation en langage naturel par un moteur d'IA, en cours d'expérimentation.
- Habilitations toujours liées à Passeport (question d'Élodie Orsini). Pascal ajoute à la main une habilitation (show, select) du profil EDSM national sur un domaine de data products, à automatiser : T06 en national voit le data product ; en local, il ne sait même pas qu'il existe.
- Démo incomplète (« j'ai un peu tout cassé ») : Pascal propose d'en refaire une sur la diffusion.

Pascal invite à penser deux types d'utilisateurs : les data analysts / préparateurs, et les consommateurs finaux. Le travail fait permet déjà aux premiers de démarrer, la zone de travail temporaire en plus. Pousser des fichiers se justifie pour des destinataires externes sans accès à la plateforme ; en interne, mieux vaut passer par les data products. Il suggère aussi de penser par schéma : n'exposer que les vues utiles à un angle d'usage (enquêteur, data scientist). Il propose des ateliers au tableau blanc ; Cécile Favre propose un point avec Guillaume Lenoble sur la consommation et un point avec tout le monde.

## Recette

Virginie Arnoult demande si ce qui est présenté correspond à la LDR 2026 1162 (gestion et accès EDSM) : Stéphanie Delépine confirme. L'outil servira à la recette sans en être l'objet : les tests porteront, via l'outil, sur les comptes locaux, les comptes d'accès nationaux et les vues attendues pour Matis décisionnel. Stéphanie Delépine fera une présentation plus générale du projet (architecture, périmètre à tester).

## IA

Stéphanie Delépine : la partie IA sera bloquée pour l'instant ; Cécile Favre confirme. Pascal : les cas d'usage d'abord, l'IA ensuite. À la question de savoir si le moteur est interne au produit et ne cherche pas sur internet, Pascal répond que le data product sert à interroger le modèle d'IA disponible ; Stéphanie Delépine conclut « on prem » (à confirmer).

Pascal juge la première étape solide ; la suivante porte sur les data products.

## DAV, Bluefiles et prestation

- Cécile Favre demande qui lui envoie le DAV1, ou un document « à rediriger » (Pascal ou Stéphane) ; envoi prévu « dans la foulée ». Expéditeur et document à confirmer.
- Cécile Favre a fait le DAV1, validé en CESDA (« CSA » dans la transcription, à confirmer). Jean-Luc fait le DAV2 ; tant que le DAV1 n'était pas passé en CESDA, il était bloqué.
- Bluefiles : Cécile Favre pose la question ; Pascal ne sait pas s'il existe un accès. Stéphanie Delépine demande si associer Starburst et Bluefiles est impossible ; Pascal préfère l'avis de la sécurité pour une vision globale et ne pas être retoqué plus tard.
- Thierry Salmon-Legagneur : une intervention Starburst est prévue pour la mise en œuvre de Matis ; des jours supplémentaires ont été demandés pour structurer l'usage, notamment les data products. Reste à voir si la personne qui accompagne déjà la CNAM sur d'autres domaines, comme DEMEX, peut être impliquée. Cécile Favre répond « Fatima et Stéphane » (sens à confirmer : intervenants DEMEX ou interlocuteurs CNAM).

## Suite côté CNAM

Stéphanie Delépine et l'équipe vont travailler sur la création de l'espace temporaire, le besoin de data products et l'export, qui passera par le bucket S3. Cécile Favre : ce sera une connexion via Passeport, jamais d'accès direct au bucket, règle de sécurité de la CNAM.
