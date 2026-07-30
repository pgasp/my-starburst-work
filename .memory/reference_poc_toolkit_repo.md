---
name: reference-poc-toolkit-repo
description: Repo standalone starburst-poc-toolkit — skills POC lifecycle (povdocument + yaml config)
metadata:
  type: reference
---

https://github.com/pgasp/starburst-poc-toolkit — repo privé, symlinké depuis workspace.

Contient 6 skills couvrant le cycle de vie complet d'un POC Starburst :
- `povdocument-create` + sous-agents (analyst, builder, audit, sync-word) — génère PPTX + architecture MD
- `starburst-poc-yaml-config` — génère les 4 fichiers Helm YAML pour SEP on-prem (Phase 0 : lit l'architecture MD pour pré-remplir les inputs)

Template PPTX dans `templates/POC-Validation-Template.pptx`.

**Règle de sync** : tout changement sur les skills `povdocument-*` ou `starburst-poc-yaml-config` → committer dans ce repo. Les fichiers dans `.claude/commands/` du workspace sont des symlinks vers ce repo.

Local : `~/git/starburst-poc-toolkit`

Lié à : [[reference-sizing-skill-repo]], [[project-starburst-demo-standalone-sync]]
