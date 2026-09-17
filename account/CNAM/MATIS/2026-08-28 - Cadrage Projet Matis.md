**Attendees:**
- Cecile Favre — CNAM
- Elodie Orsini — CNAM
- Fatima El Mountasser — CNAM
- Geoffroy Virgili — CNAM
- Guillaume Lenoble — CNAM
- Jean-Luc Cervantes — CNAM, Architecte
- Kader Kassed — CNAM / Évreux
- Stéphane Henry — CNAM / Évreux
- Stéphane Monlibert — CNAM / Évreux, Infrastructure
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SE

**Action Items:**
- Pascal to envoyer à Jean-Luc les éléments nécessaires au sizing (volumétrie par table, complexité des requêtes/jointures, volumes de données en transit) avant le point du 2 septembre 14h
- Stéphane Monlibert to organiser un point avec l'équipe Passeport/SSO côté CNAM (Sébastien et/ou Jeremy évoqués) sur la piste "group provider" Passeport → Starburst
- Thierry / Pascal to planifier les ateliers annoncés : gestion des rôles/habilitations (mapping profils Passeport ↔ rôles Starburst), export de données (CTAS / UNLOAD vers S3), traçabilité/audit
- Tous to se retrouver le 2 septembre à 14h — atelier de sizing (Jean-Luc, Fatima si disponible, Thierry, Pascal)

**Meeting Summary:**
- Première réunion de cadrage du projet Matis : l'usage de Starburst pour requêter les données Matis a été validé côté CNAM ; plusieurs ateliers de suivi à venir (rôles, sizing, traçabilité, export)
- Matis = données parmi les plus sensibles de l'Assurance Maladie (invalidité, EGI) ; stockées chiffrées dans l'entrepôt de données du service médical (EDSM), jamais restituées en clair — seules les personnes du service médical y accèdent, authentification via Passeport (outil SSO/habilitations interne CNAM)
- Deux niveaux de restitution du chiffrement (N2) : les profils régionaux voient une version masquée ("N2 primes"), les profils service médical/locaux voient une version moins masquée ("N2 secondes") ; un traitement supplémentaire sera nécessaire pour l'intégration avec Erasme
- Contexte actuel : accès via TSE + Oracle SQL Developer, limité à ~10 utilisateurs. Objectif : passer à l'échelle (180 à 300 utilisateurs demandés par le client au démarrage — Jean-Luc juge ce chiffre potentiellement optimiste par rapport à l'usage réel, montée en charge progressive attendue) via Starburst, sans TSE
- Deux populations utilisateurs identifiées :
  - Profils régionaux/nationaux (~200 profils nationaux avec droit de croiser l'ensemble des données France) : requêtage direct via l'interface Starburst, en remplacement de SQL Developer
  - Data scientists : aujourd'hui reçoivent des exports via BlueFiles envoyés par des agents habilités (workflow manuel). Objectif cible : accès direct à Starburst depuis leurs outils Python plutôt que via fichiers exportés — Pascal souligne que la diffusion de fichiers dans la durée serait un anti-pattern de sécurité (perte de contrôle et de traçabilité sur le cycle de vie de la donnée)
- Export de données : Starburst permet `CREATE TABLE AS SELECT` vers un catalogue, ou une fonction `UNLOAD` générant un fichier CSV directement sur S3 — pas besoin d'orchestrateur (Airflow) pour ces cas simples. Ateliers de démonstration à prévoir
- Organisation des espaces de travail Starburst proposée par Pascal : un schéma partagé par profil régional (ex. "Normandie") + un schéma de travail personnel par utilisateur pour les tables temporaires, plutôt qu'un rôle Starburst par utilisateur (jugé ingérable à grande échelle)
- Impersonation évoquée comme option future (propager l'UID AD jusqu'à Oracle pour un contrôle d'accès fin côté base), non nécessaire dans un premier temps
- Piste d'intégration Starburst ↔ Passeport : développer un **Starburst Group Provider** s'appuyant sur le SSO Passeport (CNAM) pour résoudre les groupes/droits de l'utilisateur et les mapper vers des rôles Starburst — objectif : éviter la création d'environ 400 groupes AD (un par profil × organisme). Pascal avait déjà évoqué la faisabilité technique avec l'équipe CNAM en amont
- Volumétrie : base Matis actuellement petite, va grossir avec l'enrichissement par d'autres données. La plus grosse base Oracle existante chez CNAM avoisine 140-150 To — EDSM jugé suffisamment robuste pour absorber la croissance de Matis
- Chiffrement stockage : données chiffrées au niveau fichier côté Oracle (pas au niveau table), avec compression HCC ; pas de certitude exprimée sur un chiffrement disque/backup additionnel — point à reconfirmer si besoin
- Temps de réponse attendus : de l'ordre de la seconde à la minute selon volume/complexité des requêtes — à affiner en atelier de sizing
- Décision d'infrastructure déjà validée en amont (31/07/2026, "Scénario 4") : Cluster Starburst dédié + S3 dédié EDSM, déployés sur l'OpenShift Prod hors SNDS existant (partagé, pas d'OpenShift dédié — jugé trop coûteux), avec micro-segmentation / PODs sécurisés pour l'isolation logique (cloisonnement logique, pas physique). Connexion agent → Starburst prévue en TLS/HTTPS
- Référence de sizing comparable citée : projet DEMEX — ~20 utilisateurs, requêtes complexes, 176 vCPU consommés (~105 600 €, à 600 €/vCPU)
- Cible à terme évoquée : jusqu'à ~1600 utilisateurs avec 300 à 600 accès simultanés max selon les scénarios de dimensionnement ; devis Starburst et choix d'architecture à partager après un point prévu fin août/début septembre
- Calendrier cible : mise à disposition visée en 2027
- Sujet traçabilité/audit à traiter en atelier dédié : tracer les actions des utilisateurs, possibilité d'envoyer les logs Starburst/traçabilité au petit outil interne de gestion des habilitations (décentralisé par organisme), et/ou export périodique pour revue des habilitations
- Sujet connexe évoqué (hors périmètre immédiat) : un autre projet interne intéressé par le remplacement d'un accès SQL par Starburst — mis en attente jusqu'au retour de congés de Fatima El Mountasser et clarification des hypothèses sur Matis

*(No Chorus recording — transcript fourni directement par Pascal, capture audio Nabu)*

---------

# Cadrage Projet Matis (CNAM)

Vendredi 28 août 2026

## Contexte et objectif du projet

Matis vise à donner accès, via Starburst, à des données parmi les plus sensibles de l'Assurance Maladie (invalidité, EGI), aujourd'hui exploitées via un TSE + Oracle SQL Developer limité à une dizaine d'utilisateurs. L'objectif est de passer à l'échelle (180 à 300+ utilisateurs visés) tout en conservant un contrôle strict de la donnée : elle reste chiffrée dans l'entrepôt EDSM et n'est jamais restituée en clair aux utilisateurs.

## Architecture (schémas transmis en réunion)

Les captures d'écran partagées montrent l'architecture cible MATIS/EDSM/SIAM Erasme :

- **SPCH** (fonctionnalité de (dé)chiffrement) traite les NIR en clair côté SIAM Erasme, avec des collecteurs NIR par cohorte MATIS et des coffres-forts **VAULT** (Toulouse et Évreux) pour la gestion des clés MATIS (Niv1 / Niv2)
- **MDCH** (batch de sur-chiffrement) reçoit les listes d'appels chiffrées et produit les données chiffrées Niv2 (DI + IDC) vers :
  - **Collecteur EDSM-NAT (LUMN)** — réconciliation en base
  - **Collecteur EDSM-REG (LUMR)**
- **EDSM** (Entrepôt Données Service Médical) : les données restent chiffrées dans l'entrepôt ; l'utilisateur ne voit que le N2' ou N2'' selon son profil, jamais le DI chiffré (N2) directement
- **Starburst** interroge l'EDSM et écrit vers un bucket **S3** dédié ; **Logstash** assure la traçabilité hors SNDS
- Le **SIO National** expose une **API Passeport** pour l'authentification/habilitations des agents du réseau Assurance Maladie qui se connectent à Starburst

## Flux de diffusion des résultats (document de cadrage transmis)

1. Travail dans le service médical (ex-DRSM)
2. Travail dans l'EDSM sur les données de détail
3. Envoi des résultats de requêtes SQL (données agrégées) vers les espaces de partage appropriés au profil (National vs Régional)
4. Accès aux répertoires par mappage assigné pour les Agents CNAM Décisionnel et Agent Service médical (ex-DRSM)
5. Partage des résultats agrégés par les Agents CNAM Décisionnel vers les Data Analysts, via BlueFiles
6. Partage des tableaux de bord par les Data Analysts aux commanditaires de l'Assurance Maladie (DG / Direction métier, MCMP, MCN, DSS, DDGOS) via IHM (ex. PowerBI déjà en production)
7. Partage des résultats agrégés par les Agents CNAM Décisionnel vers les Organismes Institutionnels (ex. Cour des comptes), via BlueFiles

Ce schéma illustre le mode de fonctionnement actuel via un serveur TSE dédié (Projet MATIS National + Projets MATIS Régionaux, espaces partagés de 10 Go chacun, accès Oracle SQL Developer) — c'est ce mode qui doit être remplacé/complété par Starburst pour le passage à l'échelle.

## Décision d'infrastructure (Scénario 4 — validée le 31/07/2026)

- **Cluster Starburst dédié** + **S3 dédié EDSM** sur la baie S3
- Déploiement sur l'**OpenShift Prod hors SNDS** existant (mutualisé) — un OpenShift dédié n'est pas retenu (coût jugé trop élevé), isolation via micro-segmentation et PODs sécurisés (cloisonnement logique, pas physique)
- VLAN médical en prod et préproduction ; le serveur d'alimentation est aujourd'hui sur le VLAN dédié médical, la base de données ne l'est pas encore ; les données C4 sont cloisonnées techniquement
- Connexion poste agent → Starburst prévue en TLS/HTTPS
- Référence de coût comparable (DEMEX) : ~20 utilisateurs, 176 vCPU consommés (~105 600 €, à 600 €/vCPU côté SEP)
- Cible à terme évoquée dans les supports : jusqu'à ~1600 utilisateurs, 300-600 accès simultanés max selon dimensionnement — devis et choix finaux à partager après un point prévu fin août / début septembre
- Déploiement visé en 2027

## Modèle d'habilitations envisagé

- Pas de rôle Starburst par utilisateur (trop lourd à grande échelle) : un schéma partagé par profil régional + un schéma de travail personnel par utilisateur pour les besoins temporaires — proposition de Pascal
- Piste retenue (proposée par Pascal en réunion) : implémenter un **Starburst Group Provider** s'appuyant sur le SSO **Passeport** (CNAM) pour résoudre les groupes/droits de l'utilisateur et les mapper vers des rôles Starburst — objectif : éviter la création de ~400 groupes AD (un par profil × organisme)
- Impersonation (propagation de l'UID jusqu'à Oracle) évoquée comme option future, non retenue dans un premier temps

## Points ouverts / à traiter en atelier

- Sizing détaillé (volumétrie, complexité des requêtes, jointures) — point prévu le 2 septembre 14h avec Jean-Luc
- Traçabilité/audit des actions utilisateurs, export vers l'outil interne de gestion des habilitations
- Intégration Passeport ↔ Starburst (point à organiser par Stéphane Monlibert avec l'équipe SSO/AD)
- Confirmation du niveau de chiffrement au repos (disque/backup) côté Oracle, au-delà du chiffrement fichier + compression HCC déjà confirmé

---
*Note : transcript audio de qualité partiellement dégradée (double-piste avec bruit/répétitions). Certains points techniques ci-dessus ont été reconstitués à partir du contexte et des captures d'écran fournies ; à valider avec Pascal si des détails divergent.*
