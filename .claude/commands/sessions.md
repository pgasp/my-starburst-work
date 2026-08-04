---
name: sessions
description: >
  Affiche toutes les sessions Claude Code actives dans ce workspace.
  Triggers: "/sessions", "show sessions", "liste des sessions", "quelles sessions sont ouvertes",
  "sessions actives", "what sessions are open"
---

## Objectif

Lire le registre `.sessions/` et afficher un tableau de toutes les sessions Claude Code connues.

## Étapes

### 1. Lire et afficher les sessions

Exécuter ce script via Bash :

```bash
python3 -c "
import json, glob, os
from datetime import datetime, timezone

sessions_dir = '/Users/pascal.gasp/Documents/Obsidian/Work/.sessions'
files = glob.glob(os.path.join(sessions_dir, '*.json'))

if not files:
    print('Aucune session enregistree.')
    exit()

sessions = []
for f in files:
    try:
        with open(f) as fp:
            data = json.load(fp)
        sessions.append(data)
    except:
        pass

now = datetime.now(timezone.utc)

def relative_time(ts):
    if not ts:
        return '?'
    try:
        dt = datetime.fromisoformat(ts.replace('Z', '+00:00'))
        diff = now - dt
        total = int(diff.total_seconds())
        if total < 60:
            return str(total) + 's'
        elif total < 3600:
            return str(total // 60) + 'min'
        else:
            h = total // 3600
            m = (total % 3600) // 60
            return (str(h) + 'h ' + str(m) + 'min') if m else (str(h) + 'h')
    except:
        return '?'

for s in sessions:
    try:
        dt = datetime.fromisoformat(s.get('last_activity','').replace('Z','+00:00'))
        if (now - dt).total_seconds() > 14400:
            s['status'] = 'ended'
    except:
        pass

sessions.sort(key=lambda s: s.get('last_activity',''), reverse=True)

print()
print('{:<20} {:<12} {:<14} {:<30} {:<14} {}'.format('NAME','SESSION','ACCOUNT','TASK','LAST ACTIVITY','STATUS'))
print('-' * 104)
for s in sessions:
    name = s.get('name', '-')[:18]
    sid = s.get('session_id','?')[:10]
    account = s.get('account','-')[:12]
    task = s.get('task','-')[:28]
    last = relative_time(s.get('last_activity',''))
    status = s.get('status','?')
    print('{:<20} {:<12} {:<14} {:<30} {:<14} {}'.format(name, sid, account, task, last, status))
print()
"
```

### 2. Afficher le résultat tel quel

Ne pas reformater ni résumer la sortie — l'afficher directement.
