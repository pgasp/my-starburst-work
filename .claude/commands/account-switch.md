---
name: account-switch
description: >
  Activate a customer account's context: loads _context.md, renames the terminal tab,
  and changes the iTerm2 color by vertical.
  Triggers: "switch account", "change account", "activate the account", "switch over to [client]",
  "context [client]", "switch to [client]", "I'm working on [client]"
---

## Goal

Load a customer account's context, rename the terminal session, and change the color
of the iTerm2 tab to visually identify the active account.

## Steps

### 1. Identify the account

Extract the account name from the request. Map it to the folders in `account/`:

| Recognized aliases | Folder |
|---|---|
| BNPP, BNP | account/BNPP/ |
| CA, Crédit Agricole, Credit Agricole, CAGIP, CACIB | account/Credit Agricole/ |
| FT, France Travail | account/France Travail/ |
| IMSA | account/IMSA/ |
| SG, Société Générale | account/SG/ |
| LBP, La Banque Postale | account/La Banque Postale/ |
| CHU, CHU Toulouse | account/CHU Toulouse/ |
| INCA | account/INCA/ |
| Unicancer | account/Unicancer/ |
| CNAM | account/CNAM/ |
| CNSA | account/CNSA/ |
| CNAV | account/CNAV/ |
| CdC, Caisse des Dépôts | account/Caisse des Dépôts/ |
| Geodis | account/Geodis/ |
| ADP | account/ADP/ |
| SNCF | account/SNCF C&T/ |
| Telefonica | account/Telefonica/ |
| Thales | account/Thales/ |
| Uniko | account/Uniko/ |
| MGEN, Harmonie | account/MGEN/ or account/Harmonie Mutuelle/ |
| Partner | account/Partner/ |

If the account is not recognized, list `account/` and ask for confirmation.

### 2. Define the color by vertical

| Vertical | Accounts | R | G | B | Color label |
|---|---|---|---|---|---|
| **FSI — Banking** | BNPP, SG, LBP, IMSA | 30 | 80 | 200 | Blue |
| **FSI — Insurance / Mutual** | MGEN, Harmonie, Uniko | 0 | 130 | 180 | Cyan |
| **FSI — Crédit Agricole** | Credit Agricole | 0 | 110 | 60 | CA Green |
| **Gov** | France Travail, CNAM, CNSA, CNAV, CdC | 30 | 140 | 90 | Gov Green |
| **Health** | CHU Toulouse, INCA, Unicancer | 140 | 40 | 160 | Purple |
| **Retail / Transportation** | ADP, Geodis, SNCF, Carrefour, Thales | 200 | 100 | 20 | Orange |
| **Partner / Other** | Partner, Telefonica | 80 | 80 | 80 | Gray |

### 3. Apply the terminal changes

Run in a single Bash call with the account's R, G, B values:

```bash
# Terminal tab title (universal)
printf "\033]0;[CLIENT_NAME] — Pascal SE\007"

# iTerm2 tab color (macOS only)
printf "\033]6;1;bg;red;brightness;R\007\033]6;1;bg;green;brightness;G\007\033]6;1;bg;blue;brightness;B\007"
```

Replace `CLIENT_NAME`, `R`, `G`, `B` with the account's values.

### 4. Load the context

Read in this order:
1. `account/<Client>/_context.md` if it exists (< 7 days) → extract the key fields
2. Otherwise → `account/<Client>/<Client>.md`

### 5. Display the active account banner

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 ACTIVE ACCOUNT : [CLIENT_NAME]
 Vertical       : [FSI / Gov / Health / ...]
 Status         : [extracted from _context.md]
 ARR            : [if available]
 Next step      : [if available]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Absolute rule**: never invent content. Use only what is in the files read.
If a field is absent from the context, display `—`.

### 6. Record in the session registry

Run this Bash block, replacing `[CLIENT_NAME]` with the exact account name resolved in step 1:

```bash
python3 -c "
import json, os
sid = os.path.basename(os.environ.get('CLAUDE_JOB_DIR','')) or 'interactive'
f = '/Users/pascal.gasp/Documents/Obsidian/Work/.sessions/' + sid + '.json'
try:
    with open(f) as fp:
        data = json.load(fp)
except:
    data = {'session_id': sid}
data['account'] = '[CLIENT_NAME]'
data['task'] = 'Context — [CLIENT_NAME]'
with open(f, 'w') as fp:
    json.dump(data, fp, indent=2, ensure_ascii=False)
" 2>/dev/null || true
```

### 7. Display the session rename command

ALWAYS end with this block, on a line of its own, ready to copy:

```
▶ To rename the session: /rename [CLIENT_NAME] — Pascal SE
```

Replace `[CLIENT_NAME]` with the exact account name (e.g. `BNPP`, `France Travail`, `Credit Agricole`).
