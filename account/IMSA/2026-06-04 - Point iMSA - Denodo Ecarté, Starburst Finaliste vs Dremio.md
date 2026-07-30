# Point iMSA — Denodo Écarté, Starburst Finaliste vs Dremio

*4 juin 2026*

## Attendees

- Pascal Gasp
- Thierry Salmon-Legagneur — AE Starburst
- Paul Huynh — Sopra Steria

---

## Action Items

- **Thierry** — Rappeler Paul rapidement pour débloquer le processus de licence POC (urgent)
- **Pascal** — Fournir document d'architecture : prérequis minimal, sizing Starburst, dimensionnement des pods (début/milieu semaine prochaine)
- **Pascal** — Envoyer liste complète des images Docker et charts Helm pour l'artifactory (début semaine prochaine, critique pour air gap)
- **Pascal + Paul** — Définir périmètre minimal de test : connectivité mono-source, fédération 3 sources, workload management, push-down
- **Clément Boulay + Paul** — Installation K8s et configuration technique du cluster MSA
- **Paul** — Continuer à obtenir les cas d'usage métier auprès des équipes MSA
- **Paul** — Peupler l'artifactory avec les images et charts (processus de promotion air gap)

---

## Meeting Summary

- Denodo écarté définitivement — coût 2× Starburst ; veto du patron de la data devant toute l'équipe lors de la restitution financière. POC Denodo en cours stoppé immédiatement.
- Starburst position de leader vs Dremio. L'équipe MSA a exprimé à l'unanimité sa préférence pour Starburst après l'élimination de Denodo.
- POC Starburst : 5-6 semaines, axé sur connectivité et intégration (pas performance — stockage S3 indisponible, Ceph FS utilisé en plan B).
- Infrastructure K8s contrainte : 6 workers × 12 vCPU × 64 Go RAM, ressources finies non extensibles.
- Environnement air gap via artifactory — processus de promotion complexe, bloquant pour le démarrage.
- Risque principal : absence de cas d'usage métier définis (Paul travaille dessus depuis 3 mois sans succès). Pascal réticent à engager le POC sans scope face à un compétiteur actif.
- COGE (CODIR MSA) a déjà validé le budget pour démarrer la plateforme — engagement commercial suit validation du POC.
- Lead bonus : AIFE (Agence pour l'Informatique Financière de l'État, pétaoctets) remet en cause sa solution actuelle — Paul en discussion avec leurs architectes.

---

## Pourquoi Denodo Éliminé

| Problème | Détail |
|---|---|
| Version Team insuffisante | Limitée à 25 TB/an de traitement — MSA traite des centaines de Go/jour ou semaine |
| Version HA requise | Seule version viable (support Presto, intégration catalogue) |
| Prix HA | = 2× Starburst — découvert tardivement après plusieurs allers-retours |
| Veto data chief | Patron de la cellule data a bloqué devant toute l'équipe à la restitution financière |
| Décision irrévocable | Arrêt POC Denodo immédiat malgré POC déjà en cours |

---

## Pourquoi Starburst Préféré vs Dremio

- Modèle vCPU fixe vs Dremio à l'usage → visibilité budgétaire critique pour MSA
- MSA a une expérience difficile avec SAP → méfiance sur le rachat de Dremio par SAP
- Starburst gère mieux les ressources que Dremio (tests réalisés chez Lucine)
- Moteur open source Apache Trino (Iceberg, Polaris) vs propriétaire Dremio
- Parité fonctionnelle assumée entre les 3 solutions pour les besoins MSA → différenciation sur prix et fiabilité

---

## Architecture Technique POC

### Sources de données

| Source | Type | Notes |
|---|---|---|
| Hive / CDP Cloudera | Data lake, ORC | HMS à connecter |
| Oracle | Relationnel | Versions 12-19 |
| PostgreSQL | Relationnel | |
| Informix | Relationnel | |

### Clients BI

| Client  | Notes                  |
| ------- | ---------------------- |
| DigDash | Principal outil BI MSA |
| SAS BI  | En parallèle           |

### Infrastructure Kubernetes

- **Workers** : 6 × 12 vCPU × 64 Go RAM — ressources finies, non extensibles
- **Stockage** : Ceph FS avec PVC de faible performance (Storage Grid S3 non prêt à temps)
- **Environnement** : Air gap — promotion via artifactory (liste complète images Docker + Helm charts requise)
- **Métastore** : HMS (Hive Metastore)

---

## Périmètre POC

### Phase 1 — Connectivité (priorité immédiate)

- Accrochage mono-source sans croisement : Oracle, PostgreSQL, Hive, Informix
- Validation clients : Qlik Dash, SAS BI
- Ouvertures de flux réseau à confirmer entre composants
- Configuration HMS à paramétrer

### Phase 2 — Fonctionnalités avancées (dépend use cases métier)

- Push-down query optimization
- Workload management avec priorisation des jobs
- Fédération multi-sources (3 sources minimum)

### Hors scope POC

- **Performance** : S3 non disponible, Ceph FS sous-performant → performance non critère de validation

---

## Risques

| Risque | Criticité | Mitigation |
|---|---|---|
| Pas de cas d'usage métier définis (3 mois d'attente) | Élevée | Scope minimal technique acceptable ; Phase 1 indépendante des use cases |
| Air gap + artifactory = délai de démarrage | Élevée | Liste artefacts à envoyer début semaine prochaine |
| Ressources K8s limitées (6 workers, non extensibles) | Moyenne | Sizing à adapter dans le document d'archi |
| Décisions MSA imprévisibles (Paul "surpris", "déconcerté") | Moyenne | Maintenir cadence de contact, ne pas laisser de vide |
| Intégration Kerberos/Hadoop | Faible | Pas de Denodo → problème Presto/Kerberos évité |

---

## Organisation MSA

| Entité | Localisation | Rôle |
|---|---|---|
| Cellule data | Montauban | Décisions techniques, lieu de rencontre si physique |
| Architecte 1 | Lille | Architecture technique |
| Architecte 2 | Montauban | Architecture technique |
| Direction data | Bobigny | Validation stratégique et budgétaire (COGE) |
| Patron de la data | — | Pouvoir de veto, a bloqué Denodo |

**Clément Boulay** : officie à la CNAM, connaît bien Starburst, accompagne Paul sur la configuration technique K8s du POC MSA.

---

## Contact Paul Huynh

- **Coordonnées directes** : disponibles — ne pas enregistrer dans le CRM Starburst (demande explicite de Paul)
- Usage : urgences uniquement (déblocage licence, liste artefacts)

---

## Opportunité Bonus — AIFE

- AIFE (Agence pour l'Informatique Financière de l'État) : plusieurs pétaoctets de données
- Remet actuellement en cause sa solution actuelle
- Paul en discussion avec leurs architectes — pourrait revenir vers Starburst
- Thierry fortement intéressé
