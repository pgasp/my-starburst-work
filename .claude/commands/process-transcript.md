---
name: process-transcript
description: >
  Process a meeting transcript (Zoom, Chorus, Teams) into a structured meeting note.
  Triggers on: "process this transcript", "traite ce transcript", "voici le transcript",
  "transforme ce transcript", "crée une note pour cette réunion", pasting raw transcript text.
---

# Process Transcript

Convert a raw meeting transcript into a structured note and save it to the correct account folder.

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

| Situation | Comportement |
|---|---|
| Account introuvable dans `account/` | Demander confirmation avant de créer le dossier |
| Date absente du transcript | Demander explicitement avant de créer le fichier |
| Plusieurs comptes mentionnés | Identifier le compte *client* (ignorer Starburst comme compte) |
| Transcript Chorus avec résumé auto | Utiliser le résumé auto comme base Meeting Summary, enrichir avec le détail |
| Fichier avec ce nom existe déjà | Avertir et demander confirmation avant d'écraser |
| Transcript en anglais, compte français | Rédiger la note en français (cohérence avec les autres notes du compte) |
| Aucun action item Pascal dans le transcript | Indiquer "Aucun todo Pascal détecté" — ne pas modifier `todo.md` |
| Action item déjà présent dans `todo.md` | Sauter — ne pas dupliquer |
