---
name: add-todo
description: >
  Add an item to the persistent todo list (todo.md at vault root).
  Triggers on: "put it in my todo", "add to my todo", "make it a todo",
  "remind me to", "don't forget to", "add a todo item", "add a task",
  "todo urgent", "mark as todo", "add this to my list".
---

# Add Todo Skill

Add one or more items to `~/Documents/Obsidian/Work/todo.md`.

**Output language: French by default (customer files); write in English only if Pascal explicitly asks for an English version.**

---

## Step 1 — Parse the request

Extract from the user's message:
- **Urgency**: urgent (🔴) if the user says "urgent", "urgently", "priority", "ASAP" — otherwise normal (🟡)
- **Account**: the customer or context (e.g. "INCA", "BNPP ITG FRESH", "CNAM", "général")
- **Action**: what needs to be done — one concise sentence
- **Context**: any extra detail (who is waiting, email subject, deadline) — keep it short, one line max
- **Date**: today's date (YYYY-MM-DD)

---

## Step 2 — Read todo.md

Read `~/Documents/Obsidian/Work/todo.md`.

If the file does not exist, create it with this structure:

```markdown
# Todo

## 🔴 Urgent

## 🟡 Normal
```

---

## Step 3 — Append the item

Insert the new item under the correct section (`## 🔴 Urgent` or `## 🟡 Normal`), **at the top** of that section (most recent first).

Item format:
```
- [ ] **{Account}** — {Action} _(ajouté {YYYY-MM-DD})_
```

If context is present, add it as an indented sub-line:
```
- [ ] **{Account}** — {Action} _(ajouté {YYYY-MM-DD})_
  > {Context}
```

Save the updated file.

---

## Step 4 — Confirm

Reply with one line: the item as formatted, and which section it was added to.

---

## Edge cases

| Situation | How to handle |
|---|---|
| Urgency not specified | Default to 🟡 Normal |
| Account not specified | Use "Général" |
| Multiple items in one request | Add each separately, preserve order |
| Item already exists (same account + action) | Warn the user, do not duplicate |
