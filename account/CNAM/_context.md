# CNAM — Context
_Consolidé : 2026-11-03 — 17 fichiers traités_

## Résumé Exécutif
CNAM est un client SEP sous abonnement actif (ARR $89,280, fin de contrat 31 jan. 2029). La dernière interaction est la session 3 du POC Passeport Matis (23/10) : la persistance et BIAC restent bloqués par le flux firewall vers la base PostgreSQL, tandis que le POC CoeurDATA reste à l'arrêt sur le blocage Oracle EDS Dijon. Des risques structurels restent ouverts (débit Oracle JDBC face au SLA Matis, PostgreSQL partagé sans réplication ni sauvegarde, correctif Oracle sans porteur). _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[CNAM.md]]
- **ARR** : $89,280 — **TCV** : $267,840 → [[CNAM.md]]
- **Close date** : _aucune donnée trouvée_ — **Fin** : 31 jan. 2029 — **Renouvellement** : Jan. 2029 → [[CNAM.md]]
- **Opportunité** : [CNAM Renewal FY27 Q1](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000FJ1z8YAD/view) → [[CNAM.md]]

## Dernière interaction
- 2026-10-23 — [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- "Pascal à livrer une première version de l'alignement profils ↔ périmètre dans le plugin : noms des rôles BIAC = noms des groupes Passeport, `passeport_perimetre()` renvoyant le périmètre du profil actif, et rien si plusieurs profils sont actifs"

## Open Action Items
- [ ] Pascal à livrer une première version de l'alignement profils ↔ périmètre dans le plugin : noms des rôles BIAC = noms des groupes Passeport, `passeport_perimetre()` renvoyant le périmètre du profil actif, et rien si plusieurs profils sont actifs → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- [ ] Pascal à fournir le script d'automatisation BIAC par YAML (rôles, grants, masques, filtres, assignations aux groupes Passeport), à intégrer dans la CI/CD CNAM → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- [ ] Pascal à ajouter une fonction de purge du cache Passeport → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- [ ] Diego Baron / CNAM à ouvrir le flux réseau vers la base PostgreSQL de persistance (pas de modification firewall le vendredi, dérogation possible en début de semaine) → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- [ ] Jean-Luc Cervantes à porter la demande de création des comptes Oracle (base de recette) et des ouvertures de flux → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- [ ] Stephane Henry à valider le modèle de profils proposé avec le métier → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- [ ] Christophe Valmir à activer la persistance et BIAC une fois la base accessible, puis les catalogues dynamiques (mots de passe en secrets) → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- [ ] Prochaines sessions : mardi 27/10 9 h 30 – 12 h, jeudi 29/10 14 h – 17 h → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- [ ] Admin OpenShift CNAM (Christophe Valmir / Paul) à faire transmettre les en-têtes `X-Forwarded-*` par la route / l'ingress du namespace Matis (erreur 406 non résolue en fin de séance) → [[MATIS/2026-10-22 - Matis - Session 2 POC Passeport - Deploiement Recette OpenShift.md]]
- [ ] Pascal à repasser le repo GitHub du plugin en privé après téléchargement par la CNAM (annoncé en séance) → [[MATIS/2026-10-22 - Matis - Session 2 POC Passeport - Deploiement Recette OpenShift.md]]
_(+ 46 items non affichés — [[PIEGE/2026-10-14 - Fiche Projet PIEGE.md]]: 4, [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]: 3, [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]: 10, [[MATIS/2026-10-07 - Matis - Point de Suivi Modele Combinatoire Profils et Chiffrement.md]]: 4, [[MATIS/2026-09-30 - Matis - Workshop POC Passeport et Modele de Masquage Multi-Caisses.md]]: 6, [[MATIS/2026-09-21 - Matis - Point d'Avancement et Intégration Passeport.md]]: 7, [[poc/coeurdata/2026-09-24 - Workshop CoeurData - Mise a jour Driver JDBC Oracle Erasme.md]]: 3, [[MATIS/2026-09-07 - Plan Implementation GroupProvider Passeport.md]]: 9 reportés du contexte précédent)_

## Points de blocage
- Base PostgreSQL créée côté CNAM mais flux bloqué par le firewall : persistance et BIAC restent désactivés → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- Un utilisateur authentifié par le SSO sans droit Matis bascule sur le rôle `public` ; le bloquer nécessiterait un composant de sécurité supplémentaire — point ouvert → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- Istio annoncé par la sécurité CNAM (sidecar automatique) : recommandation Pascal = Istio en gateway d'entrée acceptable, en sidecar sur les pods SEP risqué pour la communication coordinator ↔ workers → [[MATIS/2026-10-22 - Matis - Session 2 POC Passeport - Deploiement Recette OpenShift.md]]
- Blocage Dijon : **Aggravé** : le démonstrateur repose sur RFONC ERASME Dijon → POC-F2, F4, F5 gelés → [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]
- 1. Blocage Oracle EDS Dijon — POC CoeurDATA à l'arrêt → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Sujet espace de travail (S3) évoqué : même problématique nominatif vs. par équipe/projet déjà rencontrée sur CoeurDATA, risque de fuite via extraction par un utilisateur individuel non traité en détail, piste d'un schéma par utilisateur/groupe avec assignation automatique de l'espace de travail — non finalisé → [[MATIS/2026-10-07 - Matis - Point de Suivi Modele Combinatoire Profils et Chiffrement.md]]
- **Pilotage du correctif Oracle** : qui, côté CNAM, suit l'application du patch MOS 2118136.2 sur l'EDS Dijon, et sur quel horizon ? Sans porteur ni échéance identifiés, cette dette technique risque de rester ouverte sans date de clôture. → [[poc/coeurdata/2026-09-25 - Note Technique - Chiffrement Obsolete Driver Oracle EDS Dijon.md]]
- **Risque critique Matis** : le connecteur Oracle JDBC est plafonné à un débit mono-thread d'environ 5 Mo/s — si le pushdown ne filtre/n'agrège pas efficacement côté Oracle, le SLA cible de 5-10s pourrait être inatteignable indépendamment du nombre de workers → [[MATIS/2026-09-02 - CNAM Matis Sizing.md]]
- Risque structurel : l'instance PostgreSQL partagée (non répliquée, sans sauvegarde) = point de défaillance unique → [[2026-08-31 - CoeurDATA - Architecture Assessment (PS).md]]
- Un grant `EXECUTE` ne s'hérite pas à travers l'imbrication de rôles BIAC — a cassé l'accès de Kader Kassed le 10/09 sans qu'on le diagnostique sur le moment → [[poc/coeurdata/2026-09-14 - Proposition Architecture RLS a l'Echelle (Migration Production).md]]

## Milestones
- Mardi 27/10, 9 h 30 – 12 h : plateforme CNAM prête (persistance si flux ouvert), première version de l'alignement profils. Jeudi 29/10, 14 h – 17 h : tests. Objectif : clôturer les tests la semaine prochaine. → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- **Budget** : un point d'alignement budgets/projets 2027 est à prévoir. → [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]
- Parc connu : Starburst DEMEX/SNIIRAM (même instance, déjà commandé), Starburst de la plateforme Big Data, Matis attendu en commande avant la fin de l'année. → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Commande d'infrastructure dédiée à la prod : horizon 2027 au plus tôt (process d'achat), donc le POC se fera d'abord sur l'environnement de recette/dev où les ressources sont disponibles dès maintenant ; côté prod, quasiment aucun CPU disponible actuellement → [[MATIS/2026-09-30 - Matis - Workshop POC Passeport et Modele de Masquage Multi-Caisses.md]]

## Stack Technique
- SSO opérationnel sur la recette (configuration non synchronisée la veille, corrigée) ; cluster en **SEP 482** → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- Plugin Passeport déposé sur le Nexus CNAM et installé par initContainer (image UBI9 du Harbor CNAM) ; `wget` et `unzip` absents de l'image → `curl` et `tar` → demande d'une archive tar.gz → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- Group provider Passeport activé sur le coordinator (configuration d'abord placée par erreur côté worker), code application `SY_EDSM`, endpoint réel Passeport (pas le bouchon de dev) → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- Les catalogues dynamiques seront activés pour éviter un redémarrage à chaque ajout de catalogue ; ils imposent que les mots de passe des sources soient en secrets. → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- SSO : OAuth2 / OIDC sur le SSO web CNAM, client et secret générés par auto-inscription ; web UI en `oauth2`, API en `oauth2,password` ; principal via le claim `preferred_username` (faute d'orthographe repérée sur « preferred ») ; audience non nécessaire → [[MATIS/2026-10-22 - Matis - Session 2 POC Passeport - Deploiement Recette OpenShift.md]]
- Cible CA Cœur Data (07/07) : Starburst = catalogue technique, virtualisation, exécution & sécurisation (masking, accès) ; DataGalaxy = catalogue descriptif ; DBT + Airflow (Astronomer) ; stockage Exadata + S3 ; profils d'accès hérités des tags DataGalaxy ; clé de chiffrement unique pour les DP ; grille vue virtuelle vs matérialisation à valider au POC → [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]]
- Décision technique confirmée : le catalog BIAC Starburst et le plugin doivent être sur la même base Postgres de métadonnées — pas besoin de bases séparées, pas d'instances multiples → [[MATIS/2026-10-07 - Matis - Point de Suivi Modele Combinatoire Profils et Chiffrement.md]]
- **This POC is NOT a data-connector evaluation.** The EDSM (Oracle) source is used as a secondary, representative source, but is not the focus of the test — the central objective is the validation of the entitlement model and the masking pattern. → [[MATIS/2026-10-07 - POC Architecture Document CNAM Matis.md]]
- Le plugin est pensé comme un composant transverse réutilisable par d'autres clusters Starburst, pas seulement Matis — packaging visé : artefact Maven livré par Pascal → [[MATIS/2026-09-30 - Matis - Workshop POC Passeport et Modele de Masquage Multi-Caisses.md]]
- Réduire la charge de metadata sur Oracle en mettant en cache schémas/tables/statistiques côté SEP. → [[poc/coeurdata/2026-09-29 -synthese_optimisation_oracle_ixxxxvr1_adm_rec.md]]
- Starburst se connecte à l'Oracle EDS de Dijon (Oracle 19c) via JDBC — serveur impose 3DES168, paramètre non négociable côté Oracle → [[poc/coeurdata/2026-09-25 - Note Technique - Chiffrement Obsolete Driver Oracle EDS Dijon.md]]
- **Résultat** : déployé seul dans `/usr/lib/starburst/plugin/oracle/` du pod Starburst — le connecteur natif démarre sans erreur, conserve le filtrage intelligent des schémas natif de Starburst, et négocie 3DES168 avec succès grâce au moteur réseau de la version 21.x. → [[poc/coeurdata/2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168).md]]
- Catalogue `hive_encrypted` configuré avec `pme.environment-key-retriever`. → [[poc/coeurdata/TRIBE_STARBURST_SUMMARY_2026-09-23.md]]
- Option retenue pour la persistance du périmètre Matis = singleton map en mémoire partagée, pas la table `memory` catalog envisagée plus tôt → [[MATIS/2026-09-07 - Architecture GroupProvider Passeport.md]]
- GroupProvider et UDF packagés dans un seul et même plugin (une classe `Plugin` unique, un seul jar) — pattern standard du SPI Trino → [[MATIS/2026-09-07 - Architecture GroupProvider Passeport.md]]
- Colonne rouge `assmac_act` : visible en clair vs inaccessible (absente de la vue + catalog bloqué) selon le profil → [[poc/coeurdata/2026-09-04 - Resultats Demo BIAC.md]]
- Démo BIAC construite sur un cluster interne (sandbox, ex. warpspeed2) avec jeu de données synthétique, avant reproduction sur le cluster CoeurDATA réel → [[poc/coeurdata/2026-09-03 - Plan Implementation Demo BIAC.md]]
- Architecture Assessment (PS, Ravidhu Dissanayake) : capacité de calcul suffisante, problème = partitionnement non aligné + absence stats + scans complets ; risque n°1 = PostgreSQL partagé sans HA/backup → [[2026-08-31 - CoeurDATA - Architecture Assessment (PS).md]]
- Revue des usages : 1252 requêtes analysées (800j, 20 users) : SELECT * 50,2%, sans WHERE 69%, amplification scans ~404x → [[2026-08-31 - CoeurDATA - Revue des usages cluster Bigdata (PS).md]]
- BIAC gère les custom functions comme une entité de privilège à part entière (`Function entities` → privilège `EXECUTE`) → [[MATIS/2026-08-31 - Matis Group Provider - Estimation Effort.md]]

## Matrice RACI locale
- AE Starburst : Thierry Salmon-Legagneur — SA Starburst : Pascal Gasp → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- Responsable Applications CNAM (Matis) : Stephane Henry — OpenShift (prestataire externe) : Christophe Valmir — DNS / base PostgreSQL : Diego Baron → [[MATIS/2026-10-22 - Matis - Session 2 POC Passeport - Deploiement Recette OpenShift.md]]
- Architecte technique Matis : Jean-Luc Cervantes (porte la demande de comptes Oracle de recette et d'ouvertures de flux) → [[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]]
- Architecte Technique CNAM : Stéphane Monlibert — Solution Architects (équipe de Christophe Bechemil) : Alexandre Douillet, Aziz Jahah (porteur présumé de PIÈGE) → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Règles de sécurité par champ (Excel) : Émilie Le Tullier, Kader Kassed → [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]]
- Maintenance du plugin Passeport (dans un premier temps) : Starburst / Pascal → [[MATIS/2026-09-30 - Matis - Workshop POC Passeport et Modele de Masquage Multi-Caisses.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
[[MATIS/2026-10-23 - Matis - Session 3 POC Passeport - Integration Plugin et Modele Profils.md]], [[MATIS/2026-10-22 - Matis - Session 2 POC Passeport - Deploiement Recette OpenShift.md]], [[PIEGE/2026-10-14 - Fiche Projet PIEGE.md]], [[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data.md]], [[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire.md]], [[MATIS/2026-10-07 - Matis - Point de Suivi Modele Combinatoire Profils et Chiffrement.md]], [[MATIS/2026-10-07 - POC Architecture Document CNAM Matis.md]], [[MATIS/2026-09-30 - Matis - Workshop POC Passeport et Modele de Masquage Multi-Caisses.md]], [[poc/coeurdata/2026-09-29 -synthese_optimisation_oracle_ixxxxvr1_adm_rec.md]], [[CNAM.md]]
