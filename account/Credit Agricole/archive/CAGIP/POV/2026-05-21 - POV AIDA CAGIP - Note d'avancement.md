# POV AIDA CAGIP — Status d'avancement

_Last updated: May 21, 2026 — Pascal Gasp_

---

## Overview

| Field | Value |
|---|---|
| **Account** | Crédit Agricole — CAGIP |
| **POV Goal** | Demonstrate AIDA agent conversationnel on real CA data for 100-200 internal stakeholders |
| **Demo Date** | May 29, 2026 |
| **Status** | 🔴 Blocked — LLM integration error |
| **SA** | Pascal Gasp |
| **AE** | Thierry Salmon-Legagneur |
| **CA Champion** | Gilles Barthe (FLH Lead) |
| **CA Technical Owner** | Mohamed Biane (`mohamed.biane-prestataire@ca-gip.fr`) |

---

## POV Setup

### Platform
| Element | Value |
|---|---|
| **License** | Agentic ✅ installed |
| **LLM Infrastructure** | vLLM (CAGIP self-hosted inference engine) |
| **Models tested** | mixtral-8x22b-instruct-v0-1-awq, Qwen |
| **Deployment** | CAGIP on-prem cluster |
## Context Summary

- We have built the demo environment with a Data Product around Basel 4 Credit Risk
- The Agentic license is installed and CAGIP is providing their LLM via vLLM (Qwen model)
- We are hitting an error when testing AIDA against the Qwen endpoint
- Alex Albu had a first call with Mohamed Biane and is actively looking into the issue

---

### Data Product — Bâle IV Corporate Credit Risk

| Field           | Value                                                                             |
| --------------- | --------------------------------------------------------------------------------- |
| **Name**        | `b4-corp-credit-risk-data-product`                                                |
| **Data Domain** | `BALE 4`                                                                          |
| **Schema**      | `b4_demo_dataproduct`                                                             |
| **Source**      | `iceberg.bale_iv_raw`                                                             |
| **Summary**     | Corporate exposures Bâle IV — EAD, prudential calculations, counterparty profiles |
| **YAML**        | `dataproduct/Credit Agricole/CAGIP/b4-corp-credit-risk-data-product.yaml`         |

**6 views exposed:**

| View | Description |
|---|---|
| `corp_exposure_detail` | Exposure detail — EAD, gross amounts, risk type |
| `corp_calculation_detail` | Prudential parameters — PD, LGD, CCF, RW, solvency base |
| `counterparty_profile` | Counterparty profiles — internal/external rating, country, default status |
| `corp_mitigant_detail` | Credit mitigants — guarantees and collateral |
| `exposure_counterparty_summary` | Consolidated view exposures + counterparties (EAD, role, rating, default) |
| `corp_provision_detail` | Provisions ↔ corporate exposures links |

**AIDA sample questions for the demo:**
- *Quel est l'EAD total par type de risque ?*
- *Quelles contreparties sont en défaut ?*
- *Quelle est la PD moyenne par mode de calcul ?*
- *Quelles sont les 10 plus fortes expositions en euros ?*
- *Comment évolue l'EAD par date de clôture ?*

---


## Current Blocker 🔴

### Error

```
litellm.BadRequestError: Hosted_vllmException
{"error":{"message":"Conversation roles must alternate user/assistant/user/assistant/...","type":"BadRequestError","param":null,"code":400}}
Received Model Group=mixtral-8x22b-instruct-v0-1-awq
Available Model Group Fallbacks=None
```

**Root cause:** Incompatibility between AIDA's message format and the vLLM API constraints — conversation roles must strictly alternate user/assistant. AIDA's current request format does not satisfy this constraint.

**Actions taken by CA:** CA unchecked the relevant configuration box on their vLLM side — error persists.

---

## Timeline

| Date | Event |
|---|---|
| **May 13** | Pascal identifies error and shares HTTP trace on internal Slack |
| **May 13** | CA unchecks vLLM config box — error persists |
| **May 18** | Pascal escalates to Ryo Komatsuzaki + Matt Vazquez |
| **May 18** | Ryo: *"Looking into it - sit tight!"* |
| **~May 19-20** | Ryo connects Pascal with Alex Albu (Senior Staff Engineer, Engineering) |
| **~May 20** | Alex Albu call with Mohamed Biane — investigation started |
| **May 21** | Pascal DMs Alex for update — no reply yet |
| **May 21** | Pascal sends handoff email to Alex Albu, Mohamed Biane, Ryo Komatsuzaki, Thierry Salmon-Legagneur, Gilles Barthe |

---

## Team

| Person | Role | Contact |
|---|---|---|
| **Mohamed Biane** | CAGIP engineer, demo technical owner | `mohamed.biane-prestataire@ca-gip.fr` |
| **Gilles Barthe** | FLH Lead CAGIP, demo sponsor | — |
| **Alex Albu** | Senior Staff Engineer, Starburst Engineering | `alex.albu@starburstdata.com` |
| **Ryo Komatsuzaki** | Starburst — initial escalation | `ryo.komatsuzaki@starburstdata.com` |
| **Matt Vazquez** | Starburst — initial escalation | `matt.vazquez@starburstdata.com` |
| **Pascal Gasp** | SA Starburst | `pascal.gasp@starburstdata.com` |

---

## Open Actions

- [ ] **Alex Albu** — Resolve vLLM/AIDA conversation roles error before May 29 🔴
- [ ] **Alex + Mohamed** — Troubleshoot together (handoff from Pascal) 🔴
- [ ] **Mohamed** — Validate full demo end-to-end on Basel 4 Data Product before May 29

---

## References

- Slack escalation (Ryo/Matt): https://starburstdata.slack.com/archives/C0922305952/p1778665017558649
- Slack DM Alex Albu: https://starburstdata.slack.com/archives/D08KNTG2X2T/p1779345941011689
- Data Product YAML: `dataproduct/Credit Agricole/CAGIP/b4-corp-credit-risk-data-product.yaml`
