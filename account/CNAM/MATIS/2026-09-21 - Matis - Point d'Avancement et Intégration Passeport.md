**Attendees:**
- El Mountasser Fatima — CNAM / Paris
- Favre Cécile — CNAM / Grenoble
- Jean Cervantes — CNAM, Architecte Base De Données
- Orsini Elodie — CNAM / Evreux (absente)
- Pascal Gasp — Starburst
- Stephane Henry — CNAM, Responsable Applications
- Stéphane Monlibert — CNAM, Architecte Technique
- Thierry Salmon-Legagneur — Starburst, Account Executive Sud (France — Europe)
- Virgili Geoffroy — CNAM / Paris

**Action Items:**
- Thierry à préparer et adresser au projet le devis général (matériel : 2 bundles bi-processeurs hyperthreadés ~112 threads + licences OCP + licences Starburst)
- Pascal à organiser une démo complète avec Elodie Orsini (absente aujourd'hui) pour valider la compréhension du design d'intégration Passeport
- Pascal à corriger la régression du composant de filtre transverse (liste de tables à filtrer vide dans la version déployée — repérée en direct sur le compte de test Kader)
- Pascal (avec l'équipe Passeport) à clarifier le format JSON exact retourné par l'API Passeport (une ligne par groupe/caisse vs plusieurs caisses sur une même ligne) — demande d'exemples envoyée à Stephane Henry le 2026-09-21, en attente de retour
- Équipe CNAM (Fatima, Cécile, Geoffroy, Jean Cervantes) à trancher avec Elodie Orsini la règle métier de gestion multi-caisses (agrégation de périmètre vs bascule explicite de profil)
- Jean Cervantes à évaluer le pilotage des policies BIAC via l'API Starburst plutôt que via l'UI, notamment pour les catalogues Data Products CoeurData
- Thierry à envoyer 2-3 créneaux pour le prochain point (confirmer la récurrence du lundi, "palier 3", à revalider avec Stéphanie)

**Meeting Summary:**
- Infra/sizing : l'infra actuelle ne dispose pas des ~400 vCPU nécessaires — achat prévu de matériel additionnel (2 bundles bi-processeurs hyperthreadés, ~112 threads) + licences OCP en complément des licences Starburst ; devis général en préparation par Thierry pour transmission au projet
- Démo Pascal : présentation et test en direct du Group Provider Passeport (authentification → récupération UPN → appel API Passeport avec cache → détermination groupes/périmètre caisse → mapping vers rôles BIAC Starburst) et du filtre de sécurité transverse (application automatique du masquage/row filtering sur les tables/colonnes déclarées sécurisées, à partir du périmètre caisse)
- Format JSON Passeport encore à clarifier avec l'équipe Passeport (une ligne par groupe/caisse ou plusieurs caisses par ligne — non précisé dans les specs actuelles)
- Bug identifié en direct : filtre transverse non appliqué pour le compte de test Kader (profil limité) — cause : liste de tables à filtrer vide dans la version déployée du composant (régression de config, pas un problème de hiérarchie de règles)
- Stockage : périmètre/groupes Passeport récupérés à la connexion, mis en cache dans une table Postgres dédiée ("Passeport") côté base Insights Starburst, utilisée pendant la session
- Débat design (Stephane Henry / Jean Cervantes / Geoffroy Virgili) : composant transverse générique (actuel) vs row filtering natif BIAC déclaré table par table — le générique est avantageux si le nombre de colonnes filtrées est homogène, mais devient difficile à maintenir dès que ce nombre varie beaucoup selon les tables ; le natif est jugé plus adapté aux Data Products créés par CoeurData (chaîne maîtrisée de bout en bout), moins évident sur les catalogues Oracle historiques
- Jean Cervantes évoque la possibilité de piloter les policies BIAC via l'API Starburst plutôt que via l'UI ("as code"), en écho à une problématique similaire rencontrée lors des fusions de régions/caisses il y a ~20 ans (ex. Haute/Basse Normandie), où une table de fusion devait être recalculée à la volée côté Oracle — avec Passeport, le numéro de caisse est pré-résolu, ce qui évite ce calcul à la volée
- Sujet multi-caisses non tranché : distinction profil national (accès complet, sans filtre) vs profil régional/local (périmètre = liste de caisses du profil) ; principe de traçabilité confirmé par Stephane Henry — un même identifiant ne doit pas voir des données différentes sans bascule explicite de profil (contrainte SNDS/SNIRAM). Cas des accès multi-caisses simultanés (ex. mi-temps entre deux CPAM, "pool" de caisses) : hypothèse de Stephane Henry = périmètre par accumulation de toutes les caisses des groupes Passeport ; Fatima El Mountasser signale un risque d'être trop restrictif selon les cas → à valider avec Elodie Orsini (absente) sur la règle métier réelle
- Prochaine étape : démo complète à organiser avec Elodie Orsini avant de trancher davantage sur le design

*(No Chorus recording — transcript fourni directement par Pascal, pas de lien Chorus mentionné)*

---------

# Matis - Point d'avancement et intégration Passeport

Monday, 21 Sep 2026

## Infrastructure / Sizing

Jean Cervantes indique que l'infra actuelle ne permet pas d'atteindre les ~400 vCPU nécessaires : achat de matériel supplémentaire à prévoir, à savoir 2 bundles bi-processeurs hyperthreadés (~112 threads). Les licences OCP viendront s'ajouter aux licences Starburst. Un devis général est en cours de préparation par Thierry pour transmission au projet.

## Démo — Group Provider Passeport

Pascal présente le schéma conceptuel de l'intégration :
- L'authentification (SSO, LDAP ou Kerberos) n'est pas représentée dans le schéma car elle peut arriver par plusieurs canaux — le pivot retenu est le username (UPN).
- Une fois l'UPN obtenu, le Group Provider Passeport (développé par Pascal, basé sur les specs + exemples JSON transmis par CNAM) interroge l'API Passeport pour récupérer les groupes et le périmètre (numéros de caisse) de l'utilisateur.
- Un mécanisme de cache évite d'appeler l'API Passeport à chaque requête.
- Un composant transverse de filtre de sécurité applique ensuite automatiquement les règles de masquage/row filtering sur toutes les tables/colonnes déclarées comme sécurisées, à partir du périmètre récupéré.

Point ouvert sur le format JSON retourné par Passeport : Pascal a constaté que le périmètre est un champ texte (ex. "011,717"), sans certitude que ce format (une ligne par groupe/caisse vs plusieurs caisses par ligne) soit garanti dans les specs — à clarifier avec l'équipe Passeport.

Démonstration en direct sur un simulateur Passeport (l'API réelle n'étant pas encore accessible) :
- Compte Pascal : rattaché à plusieurs groupes/caisses.
- Compte Kader : rattaché uniquement au groupe CNAM (profil limité) — utilisé pour illustrer un profil restreint.
- Les groupes Passeport sont mappés à des rôles Starburst via BIAC (assignation utilisateur → rôle CNAM/CoeurData).

## Filtre de sécurité transverse — bug identifié en direct

En testant une policy BIAC (column mask) sur la table `vact` (catalogue Iceberg / CoeurData), le filtre s'appliquait correctement pour le rôle testé initialement, mais pas pour le compte Kader (profil limité) lors du second test. Diagnostic en direct par Stephane Henry et Pascal : la version du composant déployée avait une liste de tables à filtrer vide — pas de problème de hiérarchie de règles, une régression de configuration liée à une évolution demandée récemment.

Stockage : à la connexion, le composant enregistre le périmètre/les groupes récupérés dans une table Postgres dédiée ("Passeport") côté base Insights Starburst — utilisée ensuite par les fonctions custom du filtre transverse pendant la session.

## Débat design : filtre transverse générique vs row filtering natif BIAC

Discussion entre Stephane Henry, Jean Cervantes et Geoffroy Virgili sur l'approche à privilégier :
- **Composant transverse générique** (approche actuelle de Pascal) : une seule déclaration de règle par colonne de filtre, appliquée automatiquement partout où c'est nécessaire — avantageux quand le nombre de colonnes de filtre est homogène entre les tables.
- **Row filtering natif BIAC** (policy déclarée table par table) : plus fin mais demande une déclaration par table/colonne — Jean Cervantes note que le gain est réel quand les catalogues sont créés par l'équipe CoeurData (contrôle de bout en bout), moins évident sur les catalogues Oracle historiques où le nombre de colonnes de filtre varie beaucoup.

Jean Cervantes évoque la possibilité de piloter les policies BIAC via l'API REST Starburst plutôt que par l'UI (moins lourd à grande échelle), en écho à une problématique similaire rencontrée il y a une vingtaine d'années lors des fusions de régions/caisses (ex. Haute/Basse Normandie), où une table de fusion de caisses devait être recalculée à la volée côté Oracle pour chaque requête — approche coûteuse en ressources. Avec Passeport, le numéro de caisse est pré-résolu en amont, ce qui évite ce recalcul à la volée.

## Gestion multi-caisses — point ouvert

Sujet non tranché, discuté longuement sans conclusion définitive :
- **Profil national** : accès complet, pas de filtre de périmètre.
- **Profil régional/local** : périmètre = liste de caisses définie pour ce profil.
- Principe de traçabilité rappelé par Stephane Henry (contrainte SNDS/SNIRAM) : un même identifiant ne doit pas voir des données différentes à des moments différents sans bascule explicite de profil — la bascule entre profils (national/régional, ou entre plusieurs caisses) doit être un choix explicite et traçable de l'utilisateur, pas une agrégation automatique côté plateforme.
- Cas non résolu : utilisateurs avec accès simultané à plusieurs caisses sous un même profil (ex. mi-temps entre deux CPAM, ou "pool" de caisses évoqué par Thierry sur un autre projet). Hypothèse proposée par Stephane Henry : le périmètre serait l'accumulation de toutes les caisses des groupes retournés par Passeport pour l'identité. Fatima El Mountasser signale que cette accumulation pourrait être trop restrictive dans certains cas de figure.
- Ce point nécessite l'avis d'Elodie Orsini (experte fonctionnelle, absente) avant de trancher la règle métier définitive.

## Prochaines étapes

- Pascal organise une démo complète avec Elodie Orsini pour valider la compréhension du design avant d'avancer davantage.
- Créneau récurrent du lundi (15h-16h ou 16h-17h) à reconfirmer avec Stéphanie pour le "palier 3" du projet — Thierry doit envoyer 2-3 propositions de créneaux pour le prochain point.
