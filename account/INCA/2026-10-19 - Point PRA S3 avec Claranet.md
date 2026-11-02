**Attendees:**
- Pascal Gasp — Starburst, SA
- Thierry Salmon-Legagneur — Starburst, AE
- Mathieu Demousselle — Claranet, Service Delivery Manager
- David Claude — Claranet

**Action Items:**
- ✅ (envoyé le 19/10) Pascal to envoyer à Claranet le support de la procédure de réécriture des chemins (option C) → deck client `2026-10-19 - PRA Iceberg - Options et comparaison - Claranet.pptx` (ne pas envoyer le deck d'enablement interne)
- David / Mathieu to relire la procédure et revenir vers Pascal pour tout détail
- Claranet to présenter les options au client (3-AZ vs réécriture Spark) — décision côté INCA, budget 3-AZ à valider
- Thierry to reprendre contact avec le client (sponsor INCA) — pas d'urgence ; à caler à partir de novembre ou au plus tard en janvier
- _À clarifier : qui réalise le script Spark (Claranet ou Starburst) et l'effort estimé (demande de Claranet : « une demi-heure ou 2 jours ? »)_

**Meeting Summary:**
- Topologie : site **actif Roubaix**, site de secours **Gravelines** ; réplication S3 OVH **automatisée via l'interface OVH** (pas de rclone manuel)
- Le **test de bascule PRA** sur Gravelines a révélé le problème : les métadonnées Iceberg pointent vers le bucket de Roubaix
- **Metastore : pas de difficulté** — Claranet fait un dump HMS, remplace le nom du bucket par celui de Gravelines et le charge dans le HMS de Gravelines
- **Option B impossible** : l'espace de noms des buckets S3 OVH est **global** → pas de bucket de même nom sur deux sites
- **Proposition Claranet au client : bucket OVH 3-AZ** (répliqué sur 3 zones) — plus de bascule ni de réécriture ; le client y est plutôt favorable, mais il veut toutes les options pour décider ; budget à valider. Coût jugé proche de 2 buckets répliqués (le 3-AZ est plus cher au Go ; pas de classe haute performance en 3-AZ). Mathieu voit le 3-AZ comme la solution la plus simple
- Le client veut aussi un **bucket séparé sur Gravelines pour externaliser des sauvegardes / journaux de données** ; une personne chez Claranet commence à travailler sur la sauvegarde des snapshots Iceberg
- Option C (Spark `rewrite_table_path` + `register_table` dans un nouveau HMS) : Claranet demande la procédure, comment la mettre en place, et l'effort. Toute mise en œuvre passera d'abord par une validation interne de leur gouvernance IT (plusieurs semaines)
- **Adoption** : les key users ont été mobilisés sur d'autres sujets (départs) ; recette Iceberg et outils à finir à partir de novembre ; ouverture aux utilisateurs INCA visée décembre-janvier, probablement après la fin d'année
- **Risque relation client** : dans l'enquête de satisfaction envoyée au client à la signature, un interlocuteur INCA (« Stéphane », à identifier) a indiqué que Starburst n'avait pas tenu ses engagements. Claranet relie ce retour à la période de flottement (Starburst ne reprenant pas le développement de scripts). Claranet se dit transparent et ne partage pas ce jugement ; la restitution finale était positive

*(Transcript Pascal — transcription automatique traduite, qualité faible ; attributions des propos à vérifier)*

---------

# Point PRA S3 — INCA × Claranet

Lundi, 19 Oct 26

## Topologie et constat
- Roubaix (actif) → Gravelines (secours), réplication bucket à bucket configurée dans OVH.
- Bascule testée : le HMS se transpose facilement (dump + substitution du nom de bucket), mais les fichiers de métadonnées Iceberg contiennent toujours le nom du bucket de Roubaix.

## Options
| Option | Statut après le call |
|---|---|
| B — même nom de bucket | ❌ Impossible : espace de noms S3 OVH global |
| C — réécriture Spark (`rewrite_table_path`) + `register_table` | Documentée (procédure interne côté Claranet aussi) ; Claranet demande la procédure Starburst + l'effort |
| 3-AZ OVH | Proposée par Claranet, le client y est favorable ; budget à valider |

## Points d'attention (Pascal)
- Le 3-AZ protège contre la perte d'un site, **pas contre une suppression ou une corruption logique**, qui est répliquée → la sauvegarde externalisée (snapshots Iceberg + copie sur un autre bucket) reste nécessaire. Cela rejoint la demande du client d'avoir un bucket de sauvegarde sur Gravelines.
- Pendant le call, Pascal a proposé d'envoyer « la slide d'un collègue » : c'est le deck d'enablement interne (`iceberg_dr_enablement_deck`) → envoyer à la place le deck client.
