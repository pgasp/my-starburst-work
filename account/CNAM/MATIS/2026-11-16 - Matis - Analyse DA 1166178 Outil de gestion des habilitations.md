**Objet :** Matis — analyse du dossier d'architecture CNAM 1166178 « [MATIS EDSM] Outil de gestion des habilitations » (v0.3) — 16 novembre 2026

_Source : DA reçu par Pascal le 16/11/2026, copie Drive [1166178 - [MATIS EDSM] Outil de gestion des habilitations-DA.docx](https://drive.google.com/file/d/1RubIlBzC0DIy_y3PswDjk7UwDEEwnWTi/view) (Drive : secondbrain/account/CNAM/MATIS). Document marqué **confidentiel** par la CNAM : cette note le synthétise sans le recopier ; adresses e-mail et liens de cartographie intranet volontairement omis. Les sections 1 à 9 décrivent le contenu du DA. La section 10 est l'analyse du SA Starburst (Pascal), pas le contenu du DA. Recoupements avec les notes du vault indiqués par lien._

**Interlocuteurs (liste du DA) :** voir section 3.

**Points à remonter (proposition de l'agent, à valider par Pascal) :**
- [ ] Pascal : remonter à Cécile Favre les écarts techniques de la section 10.B pour une prochaine version du DA
- [ ] Pascal : traiter avec la sécurité CNAM les points de vigilance 10.C.1 (révocation d'urgence) et 10.C.2 (source de vérité des rôles)

**Synthèse :**
- Le DA instruit l'accrochage de l'accès à l'EDSM aux outils d'habilitation de l'Assurance Maladie : workflow dans ALOHA, attribution dans Passeport classique, application des droits dans Starburst (RBAC + RLS pilotés par une matrice).
- Starburst SEP (au catalogue CNAM, CGT du 30/06/2025) y est l'outil d'accès, de requêtage, d'écriture et d'export ; il doit remplacer de façon pérenne le TSE mis en place au palier 1, jugé non viable pour les paliers 3+.
- Sept composants nouveaux (IHM, API, moteur Trino, base PostgreSQL de métadonnées, stockage S3, plugin RBAC/RLS, connecteur Iceberg) et neuf flux Starburst, hébergés sur OCP au CSH d'Évreux.
- Période hybride annoncée : les accès TSE sont conservés le temps d'éprouver Starburst ; le décommissionnement du TSE fera l'objet d'un autre DA.
- Analyse SA : socle aligné avec le POC (vues sécurisées, Passeport, double profil, traçabilité), mais sept écarts techniques à corriger dans le DA (dont l'accès S3 décrit comme un rôle IAM Galaxy et la connexion Oracle en « Web SSO ») et neuf points de vigilance.

---

## 1. Identité du document

| Champ | Valeur |
|---|---|
| Référence | DDS 1166178 — [MATIS EDSM] Outil de gestion des habilitations |
| Nature | Dossier d'architecture applicative (template 1.3.8) |
| Direction | DDSI / DIDD / DFID / DAP |
| Domaine / PRT | Médical / AIMEP29 |
| Version | 0.3 du 09/11/2026 |
| Statut | En instruction |
| Auteur | Cécile Favre (architecte solution) |
| Confidentialité | Document confidentiel |

Historique des versions :
- 0.1 (09/09/2026) : initialisation.
- 0.2 (03/11/2026) : ajout des références aux comités d'architecture des 24/04 et 03/05/2024, qui ont validé les décisions d'architecture et de sécurité de MATIS Décisionnel.
- 0.3 (09/11/2026) : édition à la suite du pré-DATM du 09/11/2026.

Documents de référence cités : ENF DATM CNAMTS (28/03/2025), supports et CR des comités d'architecture d'avril et mai 2024, sites de cartographie intranet.

À noter : le 16/11, Cécile Favre a indiqué que le « DAV1 » est validé et que Jean-Luc Cervantes peut initier le « DAV2 » ([[2026-11-16 - Matis - Démo utilisateur]]). Le lien entre ces DAV et ce DA 1166178, encore « En instruction », n'est pas établi : à confirmer.

## 2. Contexte et objectifs

- Contexte : refonte du SI du Service Médical ; MATIS remplace Hippocrate Production et couvre la gestion des AAT, le contrôle et le ciblage, le suivi de la reprise du travail, les IJ et les invalidités. La captation de MATIS et de SIAM ERASME dans le SID doit permettre le croisement de ces données, surtout au niveau régional.
- L'ouverture de l'EDSM au réseau multiplie les utilisateurs (national, réseau régional, réseau local), avec des profils d'accès ajustés au périmètre géographique et au périmètre de vues / ciblage.
- Aujourd'hui, la MOA gère seule et de façon centralisée les demandes d'habilitation. Le besoin : centraliser demandes et résiliations (réseau et CNAM), les suivre jusqu'à leur mise en œuvre, faire le lien avec les acteurs techniques, faciliter les revues d'habilitation et assurer la traçabilité utilisateur.
- Objectif du projet : accrocher l'accès à l'EDSM aux outils de gestion des habilitations de l'AM, en cohérence avec l'architecture MATIS EDSM Décisionnel déjà en place.
- Rôle de Starburst dans le DA : accrochage avec ALOHA et Passeport, accès à l'EDSM, écriture et export de données agrégées pour les personnes habilitées, stockage des agrégats pour export dans un bucket S3, traçabilité des actions utilisateur.
- Adhérences : chaîne de traçabilité ELK hors SNDS (futur lot) ; projet 165485 [MATIS-EDSM] Données SIAM ERASME.

## 3. Interlocuteurs CNAM (liste du DA)

| Nom | Rôle dans le projet |
|---|---|
| Cécile Favre | Architecte solution (auteur du DA) |
| Élodie Orsini | Experte fonctionnelle |
| Fatima El Mountasser | Responsable projet |
| Geoffroy Virgili | Chef de projet |
| Guillaume Lenoble | Expert sécurité |
| Jairus Guenecourd | Expert sécurité |
| Kader Kassed | Expert sécurité |
| Jean-Luc Cervantes | Architecte technique |
| Jérôme Ransquin | MOA |
| Philippe Blanc | MOA |
| Stéphanie Delépine | MOA |
| Kevin Daudigny | Responsable d'application |
| Stéphane Henry | MOE |

## 4. Historique des DDS MATIS Décisionnel

| DDS | Objet | Validation |
|---|---|---|
| 898502 | Palier 1 : Entrepôt de Données du Service Médical national (GMIC et MATIS à terme dans une base France entière). Palier 2+ : consommation MATIS et enrichissement par SIAM ERASME | CSDA du 03/10/2024 |
| 01017799 | Complétion de la traçabilité : stockage ADMT_STOCK, suivi des traces et actions utilisateur ADTR_A (flux 54760, 54761, 54762), filebeats SPCH_BE et MDCH_BE (flux 52500, 52586), mise à jour de l'exigence de traçabilité ; volumétrie amendée | CSDA du 06/02/2025 |
| 1106931 | Export des données : continuité de service entre le décommissionnement de la solution d'attente MATIS de décembre 2025 (DDS 1002008) et l'entrepôt décisionnel | CSDA du 07/11/2025 |
| 1166178 | Outil de gestion des habilitations (ce DA) | En instruction (v0.3) |
| CNAM_01185223 | DDS sécurité : mise à jour des aspects sécurité de l'ISP MATIS (référencée par l'exigence EXS-001) | — |

## 5. Exigences (codes EX*-SID-01166178-nnn, résumés)

**Fonctionnelles (MOA)**
- EXF-001 à 003 : l'outil de gestion des habilitations (GDH) traduit le processus de demande ; création, modification, suppression, renouvellement d'une demande ou d'une habilitation ; suivi du statut par workflow.
- EXF-004 : paramétrage des rôles et profils d'accès à l'EDSM via une interface.
- EXF-005 : habilitation d'utilisateurs CNAM, réseau CPAM et réseau RMP.
- EXF-006 : une habilitation se traduit par des droits ouverts ou non sur les données EDSM.
- EXF-007 : authentification conforme aux pratiques AM.
- EXF-008 : plusieurs habilitations pour un même agent.
- EXF-009 : contrôle de conformité de la demande.

**Organisation (MOA)**
- EXO-001 / 002 : l'administrateur fonctionnel attribue le rôle de gestionnaire des profils nationaux et habilite les gestionnaires locaux.
- EXO-003 : un gestionnaire local ne peut pas habiliter un autre gestionnaire local.
- EXO-004 : habilitation bloquée après 6 mois d'inactivité dans l'outil EDSM ou après sortie de l'AD.
- EXO-005 : le gestionnaire local valide administrativement les demandes de son seul périmètre géographique.

**Disponibilité, technique, exploitation**
- EXD-001 : outil accessible à tous.
- EXT-001 : accessible depuis le réseau RAMAGE.
- EXT-002 : « intraçable » avec plusieurs applications de gestion des accès à la base (libellé du DA, voir 10.C.9).
- EXE-001 : suppression automatique des habilitations en cas de départ, de changement de poste ou à la date de fin. Le DA renvoie aussi aux ENF de la DOSC (document d'entrée obligatoire).

**Interface utilisateur**
- EXI-001 : interface responsive.
- EXI-002 : paramétrable depuis l'interface par l'administrateur fonctionnel.
- EXI-003 : fonctionnalités adaptées au profil.
- EXI-004 : le gestionnaire national habilite administrativement les utilisateurs EDSM nationaux depuis l'interface.
- EXI-005 : suivi des statuts des habilitations sous forme de tableau.
- EXI-006 (MOE) : interface dédiée aux équipes techniques.

**Réglementaire et sécurité**
- EXR-001 : conformité RGPD.
- EXS-001 (MOE) : sécurité de l'ISP MATIS traitée par la DDS CNAM_01185223.
- EXS-002 : le gestionnaire national peut bloquer un compte EDSM national, par exemple en cas de fraude à la demande du SSI national.

Performance et volumétrie : « sans objet ». Exigences non couvertes : « sans objet ». Dette technique : non renseignée.

## 6. Cinématique ALOHA → Passeport classique → Starburst (Figure 2 du DA)

1. L'agent soumet une demande d'accès et le formulaire de droits d'habilitation EDSM (obligatoire) via le PSN.
2. Les directeurs valident et signent le formulaire, transmis par le PSN (le DA cite le directeur médical CPAM, la DIRCAM et la DDI ; le libellé est ambigu sur qui signe dans quel cas).
3. Le formulaire validé est envoyé au manager.
4. Le manager saisit la demande dans ALOHA, formulaire signé obligatoirement joint.
5. Double validation ALOHA : validateur technique et validateur sensible (MMSI) de l'organisme, recommandée pour ce projet.
6. Attribution des habilitations dans Passeport classique.
7. Interfaçage de l'API Starburst avec Passeport : WebSSO pour l'authentification, matrice des droits pour le RBAC et le RLS.
8. Accès des utilisateurs habilités aux données (EDSM et S3).
9. Écriture des résultats de requêtes dans des buckets S3 dédiés et/ou export d'agrégats. En cours de conception : un bucket par groupe / profil pour les données de détail et agrégées, plus un bucket dédié à l'export d'agrégats.

Précisions sur ALOHA (Accès Local aux Habilitations) : workflow d'habilitation, base nationale Filigram labellisée, rattaché à l'organisme ; toutes les caisses doivent en disposer en 2026. ALOHA porte le workflow, Passeport porte l'attribution.

## 7. Composants nouveaux

| Composant | Description dans le DA | Hébergement |
|---|---|---|
| MDSB_X — IHM Starburst MATIS Décisionnel | IHM d'accès aux données de l'EDSM pour les profils autorisés ; application sous OCP, montée en charge selon les besoins. Constituants : CS-Connector S3 et CS-PLUGIN RBAC ET RLS | National et régional, CSH Évreux |
| MDSB_M — API Starburst MATIS Décisionnel | API qui valide les habilitations et expose les services Trino (REST) à l'IHM (type SM2) | Localisation non renseignée |
| MDTR_J — Moteur Trino MATIS Décisionnel | Moteur de requêtes ; workers instanciables à la demande sur OCP | Pas de fiche détaillée dans le DA |
| MDSB_O9 — Base des métadonnées Starburst | Base PostgreSQL avec la traçabilité complète de Starburst | CNAM CSH Évreux |
| EDSM_SO — Stockage S3 DIDD Starburst MATIS EDSM | Stockage S3 du projet | CNAM CSH Évreux |
| CS-PLUGIN RBAC ET RLS-MDSB | Script qui applique RBAC et RLS dans Starburst à partir d'une matrice, pour les rôles des différents projets | (constituant de MDSB_X) |
| CS-Connector S3 | Connecteur Iceberg | (constituant de MDSB_X) |

Dans la v0.3, les fiches de MDSB_X et MDSB_M laissent vides les exigences non fonctionnelles (rétention, utilisateurs simultanés en pic, disponibilité, criticité, compléments SLA) ; celles de MDSB_O9 et EDSM_SO laissent vides la sécurité d'accès et la volumétrie ; MDTR_J n'a pas de fiche détaillée.

Composants réutilisés ou impactés : concentrateur de traces ADMT_J et stockage ADMT_STOCK (impact : ajout des traces Starburst), restitution de la traçabilité ADTR_A, entrepôt EDSM_A / base EDSM_O9 (tables avec indicateurs N2, N2′, N2″ qui évitent d'afficher la DI chiffrée), collecteur LUMN_A / LUMN_O9, batch de sur-chiffrement MDCH_A (clé privée dans Vault), séparateur SPCH_A, API Passeport S1SE_M, cadre sécurité Java S8_H (Vault), Bluefiles, SQL Developer, serveur TSE MATIS (« non référencé / non cadré »).
Le DA rappelle que la base nationale Hippocrate est anonymisée par deux secrets spécifiques, ce qui exclut toute jointure avec ERASME.
Vue applicative : Vault (gestion des secrets), chiffrement MATIS SID, gestion des clés métiers et tiers de pseudonymisation figurent sans impact déclaré. Le Vault de Toulouse est utilisé temporairement pour les clés MATIS, en attendant son déploiement à Évreux (flux 51122).

## 8. Flux

### 8.1 Flux Starburst (nouveaux)

| Flux | Protocole | Appelant → appelé | Contrôle d'accès | Niveau | Fréquence / volume | Objet |
|---|---|---|---|---|---|---|
| 73698 | SQL-JDBC | MDTR_J → EDSM_O9 (base EDSM) | Web SSO | C3 | À la demande | Requêtes selon profils nationaux / locaux ; DI doublement chiffrées |
| 73699 | HTTPS-REST | MDSB_X → MDTR_J | Web SSO | C3 | À la demande | Gestion et exécution des requêtes SQL |
| 73700 | HTTP-REST | MDSB_X → MDSB_M | Chiffrement transport | C3 | À la demande | Appel de l'API Starburst dédiée MATIS |
| 73706 | HTTPS-REST | MDSB_M → S1SE_M (API Passeport) | AuthApp | C2 | < 1 TPS | Habilitations Passeport pour accéder à l'EDSM via Starburst |
| 74099 | HTTPS-REST S3 | MDSB_X → EDSM_SO | « Cross account IAM role (alias du rôle dans Starburst Galaxy) » | C4 | À la demande ; détail et agrégats, < 20 Go estimés début palier 3 | Écriture et export S3 ; DI doublement chiffrées |
| 74255 | SQLNET | ADMT_J → MDSB_O9 | Login / mot de passe | C3 | Quotidien ; < 5 Go/jour | Requête des traces d'audit Starburst |
| 74256 | SQL | MDSB_X → MDSB_O9 | Login / mot de passe | C3 | Quotidien ; 5 à 15 Go/jour | Envoi des métadonnées vers PostgreSQL |
| 74264 | HTTPS | Agent Service Médical → MDSB_X | Web SSO Agent | C2 | À la demande | Accès à l'IHM |
| 74265 | HTTPS | Agent CNAM → MDSB_X | Web SSO Agent | C2 | À la demande | Accès à l'IHM |

Flux impacté : 52461 (ADMT_J → ADMT_STOCK, NFS v4, 5 à 15 Go/jour estimés) intègre les traces Starburst.

### 8.2 Flux TSE et Bluefiles (existants)

- TSE : authentification RDP (51121 agent CNAM, 51694 agent Service Médical), login / mot de passe, C4, l'utilisateur doit appartenir à un groupe AD spécifique de son organisme, avec ouverture firewall. Accès SQLNET du TSE à EDSM_O9 en lecture sur les données chiffrées N2′ / N2″ (51691, C4) et export d'agrégats (64901, < 5 Mo par requête, C2). Traces de connexion TSE vers ADMT_J par WinlogBeat en TLS mutuel (51896).
- Bluefiles (HTTPS, login / mot de passe, C2, < quelques Go) : partage d'agrégats d'agent à agent, sans passage par Starburst (64898 Service Médical → CNAM, 64899 CNAM → CNAM, 65089 CNAM → organismes institutionnels).
- 64877 : partage de tableaux de bord via des outils déjà en production (exemple cité : Power BI).

## 9. Coexistence TSE et décommissionnement

Starburst remplacera le TSE de façon pérenne. Dans un premier temps, une solution hybride est déployée : les accès TSE sont conservés le temps d'éprouver la nouvelle solution et de faire la bascule complète. Le décommissionnement du TSE MATIS fera l'objet d'un autre DA.

---

## 10. Écarts et points de vigilance (analyse Starburst)

_Cette section est l'analyse du SA Starburst (Pascal) au 16/11/2026, pas le contenu du DA. Elle compare le DA au design mis en œuvre dans le POC et sur le lab._

### A. Points alignés

- Vues sécurisées et RBAC / RLS pilotés par la matrice : c'est le « CS-PLUGIN RBAC ET RLS » du DA. Chez Starburst, il correspond au générateur de vues sécurisées et au déploiement BIAC as code (`biac_deploy`).
- Authentification WebSSO et habilitations Passeport.
- Multi-habilitations par agent (EXF-008) : c'est le double profil avec choix explicite du rôle, montré sur le compte T06 le 16/11 ([[2026-11-16 - Matis - Démo utilisateur]]).
- Traçabilité Starburst vers le concentrateur de traces MATIS.
- Bluefiles hors Starburst (flux d'agent à agent), cohérent avec la démo du 16/11 où l'association Starburst / Bluefiles reste à soumettre à la sécurité.

### B. Écarts à corriger dans le DA

1. **Flux 74099 (écriture / export S3)** : le contrôle d'accès « Cross account IAM role (alias du rôle dans Starburst Galaxy) » ne s'applique pas. La cible est SEP, pas Galaxy, sur un S3 on-premise au CSH d'Évreux. L'accès se fait avec les identifiants S3 du catalogue, stockés dans Vault ou dans un secret OCP, sans rôle IAM cross-account.
2. **Figure 2, « connecteur Oracle pour se connecter sur du S3 »** : c'est le connecteur Iceberg, comme le DA l'indique lui-même ailleurs (CS-Connector S3 = connecteur Iceberg).
3. **Figure 2, flèche « Travail EDSM & écriture job avec requêtes » vers l'EDSM Oracle** : dans le design Starburst, l'EDSM est en lecture seule depuis Starburst et les écritures vont sur S3. À clarifier.
4. **Flux 73698 Trino → EDSM Oracle en « Web SSO »** : techniquement inexact. Trino se connecte à Oracle avec un compte de service technique, dont le secret doit être porté par Vault ; l'identité de l'utilisateur est appliquée dans Starburst (vues sécurisées, BIAC). Le compte de service et son stockage n'apparaissent pas dans le DA. Sur la recette, les identifiants des sources sont aujourd'hui dans un secret OpenShift chargé par `envFrom` ([[2026-10-27 - Matis - Session 4 POC Passeport - Catalogue Oracle et Secrets]]).
5. **Flux 74255 concentrateur → base de métadonnées en « SQLNET »** : MDSB_O9 est une base PostgreSQL, pas Oracle.
6. **MDSB_M « API Starburst MATIS Décisionnel »** : le DA la décrit comme une API qui valide les habilitations et expose Trino à l'IHM. Chez Starburst, ce rôle est tenu par le coordinateur et son API REST native, avec le plugin CNAM (group provider Passeport et fonction de périmètre). Risque : que la CNAM prévoie le développement d'une API spécifique. Le flux 73706 (API Starburst → API Passeport, AuthApp, < 1 TPS) est cohérent avec le plugin ; mode d'appel et cache à vérifier.
7. **Contrôle par colonne et masques absents** : le DA ne parle que de RBAC et de RLS. Le modèle Starburst repose aussi sur les droits par colonne : 326 colonnes sur 355 pour le profil local, 347 sur 355 pour le national ([[2026-11-16 - Matis - Démo utilisateur]]).

### C. Points de vigilance

1. **Blocage de compte (EXS-002, fraude) et blocage après 6 mois d'inactivité ou sortie de l'AD (EXO-004)** : côté Starburst, la révocation dépend du rafraîchissement des groupes Passeport (cache d'environ 15 minutes, réglable, [[2026-11-16 - Matis - Démo utilisateur]]). Prévoir une procédure d'urgence : arrêt des requêtes en cours et retrait immédiat. Une fonction de purge du cache était prévue dans le design du group provider ([[2026-09-07 - Architecture GroupProvider Passeport]], [[2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils]]).
2. **Interface de paramétrage des rôles (EXF-004, EXI-002, EXI-006)** : si des rôles sont modifiés à la main dans l'IHM BIAC, ils dérivent de la matrice, et `biac_deploy` ne révoque pas ce qui n'est plus dans la matrice. Il faut définir la source de vérité.
3. **Buckets « un par groupe / profil, plus un dédié à l'export »** (en cours de conception) : cela impose des catalogues ou schémas et des droits par profil sur S3, avec la règle CNAM « jamais d'accès direct au bucket » rappelée par Cécile Favre le 16/11. Les données de détail écrites sur S3 doivent suivre les mêmes règles N2 / N2′ / N2″ que dans l'EDSM.
4. **Chiffrement** : Vault et MDCH figurent dans le DA, mais aucun flux Starburst ↔ Vault. Les 3 colonnes à chiffrement réversible restent exclues des vues tant que la gestion de la clé n'est pas décidée ([[2026-11-10 - Matis - Avancement vues sécurisées et tests lab]]).
5. **Période hybride TSE / SQL Developer et Starburst** : deux chemins d'accès à l'EDSM avec deux modèles de sécurité (comptes Oracle N2′ / N2″ d'un côté, vues Starburst de l'autre). Les périmètres doivent rester cohérents entre les deux.
6. **Accès prévus** : seuls les accès IHM (74264, 74265) figurent. Aucun flux JDBC ou Python, ce qui est cohérent avec le « SQL uniquement » actuel ; à ajouter en cas d'ouverture.
7. **Volumétrie de la base de métadonnées** : 5 à 15 Go/jour estimés (flux 74256), sans durée de rétention. À dimensionner et rétention à définir au regard de l'exigence de traçabilité.
8. **Absents du DA** : data products, zone de travail, nommage des vues avec préfixe V. Normal à ce stade, à prévoir dans une version suivante.
9. **Coquilles** : « RBACK » (cinématique), « intraçable » dans EXT-002 (probablement « interfaçable »), « Comité d'architecture du 03/005/2024 » dans les références.
