---
name: reference-dev-projects-location
description: "Les projets de code de Pascal (repos dev, pas des notes) vivent sous ~/git, un dossier par projet — jamais dans le vault Obsidian"
metadata: 
  node_type: memory
  type: reference
  last_updated: 2026-09-24
  originSessionId: 88310584-9266-4a68-b573-cfdf48505aa9
  modified: 2026-09-24T08:37:16.636Z
---

Tous les projets de développement de Pascal (code source réel : Java, Python packagé, plugins Starburst, etc.) vivent sous `/Users/pascal.gasp/git/`, un dossier par projet (ex. `starburst-cnam-passeport`, `trino-informix`, `passeport-simulator`, `starburst-pov-cnam-coeur-data`). Convention de nommage observée : kebab-case, souvent préfixé par le client ou la techno (`cnam-*`, `starburst-*`, `trino-*`).

Le vault Obsidian (`~/Documents/Obsidian/Work`, cf. [[CLAUDE.md]] du repo) sert aux notes, scripts d'analyse ponctuels et fichiers de configuration liés à un compte (`dataproduct/<Client>/...`) — **pas** aux projets de code à part entière (dépôts avec leur propre cycle de vie, build, etc.).

**Why:** demande explicite de Pascal (2026-09-24, déplacement du client Java de diagnostic Oracle/Dijon depuis `dataproduct/CNAM/` vers `~/git/starburst-pov-cnam-coeur-data/`) — séparation claire entre notes/scripts de vault et vrais projets de dev.

**How to apply:** quand une tâche produit un vrai projet de code (pom.xml/package.json/repo avec build), le créer directement sous `~/git/<nom-projet>/`, pas dans le vault — sauf instruction contraire explicite de Pascal. Les scripts d'analyse ponctuels liés à un compte (ex. `dataproduct/CNAM/CoeurDATA-BIAC-Demo/*.py`) restent dans le vault, ce ne sont pas des "projets" à part entière.

**Point de vigilance découvert en déplaçant ce projet** : `/Users/pascal.gasp/git` est lui-même la racine d'un repo git (pas juste un dossier conteneur), avec des suppressions non committées déjà présentes (`README.md`, `harness/lab-notes.md`) au 24/09 — à vérifier avec Pascal avant tout `git add`/commit large sur ce dossier, ne jamais lancer de commande destructive dessus sans confirmation explicite.
