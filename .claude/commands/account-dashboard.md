---
name: account-dashboard
description: >
  Scan all account folders and generate a full account status report saved as dashboard.md
  at the Obsidian vault root. Triggers on: "mise à jour de mes comptes", "update my accounts",
  "génère le dashboard", "rafraîchis le dashboard", "donne-moi une vue de tous mes comptes",
  "active accounts", "mes comptes", "dashboard", "liste des comptes",
  "quels sont mes comptes", "show accounts", "refresh dashboard".
---

# Account Dashboard

Scan **every subfolder** in `account/`, read each fiche, and write a consolidated `dashboard.md` at the vault root. This is the single source of truth for account status — rebuild it entirely on each run.

## Steps

1. List all subdirectories in `account/` — process every one, no exceptions.
2. For each account folder:
   - Find the fiche file: the `.md` file whose name does **not** start with a 4-digit year (e.g. `INCA.md`, `Credit Agricole.md`). If none exists, flag the account as `⚠️ Pas de fiche`.
   - Find the most recent meeting note: the `.md` file with the latest `YYYY-MM-DD` prefix.
   - From the fiche, extract using the exact field names from the fiche template:
     - **Statut** (look for `✅`, `🟡`, `🔴`, `❌` in the `Statut` row of the SFDC table)
     - **ARR** (field `ARR`)
     - **Renouvellement** (field `Renouvellement`)
     - **AE** (field `AE`)
     - **Produit évalué** (field `Produit évalué`)
   - From the most recent meeting note filename, extract the date (`YYYY-MM-DD` prefix).
3. Categorize accounts into tiers based on status signals:
   - **Contrats actifs** (`✅ Abonnement actif`)
   - **Pipeline chaud** (`🟡` + dernière réunion dans les 30 derniers jours)
   - **Pipeline ouvert** (`🟡` + pas de réunion récente, ou ARR faible)
   - **Dormant / Perdu** (`❌ Perdu` ou `🔴 Pas d'abonnement actif` sans réunion récente)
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

- Lire les fiches entièrement pour extraire le statut — ne pas deviner depuis le nom du dossier.
- Si une fiche n'a pas de champ `Statut` explicite, inférer depuis les mots-clés SFDC (`Perdu`, `Disqualifié`, `Open`, `Closed Won`).
- Ne pas inclure le dossier `Partner` comme compte client — le mentionner en note de bas de page si activité récente.
- Ne pas modifier les fiches ou notes de réunion après écriture du dashboard.
- Les dates doivent être extraites des noms de fichiers — ne jamais les inventer.
- Si un champ (`AE`, `Renouvellement`, etc.) est absent de la fiche, afficher `—`.
