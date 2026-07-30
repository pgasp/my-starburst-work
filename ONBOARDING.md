# Workspace Starburst — Guide de démarrage

Bienvenue. Ce guide te permet de bootstrapper ton propre environnement de travail Starburst en moins de 30 minutes.

---

## Ce que tu obtiens

Un workspace **Obsidian + Claude Code** pour gérer tes comptes clients :
- Notes de réunion structurées automatiquement depuis les transcripts Zoom/Chorus
- Brief quotidien avec ton agenda et tes actions ouvertes
- Suivi de contexte par compte (statut, prochaine étape, ARR)
- Scanner d'emails → todo automatique
- Tracker de sessions ouvertes

---

## Étape 1 — Prérequis

Installe ces outils si ce n'est pas déjà fait :

| Outil | Lien | Notes |
|---|---|---|
| **Obsidian** | https://obsidian.md | Gratuit |
| **Claude Code** | https://claude.ai/code | CLI ou app desktop |
| **Git** | https://git-scm.com | Pour cloner le repo |

---

## Étape 2 — Cloner le repo

```bash
git clone https://github.com/pgasp/my-starburst-work.git ~/Documents/Obsidian/Starburst
```

> Tu peux choisir un autre chemin — adapte les étapes suivantes en conséquence.

---

## Étape 3 — Ouvrir dans Obsidian

1. Lancer Obsidian
2. **Open folder as vault** → sélectionner `~/Documents/Obsidian/Starburst`
3. Faire confiance au vault si demandé

---

## Étape 4 — Connecter les MCPs dans Claude Code

Les MCPs (Model Context Protocol) connectent Claude à tes outils. À configurer une seule fois.

Ouvre Claude Code dans le dossier du workspace :

```bash
cd ~/Documents/Obsidian/Starburst
claude
```

Dans Claude Code, connecte ces intégrations via **Paramètres > Connexions** (ou `/mcp`) :

| Intégration | Pourquoi |
|---|---|
| **Gmail** | Scanner les emails sans réponse → todo |
| **Google Calendar** | Brief quotidien avec ton agenda |
| **Google Drive** | Lire les SOWs, RFPs, decks partagés |
| **Glean** | Recherche Chorus post-call, Salesforce, base interne |
| **Slack** | Rechercher des conversations internes |
| **Zoom** | Récupérer les transcripts de réunions |

> **Note** : chaque connexion est personnelle — tu t'authentifies avec ton propre compte.

---

## Étape 5 — Créer ton premier dossier compte

Lance Claude Code dans le workspace et tape :

```
/new-account [Nom du compte]
```

Exemple : `/new-account Société Générale`

Claude crée automatiquement `account/Société Générale/` avec la fiche client.

---

## Étape 6 — Tour des skills disponibles

Tape `/` dans Claude Code pour voir toutes les commandes. Voici celles utiles pour un AE :

### Quotidien

| Skill | Usage |
|---|---|
| `/morning-brief` | Brief du jour : agenda GCal + actions ouvertes. Lance ça le matin. |
| `/email-scanner` | Scanne Gmail → ajoute les emails sans réponse dans `todo.md` |
| `/sessions` | Voir toutes tes sessions Claude Code ouvertes et leur contexte |

### Comptes

| Skill | Usage |
|---|---|
| `/account-switch [compte]` | Charge le contexte d'un compte, change la couleur de l'onglet terminal |
| `/new-account [compte]` | Crée un nouveau dossier compte |
| `/account-context-update` | Consolide le contexte d'un compte depuis les notes récentes |
| `/account-dashboard` | Vue d'ensemble : statut, ARR, actions ouvertes |
| `/account-plan` | Génère un plan de compte structuré |
| `/account-research` | Recherche interne (Glean, Drive) sur un compte |

### Réunions

| Skill | Usage |
|---|---|
| `/process-transcript` | Colle un transcript Zoom/Chorus → note structurée dans `account/<Compte>/` |
| `/add-todo` | Ajoute une action dans `todo.md` |

### Skills SE (non utiles pour un AE)
Les skills `starburst-sizing`, `starburst-demo`, `starburst-data-product`, etc. nécessitent des repos supplémentaires — ils n'apparaîtront pas si tu ne les as pas.

---

## Structure du workspace

```
account/<Compte>/           # Un dossier par client — notes + fiche <Client>.md
daily/                      # Briefs quotidiens (YYYY-MM-DD-brief.md)
weekly/                     # Notes 1:1 manager
todo.md                     # Actions ouvertes
.sessions/                  # Registre des sessions Claude Code actives (local, non commité)
```

---

## Tips

- **Renommer l'onglet terminal** : après `/account-switch`, tape `/rename [Compte] — [Ton prénom] AE` pour identifier visuellement ta session
- **Context auto** : si une note `_context.md` existe dans `account/<Compte>/`, elle est chargée automatiquement au lieu de scanner toutes les notes
- **Brief quotidien** : `/morning-brief` crée `daily/YYYY-MM-DD-brief.md` avec ton agenda et tes todos

---

## Questions

Contacter Pascal Gasp (pascal.gasp@starburstdata.com) pour toute question sur la configuration.
