# INCA — Context
_Consolidé : 2026-11-03 — 2 fichiers traités_

## Résumé Exécutif
Client actif SEP (ARR $88,000, contrat jusqu'au 14 jan. 2029), déployé et hébergé via Claranet. Le sujet en cours est le PRA du Data Lake Iceberg : l'option « même nom de bucket » est impossible chez OVH, Claranet doit présenter au client le choix entre un bucket OVH 3-AZ et la réécriture Spark des chemins Iceberg. Un risque relationnel est signalé (retour négatif d'un interlocuteur INCA dans l'enquête de satisfaction). _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[INCA.md]]
- **ARR** : $88,000 → [[INCA.md]]
- **Fin** : 14 jan. 2029 — **Renouvellement** : Jan. 2029 → [[INCA.md]]
- **Opportunité** : [INCA by Claranet](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000GtVZpYAN/view) → [[INCA.md]]

## Dernière interaction
- 2026-10-19 — [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- "✅ (envoyé le 19/10) Pascal to envoyer à Claranet le support de la procédure de réécriture des chemins (option C) → deck client `2026-10-19 - PRA Iceberg - Options et comparaison - Claranet.pptx` (ne pas envoyer le deck d'enablement interne)"

## Open Action Items
- [ ] David / Mathieu to relire la procédure et revenir vers Pascal pour tout détail → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- [ ] Claranet to présenter les options au client (3-AZ vs réécriture Spark) — décision côté INCA, budget 3-AZ à valider → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- [ ] Thierry to reprendre contact avec le client (sponsor INCA) — pas d'urgence ; à caler à partir de novembre ou au plus tard en janvier → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- [ ] _À clarifier : qui réalise le script Spark (Claranet ou Starburst) et l'effort estimé (demande de Claranet : « une demi-heure ou 2 jours ? »)_ → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- [ ] Claranet — fournir les éléments de préparation (cf. § Questions envoyées) → [[2026-10-13 - PRA bucket S3 Iceberg.md]]

## Points de blocage
- "**Option B impossible** : l'espace de noms des buckets S3 OVH est **global** → pas de bucket de même nom sur deux sites" → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- "**Risque relation client** : dans l'enquête de satisfaction envoyée au client à la signature, un interlocuteur INCA (« Stéphane », à identifier) a indiqué que Starburst n'avait pas tenu ses engagements. Claranet relie ce retour à la période de flottement (Starburst ne reprenant pas le développement de scripts)." → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- "Risque : problème en cas d'incident ou de bascule sur l'un des sites." (noms de buckets renseignés en dur) → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- "Une copie bucket à bucket vers un nom différent donne des tables inutilisables côté PRA. Contrainte du format Iceberg, pas de Starburst." → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- "**Egress inter-sites** : contrainte identifiée par Pascal. Disqualifie la copie logique complète (A) dès que le volume est significatif" → [[2026-10-13 - PRA bucket S3 Iceberg.md]]

## Milestones
- "**Adoption** : les key users ont été mobilisés sur d'autres sujets (départs) ; recette Iceberg et outils à finir à partir de novembre ; ouverture aux utilisateurs INCA visée décembre-janvier, probablement après la fin d'année" → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- "Toute mise en œuvre passera d'abord par une validation interne de leur gouvernance IT (plusieurs semaines)" (option C) → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- Renouvellement : Jan. 2029 → [[INCA.md]]

## Stack Technique
- Type de licence : Starburst Enterprise Platform (SEP) → [[INCA.md]]
- Déploiement guidé via Claranet — Kumar Datla OBE, Lucie Canuet PM → [[INCA.md]]
- Stockage : Data Lake Iceberg sur buckets S3 OVH — Roubaix (actif) → Gravelines (secours), réplication automatisée dans OVH ; HMS transposé par dump + substitution du nom de bucket → [[2026-10-19 - Point PRA S3 avec Claranet.md]] → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- Kerberos ENG-1682 ✅ résolu — ODBC v3 Linux générait tickets non-forwardables. INCA reste sur ODBC v2 → [[INCA.md]]
- "Kerberos authentication successfully deployed across both test and production environments" / "Catalog access configured - production has 2 catalogs, test environment has 1 catalog (data lake)" → [[archive/2026-04-09 Starburst - INCA - Onboarding bi-weekly status call.md]]
- "SMDS schema data copy script from PostgreSQL to Iceberg requires review and updates for incremental data loading process." → [[archive/2026-05-07 Starburst  INCA - Onboarding bi-weekly status call.md]]
- "BIAC deployment package contains unnecessary Python environment libraries increasing file size to 121MB; requires cleanup before production." → [[archive/2026-05-07 Starburst  INCA - Onboarding bi-weekly status call.md]]
- Options PRA étudiées : (B) même nom de bucket + dump HMS + sync — privilégiée si OVH le permet ; (C) `rewrite_table_path` + `register_table` ; (A/A') copie logique nocturne via Starburst — écartée (complexité, egress). Roadmap à suivre : RM-1215 (clonage Iceberg, chemins relatifs), ENG-3862 (`BACKUP` Iceberg) → [[2026-10-13 - PRA bucket S3 Iceberg.md]] _(obsolète — voir [[2026-10-19 - Point PRA S3 avec Claranet.md]])_
- "Le **test de bascule PRA** sur Gravelines a révélé le problème : les métadonnées Iceberg pointent vers le bucket de Roubaix" → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- "**Proposition Claranet au client : bucket OVH 3-AZ** (répliqué sur 3 zones) — plus de bascule ni de réécriture ; le client y est plutôt favorable, mais il veut toutes les options pour décider ; budget à valider." → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- "Le 3-AZ protège contre la perte d'un site, **pas contre une suppression ou une corruption logique**, qui est répliquée → la sauvegarde externalisée (snapshots Iceberg + copie sur un autre bucket) reste nécessaire." → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- "Le client veut aussi un **bucket séparé sur Gravelines pour externaliser des sauvegardes / journaux de données** ; une personne chez Claranet commence à travailler sur la sauvegarde des snapshots Iceberg" → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- "Option C (Spark `rewrite_table_path` + `register_table` dans un nouveau HMS) : Claranet demande la procédure, comment la mettre en place, et l'effort." → [[2026-10-19 - Point PRA S3 avec Claranet.md]]

## Matrice RACI locale
- Project Manager Starburst : Lucie Canuet → [[INCA.md]]
- Onboarding Engineer Starburst : Kumar Datla → [[INCA.md]]
- AE Starburst : Thierry Salmon-Legagneur — reprise de contact avec le sponsor INCA → [[INCA.md]], [[2026-10-19 - Point PRA S3 avec Claranet.md]]
- SA Starburst : Pascal Gasp → [[INCA.md]]
- Service Delivery Manager Data & IA (Claranet) : Mathieu Demousselle — interlocuteur PRA → [[2026-10-13 - PRA bucket S3 Iceberg.md]]
- Claranet : David Claude — relecture de la procédure PRA (avec Mathieu) → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
[[2026-10-13 - PRA bucket S3 Iceberg.md]], [[2026-10-19 - Point PRA S3 avec Claranet.md]]
