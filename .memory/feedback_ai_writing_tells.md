---
name: feedback-ai-writing-tells
description: Strip AI-generated writing tells from customer-facing and internal prose before finalizing
metadata:
  type: feedback
---

Before finalizing any written deliverable (emails, 1-pagers, meeting notes, account plans), scan for and remove AI-characteristic writing tells: suridentified lexicon ("furthermore", "delve", "leverage", "robust", "seamless", "unlock", "elevate", "it's important to note"), over-symmetrical structure (systematic triads, serial em-dashes, mechanical parallelism), a lissed-out tone (constant politeness with no edge, artificial "on one hand / on the other" balance, restating conclusions instead of advancing), and generic phrasing that could apply to any account (no name, no figure, no verifiable detail).

**Why:** Pascal considers this text a credibility risk with customers — it reads as AI-generated and undercuts the analytical, specific, unpolished-where-it-counts voice documented in [[feedback_ai_hallucination]] and the communication-style portfolio. Added 2026-09-15 alongside a full checklist written into `.context-portfolio/08-preferences-and-constraints.md` (Anti-AI-Tells Checklist) and cross-referenced from `06-communication-style.md`.

**How to apply:** Applies to customer-facing and internal prose. Does NOT apply to technical artifacts (YAML, SQL, code) where clarity outranks style. Run this check as a final pass on any drafted document before presenting it to Pascal.
