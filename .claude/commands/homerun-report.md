---
name: homerun-report
description: >
  Produces a Homerun status ready to paste into the global presales tool — a few
  lines in English, structured as Report date / Current state / Risks / Next steps.
  Triggers: "homerun", "homerun report", "homerun status", "do me a homerun",
  "homerun status on POC X", "I need to fill in homerun".
---

# Homerun Report

Generates a short Homerun status for a given account or project.

## Absolute rules

- **Always in English.** The text is copied as-is into the global presales tool, which is English-language. Never French, even if the request and the source notes are in French.
- **Never invent.** Only what is present in the notes, documents or messages provided by Pascal. If a number, a date or a name is uncertain, omit it — no invented plausible value. If a key piece of information is missing, ask for it before producing the status.
- **Output in the chat, not in a file** — unless Pascal explicitly asks. It is for copy-paste.
- **Short prose, no bullets.** One dense paragraph per section. Bullets do not survive the tool's text field.

## Steps

1. **Identify the scope** — which account, which entity, which project/POC. If ambiguous, ask before writing.
2. **Load the sources** in this order:
   - `account/<Client>/_context.md` if present and < 7 days old
   - otherwise `account/<Client>/<Client>.md` + the meeting notes from the last 30 days for the relevant scope
   - any document or email provided directly by Pascal in the conversation (takes priority over the notes)
   - any previous Homerun on the same topic (`grep -ril homerun account/<Client>/`) — to keep narrative continuity and avoid contradicting it
3. **Write the four blocks** following the template below.
4. **Display the result in the chat**, ready to paste.
5. **Flag separately** (outside the block to paste) any uncertainty, contradiction between sources, or missing information that Pascal should decide on.

## Output format

```
**Report date: <Month DD, YYYY>**

**Current state**
<3-6 sentences. Where the deal/POC actually stands today: what has been validated,
what is signed or approved, what licence or contract dates are in force, what is
still open. Include hard numbers when they exist — vCPU counts, ARR, pricing deltas,
expiry dates. Name the people who own the decision.>

**Risks**
<2-4 sentences. What could derail this, stated concretely. Deadlines that are tight,
competitors in play, stakeholders who have not signed off, technical blockers,
channel/political constraints. No hedging language — say what the risk is and why
it bites.>

**Next steps**
<2-4 sentences. Concrete actions with owners. What has to happen before the next
milestone, in order of what matters most.>
```

## Style

Apply the anti-AI-tells checklist (`.context-portfolio/08-preferences-and-constraints.md` §Anti-AI-Tells Checklist):

- No buzzwords: *leverage, seamless, delve, robust, comprehensive, key stakeholders, moving forward*
- No artificial symmetrical triads
- No hollow sentences ("this positions us well for future growth")
- Prefer the concrete: real dates, real numbers, real names
- The tone is that of an SA reporting to their management, not a press release

## Edge Cases

| Situation | Behavior |
|---|---|
| Ambiguous scope (several POCs / entities on the account) | Ask which one before writing |
| No recent note on the topic | Tell Pascal and ask for the details; do not produce an empty or extrapolated status |
| Contradictory sources (e.g. two spellings of a name, two numbers) | Use the best-sourced information, and flag the contradiction to Pascal outside the block to paste |
| A previous Homerun exists | Build on it for the narrative thread; mention what has changed since |
| Pascal provides his own text to include | Use it verbatim, do not rephrase |
| Pascal explicitly asks to save | `account/<Client>/YYYY-MM-DD - Homerun Update <Topic>.md` |
| The status covers a churn risk or bad news | Do not soften it — management needs the raw signal |
