# INCA — Context
_Consolidé : 2026-10-13 — 8 fichiers traités_

## Résumé Exécutif
> **Mise à jour 2026-10-19** — Call PRA avec Claranet : **option B impossible** (espace de noms S3 OVH global). Claranet propose au client un **bucket OVH 3-AZ** (le client y est favorable, budget à valider) ; l'option C (réécriture Spark) est documentée en alternative. Adoption : ouverture aux utilisateurs INCA visée déc.–janv. (probablement 2027). **Risque relation** : retour négatif d'un interlocuteur INCA dans l'enquête de satisfaction (« engagements non tenus »). → [[2026-10-19 - Point PRA S3 avec Claranet.md]]

Client actif (SEP), ARR $88,000, contrat jusqu'au 14 jan. 2029. Déploiement guidé via Claranet depuis mars 2026 ; dernier point d'onboarding le 07/05/2026 (timeline étendue fin mai, retard lié à Kerberos). Nouveau sujet ouvert le 09/10/2026 par Claranet : **PRA du Data Lake Iceberg** (noms de buckets S3 OVH en dur, risque en cas de bascule de site) — réponse envoyée le 13/10, échange de 30 min proposé. Aucune note sur l'onboarding entre mai et octobre. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[INCA.md]]
- **ARR** : $88,000 → [[INCA.md]]
- **Fin contrat** : 14 jan. 2029 → [[INCA.md]]
- **SFDC** : [INCA by Claranet](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000GtVZpYAN/view) → [[INCA.md]]

## Dernière interaction
- 2026-10-19 — [[2026-10-19 - Point PRA S3 avec Claranet.md]] — call PRA S3 (Mathieu Demousselle, David Claude, Thierry)
- 2026-10-13 — [[2026-10-13 - PRA bucket S3 Iceberg.md]] — réponse de Pascal au mail Claranet « [INCa] PRA bucket S3 » (09/10, Mathieu Demousselle)
- Précédente : 2026-05-07 — [[2026-05-07 Starburst  INCA - Onboarding bi-weekly status call.md]]

## Open Action Items
- [x] **Pascal** — Deck client (options 1 réécriture Spark / 2 bucket 3-AZ + comparaison) envoyé à Mathieu et David le 19/10, en réponse au fil « [INCa] PRA bucket S3 » ✅
- [ ] **Claranet** — Fournir nombre de tables, volumétrie et version Spark/Iceberg (pour estimer l'effort de l'option 1) ; présenter les options à INCA → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- [ ] **Thierry** — Reprendre contact avec le sponsor INCA (novembre, au plus tard janvier) → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- [ ] **À clarifier** — Qui réalise le script Spark et quel effort → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- ~~Mathieu Demousselle (Claranet) — confirmer le créneau de l'échange PRA~~ ✅ tenu le 19/10 → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- Claranet — fournir topologie cible, mécanisme de réplication S3 OVH (même nom de bucket possible ?), metastore et sa réplication, RPO/RTO, configs où les buckets sont en dur → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- ~~Pascal Gasp — créer l'invitation une fois le créneau confirmé~~ ✅ call tenu le 19/10 → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- Statut non connu depuis le 07/05 : "Kumar Datla to create cleaned zip file removing Python environment and log files" → [[2026-05-07 Starburst  INCA - Onboarding bi-weekly status call.md]]

## Points de blocage
- Option B (même nom de bucket) **impossible** : l'espace de noms des buckets S3 OVH est global → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- Satisfaction client : un interlocuteur INCA estime que Starburst n'a pas tenu ses engagements → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- PRA : noms de buckets S3 renseignés en dur ; les chemins Iceberg sont absolus (metadata.json, manifests, metastore) → une copie vers un bucket de nom différent rend les tables inutilisables sans réécriture (`rewrite_table_path` + `register_table`) → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- Contrainte d'egress inter-sites OVH (identifiée en interne) — écarte une copie logique complète nocturne → [[2026-10-13 - PRA bucket S3 Iceberg.md]]

## Milestones
- Recette Iceberg et outils à finir à partir de novembre ; ouverture aux utilisateurs INCA visée déc. 2026 – janv. 2027 → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- Décision PRA (3-AZ ou réécriture Spark) côté INCA, budget 3-AZ à valider → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- "Lucie Canuet to prepare project change request extending deployment timeline to May 29th" → [[2026-05-07 Starburst  INCA - Onboarding bi-weekly status call.md]]
- Échange PRA Claranet/Starburst — ✅ tenu le 19/10 → [[2026-10-13 - PRA bucket S3 Iceberg.md]]

## Stack Technique
- Type de licence : Starburst Enterprise Platform (SEP) → [[INCA.md]]
- Déploiement guidé via Claranet — Kumar Datla OBE, Lucie Canuet PM → [[INCA.md]]
- Stockage : Data Lake Iceberg sur buckets S3 OVH — Roubaix (actif) → Gravelines (secours), réplication automatisée dans OVH ; HMS transposé par dump + substitution du nom de bucket → [[2026-10-19 - Point PRA S3 avec Claranet.md]] → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- Kerberos ENG-1682 ✅ résolu — ODBC v3 Linux générait tickets non-forwardables. INCA reste sur ODBC v2 → [[INCA.md]]
- "Kerberos authentication successfully deployed across both test and production environments" / "Catalog access configured - production has 2 catalogs, test environment has 1 catalog (data lake)" → [[2026-04-09 Starburst - INCA - Onboarding bi-weekly status call.md]]
- "SMDS schema data copy script from PostgreSQL to Iceberg requires review and updates for incremental data loading process." → [[2026-05-07 Starburst  INCA - Onboarding bi-weekly status call.md]]
- "BIAC deployment package contains unnecessary Python environment libraries increasing file size to 121MB; requires cleanup before production." → [[2026-05-07 Starburst  INCA - Onboarding bi-weekly status call.md]]
- Options PRA étudiées : (B) même nom de bucket + dump HMS + sync — privilégiée si OVH le permet ; (C) `rewrite_table_path` + `register_table` ; (A/A') copie logique nocturne via Starburst — écartée (complexité, egress). Roadmap à suivre : RM-1215 (clonage Iceberg, chemins relatifs), ENG-3862 (`BACKUP` Iceberg) → [[2026-10-13 - PRA bucket S3 Iceberg.md]]

## Matrice RACI locale
- Project Manager Starburst : Lucie Canuet → [[INCA.md]]
- Onboarding Engineer Starburst : Kumar Datla → [[INCA.md]]
- AE Starburst : Thierry Salmon-Legagneur → [[INCA.md]]
- SA Starburst : Pascal Gasp → [[INCA.md]]
- Service Delivery Manager Data & IA (Claranet) : Mathieu Demousselle — interlocuteur PRA → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- Claranet : David Claude (cc PRA ; présent au call du 07/05) → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
_(synthèse générée — à vérifier, si non vide)_

## Fichiers récents (30j)
- [[2026-10-13 - PRA bucket S3 Iceberg.md]]
