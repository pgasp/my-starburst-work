#!/bin/bash
if [ -n "${CLAUDE_JOB_DIR:-}" ]; then
    SESSION_ID=$(basename "$CLAUDE_JOB_DIR")
else
    # Interactive session: no CLAUDE_JOB_DIR, so derive a stable per-terminal id
    # from the controlling TTY instead of a shared "interactive" bucket -
    # otherwise every interactive session collides on the same registry file.
    TTY=$(ps -o tty= -p $$ 2>/dev/null | tr -d ' ')
    if [ -n "$TTY" ] && [ "$TTY" != "?" ] && [ "$TTY" != "??" ]; then
        SESSION_ID="tty-$(echo "$TTY" | tr '/' '-')"
    else
        SESSION_ID="interactive"
    fi
fi
SESSION_FILE="/Users/pascal.gasp/Documents/Obsidian/Work/.sessions/${SESSION_ID}.json"
NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

export SESSION_ID SESSION_FILE NOW

python3 -c "
import json, sys, os

sid = os.environ['SESSION_ID']
f = os.environ['SESSION_FILE']
now = os.environ['NOW']

task = None
try:
    raw = sys.stdin.read()
    if raw.strip():
        data = json.loads(raw)
        prompt = data.get('prompt', '')
        if not prompt:
            # fallback: last human message in transcript
            for msg in reversed(data.get('messages', [])):
                if msg.get('role') == 'user':
                    content = msg.get('content', '')
                    if isinstance(content, list):
                        for block in content:
                            if isinstance(block, dict) and block.get('type') == 'text':
                                prompt = block.get('text', '')
                                break
                    elif isinstance(content, str):
                        prompt = content
                    break
        if prompt:
            task = prompt.replace(chr(10), ' ').replace(chr(13), '').strip()[:60]
            # sync name when native /rename is used
            stripped = prompt.strip()
            if stripped.lower().startswith('/rename '):
                parts = stripped.split(None, 1)
                if len(parts) > 1:
                    new_name = parts[1].strip()
                    if new_name:
                        import sys as _sys; globals()['_rename_name'] = new_name
except:
    pass

try:
    with open(f) as fp:
        sess = json.load(fp)
except:
    sess = {}

sess['session_id'] = sid
sess.setdefault('started_at', now)
sess['last_activity'] = now
sess['status'] = 'active'
if task:
    sess['task'] = task
rename_name = globals().get('_rename_name')
if rename_name:
    sess['name'] = rename_name

with open(f, 'w') as fp:
    json.dump(sess, fp, indent=2, ensure_ascii=False)

# emit session name as tab title if set
name = sess.get('name', '')
if name:
    print(name)
" 2>/dev/null | { read -r name && printf '\033]0;%s\007' "$name"; } || true
