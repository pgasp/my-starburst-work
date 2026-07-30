# PM Note — Privacera / Galaxy Integration Gap

**From:** Pascal Gasp (SE South EMEA)
**To:** Product Management
**Date:** July 9, 2026
**Account:** Geodis ($179K ARR, contract through March 2028)

---

## Context

Geodis is evaluating a migration of their Starburst workload from SEP on-prem to **Galaxy**. The primary blocker is their use of **Privacera** as their centralized security and entitlement management platform.

There is currently **no native Privacera integration with Galaxy**. We have discussed an async API-based approach (sync policies from Privacera into BIAC via external APIs) and Geodis is open to evaluating it — but we need to be able to give them a concrete answer on feasibility and timeline.

---

## Competitive Signal

Privacera has a **certified, GA native connector for Databricks** (including Unity Catalog), documented on both Privacera and Databricks official sites. Geodis also uses Databricks for some data engineering workloads.

If we cannot close the Galaxy/Privacera gap, this becomes a concrete argument for Databricks consolidation at renewal time (March 2028).

---

## What We Understood from Previous Discussions

PM is working on opening **REST APIs to allow external security systems** (Privacera, Immuta, etc.) to sync policies into BIAC — enabling an async, bidirectional governance model without requiring native integration.

---

## Our Ask

1. **Confirm** that this API work is on the roadmap and provide an indicative timeline
2. **Clarify** the sync model: push from Privacera → BIAC, pull, or event-driven?
3. **Flag** if there is any existing Privacera partnership discussion at Starburst level we should be aware of

Happy to set up a call with the Geodis team if useful to refine the requirements.

---

*Contact: pascal.gasp@starburstdata.com — AE: Christophe Xavier*
