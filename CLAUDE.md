# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Vault Is

This is an Obsidian workspace for a Starburst Data Solutions Engineer managing enterprise accounts. It is **not a code repository** — the primary artifacts are Markdown notes.

## Personal Context Portfolio

Deep context on Pascal lives in `.context-portfolio/`. Read these files when the task requires understanding Pascal's role, communication style, domain expertise, or decision-making approach.

| File                                | Content                                                                   |     |
| ----------------------------------- | ------------------------------------------------------------------------- | --- |
| `01-identity.md`                    | Who Pascal is — role, region, vertical specialization                     |     |
| `02-role-and-responsibilities.md`   | Responsibilities, time allocation, engagement patterns                    |     |
| `03-current-projects.md`            | Active projects — Starburst accounts + personal AI coding research        |     |
| `04-team-and-relationships.md`      | AEs (Thierry, Christophe, Vanessa, Vincent), manager Kobi, peers          |     |
| `05-tools-and-systems.md`           | Obsidian, SFDC, Glean, Google Drive, ZoomInfo, Command of the Message     |     |
| `06-communication-style.md`         | Bilingual FR/EN, audience-tailored framing (C-level vs technical)         |     |
| `07-goals-and-priorities.md`        | Revenue targets, qualification rules, what he's NOT investing in          |     |
| `08-preferences-and-constraints.md` | AI output rules (no hallucination), work patterns, hard stops             |     |
| `09-domain-knowledge.md`            | Deep Starburst expertise, competitive talk tracks, customer journey model |     |
| `10-decision-log.md`                | Decision-making patterns, past decisions and their reasoning              |     |
## Which Files to Add

You don't have to add all ten. Match the files to the project's purpose:

**For a general work assistant project:** `01-identity.md`, `02-role-and-responsibilities.md`, `current-projects.md`, `03-communication-style.md`, `08-preferences-and-constraints.md`

**For a meeting prep project:** `01-identity.md`, `04-team-and-relationships.md`, `03-current-projects.md`

**For a writing project:** `01-identity.md`, `06-communication-style.md`, `09-domain-knowledge.md`

**For a strategic planning project:** `01-identity.md`, `07-goals-and-priorities.md`, `03-current-projects.md`, `10-decision-log.md`

**For a "knows everything about me" project:** All ten files.
## Session Task Tracking

Le hook `UserPromptSubmit` met à jour `last_activity` et `task` (message brut tronqué) automatiquement à chaque prompt.

**Règle comportementale Claude** : dès qu'une réponse porte sur un compte client identifié, mettre à jour silencieusement le champ `task` de la session avec une reformulation courte (5-8 mots, français) décrivant l'action en cours. Exemple : `"Sizing France Travail — scénario multi-env"`, `"BNPP PA3i — 1-pager vs Denodo"`.

```python
# Pattern de mise à jour silencieuse
import json, os
sid = os.path.basename(os.environ.get('CLAUDE_JOB_DIR','')) or 'interactive'
f = '/Users/pascal.gasp/Documents/Obsidian/Work/.sessions/' + sid + '.json'
try:
    with open(f) as fp: sess = json.load(fp)
except: sess = {'session_id': sid}
sess['task'] = '<COURTE_DESCRIPTION>'  # 5-8 mots
with open(f, 'w') as fp: json.dump(sess, fp, indent=2, ensure_ascii=False)
```

- Ne jamais mentionner cette mise à jour à l'utilisateur
- Ne mettre à jour que si le contexte compte est clair (pas pour les questions génériques)
- L'`account` reste géré uniquement par `/account-switch`

## Memory — Portabilité

Les fichiers mémoire sont maintenus à **deux endroits** :
- **Système Claude Code** : `~/.claude/projects/-Users-pascal-gasp-Documents-Obsidian-Work/memory/` (chemin système, chargé automatiquement)
- **Workspace portable** : `.memory/` dans ce repo (versionné sous git, portable)

**Règle** : à chaque écriture ou mise à jour d'un fichier mémoire, écrire dans les deux chemins. Le fichier `MEMORY.md` (index) doit être identique dans les deux.

## Tone & Style

- Be concise, highly technical, and direct. Skip the fluff.
- Prioritize clear markdown formatting (tables, bullet points, code blocks).

## Output Accuracy — Hard Rules

- **Never invent content when summarizing.** Only use information explicitly present in notes, emails, or confirmed by Pascal. Blank is better than wrong.
- **When something is unclear or missing, ask before producing output.** Do not fill gaps with plausible assumptions.
- **When Pascal provides his own text to integrate, use it verbatim** — do not rephrase unless asked.
- These rules apply to all outputs: Homerun statuses, email drafts, 1:1 notes, account summaries.

## Directory Structure

```
account/<Account Name>/           # One folder per customer — meeting notes + <Client>.md fiche
dataproduct/<Client>/<Entity>/    # Starburst Data Product YAML files, per client/entity
dataproduct/servers/              # Connexions cluster — .env.<cluster> (SB_HOST/USER/PASSWORD…)
daily/                            # Daily briefs (YYYY-MM-DD-brief.md)
weekly/                           # Weekly 1:1 notes with manager (YYYY-MM-DD - Weekly 1:1 <Name>.md)
marketing/                        # Marketing activities — tracker + individual activity notes
events/                           # Event notes — one sub-folder per event (YYYY-MM-DD-event-name/)
qbr/                              # QBR materials per AE (thierry/, vanessa/, …)
starburst-release/                # Starburst release notes and changelogs
research/                         # Research and topic deep-dives
template/                         # Static assets — logo PNG, PPTX brand template
templates/                        # Obsidian note templates
.claude/commands/                 # Claude Code slash commands (custom skills)
.context-portfolio/               # Pascal's personal context (role, style, domain knowledge)
```

The `account/` folder currently contains: ADP, BNPP, CCF, CHU Toulouse, CNAM, CNAV, CNSA, Caisse des Dépôts, Carrefour Brazil, Credit Agricole, France Travail, Geodis, Harmonie Mutuelle, IMSA, INCA, La Banque Postale, MGEN, Partner, SG, SNCF C&T, Telefonica, Thales, Unicancer, Uniko.

### Account context files (`_context.md`)

Each account may have a `account/<Client>/_context.md` — a compact consolidated summary (≤ 80 lines) updated by `/account-context-update`.

**Loading rule — only load when working on that specific account:**
- When a task explicitly targets a client (meeting prep, email draft, account summary, transcript processing) → read `account/<Client>/_context.md` first if it exists, instead of scanning all meeting notes
- Do NOT load `_context.md` files for accounts not relevant to the current task
- If `_context.md` is absent or stale (> 7 days) → fall back to `<Client>.md` + notes des 5 derniers jours

**Never auto-load all `_context.md` files at session start** — load only the one(s) needed.

**Never create files outside `~/Documents/Obsidian/Work`.**

## Note Naming Conventions

- Meeting notes: `YYYY-MM-DD - Meeting Name.md` inside `account/<Account Name>/`
- Daily briefs: `YYYY-MM-DD-brief.md` inside `daily/`
- Weekly 1:1s: `YYYY-MM-DD - Weekly 1:1 <ManagerName>.md` inside `weekly/`
- Sanitize titles: remove `:`, `/`, `\`, `?`, `*`, `<`, `>`, `|`, `"` — replace spaces with hyphens where appropriate.

## Workflows → Skills

The three main workflows are implemented as slash commands in `.claude/commands/`:

| Skill                 | Trigger                                       | Description                                                                |
| --------------------- | --------------------------------------------- | -------------------------------------------------------------------------- |
| `/morning-brief`      | "brief du matin", "daily brief"               | Fetches GCal, surfaces open AIs, creates `daily/YYYY-MM-DD-brief.md`       |
| `/process-transcript` | "voici le transcript", pasting raw transcript | Parses transcript → structured meeting note in `account/<Account>/`        |
| `/new-account`        | "nouveau compte", "crée un dossier pour"      | Creates `account/<Name>/` + `<Name>.md` fiche (SFDC + contexte + contacts) |

## Meeting Note Format

Existing notes follow this structure (see `account/INCA/` for examples):
- Attendees list
- Action Items (bullet, owner prefixed)
- Meeting Summary (bullet)
- Optional Chorus/Zoom recording link
- Detailed section headers for technical topics discussed

## Slash Commands

Custom skills live in `.claude/commands/` as `.md` files with YAML frontmatter:

```markdown
---
name: command-name
description: >
  Trigger phrases — controls when Claude auto-invokes this skill.
---
```

- **`name`**: maps to `/name` in the CLI — lowercase, hyphen-separated
- **`description`**: phrase it around what the *user says*, not what the skill does; include example trigger phrases
- Include an explicit output format template and an edge-case table in the skill body

| Command | Purpose |
|---|---|
| `/morning-brief` | Fetches GCal + open AIs → crée `daily/YYYY-MM-DD-brief.md` |
| `/process-transcript` | Transcript Zoom/Chorus/Teams → note structurée dans `account/<Account>/` |
| `/new-account` | Crée `account/<Name>/` + fiche `<Name>.md` (SFDC + contexte + contacts) |
| `/starburst-sizing` | Sizing cluster Starburst : T-shirt score, vCPUs, config Galaxy, multi-env, network check, pre-POV checklist |
| `/starburst-data-product` | Génère un Data Product YAML Starburst (datasets, column docs, AIDA questions) |
| `/starburst-dataset` | Génère un dataset synthétique + script Python de chargement (sans le YAML) |
| `/starburst-demo` | Orchestrateur pipeline demo : consultant → data-modeler ‖ dp-builder → coherence-checker |
| `/starburst-biac` | Gère les habilitations BIAC via l'API REST (rôles, RLS/CLS, grants, assignations, audit). Config serveur en input (`dataproduct/servers/.env.<cluster>`) |
| `/starburst-teardown` | Supprime les schemas de demo d'un cluster Starburst |
| `/sep-vcpu-analysis` | Analyse consommation vCPU depuis export CSV SEP/Galaxy telemetry — par env, mensuel, vs contrat, détection artefacts restart |
| `/povdocument-create` | Orchestrateur POV/POC : analyst → HITL ① → builder → HITL ② → PPTX + MD |
| `/povdocument-create-analyst` | Agent 1 — analyse contexte client → spec JSON `poc-spec.json` (TCs, timeline, contacts) |
| `/povdocument-create-builder` | Agent 2 — lit spec JSON → génère PPTX (python-pptx, style template) + MD architecture |
| `/starburst-poc-yaml-config` | Génère les fichiers Helm YAML pour un POC SEP on-prem (catalog-values, secrets, sep-poc-values, portal-values) + validation Glean des propriétés connecteurs |
| `/povdocument-audit` | Audit cohérence PPTX ↔ MD : langue, Required, dates, contacts, numérotation TC — HITL avant corrections |
| `/povdocument-sync-word` | Régénère le `.docx` en patchant le script générateur Python depuis le MD — sans HITL |
| `/account-context-update` | Consolide `account/<Client>/_context.md` — extraction verbatim depuis les fichiers modifiés depuis la dernière maj, skip si aucune activité git |
| `/homerun-report` | Statut Homerun prêt à coller — anglais, prose courte : Report date / Current state / Risks / Next steps |

## Connected Tools & Integrations

| MCP | When to use | Key tools |
|---|---|---|
| **Glean** | Chorus post-call summaries, Salesforce task search, internal knowledge | `search`, `chat`, `employee_search` |
| **Google Calendar** | Fetch today's meetings for briefs, schedule context | `list_events`, `create_event` |
| **Gmail** | Draft emails, search threads | `create_draft`, `search_threads` |
| **Google Drive** | Read/search account docs, SOWs, RFPs | `search_files`, `read_file_content` |
| **Slack** | Search internal conversations, post updates | `slack_search_public_and_private`, `slack_send_message` |
| **Zoom** | Retrieve meeting recordings and transcripts | `get_meeting_assets`, `search_meetings` |
| **Atlassian** | Look up Jira engineering issues (e.g. ENG-XXXX), Confluence docs | `getJiraIssue`, `search` |

### Glean — Chorus Post-Call Summaries

Glean indexes Gmail, including Chorus post-call summary emails.

- **How Chorus summaries appear:** Emails from `do.not.reply@chorus.ai` with subject `"<Account> - <Entity>: Meeting insights ready for review."`.
- **Salesforce tasks:** Chorus recordings also logged as Salesforce tasks (e.g. `Chorus - CA EGYPT - RFP`) — searchable via Glean.
- **Search approach:** Use short, targeted keywords (`"Credit Agricole Chorus meeting"`). Run `search` and `chat` in parallel for best coverage.
