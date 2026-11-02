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

**Output language: French by default (customer files); write in English only if Pascal explicitly asks for an English version.**

## Steps

1. List all subdirectories in `account/` — process every one, no exceptions.
2. For each account folder:
   - Find the fiche file: the `.md` file whose name does **not** start with a 4-digit year (e.g. `INCA.md`, `Credit Agricole.md`). If none exists, flag the account as `⚠️ Pas de fiche`.
   - Find the most recent meeting note: the `.md` file with the latest `YYYY-MM-DD` prefix.
   - From the fiche, extract using the exact field names from the fiche template. Fiches use French field names; a few written in English use English ones — accept both (English / French):
     - **Status** (look for `✅`, `🟡`, `🔴`, `❌` in the `Status` / `Statut` row of the SFDC table)
     - **ARR** (field `ARR`)
     - **Renewal** (field `Renewal` / `Renouvellement`)
     - **AE** (field `AE`)
     - **Product evaluated** (field `Product evaluated` / `Produit évalué`)
   - From the most recent meeting note filename, extract the date (`YYYY-MM-DD` prefix).
3. Categorize accounts into tiers based on status signals:
   - **Active contracts** (`✅ Abonnement actif`, or English `✅ Active subscription`)
   - **Hot pipeline** (`🟡` + last meeting within the last 30 days)
   - **Open pipeline** (`🟡` + no recent meeting, or low ARR)
   - **Dormant / Lost** (`❌ Perdu` / English `❌ Lost`, or `🔴 Pas d'abonnement actif` / English `🔴 No active subscription`, with no recent meeting)
4. Overwrite `dashboard.md` at the vault root (`~/Documents/Obsidian/Work/dashboard.md`) using the template below.
5. Confirm to the user: "Dashboard mis à jour → `dashboard.md`" with a one-line count: e.g. "5 contrats actifs · 6 pipeline chaud · 3 ouverts · 2 dormants".

## Output Template

```markdown
# Dashboard Comptes
_Mis à jour : YYYY-MM-DD_

## ✅ Contrats actifs
| Compte | Produit | ARR | Renouvellement | AE | Dernière réunion |
|---|---|---|---|---|---|
| Compte | SEP / Galaxy | $X | MMM YYYY | Prénom | YYYY-MM-DD |

## 🟡 Pipeline chaud
| Compte | Produit évalué | AE | Dernière réunion | Signal clé |
|---|---|---|---|---|
| Compte | SEP / Galaxy | Prénom | YYYY-MM-DD | Contexte en une ligne |

## 🟡 Pipeline ouvert
| Compte | AE | Dernière réunion | Notes |
|---|---|---|---|
| Compte | Prénom | YYYY-MM-DD | Note courte |

## 🔴 Dormant / Perdu
| Compte | Dernière réunion | Notes |
|---|---|---|
| Compte | YYYY-MM-DD | Note courte |

---
_Pour un brief détaillé sur un compte : `/account-research <Compte>`_
```

## Rules

- Read the fiches in full to extract the status — do not guess from the folder name.
- If a fiche has no explicit `Status` / `Statut` field, infer from the SFDC keywords (`Lost`, `Perdu`, `Disqualified`, `Disqualifié`, `Open`, `Closed Won`).
- Do not include the `Partner` folder as a customer account — mention it in a footnote if there is recent activity.
- Do not modify the fiches or meeting notes after writing the dashboard.
- Dates must be extracted from file names — never invent them.
- If a field (`AE`, `Renewal`, etc.) is absent from the fiche, display `—`.
