# BNPP — Starburst AI POC (AIDA) — Homerun Update

*Update: September 24, 2026*

**Status: 🟢 Technical win secured at PA3i — POC extended to October 23 to close the business-line win**

## Where We Stand

The initial AIDA POC with BNP Paribas ITG PA3i is complete. The platform team (Xuan-Son Nguyen's org) has validated the technology and wants to fold AIDA into its Query-as-a-Service catalogue for BNPP entities. Thierry has opened licence negotiations on the back of that.

What is not yet closed is the business-line win. The IT Asset Management team still has tests to finish before it signs off — and that team reports into Jean-Michel Garcia, Group Global CTO, who owns the budget for the licence expansion under negotiation. Converting this second win is the leverage point for the wider deal.

A one-month POC extension was therefore requested during the negotiation. We asked PA3i for a written use-case justification before processing it; Khanh-Toan Tran produced it on September 18. Korbi approved the extension the following Monday.

- **Extension licence expires: October 23, 2026**

## Extension Scope

Two use cases were left uncovered by the original POC because of prerequisites missed at scoping.

**1. OpenAPI connector onto new catalogues.** Two high-priority use cases target a source that needs TLS support on the Generic JDBC connector, which the current version does not offer. The fallback is the OpenAPI connector. PA3i tried to land it inside the original POC window but the configuration effort outran the deadline. The extension validates it against:
- **ServiceNow** — AI-driven querying of ITSM modules (connector already stood up on the BNPP side, data relevance not yet verified by the customer)
- **Jira** — project tracking and issue data

**2. ACL refinement and user-role scoping through MCP.** The original POC showed how Starburst applies ACLs to user roles over the Model Context Protocol, but left no time to test the architecture where an *external* agent sits in front. The extension designs a mechanism so that the external agent talks to the Starburst MCP under the end user's own scope and permissions — so the AI cannot route around the access model.

## Expected Outcomes

1. Starburst AI queries ServiceNow and Jira data through OpenAPI.
2. A security framework where the external agent honours user-level ACLs through MCP — the precondition for a production-ready architecture.

## Teams

| Team | Role |
|---|---|
| ITGP PA3I04 | Platform management and implementation |
| ITGP STA | Use-case lead and implementation |
| Starburst | Expertise consulting |

## Commercial Picture

- Current licence: 1,500 vCPU on 2024 SEP pricing (500 added this year)
- Offer on the table: move to the AI licence while avoiding the standard +69% step-up (30% + 30% compounded on CP → AI), capped at **+10.7%** over current pricing
- Proposed ramp: +500 vCPU this year (1,500 → 2,000), +800 the year after, toward **5,000 vCPU in year 3**, converging on an **ELA in year 3**
- Son asked Thierry to run this negotiation with him directly rather than through Hamza

PA3i presented to Jean-Michel Garcia in mid-September and the reception was unusually good by Hamza's account. The message carried was that the PA3i platform and Starburst together are what makes group-scale deployment possible — local MCP and an LLM alone will not scale. Hamza wants to capitalise on that momentum before it fades, which is what drove the urgency on the extension.

## Open Items

| Item | Owner | Status |
|---|---|---|
| Support ITGP STA / PA3i on OpenAPI (ServiceNow + Jira) and MCP user-scoping | Pascal | 🔴 By Oct 23 |
| Confirm roadmap status of TLS support on the Generic JDBC connector | Pascal | 🟡 |
| Confirm year-3 vCPU target with Son (5,000 is a first estimate — could be 4,000 or 6,000) | Thierry | 🔴 |
| Check that this licence thread and the $1.5M ELA target discussed with Justin Borgman on Sep 14 converge on the same deal | Thierry | 🟡 |

## Risks

- **Hard stop October 23.** Two non-trivial workstreams in four weeks, one of which (OpenAPI) already overran its first attempt. If the business line does not sign off in time, the leverage on the wider negotiation weakens.
- **Channel sensitivity.** Hamza and Toan want to stay the single point of contact between Starburst and the IT Asset Management team, to protect the PA3i platform narrative and their budget case internally. Direct contact with the business line should go through them.
- **TigerGraph is out** — no REST API exposed, dropped as of August 5.

## Next Steps

- Frame the test scenarios for both extension workstreams with Hamza and Toan so success criteria are agreed up front, not at the deadline
- Get the customer to verify that the ServiceNow data pulled through OpenAPI is actually complete and relevant — this has not been checked
- Thierry closes the vCPU target with Son and confirms the two negotiation threads are one deal

---

*Sources: `Starburst_AI_PoC_Extention.pdf` (PA3i, Sep 18, 2026), Thierry → Korbi licence request (Sep 18, 2026), [[2026-09-17 - Prolongation du PoC Starburst et Stratégie de Licences]], [[2026-09-24 - Extension PoC Starburst AI PA3i]]*
