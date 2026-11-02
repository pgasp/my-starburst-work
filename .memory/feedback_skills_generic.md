---
name: feedback-skills-generic
description: "Un skill doit être générique et réutilisable (paramétré par env/plugin/client), jamais câblé sur un projet client ; et le déploiement d'un plugin Trino passe par une release GitHub (package en asset) référencée dans les values Helm — pas de zip/S3/URL présignée."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 502aece3-7106-4a7e-a776-be977e248418
  modified: 2026-10-02T13:53:42.790Z
---

Un skill = un playbook générique. S'il n'est utilisable que pour un projet précis (ex. le plugin CNAM
Passeport), ce n'est pas un skill : les spécificités vont dans un fichier de données (`plugins.yaml`,
`cluster.env`, contexte de persona), le skill reste paramétré.

Flux de déploiement d'un plugin Trino/SEP chez Pascal : `pom.xml` bumpé → build → **release GitHub**
(tag `v<version>`, zip en asset) → référence de l'URL de release dans les values Helm (initContainer
`wget` + `initFile`) → `helm upgrade`. Pas de bucket S3 ni d'URL présignée, pas de jar copié à la main.

**Why:** Correction de Pascal le 2026-10-02 sur `plugin-dev-deploy` : "trop spécifique pour le projet
cnam, comme il est défini il n'est pas un skill" ; et le raccourci S3 hérité de l'ancien repo ne
correspondait pas au process réel.

**How to apply:** Avant d'écrire un skill, vérifier qu'il tient avec un autre client/plugin/env sans
modification du texte ; sinon extraire les spécificités en données. Pour tout déploiement de plugin,
exiger une release GitHub existante (`gh release view`) avant de toucher aux values.
