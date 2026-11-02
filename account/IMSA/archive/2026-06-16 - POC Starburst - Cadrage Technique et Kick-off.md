**Attendees:**
- Pascal Gasp — Starburst, SA
- Thierry Salmon-Legagneur — Starburst, AE
- Nicolas Lesueur — IMSA, Responsable Data/IT (basé à Montpellier)
- Lionel — IMSA (rejoint en cours de réunion)
- Clément — Sopra (déploiement Starburst)

**Action Items:**
- Pascal to schedule Teams checkpoint jeudi 19 juin 14h–15h30 avec Clément, Nicolas et Lionel (optionnel)
- Pascal to add Nicolas et Lionel en copie des échanges avec Clément
- Pascal to vérifier driver Informix JDBC 64-bit avec l'équipe BDD IMSA / engineering Starburst
- Pascal to impliquer Nicolas Radija (Starburst) sur le setup Kerberos/Cloudera
- Thierry to envoyer la licence Starburst à Clément (fin de journée)
- Clément to déployer Starburst dès réception de la licence
- Clément to récupérer le driver Informix JDBC 4.10 depuis l'Artifactory IMSA
- Nicolas to partager le document de scoping (copier-coller par email)
- Nicolas to travailler sur les scénarios de test et ouvertures de flux réseau
- Nicolas to compléter le document de scénarios de test pour Paul

**Meeting Summary:**
- Réunion de cadrage et kick-off du POC Starburst pour la couche de data virtualisation IMSA
- L'objectif principal est de moderniser la stack décisionnelle en apposant une couche de virtualisation/fédération au-dessus des sources existantes, de façon transparente pour les applications clientes
- IMSA est full on-prem ; le cluster POC (6 nœuds, 12 vCPU, 64 Go RAM) inclut le service S3 activé — contrainte de ressources partagées
- Cas d'usage prioritaire : connecter les AIL (WinDev/ODBC) à Informix via Starburst pour permettre un décommissionnement futur de l'InfoCentre
- Timeline cible : fin juillet (1 semaine install + 4 semaines POC) — jugé ambitieux, prorogation de licence anticipée

*(No Chorus recording)*

---------

# POC Starburst — Cadrage Technique & Kick-off IMSA

Lundi 16 juin 2026

## Cas d'usage identifiés pour le POC

| Source | Outil client | Priorité |
|---|---|---|
| **InfoCentre (Informix)** | AIL nationales WinDev (ODBC) | **Indispensable** |
| **NAD (Oracle 19)** | DigDash, SAS BI, SAS Enterprise Guide | Inclus |
| **Data Lake Cloudera (HDFS)** | DigDash, Debiver | Inclus |
| **SID (Oracle + Cognos)** | Cognos | Bonus si temps |
| **HFSQL (WinDev interne)** | AIL | Bonus — connectivité ODBC non triviale |
| **RStudio** | — | À valider comme client DataVirt |

Critères de succès POC :
- Connectivité avec toutes les sources principales (Informix, Oracle, Hive/HDFS)
- Connectivité avec tous les clients identifiés (AIL WinDev, DigDash, SAS, Debiver, RStudio)
- Non-régression des requêtes existantes (types de données, résultats)
- Estimation du travail d'adaptation par source
- Choix cache vs pushdown par use case
- Dimensionnement de l'infrastructure cible
- Interactions Starburst ↔ Data Catalog Informatica (cloud)

## Sources de données à intégrer

**Informix 11.2** — source prioritaire absolue
- Driver actuel : ODBC IBM Informix 4.10 32-bit (WinDev)
- Besoin Starburst : driver JDBC 64-bit Informix
- Driver JDBC 4.10 potentiellement disponible dans l'Artifactory IMSA → Clément vérifie
- Si absent : contacter équipe BDD IMSA / engineering Starburst pour driver 64-bit
- ⚠️ HFSQL (base interne WinDev) — driver ODBC uniquement, pas de plugin ODBC natif Starburst → à investiguer côté engineering

**Oracle 19** (NAD)

**PostgreSQL 14** — bases internes Cloudera + potentiellement Sopra

**Cloudera / HDFS + Ozone** (si temps)
- Pascal confirme : pas besoin de passer par Hive — Starburst se connecte directement au HMS (Hive Metastore) + HDFS/file system
- Hive trop lent, non utilisé comme moteur de requête
- Ozone : activé sur le cluster pour décharger les IOs S3 partagés — gardé dans le périmètre pour la phase de transition vers la future modern data platform

## Environnement et infrastructure

- **6 nœuds**, 12 vCPU, 64 Go RAM total (Starburst + service S3 + tout service annexe)
- **Full on-prem** — réseau de prod (seule infra disponible)
- Applications clientes (AIL) en dev, bases de données : éviter la prod Informix si possible — flux réseau à ouvrir vers plateforme dev/sud Cloudera
- ⚠️ Itérations en prod = latences attendues pour changements de drivers, configs, etc.

## Authentification et sécurité

- **LDAP** + **Keycloak** — client IDs en cours de demande (Starburst + service S3)
- **Kerberos** pour l'accès au cluster Cloudera
  - DigDash déjà connecté à Cloudera via Kerberos → récupérer les configs existantes
  - Nicolas Radija (Starburst) sera impliqué pour accélérer cette partie
- Point ouvert : service account Kerberos vs pass-through → à clarifier avec équipe Lionel

## Connecteurs clients

- AIL WinDev : connexion ODBC → composant de connexion WinDev à adapter → développeur AIL identifié chez IMSA
- DigDash : JDBC — connectivité indispensable
- Debiver : JDBC
- SAS Enterprise Guide / SAS BI : à raccrocher à la DataVirt
- RStudio : à valider

## Scénarios de test

- Pas encore identifiés côté IMSA → à construire par Nicolas/équipe (contact identifié pour les AIL)
- L'équipe IMSA travaille activement à l'identification des scénarios de test et use cases fonctionnels — travail mené en parallèle du déploiement, au compte-gouttes selon disponibilités
- Jeux de données synthétiques disponibles sur Starburst (TPCH, TPCDS) pour tests de volume
- Objectif end-to-end : outil client (DigDash ou SAS) → Starburst → source

## Timeline et prochaines étapes

- **Objectif** : fin juillet 2026 (ambitieux selon tous les participants)
- **1 semaine** d'install + **4 semaines** de POC = 5 semaines
- Thierry gère la prorogation de licence avant expiration des 4 semaines
- **Installation prise en charge par Clément (Sopra)** — Starburst intervient uniquement sur les phases complexes (Kerberos, connecteurs non standard, debug cluster)
- **Rythme de synchro : 2 points par semaine** Pascal ↔ Clément pour suivi de l'avancement
- Prochain point : **jeudi 19 juin, 14h–15h30** sur Teams — Pascal + Clément (+ Nicolas/Lionel en optionnel)
