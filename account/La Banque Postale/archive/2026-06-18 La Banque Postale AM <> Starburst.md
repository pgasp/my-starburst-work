
 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f465@2x.png) **Attendees:**  
• Pascal Gasp  
• Patrick Pansier — Responsable De La Direction Data — Digital and Innovation  
• Sacha Bertrand — Business Development Representative  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal Gasp to explore natural language AI implementation for non-technical users accessing data  
• Patrick Pansier to schedule follow-up technical deep-dive with Starburst team in early July  
• Sacha Bertrand to send scheduling options if Patrick Pansier does not respond by end of week  
• Victor Couste Noble to present advanced Starburst solution details to LBPM technical team

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• LBPM manages assets for La Banque Postale with 500 employees across two sites; IT team comprises 60-70 people handling complex financial data.  
• Current data infrastructure uses SQL Server for structured data and MarkLogic for unstructured content; Python environment provided to advanced users.  
• Data exposure model includes API access and denormalized data warehouse; no shadow IT due to managed development environment with GitHub integration.  
• LBPM explored data sharing solutions like Snowflake and Denodo to improve scalability, stability, and fine-grained user access controls.  
• Natural language AI interface for non-technical users remains unimplemented due to prioritization and lack of plug-and-play solutions.  
• Starburst positioned as data gateway exposing multiple sources through single SQL access point with built-in security controls.  
• Proposed approach involves data productization and business object modeling to enable citizen development and simplified data access.  
• Starburst widely deployed in banking sector including BNP Paribas, Crédit Agricole, Société Générale, and other major institutions.  
• LBPM interested in solution addressing non-IT user needs with simple access layer and robust performance guarantees.  
• Follow-up technical presentation scheduled for early July with LBPM architects and business analysts for detailed solution evaluation.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/5EE80BB11C354DA28EA694B769E015C9)


----

# Data Platform Modernization Discussion with La Banque Postale Asset Management

Monday, 16 Jun 26

## Current Data Infrastructure & Challenges

**Existing Architecture**

- Dual environment setup: SQL Server for structured data and MarkLogic (NoSQL) for unstructured/textual data
- 60-70 IT personnel supporting ~500 total employees across two sites (Paris locations)
- API layer (C# development) sits above databases to federate access between SQL and NoSQL environments
- No direct data replication between systems; jointures handled at API level

**User Access Model**

- Python environment provided to advanced users with technical competencies
- IT maintains development environment, libraries, GitHub stack, and provides development support
- Data warehouse accessible directly by users with denormalized views to reduce complex joins
- Office suite users (Excel-focused) lack intuitive data access - Power BI and Excel plugins tested but not widely adopted

**Performance & Scalability Concerns**

- Reactive optimization approach: indexing, table partitioning, and model changes made as issues arise
- Risk of hitting scalability ceiling with current architecture
- User database performance degradation over time due to lack of IT ownership and monitoring
- Complex data rights management difficult to implement at database level

## Business Context & Requirements

**Asset Management Operations**

- Manage funds primarily for La Banque Postale and other major institutional clients
- Heavy data manipulation: securities data (stocks, bonds, derivatives), reference data, analytical data
- Complexity over volume: intricate data relationships rather than massive datasets
- Strong emphasis on exposing data to business users for self-service analytics

**Citizen Development Philosophy**

- Eliminated shadow IT by providing controlled development framework
- Business users develop within IT-supported environment rather than outside it
- Need for intuitive access layer for non-technical users remains unmet
- Goal: enable natural language data access for broader user base

## Technology Exploration & Strategic Direction

**Recent Vendor Evaluations**

- Denodo reviewed ~2 years ago for data virtualization capabilities
- Snowflake evaluated recently (last month) for data sharing and external data integration
- Snowflake positioning: functional approach via partnerships with data vendors (Bloomberg, MSCI) to standardize external data access
- Interest in reducing point-to-point integrations and simplifying external data consumption

**AI/Generative AI Initiatives**

- User demand exists for natural language data access but not yet implemented
- Lighton platform (French, open-source models) deployed for AI use cases with strong RAG capabilities
- Other generative AI projects underway, but data access via natural language deprioritized
- Could build custom solution but waiting to see if plug-and-play options emerge

**Data Product & Governance Vision**

- Interest in productizing data: creating business object layers vs. exposing raw tables/views
- Need for stable, scalable performance across diverse use cases (high volume/low complexity and low volume/high complexity)
- Desire for simplified user rights management at granular data level
- Roadmap being finalized: S1 program ending, S2 program in planning phase

## Next Steps

**Follow-up Technical Deep Dive**

- Schedule 1-hour session in early July with Patrick's architecture team (BAs and architects)
- Starburst to present detailed solution demonstration with Victor Couste (technical architect)
- Patrick to send available time slots by end of week; Sacha to follow up if needed

**Starburst Positioning Highlights**

- Data gateway approach: single SQL access point across all data sources without replication
- Security and federated query capabilities aligned with current architecture
- Data product methodology to enable functional decoupling and business object exposure
- Quick win potential: agentic model for text-to-SQL with MCP engine for enterprise security
- Strong banking sector presence: BNP Paribas (group-wide), BNP Asset Management, Crédit Agricole, Crédit Mutuel, Natixis, Société Générale
- 