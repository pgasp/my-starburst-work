---
name: vault-archive
description: >
  Archives vault notes older than 12 months into archive/ (mirrored tree, git mv),
  lists the heavy binaries to move out of the vault and compacts the git repository.
  Always in two phases: plan (read-only) then apply after Pascal's validation.
  Triggers: "archive the vault", "compact the vault", "vault-archive", "clean up the vault".
---

# Vault Archive

You archive the old notes of the `~/Documents/Obsidian/Work` vault without losing anything:
everything goes through `git mv` (history preserved, reversible with `git revert`), nothing is deleted.

**Absolute rules**
- `plan` mode by default: read-only, you produce the list and you stop.
- `apply` mode only after Pascal's explicit validation of **today's** plan.
- No file deletion. No git history rewrite without an explicit request (Step 6).
- No note content in the report: paths and dates only.

---

## Invocation modes

| Mode | Argument | Behavior |
|---|---|---|
| Plan | empty or `plan` | Steps 0 → 4, no file modified |
| Apply | `apply` | Steps 0 → 5 on the validated plan |
| History purge | `purge-history` | Step 6 only, on explicit request |

---

## Step 0 — Preconditions

```bash
cd ~/Documents/Obsidian/Work
git status --short | wc -l          # must be 0
CUTOFF=$(date -v-12m +%Y-%m-%d)     # macOS; threshold = today - 12 months
```

If the git tree is not clean → **stop**: ask Pascal to commit first
(otherwise the archiving gets mixed with in-progress changes and can no longer be cleanly reverted).

---

## Step 1 — Candidate notes

A note is a candidate if **both** conditions are true:
1. its name starts with a `YYYY-MM-DD` date earlier than `CUTOFF`;
2. it has not been **modified** in git after `CUTOFF`:
   `git log -1 --format=%cs --diff-filter=M -- <file>` empty or earlier than `CUTOFF`.
   The `--diff-filter=M` ignores the initial vault import and moves, which are
   not edits. An old note that was actually edited recently stays in place.

```bash
find . -path ./.git -prune -o -path '*/archive/*' -prune -o \
  -name '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]*.md' -print
```

**Destination — existing vault convention**:
- note under `account/<Client>/…` → `account/<Client>/archive/…` (sub-path preserved,
  e.g. `account/Credit Agricole/CAGIP/x.md` → `account/Credit Agricole/archive/CAGIP/x.md`);
- other top-level folder (`daily/`, `weekly/`, `events/`, `research/`…) →
  `<folder>/archive/…`.

**Exclusions (never archived)**: files at the root (`CLAUDE.md`, `ONBOARDING.md`,
`todo.md`, `dashboard.md`…), `Doctrine/`, `template/`, `templates/`, any `_context.md`,
any account fiche `account/<Client>/<Client>.md`, anything already in an `archive/` folder.

**Name uniqueness**: Obsidian resolves `[[links]]` by file name. If the name of a
candidate exists elsewhere in the vault → mark it `skip (ambiguous name)`.

---

## Step 2 — Inactive accounts

For each `account/<Client>/` folder: last commit touching the folder
(`git log -1 --format=%cs -- "account/<Client>"`).
If earlier than `CUTOFF` → inactive account: propose archiving **the whole folder**
to `account/<Client>/archive/`, except `<Client>.md` and `_context.md`, which stay in place
as the entry point.
Before the apply, run `/account-context-update <Client>` so that `_context.md` is up to date.

---

## Step 3 — Explicit path links

`[[name]]` links survive the move. Links written with a path do not:
search the whole vault for `[[<path>/…` and `](<path>…)` pointing to a candidate.
List the affected notes: they will be fixed in Step 5.

---

## Step 4 — Heavy binaries (list only)

```bash
find . -path ./.git -prune -o -type f \
  \( -name '*.pptx' -o -name '*.pdf' -o -name '*.docx' -o -name '*.xlsx' \) -size +1M -print
```

Moving them within the vault does not reduce its size. The only way to slim it down is to
**move them out** of the vault: Pascal drops them into Google Drive, and the note keeps a link
to the Drive. You do no upload yourself without explicit validation.

### Plan report

Present to Pascal, then stop:

```
Cutoff             : <CUTOFF>
Notes to archive   : N  (list path → archive/path)
Skipped            : N  (reason: recently edited / ambiguous name)
Inactive accounts  : <list>
Links to fix       : N  (files)
Binaries > 1 MB    : N, <total size>  (to move out to Drive)
Git repository     : <git count-objects -vH : size-pack>
```

---

## Step 5 — Apply (after validation)

1. For each validated candidate (destination computed in Step 1):
   `mkdir -p "$(dirname "<destination>")" && git mv "<path>" "<destination>"`
2. Fix the path links listed in Step 3 (replace with the destination path).
3. Single commit:
   `git commit -m "Archive notes older than 12 months (cutoff <CUTOFF>)"`
4. Risk-free compaction: `git gc --prune=now` then `git count-objects -vH` (before/after).
5. Report: number of files moved, links fixed, pack size before/after.

**Single recommendation, to be done by Pascal in Obsidian**: Settings → Files and links →
*Excluded files* → add the pattern `archive/` (covers all `archive/` folders). Archived notes then drop out of search,
the graph and link suggestions, but remain openable.

To undo: `git revert <commit>`.

---

## Step 6 — Git history purge (destructive, on explicit request only)

The git pack contains the old versions of the binaries: `git gc` does not remove them.
Removing them requires rewriting history (`git filter-repo --strip-blobs-bigger-than 1M`),
which:
- changes all commit identifiers;
- requires a `push --force` if the vault has a remote, and breaks any other clone;
- is **irreversible** without a backup.

Before any execution: full backup of the folder (`cp -R` to a location
outside the vault), exact announcement of the commands to Pascal, then explicit validation.
Never chain it automatically after Step 5.
