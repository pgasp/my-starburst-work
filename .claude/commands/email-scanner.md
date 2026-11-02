---
name: email-scanner
description: >
  Scan Gmail for unanswered customer emails and add them to todo.md.
  Triggered automatically each morning before the brief, or manually with
  "scan my emails", "check my customer emails", "unanswered emails".
---

# Email Scanner

Scan Gmail for customer emails awaiting a response from Pascal, and add
unhandled items to `todo.md`. Read-only on all account files — never modify
fiches or meeting notes.

**Output language: French by default (customer files); write in English only if Pascal explicitly asks for an English version.**

---

## Step 1 — Search Gmail

Run these two searches **in parallel**:

**A — External inbox, 3–7 days without reply (normal)**
```
is:inbox -from:starburstdata.com newer_than:7d older_than:3d
```

**B — External inbox, >7 days without reply (urgent)**
```
is:inbox -from:starburstdata.com older_than:7d newer_than:30d
```

---

## Step 2 — Filter threads

For each thread returned:

1. **Skip** if the last message was sent by `pascal.gasp@starburstdata.com`
   (Pascal already replied — thread is handled).
2. **Skip** if the sender domain is `@starburstdata.com` (internal Starburst).
3. **Skip** if the subject contains: `noreply`, `no-reply`, `notification`,
   `newsletter`, `unsubscribe`, `invoice`, `facture`, `automated` — these are
   transactional/automated emails.
4. **Keep** all other threads — these are external contacts awaiting a response.

---

## Step 3 — Deduplicate against todo.md

Read `~/Documents/Obsidian/Work/todo.md`.

For each kept thread, check if the account name or subject is already mentioned
in an open `[ ]` item in todo.md. If yes, skip — avoid duplicate entries.

---

## Step 4 — Identify the account

For each kept thread, infer the account from the sender domain or subject:

| Domain / Signal | Account |
|---|---|
| `@bnpparibas.com`, `@claranet.com` (INCA context) | BNPP or INCA |
| `@institutcancer.fr` | INCA |
| `@geodis.com` | Geodis |
| `@ca-gip.fr`, `ca-egypt`, `credit agricole` | Credit Agricole |
| `@connect-tech.sncf` | SNCF C&T |
| `@thalesgroup.com` | Thales |
| `@adp.com` | ADP |
| `pole-emploi.fr`, `francetravail` | France Travail |
| `@uniko` | Uniko |
| Unknown external domain | Général |

---

## Step 5 — Add to todo.md

For each unhandled thread, append an item to the correct section of
`~/Documents/Obsidian/Work/todo.md`:

- Search B (>7 days) → `## 🔴 Urgent`
- Search A (3–7 days) → `## 🟡 Normal`

Item format:
```
- [ ] **{Account}** — Répondre à {Sender Name} _(ajouté {YYYY-MM-DD})_
  > Sujet : "{Subject}" — sans réponse depuis {N} jours
```

Insert at the **top** of the relevant section (most recent first).

---

## Step 6 — Report

Output a short summary:
- Number of threads scanned
- Number of items added to todo.md (with account and subject)
- Number skipped (already in todo or already replied)

If nothing new was found: "Aucun email client en attente de réponse."

---

## Rules

- **Never modify** account fiches, meeting notes, or any file other than `todo.md`.
- **Never send emails** — read and write to todo.md only.
- If `todo.md` does not exist, create it with the standard structure before appending.
- Limit to threads newer than 30 days — ignore older threads.
