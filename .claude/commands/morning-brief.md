---
name: morning-brief
description: >
  Create the daily morning brief for today. Triggers on: "morning brief",
  "brief me", "do my brief", "daily brief", "today's brief",
  "what do I have today".
---

# Morning Brief

Generate today's daily brief and save it to `daily/YYYY-MM-DD-brief.md`.

**Output language: French by default (customer files); write in English only if Pascal explicitly asks for an English version.** The section titles and labels of the template below are kept as-is.

## Steps

1. Fetch today's Google Calendar events (`mcp__claude_ai_Google_Calendar__list_events`, full day, `Europe/Paris` timezone, `orderBy: startTime`). Run in parallel with step 2.
2. Read `todo.md` at the vault root to surface urgent and this-week tasks.
3. For each customer account with a meeting today, apply this context logic:

   **a. Read the last consolidation date**
   Read `account/<Client>/_context.md` and extract `_Consolidé : YYYY-MM-DD_` (also accept the English marker `_Consolidated: YYYY-MM-DD_`).
   If the file does not exist → `last_date = "1970-01-01"`.

   **b. Detect git activity since that date (metadata operation, no file reading)**
   ```bash
   git log --since="<last_date>" --name-only --pretty=format: -- "account/<Client>/" \
     | grep "\.md$" | grep -v "_context"
   ```

   **c. Decision based on the result:**
   - **Empty delta + `_context.md` exists** → read `_context.md` directly (no consolidation)
   - **Non-empty delta + `_context.md` exists** → read only the delta files + update `_context.md` + read `_context.md`
   - **`_context.md` missing** → read `<Client>.md` + notes from the last 5 days (classic fallback)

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

| Situation | Behavior |
|---|---|
| No customer meeting today | Fill Agenda with internal meetings only, AI/Promo Focus oriented towards preparation or prospecting |
| Previous day's note not found | Flag the accounts with no retrievable action items |
| Several duplicated events (same slot, same attendees) | Deduplicate — keep only one event in the table |
| OOO or Focus Time in the calendar | Mention as a note under the Agenda table |
| Brief already exists for today | Overwrite without asking for confirmation |
| `todo.md` empty or missing | Omit the "Todo personnelle" section from the brief |
| `_context.md` missing for an account with a meeting | Fall back to `<Client>.md` + 5-day notes — do not block |
