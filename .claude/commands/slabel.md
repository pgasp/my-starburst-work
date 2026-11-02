---
name: slabel
description: >
  Attaches a custom label to a session (`name` field in .sessions/) and renames the iTerm2 tab.
  Different from the native Claude Code /slabel (TUI status bar) — /slabel handles the JSON + iTerm2.
  Syntax: /slabel <label> (current session) or /slabel <session_id> <label> (target session).
  Triggers: "/slabel", "label session", "session label", "tag session iTerm2"
---

## Goal

Update the `name` field of a session file in `.sessions/`.
- `/slabel <label>` → current session
- `/slabel <session_id> <label>` → session identified by its ID

## Rules

- Never touch the `account` field — it is managed exclusively by `/account-switch`
- Never touch the `task` field — it is updated automatically by the `UserPromptSubmit` hook
- Only the `name` field is modified

## Steps

### 1. Parse the arguments

Extract `<session_id>` and `<label>` from the user message:
- 1 argument → current session (`interactive` or the value of `CLAUDE_JOB_DIR`)
- 2 arguments → first = target session_id, second = label

### 2. Locate the session file

```
/Users/pascal.gasp/Documents/Obsidian/Work/.sessions/<session_id>.json
```

If the file does not exist → display an error with the list of available sessions.

### 3. Update the `name` field and rename the iTerm2 tab

Run in two sequential Bash calls:

**3a. Update the JSON:**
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

**3b. Rename the iTerm2 tab via osascript:**
```bash
osascript -e 'tell application "iTerm2" to tell current session of current window to set name to "<label>"'
```

Replace `<label>` with the actual value in both commands.

### 4. Confirm

Display a confirmation line:
```
Session 'interactive' renamed → 'supervision'
```

Do not display the full table — the user can run `/sessions` if they want to check.
