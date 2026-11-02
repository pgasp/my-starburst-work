# Doctrine — Collaboration multi-agents / multi-sessions

_Rédigé le 2026-09-28. Consolide les règles de collaboration entre sessions Claude Code observées dans ce workspace (CLAUDE.md, mémoire, usage réel). Pas une extraction d'un skill unique — à mettre à jour manuellement si les règles évoluent._

## Sessions multiples (piloter plusieurs Claude Code en parallèle)

- Chaque session ouverte sur ce workspace a un nom court auto-attribué (`work-XX`) — non renommable. Le seul renommage possible est le **titre de l'onglet terminal** + le champ `task` dans `.sessions/<id>.json`, géré par `/account-switch` et le hook `UserPromptSubmit`.
- Pour connaître les sessions actives : `ListAgents`. Pour interroger une session : `SendMessage`.
- Une session ne doit jamais assigner à une autre session une action que sa propre permission a refusée (pas de contournement de permission entre sessions).
- Le champ `task` par session ne doit être mis à jour que si le contexte compte est clair — jamais pour une question générique.

## Agents internes (Agent tool) — fork vs frais

- **Fork** (`subagent_type: "fork"`) : hérite du contexte complet de la conversation. À utiliser pour de la recherche ouverte ou pour garder du bruit hors contexte (ex : lire 20 fichiers de comptes pour une régénération de `_context.md`).
- **Agent frais** (`general-purpose` ou autre) : démarre sans contexte. Nécessite un prompt auto-suffisant avec tous les chemins de fichiers et règles nécessaires. À utiliser pour des tâches mécaniques/calculatoires isolées (ex : agents de sizing arithmétique dans `/starburst-sizing` — explicitement **pas** de fork car 5-10× plus lent pour ce type de tâche).
- Ne jamais faire relire par un sous-agent un fichier qu'il n'a pas besoin de connaître en entier — donner le périmètre exact (liste de comptes, liste de fichiers).

## Règle absolue transversale — vérité terrain

- **Aucune synthèse, aucune inférence** dans les extractions de fait (ex : `_context.md`, résumés de comptes) sauf sections explicitement autorisées et marquées `_(synthèse générée — à vérifier)_`.
- Blanc/vide préférable à une valeur inventée, dans tous les skills (sizing, BIAC, data product, account-context-update).
- Toute config serveur (host, credentials, cluster cible, domaine de données Starburst) est un **input explicite à demander**, jamais une valeur devinée ou par défaut silencieuse.

## Détail complet

Voir `CLAUDE.md` (racine du workspace) pour les règles de output accuracy, naming, et la liste des skills ; `.claude/commands/*.md` pour chaque skill individuel.
