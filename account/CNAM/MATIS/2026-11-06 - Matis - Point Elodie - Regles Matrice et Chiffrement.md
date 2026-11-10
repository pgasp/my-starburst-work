**Attendees:**
- Élodie Orsini — CNAM (Évreux), projet / fonctionnel EDSM
- Pascal Gasp — Starburst, SA

**Action Items:**
- Élodie Orsini à envoyer dès que possible ses premiers éléments de réponse par mail (tous les destinataires du fil), puis la réponse officielle revue avec Jean-Luc Cervantes le lundi 09/11
- Élodie Orsini à envoyer une nouvelle version de la matrice : `SM_MHT_F` visible du seul profil national, et une ou deux colonnes « à désensibiliser » ajoutées sur le domaine MATIS pour tester le chiffrement
- Élodie Orsini à trancher avec la maîtrise d'ouvrage la convention de nommage des colonnes N2′ / N2″ (alias vers le nom de la colonne N2, ou noms d'origine)
- Élodie Orsini à faire reconfirmer par les équipes les jointures `SM_GAS_F` ↔ `SM_GDO_F` et `SM_MAS_F` ↔ `SM_MDO_F` sur l'identifiant technique de l'assuré
- Pascal à étudier la faisabilité d'un alias de colonne dépendant du profil dans une seule vue
- Pascal à générer les vues sécurisées MATIS (sans les colonnes N2, colonnes autorisées listées explicitement) et le chiffrement réversible à clé statique (clé dans un coffre local pour le POC)
- Reste ouvert (pour Jean-Luc Cervantes) : passage des numéros de caisse du périmètre Passeport aux codes `LSMCOD` du filtre ; types et longueurs des colonnes

**Meeting Summary:**
- Colonnes N2 (« fortement sensibles à bloquer ») : leur présence est **voulue** ; elles servent de source au script Python qui produit les colonnes N2′ (national) et N2″ (régional / local), et à d'autres extractions. Elles ne seront pas dans les vues
- Colonnes N2′ / N2″ : **déjà pseudonymisées**, à restituer telles quelles selon le profil
- Demande d'Élodie Orsini : exposer N2′ ou N2″ sous le nom de la colonne N2 (ex. `MACBEN`) selon le profil ; difficulté technique dans une vue unique, à étudier, préférence à fixer avec la maîtrise d'ouvrage
- « Données à désensibiliser » (identifiants techniques) : restituées **chiffrées de façon réversible** ; décision : clé de chiffrement **statique** partagée ; stockage des clés à valider avec la sécurité (Kader)
- Colonnes non listées dans la matrice : restituées à tous selon la règle actuelle, mais Élodie Orsini trouve « sage » la liste explicite des colonnes autorisées : ne rien ouvrir sans validation
- Tables de valeurs `_V` ouvertes à tous sans filtre ; les règles MNI ne concernent que `SM_MNI_F`
- `SM_MHT_F` : sans filtre géographique, **profil national uniquement** (correction de la matrice)
- Passeport : la maîtrise d'ouvrage a **supprimé les profils réseau** ; un profil local porte une ou plusieurs caisses dans le champ périmètre

---------

# Point Matis avec Élodie Orsini — règles de la matrice, chiffrement et profils

Vendredi 6 nov. 2026, 15 h — environ 25 min, Zoom enregistré. Élodie Orsini répond sur le fonctionnel avant la réponse commune avec Jean-Luc Cervantes prévue lundi 09/11, en partageant ses annotations sur le mail du 05/11.

## Colonnes N2 bloquées

Les colonnes N2 (par exemple `MACBEN`, matricule chiffré niveau 2) sont volontairement présentes dans les tables. Un script Python s'appuie sur elles pour générer deux autres colonnes : l'une pour les profils nationaux, l'autre pour les profils régionaux (désormais « locaux »). Elles servent aussi à d'autres extractions envoyées ailleurs. Elles doivent rester « dans l'ombre », invisibles des utilisateurs.

Pascal : ces colonnes n'apparaîtront pas dans les vues sécurisées ; seule une modification de la vue pourrait les y faire figurer. Élodie Orsini s'inquiète d'un besoin futur (ciblage, lutte contre la fraude : revenir au N2 pour déchiffrer). Pascal : ce cas se traitera par une zone sécurisée dédiée, avec une vue permettant la jointure ; la vue standard ne fait que limiter les colonnes. Élodie Orsini est d'accord.

## Colonnes N2′ et N2″

Le découpage national (`*NAT*`) / régional-local (`*REG*`) est confirmé. Ces colonnes sont déjà pseudonymisées : rien à transformer, à restituer telles quelles.

Demande d'Élodie Orsini (« le top du top ») : que le profil national voie `MACNAT` sous le nom `MACBEN`, et le profil local `MACREG` sous ce même nom. Pascal : avec une vue unique et des droits par colonne, deux colonnes ne peuvent pas porter le même nom ; il faudrait deux vues, ou fixer une convention (par exemple N2′ renommée en N2 et N2″ sous son nom d'origine). Il fera une recherche ; Élodie Orsini verra la préférence de la maîtrise d'ouvrage.

Pascal rappelle que `SELECT *` sera refusé sur les vues dès qu'un profil n'a pas toutes les colonnes ; Élodie Orsini note qu'il restera possible sur les tables de valeurs, ouvertes à tous.

_(Piste, déduction de Pascal / SA à vérifier : une fonction renvoyant le profil Passeport actif, dans le plugin, permettrait une colonne unique `MACBEN` calculée selon le profil — `CASE` dans la vue —, sans dupliquer les vues.)_

## Données à désensibiliser : chiffrement réversible

Les colonnes « à désensibiliser, identifiants techniques » (en orange dans la matrice) doivent être restituées transformées, peu importe la méthode, mais **réversibles**. La plupart relèvent du palier 3 d'ERASME, pas encore livré ; le POC étant limité à MATIS, Élodie Orsini ajoutera une ou deux colonnes MATIS de ce type pour les tests.

Pascal a présenté l'approche CoeurDATA (sel lié au groupe : seuls les membres d'un même groupe partagent la même clé) et les variantes : clé statique, par individu, par groupe, ou fournie par la CNAM. Élodie Orsini : le processus de retour au nominatif n'est pas encore défini ; des statisticiens (lutte contre la fraude) pourraient, sur une sélection, devoir revenir au clair, par exemple en transmettant une liste de NIR chiffrés à un autre agent habilité à déchiffrer. Conclusion : **chiffrement réversible à clé statique**.

Stockage des clés (question d'Élodie Orsini) : soit une table versionnée dans Starburst, soit un coffre (vault) ; Pascal recommande le coffre. Pour le POC, coffre local à la machine ; à terme, un coffre officiel dédié. Le design final reste à valider avec Kader (sécurité).

## Colonnes non listées

Règle actuelle confirmée (comme l'a dit Stéphane Henry) : restituées à tous les profils. Élodie Orsini trouve néanmoins la proposition de liste explicite « assez sage » : par principe, ne pas ouvrir une nouvelle colonne sans validation.

## Tables MNI, tables de valeurs et `SM_EDD_V`

Les règles de la matrice MNI s'appliquent uniquement à `SM_MNI_F`. Les tables `_V` sont des tables de valeurs, ouvertes à tous, sans périmètre géographique. Élodie Orsini a vérifié que `SM_MNI_V` ne contient ni matricule ni date (seulement code et libellé) ; elle juge que ce serait « pas bon du tout » sinon. `SM_EDD_V` (libellés des codes) est ouverte à tous.

## Tables `SM_MHT_F`, `SM_GAS_F`, `SM_MAS_F`

- `SM_MHT_F` : absence de `LSMCOD` normale, pas de restriction géographique ; matrice corrigée ce jour : visible du **seul profil national**.
- `SM_GAS_F` et `SM_MAS_F` : tables « assurés », sans notion de caisse ; filtre par jointure sur l'identifiant technique de l'assuré, avec `SM_GDO_F` (GAS) et `SM_MDO_F` (MAS). Élodie Orsini veut faire reconfirmer que c'est bien la règle appliquée aujourd'hui par les équipes.
- Les questions techniques restantes du mail sont pour Jean-Luc Cervantes.

## Passeport : suppression des profils réseau

Cette semaine, la maîtrise d'ouvrage a décidé de **supprimer les profils réseau** : un profil réseau n'est qu'un profil local portant plusieurs caisses, et le champ périmètre de Passeport accueillera une à plusieurs caisses. Restent les profils local et national.

Pascal a rappelé le fonctionnement du plugin : un utilisateur ayant plusieurs profils doit en choisir un ; il n'y a jamais de fusion des caisses de plusieurs profils, et toute tentative d'étendre le périmètre échoue. Élodie Orsini est d'accord.

_(Déduction : le périmètre Passeport est donc exprimé en numéros de caisse, alors que le filtre porte sur `LSMCOD` (codes ELSM). La correspondance caisse → ELSM n'a pas été abordée et reste ouverte.)_

## Suite

- Élodie Orsini envoie ses premiers éléments en brouillon à tout le fil, puis la réponse officielle après revue avec Jean-Luc Cervantes lundi 09/11.
