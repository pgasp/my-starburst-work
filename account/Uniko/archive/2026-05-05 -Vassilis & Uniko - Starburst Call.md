
# Vassilis & Uniko / Starburst — Pre-Call Note

Wednesday, May 6, 2026

---

## Context

Uniko is a next-generation **digital real estate platform operating in Greece**. They are evaluating a cloud data platform for analytics, BI, and AI — **not** replacing their operational databases. Scope is strictly: Business Intelligence & reporting, AI-driven analytics, ML/AI agent workloads.

Vincent Beaudet (Mid-Market AE) forwarded the RFP today (May 5, 09:03): *"Suite à mon slack. Merci !"*

---

## Attendees

| Name | Role | Company |
|---|---|---|
| Vassilis | TBD | Uniko |
| Vincent Beaudet | Mid-Market AE | Starburst |
| Pascal Gasp | Solutions Engineer | Starburst |

---

## Uniko Architecture Snapshot

| Dimension | Detail |
|---|---|
| Infrastructure | Azure (EU) — Hub & Spoke model; transitioning to multi-cloud (Azure + AWS + Cloudflare) |
| Primary DB | Azure SQL Server (REP operational data) |
| Secondary DB | PostgreSQL |
| Streaming | Azure Event Hubs (80K events/day, peak 250K) |
| ERP | Microsoft Dynamics 365 |
| BI | Power BI |
| Data volume | ~150 GB today → 1 TB mid-term |
| Users | 50 internal staff, 120 partner back-office users, 10K registered end users |
| Events | 80K portal events/day (peak 250K), 6,800 GA4 sessions/day |

**Data sources in scope:** Azure SQL Server, PostgreSQL, Azure Event Hubs, Dynamics 365, Azure DevOps, Jira, Confluence, Trello, Google Analytics 4, Google Search Console, Google Ads, Meta Ads, TikTok Ads, Microsoft Clarity.

---


---

## Action Items

 Pascal build score card to evaluate fit with Starburst Galaxy (05/05/2026)
	 see [[2026-05-05  uniko_galaxy_fit_scorecard]]
	 
 Pascal provide information about Galaxy control plan in US (05/05/2026)
	 see [[2026-05-05 Uniko_galaxy_gdpr_control_plane]]
 Vincent sent mail to Vassilis to try to get more information about the RFP . 
 - who is competitor
 - is it a budget 
 - what is the time frame


---

## Requirements & Statement of Work (Full PDF)

See: [[Uniko Cloud Data Platform - Requirements & Statement of Work.pdf]]

*Source: Gmail — Fwd: Vassilis & Uniko / Starburst - our call tomorrow (Vincent Beaudet, 2026-05-05)*
