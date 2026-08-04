#!/bin/bash
SESSION_ID=$(basename "${CLAUDE_JOB_DIR:-}")
[ -z "$SESSION_ID" ] && SESSION_ID="interactive"
SESSION_FILE="/Users/pascal.gasp/Documents/Obsidian/Work/.sessions/${SESSION_ID}.json"
NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

python3 -c "
import json
f = '${SESSION_FILE}'
now = '${NOW}'
try:
    with open(f) as fp:
        data = json.load(fp)
    data['status'] = 'idle'
    data['last_activity'] = now
    with open(f, 'w') as fp:
        json.dump(data, fp, indent=2, ensure_ascii=False)
except:
    pass
" 2>/dev/null || true
