**Attendees:**
- Badaoui Oussama — Clariane (équipe data, porte la vision et la plupart des questions)
- Simon Dame — Clariane (question environnements prod / hors prod)
- Farid Slaim — Clariane, externe (question lineage Airflow)
- Un Mathieu de Claranet (Mathieu Delon ou Mathieu Demousselle : non identifiable dans le transcript) — auteur de la démo Claranet précédente
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SA
- Invités sans présence confirmée dans le transcript : Michael Woods, Michaël Burtin, Alexandre Montgomery (externe) côté Clariane ; Jean-Christophe Rouillier, Justine Delabre, Quentin Mase, Vincent Damiens côté Claranet. Oussama parle des « quatre de l'équipe Clariane » présents.

**Action Items:**
- Pascal à envoyer les références de collecteurs OpenLineage open source (Marquez…)
- Pascal à transmettre à Claranet l'outillage de déploiement des politiques de sécurité en YAML (BIAC as code) pour les environnements Clariane
- Pascal à proposer une session de travail sur la méthodologie « couche Gold en vues sécurisées » et le choix DEFINER / INVOKER pour la propagation des droits
- Clariane (Oussama) à vérifier l'existence d'un collecteur OpenLineage côté outil de restitution
- Thierry à répondre sur la possibilité d'obtenir le serveur MCP seul (niveau de licence différent de l'actuel)
- Clariane / Claranet : mise à disposition de l'environnement Starburst de Clariane (espérée avant la fin de l'année), préalable aux workshops
- Restent ouverts : glossaire métier (cité par Oussama, non traité) ; décision Starburst bronze seul vs bronze + silver/gold ; instance unique partagée entre filiales (décision de l'équipe d'architecture Clariane)

**Meeting Summary:**
- Projet : Data Platform (Lakehouse Groupe Clariane, intégré par Claranet)
- Objectif : compléter la démo Claranet du 23/10 sur les Data Products, la gouvernance et le lineage
- Question d'architecture de Clariane : garder Starburst pour la seule couche bronze et faire silver/gold dans l'outil de restitution (« Fonderie » dans le transcript, a priori Palantir Foundry — inférence), ou y garder la couche silver. Les capacités de gouvernance de Starburst servent à trancher
- Pas de data catalogue chez Clariane ; idée d'un catalogue maison bâti sur l'outil de restitution. Pascal : Starburst n'est pas un data catalogue mais une source de vérité pour en alimenter un
- Instance partagée : selon Oussama, les filiales des autres pays viendraient sur la même instance (pas encore tranché)
- IA / agentique : l'outil de restitution a déjà des agents. Les fonctions IA et le serveur MCP ne font pas partie de la licence Clariane ; pas de besoin identifié aujourd'hui
- Démo gouvernance : profils analyste région et data steward, filtre de lignes FR, masques par colonne, assignation de rôles à des groupes ou à un utilisateur. Primitives jugées identiques à celles de leur outil de restitution
- Groupes : aujourd'hui locaux à l'outil de restitution, générés depuis le référentiel employés (codes emploi) avec une part manuelle ; Clariane veut passer à l'AD
- Ingestion : Starburst n'ingère pas (pas de CDC aujourd'hui) ; recommandation de migrer le schéma Oracle central en Iceberg (zone brute) et d'orchestrer des CTAS / INSERT SELECT avec Airflow (+ dbt), hors activité opérationnelle
- Lineage : Starburst émet des événements OpenLineage sans tableau de bord ; un collecteur central réconcilie Starburst, Airflow et dbt. Il faut combiner les sources
- Environnements : environ 13 environnements aujourd'hui, livraison manuelle ; cible Starburst hors prod + prod, tout scriptable (catalogues, vues, Data Products YAML, politiques YAML via API)

---------

# Session Starburst Clariane — Data Products, gouvernance et lineage

**Projet : Data Platform** (« data plateforme » côté Clariane ; « projet Lakehouse Groupe » côté Claranet).

Lundi 9 nov. 2026, 16 h-17 h 12 (visio). Session demandée en complément de la présentation Claranet, où la partie Data Products / lineage n'avait pas pu être montrée. Clariane n'a pas encore son environnement Starburst : « tout ce qu'on pose, ce sont des questions qu'on se pose vraiment » (Oussama).

## Attentes de Clariane

Oussama : maintenant que la data plateforme se précise, la question est de savoir si Starburst sert uniquement à la couche bronze, la couche silver/gold étant portée par leur outil de restitution (« Fonderie »), ou si la couche silver reste dans Starburst. Les éléments de gouvernance disponibles dans Starburst aideront à trancher : data lineage, glossaire, gestion des accès, accès aux données sensibles. Ils n'avaient eu qu'une présentation rapide au tout début du projet.

Thierry a demandé s'il y aurait plus tard des Starburst dans les filiales et des échanges de Data Products entre elles. Oussama (en précisant que c'est l'équipe d'architecture qui décide) : ce qui leur a été présenté est une instance unique, partagée, alimentée par les données de tous les pays. Pascal a rappelé qu'il faudra alors veiller à l'isolation entre entités (« que l'un ne cannibalise pas l'autre »).

## Positionnement Starburst

- Starburst comme passerelle d'accès unique à la donnée, en SQL, quel que soit le stockage ; compatible Iceberg / Delta et architecture médaillon.
- Pas un data catalogue : métastore et métadonnées techniques, mais pas la documentation au sens catalogue. Source de vérité pour un catalogue tiers. Clariane n'a pas de catalogue ; l'idée est d'en construire un « fait maison » sur l'outil de restitution.
- Trajectoire proposée : couche d'abstraction SQL, puis couche sémantique d'objets métiers en **vues** (découplage du stockage), puis Data Products = regroupement d'objets métiers cohérents (« urbanisation du SI data »). Oussama : « on appelle ça une ontologie ».
- Couche Gold : uniquement des vues métiers, matérialisées au cas par cas pour la performance (Iceberg sur S3) ; silver persistée.

## IA et licence

Pascal a présenté l'agentique (modèles BYOM, agents sur Data Products, serveur MCP), puis précisé que ces fonctions relèvent d'une licence différente que Clariane n'a pas (ni les fonctions IA, ni le serveur MCP). Thierry : niveau de licence différent, avec la finance associée ; la demande initiale portait sur la fédération. Oussama : l'outil de restitution a déjà des agents (dev, interrogation de la donnée) ; pas de besoin identifié aujourd'hui. Il a demandé si le serveur MCP peut être obtenu seul : renvoyé à Thierry, « dans un deuxième temps ».

Intérêt exprimé par Oussama : l'équipe se divise en data engineers et analystes ; les analystes, sur l'outil de restitution, trouveraient dans les Data Products le lien qui leur manque (« quelles données je dois utiliser »).

## Démo gouvernance

Sur le lab Starburst, avec des données fictives Clariane : deux silos, profils data steward et analyste région.
- Filtre de lignes : l'analyste ne voit que les résidents FR ; le profil admin voit tous les pays.
- Masquage par colonne (date de naissance, identité), plusieurs politiques possibles.
- Rôles assignés à des groupes ou à un utilisateur ; privilèges jusqu'à la colonne, et sur des emplacements de stockage S3.
- Oussama : « ce sont les mêmes primitives qu'on a côté Fonderie, donc ça nous parle ».

**Groupes / AD** : aujourd'hui les groupes sont locaux à l'outil de restitution, générés automatiquement depuis le référentiel employés (codes emploi), mais sans couvrir 100 % du périmètre, d'où beaucoup de manuel. Ils ont parlé le matin même avec Simon de basculer sur l'AD.

**Propagation des masques** (question d'Oussama : un masque posé sur la table source se propage-t-il à un objet dérivé ?) : cela dépend du mode de sécurité de la vue. INVOKER propage les droits de l'utilisateur sur les sources (la requête échoue s'il n'a pas droit à la table sous-jacente) ; DEFINER utilise ceux du créateur. Recommandation de Pascal : une couche de vues sécurisées (données exclues ou désensibilisées), en DEFINER, avec la politique de sécurité posée sur ces vues. Il faut choisir un parti pris ; session de travail proposée.

## Data Products

Démonstration : création d'un dataset à partir d'une requête (vue), rattachement à un Data Product, matérialisation possible sans changer le nom consommé, documentation du dataset et de chaque colonne, règles métier et documentation en texte, exemples de requêtes. Physiquement : un catalogue, un schéma par Data Product, des vues. Génération de documentation par LLM mentionnée (fonction IA, hors licence actuelle).

## Ingestion et architecture cible

Aujourd'hui (Oussama) : un ETL extrait chaque nuit un delta des bases opérationnelles vers un schéma d'entrée (« SAS ») d'une base Oracle centrale, puis transforme de schéma en schéma jusqu'à la couche Gold. Cet ETL sera décommissionné avec la data plateforme. Cible : Airflow + dbt.

Pascal :
- éviter de brancher l'analytique directement sur les bases opérationnelles (requêtes parallélisées qui chargent la base source) ;
- « quick win » : basculer la base Oracle en Iceberg (zone brute), puis rejouer les transformations sur Iceberg ;
- Starburst n'alimente pas seul (pas de CDC aujourd'hui) : extraction de nuit par `CREATE TABLE AS SELECT` / `INSERT … SELECT` filtré sur les modifications, orchestrée par Airflow, hors activité opérationnelle ;
- retour d'expérience Claranet : sortie d'une base Postgres analytique vers S3, avec gain de performance.

Volumétrie (Oussama) : pas de table au milliard de lignes, mais l'ensemble des systèmes pourrait l'atteindre.

## Lineage

Starburst fournit les événements de lineage au format OpenLineage (requêtes, tables, colonnes, jointures), pas de tableau de bord : un collecteur (ex. Marquez) les réconcilie avec ceux des autres moteurs. Oussama : il faut avoir le collecteur côté outil de restitution, à vérifier. Pascal enverra des références de collecteurs.

Farid : la présentation Claranet se concentrait sur le lineage Airflow ; faut-il tout faire dans Starburst ? Pascal : combiner les deux. Ce qui est calculé hors de Starburst (Airflow, dbt) échappe à son lineage ; Airflow et dbt ont aussi des fournisseurs OpenLineage. Starburst est un fournisseur d'événements, pas le collecteur principal.

## Environnements et livraison

Simon : environ 13 environnements aujourd'hui, livraison assez manuelle, sources hors prod et prod. Pascal : un Starburst hors prod et un Starburst prod ; tout est pilotable par script — `CREATE CATALOG`, création de vues en SQL, Data Products en YAML, politiques de sécurité en YAML via l'API — donc versionnable et déployable en CI. Pascal donnera à Claranet le code de déploiement des politiques.

## Suite

- Pascal ouvert à des workshops en présentiel ; l'équipe est à Lyon (moitié de l'équipe à Paris).
- Passer par Claranet, interlocuteur privilégié de Clariane, pour solliciter Starburst.
- Clariane attend son environnement Starburst, promis avant la fin de l'année, pour manipuler l'outil.
