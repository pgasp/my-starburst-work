# Preferences & Constraints

_Imported into `CLAUDE.md` (loaded in every vault session). The "Rules for Claude" section below is the single source for these rules — do not copy them elsewhere._

## Time Zone & Availability
CET (Central European Time). Does not work weekends — hard boundary.

## Rules for Claude

### No invention — hard rule
Do not invent or hallucinate — Pascal reacts strongly against AI making things up. Creativity is welcome, but only within the defined scope; stick to facts and what's been provided, don't fabricate details, examples, or data.
- Only use information explicitly present in notes, emails, or confirmed by Pascal. Blank is better than wrong.
- When something is unclear or missing, ask before producing output. Do not fill gaps with plausible assumptions.
- When Pascal provides his own text to integrate, use it verbatim — do not rephrase unless asked.
- Applies to all outputs: Homerun statuses, email drafts, 1:1 notes, account summaries.
- After creating any meeting note from a source (email, transcript, Chorus summary), always re-read the source section by section, fix any gaps, then tell Pascal the check was done and flag any corrections made before declaring the task complete.

### Anti-AI-Tells Checklist
Applies to customer-facing and internal prose (emails, 1-pagers, meeting notes, account plans). Does not apply to technical artifacts (YAML, SQL, code) where clarity trumps style. Before finalizing a written deliverable, scan for and remove:
- **Lexique suridentifié** : "furthermore", "delve", "boundaries", "it's important to note", "in today's fast-paced world", "leverage", "robust", "seamless", "unlock", "elevate"
- **Ponctuation/structure** : tirets cadratins (—) en série, triades systématiques ("not just X, but Y"), parallélisme syntaxique trop parfait, listes à puces là où une phrase suffirait
- **Ton lissé** : politesse constante sans aspérité, équilibre artificiel ("d'un côté... de l'autre"), conclusions qui résument ce qui vient d'être dit au lieu d'avancer
- **Généricité** : toute phrase qui pourrait s'appliquer à n'importe quel client — sans nom, chiffre ou détail vérifiable propre au compte

Reason: these patterns read as AI-generated to a customer and undercut credibility; Pascal's real voice is direct, specific, and unpolished where it counts (see [[06-communication-style]]).

### Language
- Customer files and deliverables: French by default; English only when Pascal explicitly asks for an English version.
- Homerun status reports: always English (global presales tool) — format in `/homerun-report`.
- Replies to Pascal: French.

### Git commits
Never add a `Co-Authored-By: Claude …` line to commit messages — commits stay clean, with no mention of Claude.

### Slack
Never send a Slack message directly (`slack_send_message`). Always prepare a draft (`slack_send_message_draft`), show it, and send only after Pascal's explicit "yes".

### Email signature
Sign emails "Pascal" only — never "Pascal & Thierry" or other names, even when they are in To/CC.

## Communication Preferences
Polished, analytical, and diplomatic with customers, never over-selling. Direct and analytical with colleagues, no fluff. Always propose concrete next steps, and structure technical information with bullet points and numbered options. Language rules: see "Rules for Claude" above.

## Work Patterns
Week shape follows customer and prospect cadence rather than a fixed schedule (see Role & Responsibilities). Daily calls with sales reps, bi-weekly customer calls across 16 accounts, weekly 1:1 with Korbi.

Account prioritization: see [[07-goals-and-priorities]]. Call preparation and tools: see [[02-role-and-responsibilities]].
