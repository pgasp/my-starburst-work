# Retour sur les tests CI/CD GRC et amélioration Iceberg/Starburst

**Date :** 7 mai 2026  
**Compte :** CNAM  
**Organisateur :** BELLIL Antonio  

---

## Participants

- **Pascal Gasp** — Starburst, SA
- **BELLIL Antonio** — CNAM, organisateur
- **DOUILLET Alexandre** — CNAM
- **BERGER Christian** — CNAM, DDD (Data)
- **Mohamed Zahaf** — CNAM, ingénieur data (pipeline CI/CD GRC)
- **Véronique Resseguier** — CNAM, analytique / requêtes SQL
- **Kevin Velayoudame** — CNAM

---

## Actions

- **[Mohamed]** Continuer les tests CI/CD actuels et collecter les statistiques (durées d'exécution par étape, volumétrie des tables) — à partager avant le 5 juin
- **[Véronique]** ~~Envoyer les requêtes SQL du CU2 à Pascal~~ ✅ envoyées en fin de réunion
- **[Véronique / Christian]** Fournir les clés de partitionnement et index Oracle des tables cibles (ceux utilisés à l'époque dans Oracle)
- **[Antonio / Christian / Pascal]** ~~Coordonner la copie des fichiers et la transformation en Iceberg avec les bons partitionnements~~ → **Meeting "Configuration Iceberg en Prod Plt Data" fixé le 13 mai 2026, 14h30–15h30** — organisé par GRISEL Clément (CNAM/Evreux), avec BERGER Christian (CTI Saint-Étienne) et COCHET Benoît. Zoom.
- **[Pascal]** Analyser les requêtes SQL de Véronique, identifier les plans de requête, proposer les partitionnements Iceberg optimaux
- **[Pascal + Antonio]** Organiser une session de scoping le **5 juin, 11h–12h** — définir inputs/outputs, attentes de chacun, modèle itératif

---

## Résumé

Réunion de bilan sur l'avancement des tests CI/CD GRC de Mohamed et discussion sur la trajectoire de migration vers Iceberg/Starburst. Deux fils conducteurs : (1) l'état actuel du pipeline et les statistiques de performance, et (2) les prochaines étapes concrètes pour tester Iceberg avec les bonnes pratiques de partitionnement.

---

## Contexte plateforme (rappel)

- **JupyterHub** : Python/PySpark, 1 instance, ~64 GB mémoire — utilisé par Mohamed pour les traitements batch GRC
- **Starburst** : 5 workers × 15 CPU × 85 GB chacun — utilisé par Véronique pour les requêtes SQL analytiques
- **Pipeline CI/CD Mohamed** : 150 GB / 10 CPU, traitement par étapes (GitLab), scripts PySpark + SQL
- Plateforme décrite comme "init size", pas encore dimensionnée production

---

## Point sur les tests CI/CD GRC (Mohamed)

- Mohamed est encore dans la **première partie** de ses tests — n'a pas encore tout passé jusqu'au bout
- Souhaite faire passer des étapes plus robustes, notamment les modèles les plus complexes, pour évaluer où ça bloque
- Traite la population complète (pas un échantillon), par curiosité et pour prouver les limites actuelles
- Les tests sont lents mais avancent — collecte en cours de statistiques (durées, volumétries)
- **Point critique :** les données S3 sont partitionnées par **"miam"** (mauvais choix) au lieu du **champ date** utilisé dans Oracle → cause des problèmes mémoire sur les jointures et scans de tables larges

---

## Diagnostic : problème de partitionnement

Pascal a identifié la cause principale des ralentissements et OOM :

- Dans Oracle, la partition était sur un **champ daté** (mois) — performant pour les filtres
- Dans le lac S3 actuel, la partition a été faite sur "miam" — ne correspond pas aux patterns de requêtage → Starburst/Spark brasse tout le dataset
- **Solution Iceberg** : repartitionner sur la date, sans avoir à tout réécrire (Iceberg permet de changer le schéma de partitionnement à la volée)
- Véronique a confirmé retrouver le même type de problème qu'elle connaissait avec Oracle

---

## Plan d'action — Migration vers Iceberg

**Approche retenue :** double commande — ne pas disrupter le pipeline existant de Mohamed, travailler en parallèle sur une copie des données en Iceberg pour valider les gains.

**Étape 1 — Collecte d'informations (avant 5 juin)**
- Mohamed fournit statistiques actuelles (temps d'exécution, tables, volumétries)
- Véronique fournit clés de partitionnement + index Oracle des tables cibles (ce qui existait à l'époque)
- Véronique envoie les requêtes SQL pures (SELECT...) pour les use cases cibles

**Étape 2 — Transformation en Iceberg (DDD + Pascal)**
- Christian copie les fichiers et transforme les tables en Iceberg avec les bons partitionnements
- Pascal contribue à définir les partitionnements optimaux à partir de l'analyse des requêtes
- Commande type dans Starburst : `CREATE TABLE iceberg... AS SELECT * FROM source` (CTAS)

**Étape 3 — Validation (session scoping + itérations)**
- Rejeu des requêtes SQL de Véronique sur les tables Iceberg
- Comparaison des performances : pipeline actuel vs. Iceberg avec bonnes partitions
- Modèle itératif : première version → validation → ajustements

**Ce qu'on ne touche pas (pour l'instant) :** pipeline Spark de Mohamed — on ne casse pas la chaîne existante.

---

## Accès Pascal à la plateforme

- Pascal **n'a pas d'accès direct** à la plateforme CNAM
- Mode opératoire : Christian copie les fichiers/données et les met à disposition, Pascal travaille dessus (comme lors de la session précédente avec Christian)
- Si besoin d'accès admin ponctuel : Pascal + Christian + DGT peuvent se coordonner directement

---

## Prochaine réunion

**Date :** 5 juin 2026, 11h–12h  
**Objet :** Session de scoping — définir concrètement les tables cibles, inputs/outputs, expectations, modèle itératif  
**Participants prévus :** Antonio, Pascal, consultant Starburst (à confirmer), Mohamed, Véronique, Christian  
**Pré-requis :** statistiques CI/CD de Mohamed + requêtes SQL + partitionnements Oracle de Véronique/Christian
