**Attendees:**
- Pascal Gasp — Starburst, SA
- Christophe Xavier — Starburst, AE
- HAMDOUNI El Bachir — Harmonie Mutuelle, Lead technique data
- Mathieu (WINGEL) — Harmonie Mutuelle *(mentionné à l'ouverture, présence non confirmée dans le transcript)*

**Action Items:**
- Pascal Gasp to envoyer les slides à El Bachir : deck OLAP use case WarpSpeed sizing + deck nouveautés v4.8.0

**Meeting Summary:**
- Contexte : une précédente présentation avait eu lieu avec Gilles/Franck — audience non ciblée, Franck en pushback car décision Pinot déjà prise par sa direction (compromis politique, pas technique)
- Bachir est sceptique sur Pinot : "c'est une connerie", ils ont déjà ESBASE et SSAS en boutique, ajouter un troisième OLAP est questionnable
- Pascal a présenté un sizing WarpSpeed pour le use case OLAP : cluster M, 9 workers × 32 vCPU / 128 GB RAM = 320 vCPU — Bachir a challengé en rappelant que la donnée compressée (Parquet ~1:10) tient en RAM
- WarpSpeed expliqué en détail : indexation des splits (pas des requêtes complètes), cache NVMe, flush index sur S3 à chaque scale down, Lucene pour les LIKE
- Leur SAN "dépote" → compatible avec les besoins NVMe de WarpSpeed
- Plan convergé : (1) mise à jour Starburst sur hors-prod, (2) test vanilla sur leurs requêtes existantes + tableau de bord Super 7, (3) activation WarpSpeed sur même infra pour mesure comparative, pas d'infra supplémentaire nécessaire pour le test
- Discussion data modeling : Bachir alerte sur le danger du lift & shift BO → Super 7 sans refonte du modèle de données — pré-agrégation, dénormalisation, jointures anticipées indispensables
- Pascal défend la valeur de mettre la logique métier dans la plateforme (pas dans l'UI) pour éviter la dépendance à un outil front

*(No Chorus recording — appel Zoom direct)*

---------

# Harmonie Mutuelle — OLAP Use Case WarpSpeed Sizing

Mardi, 01 Jul 26

## Contexte — Pinot vs Starburst

Une présentation avait eu lieu avec Franck (directeur de Sébastien) et une équipe élargie. Résultat :
- Sébastien (lead du sujet Pinot) + Pierre Centran + Thibault Marma présents
- Franck = décideur qui a maintenu Pinot (décision politique, pas technique — StarTree n'a pas répondu, benchmarks Pinot pas convaincants non plus)
- Bachir n'avait pas été informé de cette réunion
- Harmonie a déjà **ESBASE** et **SSAS** (Microsoft) comme bases OLAP — un troisième composant interroge

**Position Bachir :** le cas d'usage n'est peut-être pas assez mûr, et le coût opérationnel d'ajouter Pinot n'est pas pris en compte par les études. Les données sont déjà dans Starburst → POC possible sans infrastructure supplémentaire dans un premier temps.

## Sizing WarpSpeed (Pascal)

| Paramètre | Valeur | Source |
|---|---|---|
| Utilisateurs simultanés | 3–4 | Harmonie Mutuelle |
| Volume total dataset | 2 TB non compressé (3 ans d'historique) | Harmonie Mutuelle |
| Croissance | +20 GB/mois | Harmonie Mutuelle |
| Données brassées par requête | 1–5% (hypothèse) | Pascal — extrapolation |
| Config sizing proposée | 9 workers × 32 vCPU / 128 GB RAM | Pascal — cluster type M |
| **Total vCPU** | **320 vCPU** | |
| **Total RAM** | **1,15 TB** | |

**Challenge Bachir :**
- 2 TB non compressé → ~200 GB compressé en Parquet (ratio 1:10 observé chez HM)
- La totalité des données tiendrait en RAM → NVMe non indispensable dans un premier temps
- La souscription actuelle HM = **216 vCPU** pour beaucoup plus de workloads → 320 vCPU pour 2 TB semble sur-dimensionné
- Le pricing évoqué : ~127K/an pour 320 vCPU Elite vs 70K actuel

**Conclusion sizing :**
- Pascal reconnaît que la nature des requêtes (sélectivité réelle) est la grande inconnue
- Le POC permettra de calibrer → approche "taille max d'abord, on descend ensuite"
- La RAM sera l'axe à challenger en premier (pas le vCPU) une fois les requêtes connues

## WarpSpeed — Architecture et Fonctionnement

- **Couche d'accélération** sur les fichiers Iceberg/Delta (lecture seule — ne remplace pas le stockage S3)
- Chaque worker dispose d'un SSD NVMe attaché
- Le cost based optimizer découpe la requête en **splits** → WarpSpeed indexe les splits (pas la requête complète) → réutilisabilité des index sur des requêtes partiellement similaires
- **Lucene embarqué** pour la gestion des LIKE et full-text
- **Flush index → S3** à chaque scale down → pas de perte d'index lors du scale up/down
- Rafraîchissement automatique (progressif, basé sur l'usage)
- **Gain annoncé** : ~40% de performance en moins de compute vs Starburst vanilla

**SAN Harmonie Mutuelle** : performant selon Bachir → à qualifier pour compatibilité NVMe (attaché ou non)

## Plan d'Expérimentation Convergé

1. **Mise à jour Starburst** vers une version plus récente (hors-prod)
2. **Étalonnage vanilla** : brancher les données existantes, laisser les équipes construire leurs tableaux de bord Super 7, mesurer les temps de réponse
3. **Activation WarpSpeed** sur la même infra hors-prod (provisionnement de disques SSD si besoin) → mesure comparative
4. **Décision** basée sur les métriques réelles — pas d'infrastructure supplémentaire requise pour la phase test

## Discussion Data Modeling (Super 7 / Business Objects)

Bachir alerte sur les risques du lift & shift BO → Super 7 :

- BO a une notion d'**univers** avec logique métier embarquée dans l'UI → Super 7 n'a pas cette notion
- Si la logique métier reste dans l'UI, elle doit être re-portée à chaque changement de front → dette technique
- **Ce qu'il faut faire** : pré-agréger, dénormaliser, anticiper les jointures — construire le modèle de données pour l'OLAP avant de brancher l'outil
- Pascal : mettre la logique dans la plateforme (Data Products / vues Starburst) plutôt que dans Super 7 → meilleure résilience au changement de front
- Bachir complètement d'accord — les équipes ont déjà été alertées, c'est en cours de prise de conscience

**Super 7 (Superset)** : génère du SQL pur, cache Redis intégré pour la navigation (évite de rejouer 50k fois la même requête), donc WarpSpeed n'est sollicité que sur les vraies nouvelles requêtes.

## Slides Demandées par Bachir

Bachir demande à recevoir :
- Le deck OLAP use case WarpSpeed sizing (cette session)
- Le deck nouveautés v4.8.0 / Elite / Agentique (session précédente avec Gilles, Bachir absent)
- Option : session dédiée si besoin d'explications supplémentaires
