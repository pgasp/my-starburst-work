---
name: sessions
description: >
  Affiche toutes les sessions Claude Code actives (ce workspace + machine), en direct.
  Triggers: "/sessions", "show sessions", "liste des sessions", "quelles sessions sont ouvertes",
  "sessions actives", "what sessions are open", "où j'en suis sur mes autres sessions"
---

## Objectif

Donner une vue à jour de toutes les sessions Claude Code connues, en combinant :
- le **registre local** `.sessions/` (compte, dernière tâche connue — peut être périmé ou pollué)
- l'**état live** obtenu via `ListAgents` (source de vérité : qui est réellement joignable, idle/busy)
- un **rafraîchissement demandé** aux sessions vivantes via `SendMessage`, pour obtenir leur statut réel au lieu de deviner depuis un timestamp.

Le registre seul ne suffit pas : son champ `task` est écrit par un hook sur chaque prompt reçu, y compris un message cross-session — ce qui peut le polluer avec le texte brut du wrapper (`<cross-session-message from=...>`) au lieu d'une vraie description. `ListAgents`/`SendMessage` donnent l'état réel, indépendamment de ce bug.

## Étapes

### 1. Interroger les sessions en direct

Appeler l'outil `ListAgents` (pas de paramètre). Il retourne, pour chaque session atteignable sur cette machine (et les sessions cloud/autre machine si connecté à Remote Control) : nom, statut (idle/busy/offline), ancienneté. C'est la source de vérité pour "est-ce que cette session est encore vivante" — ne pas se fier uniquement à la colonne `status`/`last_activity` du registre.

### 2. Lire le registre local pour l'enrichissement (compte, dernière tâche connue)

Exécuter ce script via Bash :

```bash
python3 -c "
import json, glob, os
from datetime import datetime, timezone

sessions_dir = '/Users/pascal.gasp/Documents/Obsidian/Work/.sessions'
files = glob.glob(os.path.join(sessions_dir, '*.json'))

if not files:
    print('Aucune session enregistree.')
    exit()

sessions = []
for f in files:
    try:
        with open(f) as fp:
            data = json.load(fp)
        sessions.append(data)
    except:
        pass

now = datetime.now(timezone.utc)

def relative_time(ts):
    if not ts:
        return '?'
    try:
        dt = datetime.fromisoformat(ts.replace('Z', '+00:00'))
        diff = now - dt
        total = int(diff.total_seconds())
        if total < 60:
            return str(total) + 's'
        elif total < 3600:
            return str(total // 60) + 'min'
        else:
            h = total // 3600
            m = (total % 3600) // 60
            return (str(h) + 'h ' + str(m) + 'min') if m else (str(h) + 'h')
    except:
        return '?'

for s in sessions:
    try:
        dt = datetime.fromisoformat(s.get('last_activity','').replace('Z','+00:00'))
        if (now - dt).total_seconds() > 14400:
            s['status'] = 'ended'
    except:
        pass

sessions.sort(key=lambda s: s.get('last_activity',''), reverse=True)

print()
print('{:<20} {:<12} {:<14} {:<30} {:<14} {}'.format('NAME','SESSION','ACCOUNT','TASK','LAST ACTIVITY','STATUS'))
print('-' * 104)
for s in sessions:
    name = s.get('name', '-')[:18]
    sid = s.get('session_id','?')[:10]
    account = s.get('account','-')[:12]
    task = s.get('task','-')[:28]
    last = relative_time(s.get('last_activity',''))
    status = s.get('status','?')
    print('{:<20} {:<12} {:<14} {:<30} {:<14} {}'.format(name, sid, account, task, last, status))
print()
"
```

### 3. Fusionner et afficher le tableau

Combiner les deux sources (par nom de session, sinon par correspondance approximative — les identifiants `session_id` du registre et les refs `ListAgents` ne sont pas le même format) :

- **STATUS** vient de `ListAgents` (idle/busy/offline) quand la session y apparaît — c'est la valeur affichée, pas celle du registre.
- **ACCOUNT** et **LAST TASK** viennent du registre `.sessions/` quand disponible, sinon `-`.
- Une session listée par `ListAgents` mais absente du registre : l'ajouter quand même (ACCOUNT/TASK = `-`).
- Une session du registre marquée `ended` (>4h d'inactivité) et absente de `ListAgents` : la garder telle quelle, elle est bien terminée.
- Ne jamais reformater ou tronquer la table brute produite par le script Python (étape 2) autrement qu'en la présentant directement — mais la table finale affichée à l'utilisateur est la version fusionnée de cette étape, pas le brut de l'étape 2.

### 4. Rafraîchir le statut des sessions vivantes

Pour chaque session listée par `ListAgents` avec un statut `idle` ou `busy` (hors soi-même, qui n'apparaît pas dans la liste), envoyer via `SendMessage` un message court, par exemple :

> "Donne-moi en une ligne ton compte/sujet en cours et ton statut (bloqué, en attente de X, terminé, rien en cours)."

Envoyer ces demandes en parallèle (un seul message par session, pas de relance). Informer ensuite l'utilisateur, en clair, à qui la demande a été envoyée — les réponses arrivent de façon asynchrone (nouveaux tours de conversation) et ne peuvent pas être attendues dans cet appel : ne jamais fabriquer ou deviner leur contenu.

### 5. Restituer

- Afficher la table fusionnée (étape 3).
- Lister les demandes de statut envoyées (étape 4) et préciser qu'elles arriveront en asynchrone.

## Cas particuliers

| Cas | Comportement |
|---|---|
| `ListAgents` échoue ou ne retourne rien | Afficher uniquement le registre (étape 2 brute), avertir que le statut live n'a pas pu être vérifié — ne pas envoyer de `SendMessage` |
| Session dans `ListAgents` absente du registre | L'inclure avec ACCOUNT/TASK = `-` |
| Session du registre marquée `active`/`idle` mais absente de `ListAgents` | La marquer `offline`/injoignable dans la table fusionnée — le registre ment sur ce point |
| `task` du registre commence par `<cross-session-message` | Ignorer cette valeur (bug connu du hook), afficher `-` à la place |
| Session cloud / autre machine visible via `ListAgents` | L'inclure dans la table et dans les demandes de rafraîchissement comme une session locale |
| Beaucoup de sessions vivantes (>5) | Envoyer quand même une demande à chacune, mais prévenir l'utilisateur que plusieurs réponses vont arriver successivement |
