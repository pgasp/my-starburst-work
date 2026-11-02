---
name: account-dashboard
description: >
  Scan all account folders and generate a full account status report saved as dashboard.md
  at the Obsidian vault root. Triggers on: "update of my accounts", "update my accounts",
  "generate the dashboard", "refresh the dashboard", "give me a view of all my accounts",
  "active accounts", "my accounts", "dashboard", "list of accounts",
  "what are my accounts", "show accounts", "refresh dashboard".
---

# Account Dashboard

Scan **every subfolder** in `account/`, read each fiche, and write a consolidated `dashboard.md` at the vault root. This is the single source of truth for account status — rebuild it entirely on each run.

## Steps

1. List all subdirectories in `account/` — process every one, no exceptions.
2. For each account folder:
   - Find the fiche file: the `.md` file whose name does **not** start with a 4-digit year (e.g. `INCA.md`, `Credit Agricole.md`). If none exists, flag the account as `⚠️ No fiche`.
   - Find the most recent meeting note: the `.md` file with the latest `YYYY-MM-DD` prefix.
   - From the fiche, extract using the exact field names from the fiche template. Fiches created before the English template use French field names — accept both (English / legacy French):
     - **Status** (look for `✅`, `🟡`, `🔴`, `❌` in the `Status` / `Statut` row of the SFDC table)
     - **ARR** (field `ARR`)
     - **Renewal** (field `Renewal` / `Renouvellement`)
     - **AE** (field `AE`)
     - **Product evaluated** (field `Product evaluated` / `Produit évalué`)
   - From the most recent meeting note filename, extract the date (`YYYY-MM-DD` prefix).
3. Categorize accounts into tiers based on status signals:
   - **Active contracts** (`✅ Active subscription`, or legacy `✅ Abonnement actif`)
   - **Hot pipeline** (`🟡` + last meeting within the last 30 days)
   - **Open pipeline** (`🟡` + no recent meeting, or low ARR)
   - **Dormant / Lost** (`❌ Lost` / legacy `❌ Perdu`, or `🔴 No active subscription` / legacy `🔴 Pas d'abonnement actif`, with no recent meeting)
4. Overwrite `dashboard.md` at the vault root (`~/Documents/Obsidian/Work/dashboard.md`) using the template below.
5. Confirm to the user: "Dashboard updated → `dashboard.md`" with a one-line count: e.g. "5 active contracts · 6 hot pipeline · 3 open · 2 dormant".

## Output Template

```markdown
# Accounts Dashboard
_Updated: YYYY-MM-DD_

## ✅ Active contracts
| Account | Product | ARR | Renewal | AE | Last meeting |
|---|---|---|---|---|---|
| Account | SEP / Galaxy | $X | MMM YYYY | First name | YYYY-MM-DD |

## 🟡 Hot pipeline
| Account | Product evaluated | AE | Last meeting | Key signal |
|---|---|---|---|---|
| Account | SEP / Galaxy | First name | YYYY-MM-DD | One-line context |

## 🟡 Open pipeline
| Account | AE | Last meeting | Notes |
|---|---|---|---|
| Account | First name | YYYY-MM-DD | Short note |

## 🔴 Dormant / Lost
| Account | Last meeting | Notes |
|---|---|---|
| Account | YYYY-MM-DD | Short note |

---
_For a detailed brief on an account: `/account-research <Account>`_
```

## Rules

- Read the fiches in full to extract the status — do not guess from the folder name.
- If a fiche has no explicit `Status` / `Statut` field, infer from the SFDC keywords (`Lost`, `Perdu`, `Disqualified`, `Disqualifié`, `Open`, `Closed Won`).
- Do not include the `Partner` folder as a customer account — mention it in a footnote if there is recent activity.
- Do not modify the fiches or meeting notes after writing the dashboard.
- Dates must be extracted from file names — never invent them.
- If a field (`AE`, `Renewal`, etc.) is absent from the fiche, display `—`.
