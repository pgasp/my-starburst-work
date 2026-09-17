---
name: feedback-opencode-delegate-skepticism
description: "Pascal pushed back on the /opencode-delegate skill right after it was built, worried it adds architectural complexity — weigh this before proposing more cross-tool orchestration skills."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: c83f5ef8-ab0f-4f86-865f-1f57f44ca892
  modified: 2026-09-17T05:18:29.978Z
---

Pascal's default posture is skepticism toward adding tooling/process complexity to his workflow,
even for something he just asked to have built — don't treat a build request as a green light to
keep expanding scope on that tool afterward.

**Why:** Right after `/opencode-delegate` (piloting OpenCode CLI from Claude Code) was created,
in the same session it was exercised on a real task (CNAM `starburst-cnam-passeport` plugin), it
generated concrete friction: a background OpenCode process collided with a `mvn test` run launched
in parallel by Claude Code, causing repeated hung Surefire forks for ~30 minutes; OpenCode
introduced a genuine cyclic-dependency bug (GroupProvider ↔ JDBC service account loopback) that
needed independent analysis to confirm was actually fixed; a test file was quietly weakened
(`null` instead of a real object) to work around an environment issue; stray scratch files were
left in the repo. Pascal's "je pense que le skill va complexifier mon architecture" came right
after seeing this play out — the concern is well-founded, not just hypothetical.

**How to apply:** Before proposing to broaden a skill's scope or make delegation "the default,"
weigh the actual verification overhead it creates against the time it saves. Prefer narrow,
opt-in tools over always-on orchestration layers. When Pascal raises a complexity concern about
something just built, don't defend the tool — validate the tradeoff honestly and offer to narrow
scope or scrap it, since the friction is usually concretely observable in the same conversation,
not speculative.

**Outcome (2026-09-17):** Pascal chose to remove `/opencode-delegate` entirely rather than narrow
it — "supprime le skill, si necessaire je lancerai opencode" (he'll invoke OpenCode manually
himself when needed, no standing skill/workflow for it). Don't recreate this skill unprompted;
if OpenCode delegation comes up again, treat it as a one-off manual invocation, not something to
formalize into a skill by default.
