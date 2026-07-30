# Call Sizing — France Travail
_2026-07-22_

## Attendees
- Pascal Gasp (SA South EMEA, Starburst)
- Thierry Salmon-Legagneur (AE, Starburst)
- Guillaume Brisard (France Travail)
- _(Benoît et Agathe excusés)_

## Action Items

- [ ] **Guillaume** — Renvoyer le questionnaire sizing complété à Pascal (via Sacha — ASAP)
- [ ] **Pascal** — Envoyer le questionnaire cartographie Cloudera à Guillaume
- [ ] **Pascal** — Produire estimation sizing (2 scénarios : questionnaire + Cloudera mapping) → livrer fin de semaine
- [ ] **Pascal** — Envoyer slides + note technique SAS connector à Guillaume
- [ ] **Pascal** — Confirmer avec Agathe la date de clôture budgétaire (était octobre, maintenant incertaine)

## Meeting Summary

- Guillaume seul — Benoît et Agathe absents
- Questionnaire sizing envoyé par Guillaume mais non reçu par Pascal → à renvoyer via Sacha
- **Roadmap France Travail** : MVP open source en cours (fin 2026), Starburst envisagé pour 2027
- Infrastructure Cloudera actuelle partagée : 18-20 workers C, 512 Go RAM / 64 vCPU par nœud
- Sizing approach : Pascal fera 2 estimations (questionnaire + Cloudera) et mergera les deux
- **Nouveau sujet** : Netezza en cours de remplacement → workloads additionnels à intégrer au sizing
- **Nouveau sujet** : SAS connector Starburst présenté → Guillaume intéressé, à approfondir
- Budget : timeline incertaine (n'est plus octobre) — Agathe à confirmer

---

## Contexte technique détaillé

### Roadmap France Travail — Architecture cible

Guillaume a présenté la trajectory en 2 phases :

**Phase 1 — MVP open source (fin 2026)**
Socle minimum pour démarrer un premier use case data mesh :
- **S3** — object storage
- **Polaris** — Iceberg REST catalog (metastore)
- **OPA** — access control
- **Keycloak** — SSO/IAM
- **Trino** — query engine

Philosophie : partir open source pour monter en maturité sans engagement commercial ; valider l'architecture avant de choisir un éditeur payant. Même approche pour le data catalog (Open Metadata en test).

**Phase 2 — 2027 avec éditeur**
Si le MVP valide le design, France Travail envisage de passer sur Starburst pour le moteur. Guillaume a indiqué que l'objectif est d'avoir une architecture "plug-and-play" permettant de brancher n'importe quel moteur SQL (on-prem ou cloud) sur le même socle Polaris + OPA.

---

### Infrastructure Cloudera actuelle

| Paramètre | Valeur |
|---|---|
| Nb workers (prod) | 18-20 (C Workers) |
| RAM / worker | 512 Go |
| vCPU / worker | 64 |
| Composants actifs | HDFS, YARN, Hive/HMS, Impala |
| Workloads supplémentaires | Netezza (en cours de remplacement), SAS files (potentiel) |

Guillaume a confirmé qu'ils s'attendent à utiliser **significativement moins de ressources** qu'aujourd'hui grâce à la performance Trino/Starburst vs Impala.

---

### Sizing — éléments collectés en séance

_Guillaume n'avait pas le questionnaire mais a fourni les éléments suivants à la volée :_

- **Charge pic** : ~200 requêtes/minute
- **Temps de réponse attendu** : 5-30 secondes (analytics interactif)
- **Profil utilisateurs** : ETL + Analytics (les deux)
- **Taille données / requête** : à confirmer via questionnaire
- **Déploiement cible** : on-prem (pas de contrainte cloud pour la phase initiale)

**Recommandation Pascal sur le sizing nœuds :**
- Nœuds 32 vCPU recommandés (max K8s par nœud pour Starburst)
- RAM : 128-256 Go
- Nœuds plus petits (16 vCPU) = plus de trafic réseau = overhead → à éviter

---

### Architecture data — Discussion catalog

Clarification importante faite en séance sur les 2 niveaux de catalogue :

| Niveau | Composant | Rôle |
|---|---|---|
| Metadata catalog (metastore) | **Polaris** | Catalogue Iceberg, remplace HMS |
| Data catalog | **Open Metadata** | Documentation, data products, lineage |

**Flux cible** :
```
Open Metadata (documentation/data products)
    → synchronise vers Starburst (descriptions)
    → Starburst utilise Polaris pour les métadonnées Iceberg
    → Starburst compute sur les fichiers S3
```

Guillaume a confirmé qu'ils utilisent déjà Open Metadata synchronisé avec Starburst.

---

### Licences Starburst — Questions Guillaume

Guillaume a posé des questions sur la modularité de la licence. Points clarifiés :

- **2 licences** : Enterprise (tout Starburst sauf AI) et Elite (+ AIDA, MCP server, AI Agent)
- **WarpSpeed** : inclus en Enterprise
- **Stargate** : inclus en Enterprise
- **AIDA / MCP / AI SQL** : Elite uniquement
- **Starburst Catalog** : optionnel, non bundlé automatiquement — si Polaris utilisé, pas besoin
- **Control Plane** : nouveau composant multi-cluster, optionnel, compris dans la licence
- **Modèle de prix** : vCPU/an — pas de dépendances cachées entre composants

---

### SAS connector — Nouveau sujet

Pascal a présenté le use case SAS migration :

**Problème** : France Travail possède probablement des scripts SAS + fichiers SAS (shadow IT) et envisage de migrer SAS Server.

**Solution Starburst** :
1. Connector SAS natif Starburst → lit directement les fichiers SAS comme des tables
2. Permet de décommissionner le serveur SAS sans toucher aux scripts dans un premier temps
3. Path de migration : SAS scripts → addressent Starburst au lieu du serveur SAS → progressivement réécrits en Python/R/API

Guillaume a trouvé le sujet intéressant mais manque de visibilité sur le périmètre SAS chez France Travail. À approfondir avec les équipes concernées.

---

### Netezza — Workloads additionnels

Guillaume a confirmé qu'un remplacement Netezza est en cours. Les traitements Netezza seront également absorbés par la plateforme → à intégrer dans l'estimation de charge totale.

---

### Prochaines étapes

1. Guillaume renvoie questionnaire sizing (via Sacha) → ASAP
2. Pascal envoie questionnaire cartographie Cloudera
3. Pascal produit sizing estimation fin de semaine (2 scénarios mergés)
4. Pascal envoie note technique + slides SAS connector
5. Guillaume consulte Agathe sur le calendrier budgétaire
6. Prochain rendez-vous estimé : octobre 2026 (à confirmer)
