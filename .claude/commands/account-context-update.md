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

**Output language: French by default (customer files); write in English only if Pascal explicitly asks for an English version.**
The headings, marker, labels and placeholders you write are the French ones shown below. Verbatim facts are copied as-is, in their original language.
When reading an existing `_context.md`, accept both the French and the English forms (files written in English during a short window use English headings and markers).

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
_Consolidé : YYYY-MM-DD_
```
Also accept the English marker (files written in English):
```
_Consolidated: YYYY-MM-DD_
```

If the file does not exist → `last_date = "1970-01-01"` (process all files).

### 2b — Detect git activity (metadata only — no file reading)

```bash
git -c core.quotepath=false log --since="<last_date>" --name-only --pretty=format: -- "account/<Client>/" \
  | grep "\.md$" | grep -v "_context" | grep -v "/archive/" | sort -u
```

`core.quotepath=false` is mandatory: without it git quotes accented file names (`Souveraineté`, `évolution`) and
`grep "\.md$"` silently drops them. Files under `archive/` are excluded: a move to `archive/` is not account activity.

**Complete with the file-name date** — `git log --since` misses notes whose commit date predates `last_date`
(e.g. a note written later but committed in a batch). Add every non-archived `.md` file of the account whose name
starts with a date `YYYY-MM-DD` strictly later than `last_date`:

```bash
find "account/<Client>" -name "20??-??-??*.md" -not -path "*/archive/*" | while read f; do
  d=$(basename "$f" | cut -c1-10); [[ "$d" > "<last_date>" ]] && echo "$f"; done
```

`changed_files` = union of both lists (deduplicated), only files that still exist.
If the union is empty → **skip this account**, note in the log "aucune activité depuis <last_date>".
Accounts flagged as transferred (vault `CLAUDE.md`, section "Transferred accounts", or a "Compte transféré" banner in
`<Client>.md`) are always skipped, logged as "compte transféré".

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

### Last Interaction (`## Dernière interaction`) → most recent file by date in the name

Identify the `changed_files` file whose name starts with the most recent date.
Extract: file title + date + first bullet under `## Action Items` or
`## Meeting Summary` if it exists. Verbatim only, one line max.

### Open Action Items → checkboxes + `Action Items` section bullets + carry-forward

Three sources, merged:

1. **Checkboxes** — for each file in `changed_files`:
   ```bash
   grep -n -- "- \[ \]" "account/<Client>/<file>.md"
   ```
2. **Action Items bullets** — many meeting notes write their actions as plain bullets, not checkboxes. For each file
   in `changed_files`, also take every top-level bullet (`- ` or `* `) under a heading named `## Action Items`,
   `## Actions`, `## Next Steps`, `## Prochaines étapes` or `## Actions ouvertes`, up to the next heading. Skip bullets
   marked done (`- [x]`, `✅`, `~~strikethrough~~`, or text such as "fait", "done", "envoyé ✅"). Write them as `- [ ]`.
3. **Carry-forward** — keep every `- [ ]` item of the previous `_context.md` whose source file (`→ [[…]]`) is not in
   `changed_files`, as long as that source still exists and is ≤ 90 days old by the date in its name, and the item does
   not appear as done (`- [x]`, `✅`, strikethrough) in its source or in the new notes. These items were open at the last
   consolidation and nothing has closed them: never drop them just because their file did not change.

For all three: copy verbatim, add `→ [[file.md]]`, deduplicate (same text = one item, keep the most recent source).
Exclude items present in the previous `_context.md` with `- [x]`.
Only keep items from files from the last 90 days.
**Maximum 10 items** — if more than 10, keep the 10 most recent (by source file date) and note
`_(+ N items non affichés — <source1>: n1, <source2>: n2…)_` so that the hidden items can be found again.

### Tech Stack (`## Stack Technique`) → keep the existing content + append

(Formerly "Contexte technique".) Keep the existing content of `## Stack Technique`
from the previous `_context.md` — or of `## Tech Stack` if the previous file was written in English. For each file in `changed_files`, look for lines
containing technical keywords: `cluster`, `catalog`, `API`, `YAML`, `SEP`, `Galaxy`,
`connecteur`, `schema`, `SQL`, `data product`, `Trino`, `Iceberg`, `POC`, `POV`.
Append these lines verbatim with `→ [[source.md]]`.
If the section exceeds 20 lines → keep the 20 most recent (by `→ [[]]` date).

### Blockers (`## Points de blocage`) → grep blocker keywords

For each file in `changed_files`, look for lines containing:
`bloqu`, `blocage`, `risque`, `escalade`, `en attente de`, `stuck`, `blocked`.
Copy each line verbatim with `→ [[source.md]]`. Exclude items already
resolved if the previous `_context.md` marked them as such.
**Carry-forward**: keep the previous `_context.md` blockers whose source is not in `changed_files`, unless a newer note
states they are resolved or obsolete (same rule as action items).
If the section exceeds 10 lines → keep the 10 most recent.

### Milestones → grep deadline keywords

For each file in `changed_files`, look for lines containing:
`prochaine étape`, `next step`, `milestone`, `go-live`, `échéance`, `deadline`,
`Q1`, `Q2`, `Q3`, `Q4`, or an explicit future date (`YYYY-MM-DD` later
than today). Copy verbatim with `→ [[source.md]]`.
If none found → `_aucune donnée trouvée_`.

### Executive Summary (`## Résumé Exécutif`) → synthesis allowed (exception to the verbatim rule)

**Only section of the document where rephrasing is allowed.** Write 2-3 sentences
maximum summarizing the current state of the relationship, based on the Pipeline,
Last Interaction and Blockers sections already extracted (no new search
in the source files). Do not invent any fact absent from these sections.
Always end the section with the mention `_(synthèse générée — à vérifier)_`.

### Local RACI Matrix (`## Matrice RACI locale`) → synthesis limited to explicit role mentions

Look in `changed_files` for explicit mentions of a role/responsibility
associated with a named person (e.g. "X is responsible for", "Y validates", "technical
contact: Z"). If at least one explicit mention exists, produce a list
`- <Rôle> : <Nom>` and end with `_(synthèse générée — à vérifier)_`.
If no explicit mention exists → `_aucune donnée trouvée_` (never invent
a role or a name).

### Recent Files (`## Fichiers récents (30j)`) → git log

```bash
git -c core.quotepath=false log --since="30 days ago" --name-only --pretty=format: -- "account/<Client>/" \
  | grep "\.md$" | grep -v "_context" | grep -v "/archive/" | sort -u
```

---

## Step 5 — Write `_context.md`

Save to `account/<Client>/_context.md`:

```markdown
# <Client> — Context
_Consolidé : YYYY-MM-DD — <N> fichiers traités_

## Résumé Exécutif
<2-3 phrases> _(synthèse générée — à vérifier)_

## Pipeline
- **Stage** : <verbatim> → [[<Client>.md]]
- **ARR** : <verbatim> → [[<Client>.md]]
- **Close date** : <verbatim> → [[<Client>.md]]
- **Opportunité** : <lien SFDC verbatim> → [[<Client>.md]]

## Dernière interaction
- <YYYY-MM-DD> — [[<fichier.md>]]
- "<premier bullet verbatim>"

## Open Action Items
- [ ] <item verbatim> → [[<source.md>]]

## Points de blocage
- <fait verbatim> → [[<source.md>]]

## Milestones
- <fait verbatim> → [[<source.md>]]

## Stack Technique
- <fait verbatim> → [[<source.md>]]

## Matrice RACI locale
- <Rôle> : <Nom> → [[<source.md>]]
_(synthèse générée — à vérifier, si non vide)_

## Fichiers récents (30j)
[[f1.md]], [[f2.md]], [[f3.md]]
```

Write the French headings and marker above by default. If the previous `_context.md` was written in English
(`_Consolidated: …_`, `## Executive Summary`, `## Last Interaction`, `## Blockers`, `## Tech Stack`,
`## Local RACI Matrix`, `## Recent Files (30d)`), it is not malformed: read it and rewrite it with the French headings
(unless Pascal explicitly asked for an English version).

**Format rules:**
- If a section is empty → write `_aucune donnée trouvée_`, never invent
- Only the **Résumé Exécutif** and **Matrice RACI locale** sections may contain synthesis (rephrasing) — all the others remain strictly verbatim with `→ [[source]]`
- **Maximum 80 lines per file** — if exceeded, truncate in this order: `## Stack Technique` (keep the 20 most recent) → `## Open Action Items` (keep the 10 most recent) → `## Points de blocage` (keep the 10 most recent) → `## Milestones`
- Simple lists only — no tables, no nested headers
- Links in the `[[file-name.md]]` format (Obsidian-compatible)

---

## Step 6 — Log the results

Append to `daily/<YYYY-MM-DD>-context-refresh.md`
(create the file if it does not exist):

```markdown
# Context Refresh — <YYYY-MM-DD>

## Comptes mis à jour (<N>)
- <Client> — <N> fichiers traités — <N> AIs extraits

## Comptes skippés (<N>)
- <Client> — aucune activité depuis <last_date>
```

---

## Edge cases

| Situation | Behavior |
|---|---|
| `<Client>.md` missing | Pipeline section: `_fiche client absente_` |
| No YYYY-MM-DD file in the folder | Dernière interaction: `_aucune donnée trouvée_` |
| `- [ ]` in file > 90d | Ignore |
| Existing `_context.md` malformed | Ignore the existing one, rebuild from scratch |
| Account with subfolders | Process all `.md` files recursively |
| File without a date in the name | Include but do not use for "Dernière interaction" |
