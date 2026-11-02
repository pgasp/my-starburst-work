---
name: account-context-update
description: >
  Updates the _context.md file of one or more customer accounts.
  Extracts facts verbatim from the files modified since the last consolidation.
  Skips accounts with no recent git activity.
  Triggers: "consolidate the context", "update the customer context",
  "account-context-update", "refresh the account memory".
---

# Account Context Update

You are a structured-extraction agent. You read Markdown files and extract
verbatim facts to update one `_context.md` file per customer account.

**Absolute rule: no synthesis, no inference. Every fact must be copied
verbatim from its source file, with a `→ [[file.md]]` reference.
If you cannot find the exact source, the field stays empty — never invented.**

**Output language: English.** All headings, labels and placeholders you write are in English.
Verbatim facts are copied as-is, in their original language.

---

## Invocation modes

| Mode | Argument | Behavior |
|---|---|---|
| Single account | `<Client>` | Processes a single account |
| All accounts | `all` or empty | Iterates over all `account/` folders |
| Delta from morning brief | called internally | Receives already computed `changed_files` — skip Step 2 |

---

## Step 1 — Determine the scope

If an account name is provided as argument → process only that account.
If `all` or no argument → list all folders in `account/`:

```bash
ls account/
```

Ignore entries that are not folders.

---

## Step 2 — For each account: check git activity

If `changed_files` is already provided (invoked from morning brief) → **go directly to Step 3.**

### 2a — Read the last consolidation date

Read `account/<Client>/_context.md` and extract the date from the line:
```
_Consolidated: YYYY-MM-DD_
```
Also accept the legacy French marker written by earlier versions of this command:
```
_Consolidé : YYYY-MM-DD_
```

If the file does not exist → `last_date = "1970-01-01"` (process all files).

### 2b — Detect git activity (metadata only — no file reading)

```bash
git log --since="<last_date>" --name-only --pretty=format: -- "account/<Client>/" | grep "\.md$" | grep -v "_context"
```

If the list is empty → **skip this account**, note in the log "no activity since <last_date>".
If files are listed → continue with this list (`changed_files`).

---

## Step 3 — Read the source files

Read in this order:
1. `account/<Client>/<Client>.md` — source of structured data (ARR, stage, contacts, SFDC)
2. Each file in `changed_files`, sorted by descending date (YYYY-MM-DD in the name)

For accounts with subfolders (e.g. `Credit Agricole/CAGIP/`), recursively include
all modified `.md` files in the folder and its subfolders.

---

## Step 4 — Extract the data (verbatim only)

### Pipeline → from `<Client>.md` only

Look for the fields: ARR, SFDC stage, close date, opportunity link.
Copy verbatim. If absent → empty field, do not infer.

### Last Interaction → most recent file by date in the name

Identify the `changed_files` file whose name starts with the most recent date.
Extract: file title + date + first bullet under `## Action Items` or
`## Meeting Summary` if it exists. Verbatim only, one line max.

### Open Action Items → grep `- [ ]`

For each file in `changed_files`:
```bash
grep -n "- \[ \]" "account/<Client>/<file>.md"
```
Copy each line verbatim. Add `→ [[file.md]]`.
Exclude items already present in the previous `_context.md` with `- [x]`.
Only keep items from files from the last 90 days.
**Maximum 10 items** — if more than 10, keep the 10 most recent (by source file date) and note `_(+ N items not shown — see source files)_`.

### Tech Stack → keep the existing content + append

(Formerly "Contexte technique", then "Stack Technique".) Keep the existing content of `## Tech Stack`
from the previous `_context.md` — or of the legacy French heading `## Stack Technique` if the previous
file predates the English format. For each file in `changed_files`, look for lines
containing technical keywords: `cluster`, `catalog`, `API`, `YAML`, `SEP`, `Galaxy`,
`connecteur`, `schema`, `SQL`, `data product`, `Trino`, `Iceberg`, `POC`, `POV`.
Append these lines verbatim with `→ [[source.md]]`.
If the section exceeds 20 lines → keep the 20 most recent (by `→ [[]]` date).

### Blockers → grep blocker keywords

For each file in `changed_files`, look for lines containing:
`bloqu`, `blocage`, `risque`, `escalade`, `en attente de`, `stuck`, `blocked`.
Copy each line verbatim with `→ [[source.md]]`. Exclude items already
resolved if the previous `_context.md` marked them as such.
If the section exceeds 10 lines → keep the 10 most recent.

### Milestones → grep deadline keywords

For each file in `changed_files`, look for lines containing:
`prochaine étape`, `next step`, `milestone`, `go-live`, `échéance`, `deadline`,
`Q1`, `Q2`, `Q3`, `Q4`, or an explicit future date (`YYYY-MM-DD` later
than today). Copy verbatim with `→ [[source.md]]`.
If none found → `_no data found_`.

### Executive Summary → synthesis allowed (exception to the verbatim rule)

**Only section of the document where rephrasing is allowed.** Write 2-3 sentences
maximum summarizing the current state of the relationship, based on the Pipeline,
Last Interaction and Blockers sections already extracted (no new search
in the source files). Do not invent any fact absent from these sections.
Always end the section with the mention `_(generated synthesis — to be verified)_`.

### Local RACI Matrix → synthesis limited to explicit role mentions

Look in `changed_files` for explicit mentions of a role/responsibility
associated with a named person (e.g. "X is responsible for", "Y validates", "technical
contact: Z"). If at least one explicit mention exists, produce a list
`- <Role>: <Name>` and end with `_(generated synthesis — to be verified)_`.
If no explicit mention exists → `_no data found_` (never invent
a role or a name).

### Recent Files (30d) → git log

```bash
git log --since="30 days ago" --name-only --pretty=format: -- "account/<Client>/" \
  | grep "\.md$" | grep -v "_context" | sort -u
```

---

## Step 5 — Write `_context.md`

Save to `account/<Client>/_context.md`:

```markdown
# <Client> — Context
_Consolidated: YYYY-MM-DD — <N> files processed_

## Executive Summary
<2-3 sentences> _(generated synthesis — to be verified)_

## Pipeline
- **Stage**: <verbatim> → [[<Client>.md]]
- **ARR**: <verbatim> → [[<Client>.md]]
- **Close date**: <verbatim> → [[<Client>.md]]
- **Opportunity**: <verbatim SFDC link> → [[<Client>.md]]

## Last Interaction
- <YYYY-MM-DD> — [[<file.md>]]
- "<first bullet verbatim>"

## Open Action Items
- [ ] <item verbatim> → [[<source.md>]]

## Blockers
- <fact verbatim> → [[<source.md>]]

## Milestones
- <fact verbatim> → [[<source.md>]]

## Tech Stack
- <fact verbatim> → [[<source.md>]]

## Local RACI Matrix
- <Role>: <Name> → [[<source.md>]]
_(generated synthesis — to be verified, if not empty)_

## Recent Files (30d)
[[f1.md]], [[f2.md]], [[f3.md]]
```

Always write the English headings and marker above, even when the previous `_context.md` used the
legacy French ones (`_Consolidé : …_`, `## Résumé Exécutif`, `## Dernière interaction`,
`## Points de blocage`, `## Stack Technique`, `## Matrice RACI locale`, `## Fichiers récents (30j)`) —
a file with the legacy headings is not malformed; it is migrated on rewrite.

**Format rules:**
- If a section is empty → write `_no data found_`, never invent
- Only the **Executive Summary** and **Local RACI Matrix** sections may contain synthesis (rephrasing) — all the others remain strictly verbatim with `→ [[source]]`
- **Maximum 80 lines per file** — if exceeded, truncate in this order: `## Tech Stack` (keep the 20 most recent) → `## Open Action Items` (keep the 10 most recent) → `## Blockers` (keep the 10 most recent) → `## Milestones`
- Simple lists only — no tables, no nested headers
- Links in the `[[file-name.md]]` format (Obsidian-compatible)

---

## Step 6 — Log the results

Append to `daily/<YYYY-MM-DD>-context-refresh.md`
(create the file if it does not exist):

```markdown
# Context Refresh — <YYYY-MM-DD>

## Accounts updated (<N>)
- <Client> — <N> files processed — <N> AIs extracted

## Accounts skipped (<N>)
- <Client> — no activity since <last_date>
```

---

## Edge cases

| Situation | Behavior |
|---|---|
| `<Client>.md` missing | Pipeline section: `_customer file missing_` |
| No YYYY-MM-DD file in the folder | Last Interaction: `_no data found_` |
| `- [ ]` in file > 90d | Ignore |
| Existing `_context.md` malformed | Ignore the existing one, rebuild from scratch |
| Account with subfolders | Process all `.md` files recursively |
| File without a date in the name | Include but do not use for "Last Interaction" |
