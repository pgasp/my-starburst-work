**Attendees:**
- Christophe VALMIR — CNAM (prestataire externe, Atos), OpenShift
- DIEGO BARON — CNAM (Évreux), base PostgreSQL / flux (présence partielle)
- Pascal Gasp — Starburst, SA
- Stephane Henry — CNAM, Responsable Applications
- Thierry Salmon-Legagneur — Starburst, Account Executive (présence partielle)

**Action Items:**
- Pascal à livrer une première version de l'alignement profils ↔ périmètre dans le plugin : noms des rôles BIAC = noms des groupes Passeport, `passeport_perimetre()` renvoyant le périmètre du profil actif, et rien si plusieurs profils sont actifs
- Pascal à fournir le script d'automatisation BIAC par YAML (rôles, grants, masques, filtres, assignations aux groupes Passeport), à intégrer dans la CI/CD CNAM
- Pascal à ajouter une fonction de purge du cache Passeport
- Diego Baron / CNAM à ouvrir le flux réseau vers la base PostgreSQL de persistance (pas de modification firewall le vendredi, dérogation possible en début de semaine)
- Jean-Luc Cervantes à porter la demande de création des comptes Oracle (base de recette) et des ouvertures de flux
- Stephane Henry à valider le modèle de profils proposé avec le métier
- Christophe Valmir à activer la persistance et BIAC une fois la base accessible, puis les catalogues dynamiques (mots de passe en secrets)
- Prochaines sessions : mardi 27/10 9 h 30 – 12 h, jeudi 29/10 14 h – 17 h

**Meeting Summary:**
- SSO opérationnel sur la recette (configuration non synchronisée la veille, corrigée) ; cluster en **SEP 482**
- Plugin Passeport déposé sur le Nexus CNAM et installé par initContainer (image UBI9 du Harbor CNAM) ; `wget` et `unzip` absents de l'image → `curl` et `tar` → demande d'une archive tar.gz
- Group provider Passeport activé sur le coordinator (configuration d'abord placée par erreur côté worker), code application `SY_EDSM`, endpoint réel Passeport (pas le bouchon de dev)
- Première erreur « expected a JSON array at the top level » : l'API Passeport renvoie une **chaîne JSON contenant le tableau** (double encodage) ; corrigé par la v3.0.23 déployée en séance (tar) → `current_groups()` et `passeport_perimetre()` renvoient les groupes et les numéros de caisse : intégration Passeport validée
- Base PostgreSQL créée côté CNAM mais flux bloqué par le firewall : persistance et BIAC restent désactivés
- `authorized-users` : choix d'une liste nominative d'utilisateurs plutôt qu'un groupe admin Passeport (les gestionnaires Passeport pourraient sinon attribuer les droits d'administration)
- Constat partagé : sans notion de profil, les périmètres de tous les groupes sont fusionnés ; proposition de Pascal (rôle BIAC = groupe Passeport, périmètre du profil actif, rien si plusieurs profils) jugée claire par Stephane Henry, à valider avec le métier
- Un utilisateur authentifié par le SSO sans droit Matis bascule sur le rôle `public` ; le bloquer nécessiterait un composant de sécurité supplémentaire — point ouvert

---------

# Session 3 POC Passeport Matis — Intégration du plugin et modèle de profils

Vendredi 23 oct. 2026 — 2 h 57

## Recette : SSO et version

Le SSO fonctionne : la configuration n'avait pas été synchronisée vers le conteneur la veille, corrigé par Christophe Valmir. Le cluster de recette tourne en **SEP 482** (l'image a été récupérée), ce qui lève le risque de compatibilité du plugin avec une 479 évoqué en session 2. Pas de persistance à ce stade ; seul le catalogue TPCH est disponible.

## Installation du plugin Passeport

Le paquet du plugin a été déposé sur le Nexus de la CNAM (le Harbor ne sert qu'aux images). L'installation suit la procédure initContainer d'`INTEGRATION.md`, sur une image UBI9 du Harbor CNAM : `wget` et `unzip` n'y étant pas disponibles, Christophe a utilisé `curl` et `tar`, d'où la demande d'une archive tar.gz (fournie avec la 3.0.23). L'initContainer et le volume du plugin sont répliqués sur coordinator et workers. Le graceful shutdown configuré la veille accélère nettement les redéploiements.

Cible évoquée par Pascal : une image Starburst dérivée embarquant le plugin (pattern déjà mis en place avec la Data Platform), plutôt qu'un téléchargement au démarrage de chaque pod.

## Group provider et première erreur

`group-provider.properties` a d'abord été placé dans la configuration worker, puis déplacé côté coordinator. Paramètres : code application `SY_EDSM`, endpoint réel Passeport (chemin `/s1sem/habilitations`), logs du package du plugin en DEBUG. L'équipe CNAM a préféré tester directement sur le vrai Passeport plutôt que sur le bouchon de développement.

Première tentative : erreur « Unexpected response format from Passeport API: expected a JSON array at the top level ». Diagnostic en séance (Christophe Valmir) : la réponse est une **chaîne de caractères contenant le tableau JSON**, et non un tableau JSON. La version 3.0.23, qui décode une fois ce double encodage, a été livrée et déployée pendant la séance : `current_groups()` renvoie les groupes Passeport et `passeport_perimetre()` les numéros de caisse. L'intégration Passeport ↔ Starburst est jugée correcte.

Pascal a demandé un second scénario de non-régression : un compte avec plusieurs périmètres séparés par des virgules et un second groupe.

## Persistance, BIAC et administration

La base PostgreSQL existe côté CNAM, mais le flux réseau est bloqué par le firewall ; aucune modification n'est possible le vendredi, une dérogation est envisageable en début de semaine. Sans base, BIAC ne peut pas être activé (les habilitations doivent être persistées) : la section correspondante a été commentée pour que le coordinator démarre.

Administration : plutôt qu'un groupe Passeport « admin » automatiquement `sysadmin`, Stephane Henry préfère une liste nominative d'utilisateurs dans la configuration de déploiement — les gestionnaires d'habilitations Passeport pourraient sinon donner des droits d'administration à n'importe qui. Décision : `authorized-users` nominatif.

Les catalogues dynamiques seront activés pour éviter un redémarrage à chaque ajout de catalogue ; ils imposent que les mots de passe des sources soient en secrets. Pascal a signalé le débat en cours sur l'accès aux secrets par quiconque peut créer un catalogue.

## Modèle de profils et périmètre

Constat : aujourd'hui, il n'existe pas de notion de profil — l'utilisateur arrive avec la fusion de tous ses groupes et de tous leurs périmètres. Démonstration de Pascal sur son cluster de démonstration (simulateur Passeport, assignation de groupes aux rôles BIAC `poc_profil_libre` / `poc_profil_limite`).

Proposition de Pascal :
- correspondance stricte : nom du rôle BIAC = nom du groupe (profil) Passeport, maintenue par le script d'automatisation YAML ;
- `passeport_perimetre()` renvoie le périmètre du profil actif (`current_role`) ;
- si plusieurs profils sont actifs (ex. `SET ROLE ALL`), aucun périmètre n'est renvoyé : l'utilisateur doit choisir son profil, ce qui empêche de joindre des données de caisses relevant de profils différents.

Alternative évoquée : préfixer chaque caisse par le nom du profil. Stephane Henry : « pour moi, c'est clair » — à confirmer avec le métier. Les noms des groupes Passeport ne changeront pas.

Point ouvert (Christophe Valmir) : un utilisateur authentifié par le SSO mais sans droit Matis reste authentifié et bascule sur le rôle `public`. Le bloquer nécessiterait un composant de sécurité supplémentaire.

## Sécurité OpenShift

La sécurité CNAM imposera `readOnlyRootFilesystem` sur les conteneurs mis en production (Starburst inclus) ; un problème a déjà été rencontré sur MEPS.

## Autres sujets

- Comptes Oracle de la base de recette et ouvertures de flux : demande portée par Jean-Luc Cervantes ; nommage des comptes par trigramme imposé sur la recette.
- Pascal fournira le script Python BIAC-as-code (appel de l'API Starburst), à intégrer dans la CI/CD : reconstruction complète de la plateforme (catalogues, politiques) sans intervention manuelle.

## Points d'attention (analyse post-séance)

- *Déduction* — Ce modèle de périmètre suppose un rôle actif unique. Or, une session CLI/JDBC/API sans `SET ROLE` active tous les rôles (testé sur le lab le 23/10) : avec le comportement proposé, ces utilisateurs n'auraient aucun périmètre tant qu'ils ne choisissent pas un rôle. La web UI n'active qu'un rôle à la fois. À expliquer aux utilisateurs et à vérifier avec les outils clients (DBeaver, Power BI…).
- *Déduction* — Le téléchargement du plugin par l'initContainer a été fait sans vérification du certificat (`curl -k`) et sans contrôle du SHA-256 : à corriger avant la production (CA interne, `sha256sum -c`), ou à rendre caduc par l'image dérivée.
- *À vérifier* — Compatibilité de `readOnlyRootFilesystem` avec l'installation du plugin et les répertoires d'écriture de SEP (volumes emptyDir).

## Prochaines étapes

Mardi 27/10, 9 h 30 – 12 h : plateforme CNAM prête (persistance si flux ouvert), première version de l'alignement profils. Jeudi 29/10, 14 h – 17 h : tests. Objectif : clôturer les tests la semaine prochaine.
