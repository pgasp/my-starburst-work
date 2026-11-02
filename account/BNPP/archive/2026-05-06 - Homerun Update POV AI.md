# BNPP — POV Starburst AI (AIDA / agent conversationnel)

*Update: May 6, 2026*

**Status: 🟡 Ready to Start — License delivered, kick-off to be scheduled from May 11**

## Context

BNP Paribas ITG PA3i operates Starburst in "Query as a Service" mode for BNPP entities (BCEF, Fortis, BNL, Cardif, Personal Finance, etc.). After months of work on Datahub V1→V2 migration and operational best practices, the PA3i team is now ready to test Starburst AI (AIDA) in a structured POC.

Hamza CHTIOUI (PA3i Lead) has explicitly confirmed this POC is strategic for him: *"The Starburst AI POC will help me request and defend budget for an MVP and secure the next steps."*

## Current Platform

- **Product**: Starburst Enterprise Platform (SEP) — on-prem
- **Version**: 474, upgrade in progress to 479-e.5
- **License**: 1,500 vCPU, extended through end of September 2026 to cover AI testing

## What's Happened

- AIDA trial license obtained by Thierry from Deal Desk and delivered to PA3i team on May 5 ✅
- Hamza confirmed the AI POC is decoupled from the 474→479 upgrade — can start independently
- **Inbound signal**: Emmanuel SALZARD (Jean-Michel Garcia Production — Digital Reliability) reached out proactively after talking to Hamza, wants to test Starburst to feed data to his agentic platform (ITAM / production AI program) — extends the POC scope beyond self-service BI into native agentic use cases

## POC Scope

- **AIDA**: Natural Language Querying on federated data — self-service access for Data Analysts and Scientists without advanced SQL
- **BI/AI workload isolation**: dedicated Starburst instances with synchronized catalogs (operational vs. self-service)
- **AI Data Products**: AI usage on top of already-deployed Data Products in Datahub V2
- Initial scope: BCEF IT + PA3i, then rollout to entities via QaaS offering

## Open Items

| Item | Owner | Status |
|---|---|---|
| Schedule POC kick-off with Hamza + Toan | Pascal + Thierry | 🔴 Before May 11 |
| Qualify Emmanuel SALZARD agentic use case (Jean-Michel Garcia Production) | Thierry | 🟡 On Thierry's return |

## Next Steps

- Schedule kick-off session with Hamza and Toan (PA3i) before May 11
- Qualify the Jean-Michel Garcia Production agentic use case with Emmanuel SALZARD — understand the agent platform architecture and data requirements
- Identify showcase data product for the demo (to be aligned with Hamza at kick-off)
