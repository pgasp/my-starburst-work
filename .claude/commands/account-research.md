---
name: account-research
description: >
  Research an account using internal data (Glean, Chorus, SFDC) and local notes.
  Triggers on: "research [account]", "prepare me a brief on", "give me the context on",
  "what do we know about [account]", "intel on", "brief on [account]",
  "who is [account]", "context [account]".
---

# Account Research

Build a complete picture of an account by combining local vault notes, Glean (Chorus + SFDC), and optional web search.

**Output language: French by default (customer files); write in English only if Pascal explicitly asks for an English version.**

## Steps

Run steps 1–3 in parallel, then synthesize.

### Step 1 — Local Vault
- Find the account folder: `account/<Account>/`
- Read the fiche file (the `.md` without a date prefix, e.g. `INCA.md`)
- List all meeting notes (files with `YYYY-MM-DD` prefix) and read the 3 most recent ones
- Extract: SFDC status, ARR, contacts, open action items, last discussed topics

### Step 2 — Glean (run search and chat in parallel)
- `search`: query `"<Account> Chorus"` → surface post-call summaries from Chorus emails (sender: `do.not.reply@chorus.ai`)
- `search`: query `"<Account> Salesforce"` or `"<Account> SFDC"` → surface logged tasks and CRM activity
- `search`: query `"<Account> Starburst"` → any internal docs, Slack threads, proposals
- `chat`: ask `"What do we know about <Account>? Summarize recent interactions, key contacts, and open topics."` → synthesized view
- Extract: call summaries, decision signals, objections, next steps mentioned internally

### Step 3 — Web Search (optional, skip if account is internal/gov with no public profile)
- `"<Account> data platform"` or `"<Account> data infrastructure"`
- `"<Account> news 2025 2026"`
- `"<Account> open positions data engineering"`
- Extract: tech stack signals, strategic initiatives, org changes, hiring trends

### Step 4 — Synthesize & Write
Combine all sources into a research brief and save it to `account/<Account>/<YYYY-MM-DD> - Research Brief.md`.

## Output Template

```markdown
# Research Brief — <Account>
_Généré le : YYYY-MM-DD_

## Synthèse rapide
[2–3 phrases : où en est le compte, opportunité ou risque principal, prochaine action recommandée]

## Statut SFDC
| Champ | Valeur |
|---|---|
| **Statut** | ✅/🟡/🔴 |
| **ARR** | $X ou — |
| **Renouvellement** | MMM YYYY ou — |
| **Produit évalué** | SEP / Galaxy / — |
| **Dernière réunion** | YYYY-MM-DD |
| **AE** | Prénom Nom |

## Contacts clés
| Nom | Rôle | Notes |
|---|---|---|
| Nom | Titre | ex. sponsor technique principal |

## Ce qu'on sait (interne)
### Appels récents (Chorus)
- [Date] — [Point clé du résumé d'appel]

### Activité CRM (SFDC via Glean)
- [Tâche ou activité loggée]

### Actions ouvertes
- [ ] [Responsable] — [Action]

## Intel externe (Web)
### Signaux marché
- [Signal et pertinence pour le pitch Starburst]

### Recrutement
- [Postes ouverts pertinents]

## Signaux de qualification
| Signal | Statut |
|---|---|
| Budget identifié | ✅ / ❓ / ❌ |
| Champion technique | ✅ / ❓ / ❌ |
| Cas d'usage défini | ✅ / ❓ / ❌ |
| Timeline | ✅ / ❓ / ❌ |
| Compétition | [Noms ou inconnu] |

## Prochaine action recommandée
**Action :** [Prochaine étape concrète]
**Avec :** [Personne]
**Accroche :** [Angle d'entrée]

## Sources
- Fiche locale + notes de réunion
- Glean : [requêtes utilisées]
- Web : [si applicable]
```

## Rules
- Never invent contacts, ARR figures, or call summaries — only report what sources return.
- If Glean returns nothing for an account, say so explicitly rather than skipping the section.
- If no account folder exists, say so and offer to run `/new-account` first.
- Web search is optional — skip for public sector accounts with minimal web presence (CNAM, CNSA, France Travail) unless the user explicitly asks for it.
- After writing the brief, confirm in chat: "Brief sauvegardé → `account/<Account>/YYYY-MM-DD - Research Brief.md`" and show the Synthèse rapide inline.
