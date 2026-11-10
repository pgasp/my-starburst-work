#!/usr/bin/env bash
# PreToolUse hook (Bash): refuse a git commit whose message carries an AI attribution
# (Co-Authored-By). Rule: .context-portfolio/08-preferences-and-constraints.md (Git commits). Exit 2 = block, stderr goes to the model.
cmd=$(jq -r '.tool_input.command // ""')
if printf '%s' "$cmd" | grep -Eq '(^|[^[:alnum:]_-])git[[:space:]](.*[[:space:]])?commit([[:space:]]|$)' \
   && printf '%s' "$cmd" | grep -iq 'co-authored-by'; then
  echo "Blocked: no Co-Authored-By line in commit messages (Rules for Claude, 08-preferences-and-constraints.md). Remove it and commit again." >&2
  exit 2
fi
exit 0
