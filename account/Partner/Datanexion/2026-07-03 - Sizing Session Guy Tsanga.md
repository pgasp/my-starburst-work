**Attendees:**
- Guy Tsanga — Datanexion, Partner (connecting depuis le Cameroun — 10h locale = 11h Paris)
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SE

**Action Items:**
- Thierry to compiler les inputs sizing → livrer une estimation au client d'ici fin de journée

**Meeting Summary:**
- Session de sizing pour un client bancaire de Datanexion — migration SAP IQ → MinIO (Iceberg) → Starburst
- 650 utilisateurs totaux, 20% de concurrence = 130 users simultanés, Tableau (packaged dashboards, pas d'ad-hoc dans un premier temps)
- Volume requêtes : typiquement < 2 Go, jusqu'à 10 Go en pointe ; 20 tables de faits × 10M lignes (2 ans)
- Déploiement on-prem, phase 1 : cluster unique ; phase 2 : HA active-passive (décisionnel, pas transactionnel)
- Sécurité centralisée dans Tableau (compte de service unique vers Starburst, RLS fonctionnel au niveau portefeuille/agence) — contrainte explicitée par Guy : administration dans un seul outil
- Pas de connecteur SAP nécessaire : la donnée atterrit déjà sur MinIO, Starburst interroge les tables Iceberg directement

*(Pas d'enregistrement Chorus)*

---------

# Sizing Session — Client Bancaire Guy Tsanga (Datanexion)

Vendredi, 03 Jul 26

## Architecture source → cible

- **Source** : SAP IQ — données déjà migrées vers **MinIO** (object storage on-prem)
- **Format cible** : tables **Iceberg** sur MinIO
- **Accès** : Starburst interroge les tables Iceberg via connecteur S3/MinIO → **pas de connecteur SAP IQ nécessaire**
- **BI** : Tableau (cluster) — principal outil de consommation ; Active Directory branché sur Tableau

> Pascal + Thierry ont confirmé qu'il n'y a pas besoin de connecteur SAP : la donnée est déjà sur MinIO.

## Questionnaire de dimensionnement — réponses

| # | Question | Réponse |
|---|---|---|
| 1a | Utilisateurs simultanés au pic | 20% × 650 = **130 concurrent** |
| 1b | Profil utilisateurs | Analystes métier / BI — tableaux de bord, rapports |
| 2a | Temps de réponse acceptable | **< 5 secondes** — navigation interactive |
| 2b | Dashboards partagés simultanément | Oui — rapports partagés |
| 3a | Volume par requête type | **2 à 10 Go** (20 tables de faits + 30 dimensions) |
| 3b | Fenêtre de données | Historique complet multi-années |
| 3c | Croissance annuelle | **10% par mois glissant sur 10 ans** |
| 4a | Déploiement | On-premises |
| 4b | Sources de données | **Les deux** — MinIO (object storage) + bases relationnelles |
| 4c | Environnements | **Production + Recette + Développement** (3 envs) |
| 5a | Durée d'indisponibilité acceptable | **15 à 30 minutes** |
| 5b | PRA réglementaire | Non |
| 6 | Contraintes particulières | Active Directory LDAP — sécurité gérée au niveau Tableau |

> Le questionnaire complet est disponible : `Questionnaire Sizing Starburst.docx`

## Volumétrie et profil de charge

| Paramètre | Valeur |
|---|---|
| Utilisateurs totaux | 650 |
| Concurrence peak (20%) | 130 utilisateurs simultanés |
| Profil | Analystes métier / BI — dashboards Tableau packagés |
| Temps de réponse cible | < 5 secondes (navigation interactive) |
| Ad-hoc | Non en phase 1 ; possible en phase 2 |
| Volume par requête | 2 à 10 Go |
| Tables de faits | 20 tables × ~10M lignes |
| Tables de dimensions | ~30 |
| Agrégation | 3 niveaux |
| Croissance données | ~10% / mois glissant sur 10 ans |
| Rétention cible | 10 ans (démarrage sur 2-3 ans) |
| Environnements | **3** — Prod + Recette + Dev |

## Déploiement et HA

**Phase 1** : cluster unique on-prem.

**Phase 2 — HA** :
- Thierry recommande actif-actif (gros cluster primaire + cluster secondaire plus petit) — en cas de panne d'un datacenter, repli en mode dégradé sur le site secondaire
- Guy valide : système décisionnel (pas transactionnel) → pas de PRA strict ; mode dégradé acceptable en cas de panne datacenter
- Pas d'exigence de continuité totale → active-passive comme première étape de HA

Guy confirme qu'il n'y a pas d'autres points d'architecture particuliers à ce stade ; Tableau est lui-même en cluster.

## Sécurité — modèle retenu

- **Authentification** : Active Directory — géré au niveau Tableau
- **Compte de service** : Tableau utilise un unique compte technique pour interroger Starburst — les utilisateurs finaux n'ont pas de credentials Starburst
- **Habilitations fonctionnelles** : paramétrées dans Tableau → qui a droit à quel dashboard, et quel périmètre fonctionnel (portefeuille / agences)
- **Pas de données sensibles au niveau ligne/colonne** : la sécurité est purement fonctionnelle — *"je vois les agences de mon portefeuille, je vois tout ce qui les concerne"*
- **Contrainte explicitée** : Guy ne peut pas avoir plusieurs endroits où les droits sont gérés — complexité d'administration en contexte bancaire

> Guy reconnaît que c'est une "mauvaise pratique" du point de vue architectural Starburst (sécurité déportée dans la couche BI), mais la contrainte opérationnelle est réelle. Speaker 5 (Thierry) note que si des données sensibles traversent plusieurs dashboards à terme, la duplication des règles dans Tableau devient un problème de maintenance — point à garder en tête pour la phase 2.

## Réponse à Pascal / Trino OSS

Thierry a réaffirmé la position : **ne pas déployer Prod sur Starburst + Dev sur Trino OSS** — deux systèmes différents = risque opérationnel et divergence de comportement. Guy a pris note.

## Prochaines étapes

- Thierry compile tous les inputs dans les calculateurs → **estimation de sizing à livrer dans la journée** à Guy
- Guy présentera le dimensionnement à son client

