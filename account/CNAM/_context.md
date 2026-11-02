# CNAM — Context
_Consolidé : 2026-09-28 — 22 fichiers traités · Mis à jour : 2026-10-14 (point bi-mensuel du 12/10 + mail Alexandre Douillet du 13/10, à la demande de Pascal)_

## Résumé Exécutif
CNAM est un compte actif (ARR $89,280, fin de contrat 31 jan. 2029) avec deux chantiers actifs en parallèle : le POC CoeurDATA (démo BIAC, RLS à l'échelle, chiffrement AES-256) et le projet Matis (Group Provider Passeport pour remplacer ~400 groupes AD). Plusieurs points bloquants techniques ont été levés récemment (driver Oracle EDS Dijon 3DES168) mais des risques structurels demeurent (pushdown Oracle JDBC pour le SLA Matis, dette technique EDS Dijon sans porteur identifié). _(synthèse générée — à vérifier)_

**Mise à jour 12/10** : le POC CoeurDATA est **à l'arrêt** — le user Oracle de Dijon manque de ressources (connexions max atteintes, tablespace saturé, `count(*)` sur `VACT` ≈ 8 min 50), escalade CNAM en cours. Une architecture **transitoire** se dessine (Starburst devant Erasme/SNIIRAM appliquant la sécurité, CoeurDATA collectant les données opérationnelles), à trancher dans la conclusion du POC. Nouveau projet **PIÈGE** (Aziz Jahah) évoqué, besoin SEP non qualifié. **Enjeu commercial** : aucune expression de besoin 2026-2027 côté plateforme data ; Starburst (VP Europe) attend une finalité licence au bout du POC, sinon arrêt de l'investissement. → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]

**Mise à jour 13/10** : premier **besoin écrit** — Alexandre Douillet (mail confidentiel aux décideurs Closier / Bechemil / Auvray) chiffre la cible Starburst à **3 SEP (SIDAM/DEMEX, plateforme Big Data, ERASME ou Cœur Data) + une licence Stargate**, stockage Exadata + S3, volumétrie à estimer (CU roadmap 2026-2027 + 20 %), et demande un point d'alignement budget 2027. Matis et PIÈGE n'y figurent pas. → [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]

## Pipeline
- **Statut** : ✅ Abonnement actif → [[CNAM.md]]
- **ARR** : $89,280 — **TCV** : $267,840 → [[CNAM.md]]
- **Durée** : 36 mois — Fin : 31 jan. 2029 → [[CNAM.md]]
- **SFDC** : [CNAM Renewal FY27 Q1](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000FJ1z8YAD/view) → [[CNAM.md]]

## Dernière interaction
- 2026-10-13 — [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]
- Mail d'Alexandre Douillet « Evolution Stockage DIDD pour Cœur Data » (confidentiel) : 3 SEP + Stargate, point budget 2027 demandé. Thierry veut se caler avec Pascal avant de revoir CNAM.
- 2026-10-12 — [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Point bi-mensuel CNAM-Starburst : blocage du user Oracle Dijon (POC en pause), architecture transitoire, projet PIÈGE, absence de besoin budgétaire exprimé pour 2026-2027.
- Précédent : 2026-10-07 — [[MATIS/2026-10-07 - Matis - Point de Suivi Modele Combinatoire Profils et Chiffrement.md]]
- 2026-09-25 — [[poc/coeurdata/2026-09-25 - Note Technique - Chiffrement Obsolete Driver Oracle EDS Dijon.md]]
- "Le serveur Oracle EDS de Dijon impose un algorithme de chiffrement réseau obsolète (3DES168), que les versions récentes du driver JDBC Oracle refusent désormais d'utiliser par défaut — c'est ce conflit, pas une erreur de configuration côté Starburst, qui bloquait la connexion."

## Open Action Items
- [ ] Pascal + Thierry : se caler avant de revoir CNAM sur la cible 3 SEP + Stargate (+ Matis, PIÈGE éventuel) → [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]
- [ ] Réponse à Alexandre Douillet : atelier de dimensionnement par cas d'usage, état de Strasbourg et PIÈGE, urgence Dijon → [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]
- [ ] Sourcer le comportement de Stargate (propagation identité / BIAC entre clusters) avant de s'engager sur la topologie → [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]
- [ ] CNAM (Stéphane Monlibert / Clément Grisel) : débloquer le user Oracle Dijon via Fabien Longeray et Greta Caron, escalade à Christophe Bechemil sinon ; DBA à vérifier connexions parallèles, tablespace, profil de ressources → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- [ ] Clément Boulay : transmettre serveur / schéma / user Oracle Dijon → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- [ ] Pascal + Alexandre Douillet + Émilie Le Tullier : point vues sécurisées et profils CoeurDATA → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- [ ] Qualifier le projet PIÈGE (Aziz Jahah) : nature, décideur, besoin SEP / Stargate — questions de Thierry du 07/10 sans réponse → [[PIEGE/2026-10-14 - Fiche Projet PIEGE.md]]
- [ ] Thierry + Pascal : réunion VP Europe Starburst (justification du temps passé sur CNAM) → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- [ ] Confirmer la valeur du `code_application` Matis à passer en configuration du plugin → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
- [ ] Confirmer avec Stéphane Henry le(s) `code_pa` réellement utilisés pour Matis et leur `perimetre` associé → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
- [ ] Définir la valeur cible du cache TTL (arbitrage fraîcheur des habilitations vs charge API Passeport, jusqu'à ~1600 utilisateurs) → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
- [ ] Obtenir un accès à l'environnement de qualification Passeport pour les tests d'intégration (Phase 8) → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
- [ ] Confirmer le nom exact de l'attribut UPN tel qu'exposé par Starburst post-SSO → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
- [ ] Créer la classe `Plugin` unique du module Matis, avec un champ statique partagé thread-safe → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
- [ ] Déclarer `getGroupProviderFactories()` et `getFunctions()` sur cette même classe `Plugin` → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
- [ ] Déployer un squelette minimal sur un cluster de test pour confirmer l'enregistrement conjoint → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
- [ ] Confirmer empiriquement que BIAC autorise bien l'appel d'un UDF custom dans un row filter → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
- [ ] Squelette de plugin Trino (`GroupProviderFactory` + `group-provider.properties`) → [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]
_(+ 37 items non affichés — voir fichiers sources : [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]] contient 43 items au total, plan d'implémentation détaillé)_

## Points de blocage
- Le blocage Dijon gèle aussi le démonstrateur du CA (RFONC ERASME Dijon) : cas POC-F2, F4, F5 → [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]
- **POC CoeurDATA à l'arrêt (12/10)** : user Oracle Dijon sous-dimensionné (connexions max, tablespace saturé, `count(*)` `VACT` ≈ 8 min 50) ; la copie vers S3 échoue aussi sur le tablespace. Dépend d'une action DBA Dijon, hors des mains du projet → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Données SNIIRAM inexploitables aujourd'hui faute de droits → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Aucune expression de besoin Starburst 2026-2027 côté plateforme data ; 2027 année électorale (risque de gel) → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Le deuxième point (`ORA-18903`) s'est révélé être le vrai blocage structurel : le driver JDBC récent embarqué par défaut dans Starburst a physiquement retiré le code qui sait parler 3DES → [[poc/coeurdata/2026-09-25 - Note Technique - Chiffrement Obsolete Driver Oracle EDS Dijon.md]]
- Fix `allow_weak_crypto=true` (sans préfixe) pas encore testé en conditions réelles côté SEP — risque identifié, non confirmé → [[poc/coeurdata/2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168).md]]
- Pilotage du correctif Oracle : qui, côté CNAM, suit l'application du patch MOS 2118136.2 sur l'EDS Dijon ? Sans porteur ni échéance identifiés, cette dette technique risque de rester ouverte → [[poc/coeurdata/2026-09-25 - Note Technique - Chiffrement Obsolete Driver Oracle EDS Dijon.md]]
- **Risque critique Matis** : le connecteur Oracle JDBC est plafonné à un débit mono-thread d'environ 5 Mo/s — si le pushdown ne filtre/n'agrège pas efficacement côté Oracle, le SLA cible de 5-10s pourrait être inatteignable indépendamment du nombre de workers → [[MATIS/2026-09-02 - CNAM Matis Sizing.md]]
- Sujet multi-caisses non tranché : distinction profil national vs régional/local — Fatima El Mountasser signale un risque d'être trop restrictif selon les cas → à valider avec Elodie Orsini → [[MATIS/2026-09-21 - Matis - Point d'Avancement et Intégration Passeport.md]]
- Un grant `EXECUTE` ne s'hérite pas à travers l'imbrication de rôles BIAC — a cassé l'accès de Kader Kassed le 10/09 sans qu'on le diagnostique sur le moment → [[poc/coeurdata/2026-09-14 - Proposition Architecture RLS a l'Echelle (Migration Production).md]]
- Ancien schéma `postgres.erasme_dijon` : suppression bloquée par le classifieur auto-mode de Claude Code (DROP SCHEMA CASCADE = action destructive) — reste orphelin sur le cluster → [[poc/coeurdata/2026-09-07 - Extension Demo BIAC - Multi-Bases Erasme.md]]
- Joyce bloquée sur config habilitations Starburst : prérequis (droits périmètre POC) non encore disponibles → [[2026-08-04 - Point de suivi POC - Infra et acces.md]]
- Risque structurel : l'instance PostgreSQL partagée (non répliquée, sans sauvegarde) = point de défaillance unique → [[2026-08-31 - CoeurDATA - Architecture Assessment (PS).md]]
- L'API Passeport pourrait ne pas forwarder correctement certaines properties via UCP/PoolDataSourceImpl (risque identifié, non confirmé) → [[poc/coeurdata/2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168).md]]

## Milestones
- Point POC CoeurDATA mercredi matin (après le 12/10) : évoquer le scénario transitoire ; la conclusion du POC devra trancher transition vs cible → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Réunion data office du 20 (octobre, à confirmer) avec compte rendu attendu ; réunion de haut niveau envisagée (Olivier Lafosse, Cédric Closier, Mickaël Lechapelier, Laurence Auvray) → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Matis : commande attendue avant fin 2026 ; premier déploiement POC visé semaine du 19/10 → [[MATIS/2026-10-07 - Matis - Point de Suivi Modele Combinatoire Profils et Chiffrement.md]]
- Prochaine étape : démo complète à organiser avec Elodie Orsini avant de trancher davantage sur le design → [[MATIS/2026-09-21 - Matis - Point d'Avancement et Intégration Passeport.md]]
- Échéance GRC2/Itérants (alimentation MGCE) qui amplifiera tout écart non corrigé → [[2026-08-31 - CoeurDATA - Architecture Assessment (PS).md]]
- Next step à définir avec Thierry post-workshop → [[CNAM.md]]
- Prochaine étape — client Java de diagnostic (24/09) → [[poc/coeurdata/2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168).md]]

## Stack Technique
- Cible CA Cœur Data (07/07) : Starburst = catalogue technique, virtualisation, exécution & sécurisation (masking, accès) ; DataGalaxy = catalogue descriptif ; DBT + Airflow (Astronomer) ; stockage Exadata + S3 ; profils d'accès hérités des tags DataGalaxy ; clé de chiffrement unique pour les DP ; grille vue virtuelle vs matérialisation à valider au POC → [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]
- Workshop livré 30 avril 2026 — démo AIDA sur données fraude transport → [[CNAM.md]]
- Décisions clés : architecture décentralisée obligatoire, Data Products prérequis IA → [[CNAM.md]]
- Architecture Assessment (PS, Ravidhu Dissanayake) : capacité de calcul suffisante, problème = partitionnement non aligné + absence stats + scans complets ; risque n°1 = PostgreSQL partagé sans HA/backup → [[2026-08-31 - CoeurDATA - Architecture Assessment (PS).md]]
- Revue des usages : 1252 requêtes analysées (800j, 20 users) : SELECT * 50,2%, sans WHERE 69%, amplification scans ~404x → [[2026-08-31 - CoeurDATA - Revue des usages cluster Bigdata (PS).md]]
- Infra Matis validée (Scénario 4) : Cluster Starburst dédié + S3 dédié EDSM, sur OpenShift Prod hors SNDS existant → [[MATIS/2026-08-28 - Cadrage Projet Matis.md]]
- Option retenue pour la persistance du périmètre Matis = singleton map en mémoire partagée, pas la table `memory` catalog envisagée plus tôt → [[MATIS/2026-09-07 - Architecture GroupProvider Passeport.md]]
- GroupProvider et UDF packagés dans un seul et même plugin (une classe `Plugin` unique, un seul jar) — pattern standard du SPI Trino → [[MATIS/2026-09-07 - Architecture GroupProvider Passeport.md]]
- BIAC gère les custom functions comme une entité de privilège à part entière (`Function entities` → privilège `EXECUTE`) → [[MATIS/2026-08-31 - Matis Group Provider - Estimation Effort.md]]
- Démo BIAC construite sur un cluster interne (sandbox, ex. warpspeed2) avec jeu de données synthétique, avant reproduction sur le cluster CoeurDATA réel → [[poc/coeurdata/2026-09-03 - Plan Implementation Demo BIAC.md]]
- Colonne rouge `assmac_act` : visible en clair vs inaccessible (absente de la vue + catalog bloqué) selon le profil → [[poc/coeurdata/2026-09-04 - Resultats Demo BIAC.md]]
- Starburst se connecte à l'Oracle EDS de Dijon (Oracle 19c) via JDBC — serveur impose 3DES168, paramètre non négociable côté Oracle → [[poc/coeurdata/2026-09-25 - Note Technique - Chiffrement Obsolete Driver Oracle EDS Dijon.md]]

## Matrice RACI locale
- Admin Starburst CNAM : Olivier Calis → [[2026-08-05 - Comite Suivi Pilotage POC.md]]
- Habilitations Starburst (rôles, masking, RLS) : Joyce Lambert → [[2026-08-04 - Point de suivi POC - Infra et acces.md]]
- Architecte technique CNAM (Matis) : Jean-Luc Cervantes (équipe de Mickaël Lechapelier, même rôle que Stéphane Monlibert) → [[MATIS/2026-09-02 - CNAM Matis Sizing.md]] — à ajouter au point bi-mensuel (12/10)
- Architecte technique CNAM : Stéphane Monlibert → [[MATIS/2026-10-07 - Matis - Point de Suivi Modele Combinatoire Profils et Chiffrement.md]]
- Architecte technique CoeurDATA : Arnauld Daniel (cité, peu présent — à faire monter à bord) → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Solution Architect CNAM : Alexandre Douillet (équipe de Christophe Bechemil) → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Solution Architect CNAM : Aziz Jahah (équipe de Christophe Bechemil) — porteur présumé du projet PIÈGE → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Règles de sécurité par champ (Excel) : Émilie Le Tullier, Kader Kassed → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- AE Starburst : Thierry Salmon-Legagneur → [[CNAM.md]]
- SA Starburst : Pascal Gasp → [[CNAM.md]]
_(synthèse générée — à vérifier, si non vide)_

## Fichiers récents (30j)
[[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]], [[PIEGE/2026-10-14 - Fiche Projet PIEGE.md]],
[[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]], [[MATIS/2026-10-07 - Matis - Point de Suivi Modele Combinatoire Profils et Chiffrement.md]], [[MATIS/2026-10-07 - POC Architecture Document CNAM Matis.md]],
[[MATIS/2026-09-02 - CNAM Matis Sizing.md]], [[MATIS/2026-09-07 - Architecture GroupProvider Passeport.md]], [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]], [[MATIS/2026-09-21 - Matis - Point d'Avancement et Intégration Passeport.md]], [[poc/coeurdata/2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168).md]], [[poc/coeurdata/2026-09-25 - Note Technique - Chiffrement Obsolete Driver Oracle EDS Dijon.md]]
