---
name: process-transcript
description: >
  Process a meeting transcript (Zoom, Chorus, Teams) into a structured meeting note.
  Triggers on: "process this transcript", "handle this transcript", "here is the transcript",
  "turn this transcript into a note", "create a note for this meeting", pasting raw transcript text.
---

# Process Transcript

Convert a raw meeting transcript into a structured note and save it to the correct account folder.

**Output language: French by default (customer files); write in English only if Pascal explicitly asks for an English version.** This applies to the note body, title and todo lines; the template's structural labels (`Attendees`, `Action Items`, `Meeting Summary`) are kept as-is.

## Steps

1. **Identify the account** — infer from participant email domains, company names mentioned, or explicit context in the transcript. If ambiguous, ask before proceeding.
2. **Extract the date** — from transcript metadata, first lines, or calendar context. If not found, ask.
3. **Infer a meeting title** — from the transcript topic/agenda (e.g. "Technical Checkpoint", "Onboarding Status Call").
4. **Sanitize filename** — remove `:`, `/`, `\`, `?`, `*`, `<`, `>`, `|`, `"`. Format: `YYYY-MM-DD - <Meeting Title>.md`.
5. **Route the file** — save to `account/<Account Name>/`. If the folder does not exist, ask for confirmation before creating it.
6. **Write the note** using the template below.
7. **Extract todos** — after saving the note, scan the Action Items section for items owned by Pascal (lines containing "Pascal"). For each one, add it to `~/Documents/Obsidian/Work/todo.md` using the format below — unless an identical or near-identical item already exists in an open `[ ]` entry.

### Todo format for extracted action items

```
- [ ] **{Account}** — {Action} _(extrait de la note du {YYYY-MM-DD})_
```

- Urgency: 🔴 if the action has a deadline within 7 days or is marked as blocking — otherwise 🟡 Normal.
- Insert at the TOP of the correct section.
- If `todo.md` does not exist, create it with the standard structure (`# Todo / ## 🔴 Urgent / ## 🟡 Normal`).
- After updating `todo.md`, confirm to the user: "X todo(s) ajouté(s) dans `todo.md`" — or "Aucun todo Pascal détecté" if none found.

## Output Template

```markdown
**Attendees:**
- <Name> — <Company>, <Role>

**Action Items:**
- <Owner> to <action>

**Meeting Summary:**
- <Key point 1>
- <Key point 2>

*(No Chorus recording — <reason>)* | *[Watch on Chorus](<url>)*

---------

# <Meeting Full Title>

<Weekday, DD Mon YY>

## <Section heading — main technical topic>

<Detail>

## <Section heading>

<Detail>
```

## Edge Cases

| Situation | Behavior |
|---|---|
| Account not found in `account/` | Ask for confirmation before creating the folder |
| Date missing from the transcript | Ask explicitly before creating the file |
| Several accounts mentioned | Identify the *customer* account (ignore Starburst as an account) |
| Chorus transcript with auto-summary | Use the auto-summary as the base for Meeting Summary, enrich with the detail |
| A file with this name already exists | Warn and ask for confirmation before overwriting |
| Transcript in English, French account | Write the note in French (consistency with the account's other notes), unless Pascal explicitly asks for an English version |
| No Pascal action item in the transcript | Say "Aucun todo Pascal détecté" — do not modify `todo.md` |
| Action item already present in `todo.md` | Skip — do not duplicate |
