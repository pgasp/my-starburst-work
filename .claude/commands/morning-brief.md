---
name: morning-brief
description: >
  Create the daily morning brief for today. Triggers on: "morning brief",
  "brief du matin", "fais mon brief", "daily brief", "brief de la journée",
  "qu'est-ce que j'ai aujourd'hui".
---

# Morning Brief

Generate today's daily brief and save it to `daily/YYYY-MM-DD-brief.md`.

## Steps

1. Fetch today's Google Calendar events (`mcp__claude_ai_Google_Calendar__list_events`, full day, `Europe/Paris` timezone, `orderBy: startTime`). Run in parallel with step 2.
2. Read `todo.md` at the vault root to surface urgent and this-week tasks.
3. Pour chaque compte client avec un meeting aujourd'hui, appliquer cette logique de contexte :

   **a. Lire la date de dernière consolidation**
   Lire `account/<Client>/_context.md` et extraire `_Consolidé : YYYY-MM-DD_`.
   Si le fichier n'existe pas → `last_date = "1970-01-01"`.

   **b. Détecter l'activité git depuis cette date (opération metadata, pas de lecture fichier)**
   ```bash
   git log --since="<last_date>" --name-only --pretty=format: -- "account/<Client>/" \
     | grep "\.md$" | grep -v "_context"
   ```

   **c. Décision selon le résultat :**
   - **Delta vide + `_context.md` existe** → lire `_context.md` directement (pas de consolidation)
   - **Delta non vide + `_context.md` existe** → lire uniquement les fichiers du delta + mettre à jour `_context.md` + lire `_context.md`
   - **`_context.md` absent** → lire `<Client>.md` + notes des 5 derniers jours (fallback classique)

4. Create `daily/YYYY-MM-DD-brief.md` using the template below.

## Output Template

```markdown
# Brief — <Weekday> <DD> <Month> <YYYY>

## Today's Agenda

| Heure | Réunion | Compte |
|---|---|---|
| HH:MM–HH:MM | <Meeting title> | <Account or Interne> |

> ⚠️ <Any OOO / focus blocks worth noting>

---

## Today's Accounts

### <Account Name> — <Meeting title> HH:MM–HH:MM
- <ARR + contract status, one line>
- <Current phase / main project, one line>
- <Key context or blocker relevant to today's meeting>

---

## Action Items ouverts

### 🔴 Priorité max
- [ ] **<Owner>** — <action> **<deadline if any>**

### <Account>
- [ ] **<Owner>** — <action>

---

## Todo personnelle

### 🔴 Urgent
- [ ] <item from todo.md>

### 🗓️ Cette semaine
- [ ] <item from todo.md>

---

## AI/Promo Focus

<One concrete, specific suggestion to apply AI tooling to today's work — tied to an actual meeting or account on today's agenda. Not generic.>
```

## Edge Cases

| Situation | Comportement |
|---|---|
| Aucune réunion client aujourd'hui | Remplir Agenda avec réunions internes uniquement, AI/Promo Focus orienté préparation ou prospection |
| Note de la veille introuvable | Signaler les accounts sans action items récupérables |
| Plusieurs events dupliqués (même créneau, même participants) | Dédupliquer — ne garder qu'un seul event dans le tableau |
| OOO ou Focus Time dans le calendrier | Mentionner en note sous le tableau Agenda |
| Brief déjà existant pour aujourd'hui | Overwrite sans demander confirmation |
| `todo.md` vide ou inexistant | Omettre la section "Todo personnelle" du brief |
| `_context.md` absent pour un compte avec meeting | Fallback sur `<Client>.md` + notes 5j — ne pas bloquer |
