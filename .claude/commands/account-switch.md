---
name: account-switch
description: >
  Activer le contexte d'un compte client : charge _context.md, renomme l'onglet terminal,
  et change la couleur iTerm2 par vertical.
  Triggers: "switch account", "change de compte", "active le compte", "bascule sur [client]",
  "contexte [client]", "switch to [client]", "je travaille sur [client]"
---

## Objectif

Charger le contexte d'un compte client, renommer la session terminal, et changer la couleur
de l'onglet iTerm2 pour identifier visuellement le compte actif.

## Étapes

### 1. Identifier le compte

Extraire le nom du compte depuis la demande. Mapper aux dossiers dans `account/` :

| Alias reconnus | Dossier |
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
| MGEN, Harmonie | account/MGEN/ ou account/Harmonie Mutuelle/ |
| Partner | account/Partner/ |

Si le compte n'est pas reconnu, lister `account/` et demander confirmation.

### 2. Définir la couleur par vertical

| Vertical | Comptes | R | G | B | Label couleur |
|---|---|---|---|---|---|
| **FSI — Banking** | BNPP, SG, LBP, IMSA | 30 | 80 | 200 | Bleu |
| **FSI — Assurance / Mutuelle** | MGEN, Harmonie, Uniko | 0 | 130 | 180 | Cyan |
| **FSI — Crédit Agricole** | Credit Agricole | 0 | 110 | 60 | Vert CA |
| **Gov** | France Travail, CNAM, CNSA, CNAV, CdC | 30 | 140 | 90 | Vert Gov |
| **Health** | CHU Toulouse, INCA, Unicancer | 140 | 40 | 160 | Violet |
| **Retail / Transports** | ADP, Geodis, SNCF, Carrefour, Thales | 200 | 100 | 20 | Orange |
| **Partner / Autre** | Partner, Telefonica | 80 | 80 | 80 | Gris |

### 3. Appliquer les changements terminal

Exécuter en un seul appel Bash avec les valeurs R, G, B du compte :

```bash
# Titre onglet terminal (universel)
printf "\033]0;[CLIENT_NAME] — Pascal SE\007"

# Couleur onglet iTerm2 (macOS uniquement)
printf "\033]6;1;bg;red;brightness;R\007\033]6;1;bg;green;brightness;G\007\033]6;1;bg;blue;brightness;B\007"
```

Remplacer `CLIENT_NAME`, `R`, `G`, `B` par les valeurs du compte.

### 4. Charger le contexte

Lire dans cet ordre :
1. `account/<Client>/_context.md` si existant (< 7 jours) → extraire les champs clés
2. Sinon → `account/<Client>/<Client>.md`

### 5. Afficher le bandeau compte actif

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 COMPTE ACTIF : [CLIENT_NAME]
 Vertical     : [FSI / Gov / Health / ...]
 Statut       : [extrait _context.md]
 ARR          : [si disponible]
 Prochaine étape : [si disponible]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Règle absolue** : ne jamais inventer de contenu. Utiliser uniquement ce qui est dans les fichiers lus.
Si un champ est absent du contexte, afficher `—`.

### 6. Enregistrer dans le registre de sessions

Exécuter ce bloc Bash en remplaçant `[CLIENT_NAME]` par le nom exact du compte résolu à l'étape 1 :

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

### 7. Afficher la commande de renommage session

Terminer TOUJOURS par ce bloc, sur une ligne seule, prête à copier :

```
▶ Pour renommer la session : /rename [CLIENT_NAME] — Pascal SE
```

Remplacer `[CLIENT_NAME]` par le nom exact du compte (ex: `BNPP`, `France Travail`, `Credit Agricole`).
