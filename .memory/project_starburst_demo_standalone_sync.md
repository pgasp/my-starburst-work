---
name: project-starburst-demo-standalone-sync
description: "Workflow standalone starburst-demo-pipeline : symlinks depuis le workspace vers ~/git/starburst-agentic-demo-pipeline — plus de sync manuel"
metadata:
  type: project
---

Les 6 skills `starburst-demo-*` et `starburst-data-product` dans `.claude/commands/` du workspace sont maintenant des **symlinks** pointant vers le clone permanent :

**Clone permanent** : `~/git/starburst-agentic-demo-pipeline/.claude/commands/`
**Repo GitHub** : `pgasp/starburst-agentic-demo-pipeline`
**Branch** : `main` (push direct, pas de PR — voir [[feedback-github-workflow]])

**Why:** Option B — standalone = source de vérité. Toute édition via les symlinks du workspace modifie directement le clone standalone. Plus besoin de sync manuel.

**How to apply:**
- Éditer les skills normalement dans le workspace (via symlinks, les vrais fichiers sont dans `~/git/starburst-agentic-demo-pipeline/`)
- Pour publier : `cd ~/git/starburst-agentic-demo-pipeline && git add -p && git commit && git push origin main`
- Le workspace (`pgasp/my-starburst-work`) verra des symlinks dans `.claude/commands/` — c'est normal
- Skills concernés (tous en symlink) : `starburst-demo.md`, `starburst-demo-consultant.md`, `starburst-demo-data-modeler.md`, `starburst-demo-dp-builder.md`, `starburst-demo-coherence-checker.md`, `starburst-data-product.md`
