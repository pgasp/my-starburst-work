---
name: project_imsa_initfile_version
description: Incohérence version trino-informix dans sep-poc-values.yaml IMSA — v1.2.0 dans initFile vs v1.4.0 sur le cluster
metadata:
  type: project
---

`sep-poc-values.yaml` (account/IMSA/poc/) : l'`initFile` reconstruit et déploie `trino-informix-1.2.0-plugin.zip` (ligne 559), alors que le connecteur actif sur le cluster IMSA est en v1.4.0.

**Why:** Pas encore corrigé — Pascal a demandé à y revenir. Un `helm upgrade` avec ce fichier redéploierait la v1.2.0 et écraserait le connecteur actuel.

**How to apply:** Rappeler cette incohérence si Pascal travaille sur sep-poc-values.yaml, prépare un upgrade Helm IMSA, ou envoie ce fichier à Nicolas. La ligne à corriger : `cat $(ls /tmp/informix-chunk-*/data | sort) > /tmp/trino-informix-1.2.0-plugin.zip` → remplacer par `1.4.0`.
