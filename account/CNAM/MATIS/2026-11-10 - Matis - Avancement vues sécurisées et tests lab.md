**Participants / Sources :**
- Pascal Gasp — Starburst, SA (travaux lab du 10/11)
- Mail Élodie Orsini + Jean-Luc Cervantes du 09/11, « réponse commune » (ajouts en violet par rapport au 06/11), extraction de colonnes en pièce jointe
- Mail Élodie Orsini du 06/11 avec la matrice d'habilitations V0.3
- Extraction de colonnes du 09/11 (Jean-Luc Cervantes) : `spec/edsm_table_20261109.csv`
- Note précédente : [[2026-11-06 - Matis - Point Elodie - Regles Matrice et Chiffrement]]

**Action Items :**
- Pascal à envoyer à Jean-Luc Cervantes le mail des questions ouvertes (brouillon prêt, non envoyé)
- Pascal à livrer le script des vues sécurisées, la politique d'accès et la liste des écarts relevés dans la matrice, après les réponses
- Pascal à implémenter le chiffrement réversible à clé statique des 3 colonnes orange (`MAJDTE_GAS`, `SINNUM_GIJ`, `CIMCOD_MAA`), aujourd'hui exclues de toutes les vues ; design clé / coffre à valider avec Kader (sécurité)
- Pascal : droits de diagnostic du plugin à retirer des profils avant la recette
- Jean-Luc Cervantes / Élodie Orsini : répondre aux questions ouvertes (séparateur et format du périmètre, noms des profils, `VSM_SUP_T` / `VMN_BIL_T`, `MN_SUP_T`, `SM_MNI_F`, jointures GAS / MAS)
- Élodie Orsini : convention d'alias N2′ / N2″ sous le nom N2, en attente de la maîtrise d'ouvrage
- Tous : liste explicite des colonnes autorisées (allow-list) à rediscuter ensemble

**Summary :**
- Profils Passeport : `EDSM_LOC_MATIS` et `EDSM_NAT_MATIS` (sans `SY_`) ; confirmation demandée, la matrice V0.3 portant encore `SY_EDSM_*`
- Périmètre : « les codes ELSM sont iso aux codes caisses » ; le périmètre Passeport (ex. 271, 141) est comparé directement à `LSMCOD`, plus de table de correspondance
- `SM_SUP_T` correspond bien à `VSM_SUP_T` ; une phrase sur `VSM_SUP_T` / `VMN_BIL_T` reste à clarifier
- Livrable régénéré à partir de la V0.3 et de l'extraction du 09/11 : 58 vues sécurisées, 326 colonnes accordées au profil local, 347 au profil national
- Lab Starburst : 58 vues créées, politique d'accès appliquée, 43 tests d'habilitation sur 43 réussis (couverture partielle du filtre `LSMCOD`)
- Brouillon de mail préparé pour Jean-Luc Cervantes avec les questions ouvertes, non envoyé

---------

# Avancement Matis — vues sécurisées et tests en lab

Mardi 10 nov. 2026. Journal de travail, pas de réunion : intégration de la réponse commune CNAM du 09/11, de la matrice V0.3 et de l'extraction de colonnes, puis génération et test des vues sécurisées sur le lab Starburst.

## Réponse commune CNAM du 09/11

Mail d'Élodie Orsini et Jean-Luc Cervantes, réponses ajoutées en violet aux annotations du 06/11.

### Noms des profils Passeport

Réponse : `EDSM_LOC_MATIS` et `EDSM_NAT_MATIS`, et non `SY_EDSM_LOC_MATIS` / `SY_EDSM_NAT_MATIS` comme proposé dans la question.

_(Déduction : `SY_EDSM` est le code application Passeport noté en session 3 du 23/10 ([[2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils]]) ; les en-têtes de la matrice V0.3 portent encore `SY_EDSM_*`. Le rôle Starburst devant porter exactement le nom renvoyé par Passeport, confirmation demandée.)_

### Périmètre Passeport

- « Les codes ELSM sont iso aux codes caisses » : le champ périmètre contiendra des numéros comme 271 ou 141, comparés directement à `LSMCOD`. La table de correspondance caisse → ELSM évoquée le 06/11 n'est plus nécessaire.
- Le périmètre sera renseigné dans le champ « périmètre » de Passeport pour les profils Matis.
- Plusieurs caisses : réponse « oui » à une liste séparée par des virgules. L'onglet PASSEPORT de la matrice V0.3 indique en revanche un séparateur « ; » pour le multi-caisses. Le plugin attend la virgule.

### Tables `SM_SUP_T`, `VSM_SUP_T`, `VMN_BIL_T`

`SM_SUP_T` correspond bien à `VSM_SUP_T`. Sur la correspondance `VSM_xxx_y` → `SM_xxx_y`, la réponse est : « VSM_SUP_T et VMN_BIL_T ne sont pas dans l'entrepôt mais que l'on restitue ». Le sens de la phrase reste ambigu.

### `SM_MNI_F`

Le mail ajoute : « vu ensemble pas de champ MACBEN_MNI, NAIDAT_MNI dans la SM_MNI_F ». L'extraction du 09/11 place pourtant `MACBEN_MNI` et `NAIDAT_MNI` dans `SM_MNI_F`. Contradiction non bloquante : ces colonnes N2 sont de toute façon exclues des vues.

_(Déduction à confirmer : la question portait sur `SM_MNI_V`, la phrase visait peut-être cette table.)_

### Réponses du 06/11 confirmées

- Colonnes N2 : stockées en base (calcul des N2′ / N2″, liste d'appel des NIR envoyés vers ERASME), jamais restituées.
- N2′ (`*NAT*`) et N2″ (`*REG*`) : déjà chiffrées, restituées respectivement aux profils nationaux et locaux. Demande d'alias sous le nom de la colonne N2 (ex. `MACNAT_GAS` restitué sous le nom `MACBEN_GAS`), en attente de la maîtrise d'ouvrage.
- Liste explicite des colonnes autorisées : « plus sage (à rediscuter tous ensemble) » ; règle actuelle, les colonnes non listées sont restituées à tous.
- Jointures : `SM_GAS_F` ↔ `SM_GDO_F` et `SM_MAS_F` ↔ `SM_MDO_F` sur l'identifiant technique de l'assuré (`ASSIDT`). Le mail écrit « ASSIDT_MDO/ASSIDT_MDO » pour MAS _(déduction : `ASSIDT_MAS` / `ASSIDT_MDO`, colonnes présentes dans l'extraction)_.
- Tables `_V` : tables de valeurs, ouvertes à tous sans restriction géographique ; rien de secret dans `SM_EDD_V`.
- `SM_MHT_F` : traitée comme une table de valeurs, sans restriction géographique, visible du seul profil national.
- `SELECT *` refusé sur toutes les vues, sauf les tables de valeurs.

## Matrice V0.3 (mail d'Élodie Orsini du 06/11)

- Profil réseau supprimé, décision de la maîtrise d'ouvrage.
- 3 données à chiffrer ajoutées en restitution pour le POC.
- `SM_MHT_F` : accès réservé au profil national.

## Extraction de colonnes du 09/11

- 59 tables, 373 colonnes, avec type, longueur et nullabilité : 234 `VARCHAR2`, 72 `NUMBER`, 67 `DATE`.
- Nouvelle table `SM_SUP_T`.
- `LSMCOD` en `VARCHAR2(3)` ; `ASSIDT` en `NUMBER(22)`.
- N2′ / N2″ en `VARCHAR2(130)`, alors que la matrice indique 35 (informatif).

## Livrable régénéré (10/11)

Script des vues et politique d'accès régénérés à partir de la V0.3 et de l'extraction du 09/11 :

- 58 vues sécurisées : 22 filtrées sur `LSMCOD`, 2 filtrées par jointure (`SM_GAS_F`, `SM_MAS_F`), 31 tables de valeurs, 3 réservées au national (`MN_BIL_T`, `SM_SUP_T`, `SM_MHT_F`).
- Colonnes accordées : 326 au profil local, 347 au profil national.
- `MN_SUP_T` : pas de vue, la table n'est pas citée par la matrice (question ouverte).
- Les 3 colonnes orange (`MAJDTE_GAS`, `SINNUM_GIJ`, `CIMCOD_MAA`) sont exclues de toutes les vues en attendant le chiffrement réversible à clé statique.

## Lab Starburst et tests d'habilitation

Montage sur le lab Starburst : catalogue Iceberg `matis` avec des données fictives typées selon l'extraction (schéma source) et les vues sécurisées (schéma `matis`), construites par un profil data engineer dédié. Politique d'accès appliquée, 58 vues créées.

Tests d'habilitation : 43 sur 43 réussis, avec des comptes de test local 271, local 764, national, double profil et sans profil.

- Isolement des lignes par caisse ; les assurés de `SM_GAS_F` / `SM_MAS_F` sans correspondance dans `SM_GDO_F` / `SM_MDO_F` sont invisibles du profil local.
- Colonnes N2 et colonnes orange absentes des vues ; colonnes NAT visibles du national, REG du local.
- `SELECT *` refusé, sauf sur les tables `_V`.
- Tables réservées au national inaccessibles au local.
- Double profil : erreur tant que le profil n'est pas choisi (`SET ROLE`) ; sans profil : aucun accès.
- Aucun profil ne lit les tables sources.
- Périmètre « 271,764,765,141,611,501 » bien découpé en 6 caisses avec la virgule comme séparateur.

Couverture partielle : le filtre `LSMCOD` a été vérifié sur 3 des 22 vues filtrées.

## Questions ouvertes

Brouillon de mail préparé pour Jean-Luc Cervantes, non envoyé :

- Séparateur du périmètre : « ; » dans l'onglet PASSEPORT de la matrice, « , » dans la réponse du 09/11 ; le plugin attend la virgule.
- Format exact des codes caisse dans le périmètre (3 caractères, zéros initiaux).
- Nom des profils sans `SY_` à confirmer.
- Sens de la phrase sur `VSM_SUP_T` / `VMN_BIL_T`.
- Exposition de `MN_SUP_T`.
- Contradiction sur `MACBEN_MNI` / `NAIDAT_MNI` dans `SM_MNI_F`.
- Reconfirmation des jointures GAS / MAS.
- Longueur de N2′ / N2″ (informatif).

Autres sujets ouverts : liste explicite des colonnes autorisées à rediscuter tous ensemble ; design clé / coffre du chiffrement réversible avec Kader (sécurité) ; convention d'alias N2′ / N2″ (maîtrise d'ouvrage).

## Suite

- Envoi du mail à Jean-Luc Cervantes par Pascal.
- Après les réponses : livraison du script des vues, de la politique d'accès et de la liste des écarts.
- Implémentation du chiffrement réversible des colonnes orange.
- Droits de diagnostic du plugin à retirer des profils avant la recette.
