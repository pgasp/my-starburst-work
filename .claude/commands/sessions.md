---
name: sessions
description: >
  Displays all active Claude Code sessions (this workspace + machine), live.
  Triggers: "/sessions", "show sessions", "list of sessions", "which sessions are open",
  "active sessions", "what sessions are open", "where am I on my other sessions"
---

## Goal

Give an up-to-date view of all known Claude Code sessions, by combining:
- the **local registry** `.sessions/` (account, last known task — may be stale or polluted)
- the **live state** obtained via `ListAgents` (source of truth: who is actually reachable, idle/busy)
- a **refresh requested** from the live sessions via `SendMessage`, to get their real status instead of guessing from a timestamp.

The registry alone is not enough: its `task` field is written by a hook on every prompt received, including a cross-session message — which can pollute it with the raw wrapper text (`<cross-session-message from=...>`) instead of a real description. `ListAgents`/`SendMessage` give the real state, regardless of this bug.

## Steps

### 1. Query the sessions live

Call the `ListAgents` tool (no parameter). It returns, for each reachable session on this machine (and cloud/other-machine sessions if connected to Remote Control): name, status (idle/busy/offline), age. It is the source of truth for "is this session still alive" — do not rely only on the registry's `status`/`last_activity` column.

### 2. Read the local registry for enrichment (account, last known task)

Run this script via Bash:

```bash
python3 -c "
import json, glob, os
from datetime import datetime, timezone

sessions_dir = '/Users/pascal.gasp/Documents/Obsidian/Work/.sessions'
files = glob.glob(os.path.join(sessions_dir, '*.json'))

if not files:
    print('No session recorded.')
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

### 3. Merge and display the table

Combine the two sources (by session name, otherwise by approximate match — the registry's `session_id` identifiers and the `ListAgents` refs are not the same format):

- **STATUS** comes from `ListAgents` (idle/busy/offline) when the session appears there — that is the displayed value, not the registry's.
- **ACCOUNT** and **LAST TASK** come from the `.sessions/` registry when available, otherwise `-`.
- A session listed by `ListAgents` but absent from the registry: add it anyway (ACCOUNT/TASK = `-`).
- A registry session marked `ended` (>4h of inactivity) and absent from `ListAgents`: keep it as-is, it really has ended.
- Never reformat or truncate the raw table produced by the Python script (step 2) other than by presenting it directly — but the final table displayed to the user is the merged version from this step, not the raw output of step 2.

### 4. Refresh the status of the live sessions

For each session listed by `ListAgents` with an `idle` or `busy` status (excluding yourself, which does not appear in the list), send a short message via `SendMessage`, for example:

> "Give me in one line your current account/topic and your status (blocked, waiting for X, done, nothing in progress)."

Send these requests in parallel (a single message per session, no follow-up). Then tell the user, plainly, who the request was sent to — the replies arrive asynchronously (new conversation turns) and cannot be awaited in this call: never fabricate or guess their content.

### 5. Report back

- Display the merged table (step 3).
- List the status requests sent (step 4) and state that the replies will arrive asynchronously.

## Special cases

| Case | Behavior |
|---|---|
| `ListAgents` fails or returns nothing | Display only the registry (raw step 2), warn that the live status could not be verified — do not send any `SendMessage` |
| Session in `ListAgents` absent from the registry | Include it with ACCOUNT/TASK = `-` |
| Registry session marked `active`/`idle` but absent from `ListAgents` | Mark it `offline`/unreachable in the merged table — the registry is wrong on this point |
| Registry `task` starts with `<cross-session-message` | Ignore this value (known hook bug), display `-` instead |
| Cloud / other-machine session visible via `ListAgents` | Include it in the table and in the refresh requests like a local session |
| Many live sessions (>5) | Still send a request to each one, but warn the user that several replies will arrive one after another |
