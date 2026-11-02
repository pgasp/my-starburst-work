**Source :** mail d'Alexandre Douillet « TR: Evolution Stockage DIDD pour Cœur Data » (13/10/2026, transféré à Pascal et Thierry) + pièce jointe « DDSI-CA-Architecture Data .pptx » (support du comité d'architecture, copie dans le Drive de Pascal).

_Confidentiel : Alexandre précise « PI cela reste entre nous » — ne pas rediffuser. Analyse déposée par l'agent sr-solution-architect à la demande de Pascal. Les 2 images intégrées au mail (CR du CA, schéma de transition) n'ont pas pu être lues._

**Destinataires du mail d'origine :** Cédric Closier, Christophe Bechemil, Laurence Auvray ; cc Stéphane Monlibert, Arnauld Daniel, Stephane Henry, Mickaël Lechapelier, Clément Grisel, DPVS DFID DAP-AS.

## Ce que dit le mail
- **Cadre** : suite du comité d'architecture Cœur Data du 07/07/2026 — besoin d'une vision d'ensemble des évolutions d'infrastructure et de stockage.
- **Transition** : initier le Cœur Data, qui hébergera les Data Product Source (copie « ISO » des bases applicatives SIO, ou ce que le métier choisit de publier) et deviendra le **collecteur unique** d'alimentation d'ERASME via les DPS.
- **Plateforme Data** (Big Data + DataViz) : couche de service d'accès au Cœur Data, à ERASME et à SIDAM (SNIIRAM chiffré).
- **Accès fédéré par Starburst** :
  1. un SEP **SIDAM** (déjà initié via DEMEX) ;
  2. un SEP sur la **plateforme Big Data** ;
  3. un SEP **côté ERASME ou au Cœur Data** ;
  4. une **licence Stargate** pour fédérer depuis le SEP de la plateforme Big Data.
- **Volumétrie** : inconnue ; à estimer d'après les cas d'usage de la roadmap fin 2026 / 2027, tous projets confondus, + 20 %.
- **Stockage** : Exadata et S3 au Cœur Data (technologies validées CNAM), choix selon l'usage.
- **Budget** : un point d'alignement budgets/projets 2027 est à prévoir.
- **Thierry** (réponse interne) : se caler avec Pascal avant de revoir CNAM.

## Ce que contient le deck (points utiles pour Starburst)
- Data Products en 3 niveaux : Source (dépôt iso SIO, historisation), Fondation (source de vérité certifiée par la MOA), Consommateur (« produit valorisé »).
- Architecture transitoire et cible doivent **cohabiter** pendant toute la transition (P04/P05) : alimentation via ERASME/SNIIRAM puis directement depuis les systèmes opérationnels (CDC, sans règle métier dans le CDC).
- Starburst positionné comme **catalogue technique, virtualisation et « exécution & sécurisation (masking, accès) »** ; DataGalaxy comme catalogue descriptif ; DBT + Airflow (Astronomer) pour les transformations.
- Profils d'accès **hérités de la nature de la donnée dans DataGalaxy** (ex. profil FRAUDE ; profil CPAM27-FACTURE ne voyant que les données taguées CPAM27).
- Chiffrement des DP avec une **clé unique** ; le RAN (retour au nominatif) deviendrait inutile avec un chiffrement des identifiants au lieu d'une pseudonymisation par hachage.
- Grille **vue virtuelle vs matérialisation** à valider au POC (logique simple, fraîcheur temps réel → vue ; jointures multi-systèmes, dashboards lourds, ML, protection des sources → matérialisation).
- Périmètre POC F1 à F10 ; démonstrateur sur plateforme Big Data Évreux (validation) + **RFONC ERASME (Dijon)** + RFONC SNIIRAM.
- Cas d'usage : contrôle des transporteurs (CPAM 67) et prévention (« Visualiser l'état de prévention de ma patientèle »).

## Recoupement avec le contexte CNAM
| Sujet | Contexte connu | Apport du mail / deck |
|---|---|---|
| Besoin budgétaire | 12/10 : aucune expression de besoin, risque de report à 2028 | **Besoin écrit** : 3 SEP + Stargate, point budget 2027 demandé, adressé aux décideurs |
| Architecture transitoire | Évoquée le 12/10 | Formalisée, avec cohabitation transitoire / cible |
| SEP DEMEX | « Déjà commandé, même instance que SNIIRAM » (12/10) | Confirmé : c'est le SEP SIDAM |
| Matis | Cluster dédié, commande attendue fin 2026 | Absent du mail — périmètre à part, à ajouter au compte |
| PIÈGE | Évoqué le 07/10 et le 12/10, non qualifié | Absent du mail ; pourrait être absorbé par le « SEP côté ERASME » (piste d'Alexandre) — à vérifier |
| Stockage | 12/10 : rien de décidé ; S3 à Évreux sans PRA à Strasbourg, migration Dell ECS → Hitachi HCP | Exadata + S3 positionnés ; Strasbourg, PRA et HCP non traités |
| Rôle de Starburst | Démo BIAC (profils libre / limité, masques, filtres par caisse) | Confirmé comme couche de sécurisation ; profils pilotés par les tags DataGalaxy = modèle BIAC piloté par les métadonnées |
| Chiffrement | Travaux AES-256 `assmac_act` ; `decrypt_assmac` abandonné le 05/10 | Exigence de clé unique pour les DP |
| Vue vs matérialisation | Démo MV sur le lab | Grille à valider au POC = terrain MV / cache Starburst |
| Blocage Dijon | User Oracle sous-dimensionné, POC à l'arrêt | **Aggravé** : le démonstrateur repose sur RFONC ERASME Dijon → POC-F2, F4, F5 gelés |

## Points d'attention
1. **Stargate et sécurité** : avec 3 ou 4 clusters reliés, vérifier la propagation de l'identité utilisateur et des règles BIAC entre clusters (notamment pour le SNIIRAM chiffré) — non vérifié à ce stade.
2. **Volumétrie « CU + 20 % »** : trop flou pour dimensionner ; proposer la méthode du dimensionnement Matis.
3. **Gouvernance multi-cluster** : politiques BIAC cohérentes sur plusieurs SEP, alimentées par DataGalaxy et le périmètre Passeport — chantier d'architecture à part entière.

## Prochaines étapes proposées
- [ ] Pascal + Thierry : se caler avant de revoir CNAM (position commune : 3 SEP + Stargate + Matis + PIÈGE éventuel) ; argument pour le point VP Europe
- [ ] Réponse à Alexandre : remercier, proposer un atelier de dimensionnement par cas d'usage, demander où en sont Strasbourg et PIÈGE, rappeler l'urgence du déblocage de Dijon
- [ ] Sourcer le comportement de Stargate (identité, BIAC) avant de s'engager sur la topologie
