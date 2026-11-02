---
name: feedback-agent-file-hygiene
description: "Pascal exige que les agents (et moi) ne laissent aucun fichier temporaire dans un projet : tout fichier créé pour une tâche est soit supprimé, soit promu en tool documenté — règle formalisée dans starburst-sa-agents/agents/_hygiene.md."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 502aece3-7106-4a7e-a776-be977e248418
  modified: 2026-10-02T13:37:13.033Z
---

Tout fichier créé pour accomplir une tâche doit, à la fin, être **soit supprimé, soit persisté comme
tool** (dossier `tools/` + ligne dans `tools/README.md`, nom stable sans suffixe `_v2`/`_final`/`_retry`).
Rien ne traîne à la racine d'un workspace ; les fichiers de travail vont dans `scratch/` (gitignoré).

**Why:** Pascal a constaté que ses agents OpenCode laissaient des dizaines de scripts jetables
(`mission*.sql`, `get_error.py`, `final_quick_check_dns_patch.py`…) qui rendaient le projet
"dégueulasse". Il a demandé un harnais explicite, pas un nettoyage ponctuel.

**How to apply:** Dans n'importe quel repo de Pascal, quand je crée un script/fichier intermédiaire,
le supprimer en fin de tâche ou le ranger comme tool documenté — et le dire dans le bilan. Pour les
scripts one-shot que j'écris moi-même (migration, scrubbing), utiliser le scratchpad et le supprimer.
Quand j'archive plutôt que supprimer, le faire dans `archive/` (gitignoré), jamais à la racine.
