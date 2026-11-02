**Sujet :** PRA du Data Lake Iceberg — synchronisation des buckets S3 OVH entre sites
**Statut :** 🟡 Mis à jour le 19/10 : option B impossible (espace de noms OVH global), 3-AZ proposé par Claranet → [[2026-10-19 - Point PRA S3 avec Claranet.md]]
**Statut initial :** 🟡 En cadrage — échange de 30 min proposé à Claranet (lun. 19/10 ou mar. 20/10, 11h00), en attente de confirmation

**Contacts :**
- Mathieu Demousselle — Claranet, Service Delivery Manager Data & IA (demandeur)
- David Claude — Claranet (cc)
- Pascal Gasp — Starburst, SA

**Action Items :**
- Mathieu Demousselle — confirmer le créneau de l'échange (19/10 ou 20/10, 11h00)
- Claranet — fournir les éléments de préparation (cf. § Questions envoyées)
- Pascal Gasp — créer l'invitation une fois le créneau confirmé

---

## Demande (mail Claranet du 09/10/2026, « [INCa] PRA bucket S3 »)
- Lors des derniers tests de validation du projet, Claranet a identifié un point de vigilance : sur le Data Lake Iceberg, **les noms de buckets sont renseignés en dur** dans certaines configurations.
- Risque : problème en cas d'incident ou de bascule sur l'un des sites.
- Demande : échange de ~30 min + retour d'expérience Starburst sur des solutions similaires chez d'autres clients.

## Réponse envoyée (13/10/2026)
- **Le bucket « en dur » n'est pas qu'un sujet de configuration** : Iceberg stocke des chemins absolus (`s3://<bucket>/...`) dans `metadata.json`, manifest lists et manifests ; le metastore stocke la location de chaque table. Une copie bucket à bucket vers un nom différent donne des tables inutilisables côté PRA. Contrainte du format Iceberg, pas de Starburst.
- **Option 1 — bucket de même nom sur les deux sites** (si OVH le permet, sur un autre endpoint) : la bascule se réduit à changer l'endpoint S3 des catalogues ; les chemins `s3://` restent valides. Le plus simple.
- **Option 2 — noms différents** : réécriture des métadonnées via `rewrite_table_path` (Iceberg, sous Spark) puis `register_table` côté catalogue PRA. Pattern documenté, à automatiser dans le runbook PRA.
- **Vigilance** : cohérence données/métadonnées en réplication asynchrone (impact RPO) ; PRA du metastore (HMS + base) en plus des buckets ; maintenance (`expire_snapshots`, `remove_orphan_files`) uniquement sur le site actif.

### Questions envoyées
- Topologie cible : actif/passif ou actif/actif, un cluster Starburst par site ou un seul
- Mécanisme de réplication S3 OVH en place/prévu ; possibilité d'un bucket de même nom sur les deux sites
- Type de metastore (HMS + base) et sa réplication
- RPO / RTO visés
- Configurations où les noms de buckets sont en dur (catalogues, scripts d'ingestion…)

## Analyse interne (non partagée avec le client)
Options étudiées en interne, gardées pour l'échange si le sujet vient sur la table :

| Option | Principe | Volume transféré / nuit | Complexité |
|---|---|---|---|
| A. Copie logique nocturne | Job Starburst `CREATE OR REPLACE TABLE pra.… AS SELECT … FROM prod.…` vers un catalogue PRA (metastore + bucket dédiés), RPO 24 h | **Totalité du lac** (sauf incrémental) | Faible à moyenne |
| A'. Copie logique incrémentale | INSERT par partition / MERGE / `table_changes` | Delta | Moyenne à élevée |
| B. Même nom de bucket + dump HMS | `pg_dump` du metastore **puis** sync des fichiers ; bascule = changement d'endpoint | Delta (fichiers Iceberg immuables) | **La plus faible** si OVH le permet |
| C. Sync + `rewrite_table_path` + `register_table` | Réécriture des chemins vers le bucket PRA | Delta + métadonnées réécrites | Élevée |

- **Egress inter-sites** : contrainte identifiée par Pascal. Disqualifie la copie logique complète (A) dès que le volume est significatif → B privilégiée si OVH le permet, sinon A' ou C.
- Option A jugée **trop complexe à proposer** à ce stade (dérive de schéma, propriétés de tables, vues/BIAC, cohérence inter-tables, supervision) → non mentionnée dans le mail.
- Astuces si A/A' revient sur la table : figer un snapshot par table au lancement (`FOR VERSION AS OF`) pour un point de cohérence unique ; générer le DDL depuis `SHOW CREATE TABLE` ; alerter sur l'échec du job.
- Pour B : ordre impératif dump metastore → sync fichiers ; ne pas faire tourner `expire_snapshots` / `remove_orphan_files` pendant la fenêtre.
- **Non vérifié** : possibilité d'un bucket de même nom sur deux sites OVH ; offre de réplication native OVH et sa facturation ; volumétrie INCA ; version SEP INCA (support de `table_changes`).

## Références internes Starburst
- Confluence — *Best Practices: Iceberg Table Replication for Disaster Recovery* (Andrew Etzel, maj 2026-07-09) : https://starburstdata.atlassian.net/wiki/spaces/STARBURST/pages/4369809457
- Guidewire — *Starburst Galaxy Disaster Recovery Strategy* (Andrew Etzel) : confirme que `register_table` sans réécriture suppose un bucket PRA aux chemins identiques — https://docs.google.com/document/d/1iWyjY15US8Rs2PgAdJZOOgCr8YZulAOHA76Y-kx2_Jg
- Deck *iceberg_dr_enablement_deck* (Andrew Etzel) : https://docs.google.com/presentation/d/1FhQJ3G3TBDCjYi9zsdEKldLJoIEDzwXA
- Roadmap : **RM-1215** — Iceberg table cloning, support des chemins relatifs (In Development) ; **ENG-3862** — fonction `BACKUP` pour tables Iceberg (To Do). À suivre : pourraient simplifier le PRA à terme.

*(Source : mail Claranet du 09/10/2026 + réponse de Pascal du 13/10/2026 ; analyse préparée avec Claude)*
