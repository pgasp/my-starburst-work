---
name: feedback-customer-separation
description: "Le lab EKS fr-ai-workshop et le mesh d'agents sont partagés entre clients : tout ce qui touche Passeport/erasme/PME est du travail client CNAM, pas de la plateforme ; ne jamais présumer qu'une tâche est CNAM, isoler le spécifique client dans customers/<client>/."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 502aece3-7106-4a7e-a776-be977e248418
  modified: 2026-10-02T15:31:37.642Z
---

Séparer strictement **plateforme** (infra partagée, personas, skills, tools génériques) et **client**
(`customers/<client>/` + `mesh-workspaces/<rôle>/tools/<client>/`). Passeport, simulateur, données
erasme/PME, UDF `decrypt_passeport`, catalogue `hive_encrypted` = client **CNAM**.

**Why:** Correction de Pascal le 2026-10-02 : "tous les travaux relatifs à Passeport sont relatifs au
client CNAM ; il se peut que j'aie d'autres choses à faire sur le cluster qui ne soient pas CNAM
oriented". Les personas (`senior-java-dev`) et les values plateforme embarquaient du contexte CNAM.

**How to apply:** Avant d'agir sur le cluster ou d'écrire un persona/skill/tool, se demander "plateforme
ou client ?". Le client d'une tâche est explicite (`customer` dans `board/tasks.json`) ; s'il ne l'est
pas, demander. Un overlay client s'active par `WORKLOADS` dans `cluster.env`, jamais en éditant `infra/`.
Valable pour tout futur client sur le lab (pas seulement CNAM).

Le **contexte client** (chantiers, décisions, interlocuteurs) vit dans le vault Obsidian
(`account/<Client>/_context.md`, `poc/`, projets) — ne pas le dupliquer dans un repo de code :
`customers/<client>/README.md` reste un index technique (pointeurs vault + fichiers déployés).
Précision de Pascal le 2026-10-02 après une première version trop narrative.
