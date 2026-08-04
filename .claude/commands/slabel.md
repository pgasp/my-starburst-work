---
name: slabel
description: >
  Attache un label personnalisé à une session (champ `name` dans .sessions/) et renomme l'onglet iTerm2.
  Différent du /slabel natif Claude Code (status bar TUI) — /slabel gère le JSON + iTerm2.
  Syntaxe : /slabel <label> (session courante) ou /slabel <session_id> <label> (session cible).
  Triggers: "/slabel", "label session", "session label", "tag session iTerm2"
---

## Objectif

Mettre à jour le champ `name` d'un fichier session dans `.sessions/`.
- `/slabel <label>` → session courante
- `/slabel <session_id> <label>` → session identifiée par son ID

## Règles

- Ne jamais toucher au champ `account` — il est géré exclusivement par `/account-switch`
- Ne jamais toucher au champ `task` — il est mis à jour automatiquement par le hook `UserPromptSubmit`
- Seul le champ `name` est modifié

## Étapes

### 1. Parser les arguments

Extraire `<session_id>` et `<label>` depuis le message utilisateur :
- 1 argument → session courante (`interactive` ou valeur de `CLAUDE_JOB_DIR`)
- 2 arguments → premier = session_id cible, second = label

### 2. Localiser le fichier session

```
/Users/pascal.gasp/Documents/Obsidian/Work/.sessions/<session_id>.json
```

Si le fichier n'existe pas → afficher une erreur avec la liste des sessions disponibles.

### 3. Mettre à jour le champ `name` et renommer l'onglet iTerm2

Exécuter en deux appels Bash séquentiels :

**3a. Mettre à jour le JSON :**
```bash
python3 -c "
import json, os
sessions_dir = '/Users/pascal.gasp/Documents/Obsidian/Work/.sessions'
session_id = '<session_id>'
label = '<label>'
path = os.path.join(sessions_dir, session_id + '.json')
try:
    with open(path) as f:
        data = json.load(f)
except:
    data = {'session_id': session_id}
data['name'] = label
with open(path, 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
"
```

**3b. Renommer l'onglet iTerm2 via osascript :**
```bash
osascript -e 'tell application "iTerm2" to tell current session of current window to set name to "<label>"'
```

Remplacer `<label>` par la valeur réelle dans les deux commandes.

### 4. Confirmer

Afficher une ligne de confirmation :
```
Session 'interactive' renommée → 'supervision'
```

Ne pas afficher le tableau complet — l'utilisateur peut lancer `/sessions` s'il veut vérifier.
