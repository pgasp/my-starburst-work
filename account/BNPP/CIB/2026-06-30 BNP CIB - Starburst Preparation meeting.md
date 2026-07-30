 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f465@2x.png) **Attendees:**  
• Alves Manuel — Directeur D'Agence  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to prepare demo focused on data products and agent integration for banking use cases  
• Pascal to explain agent architecture supporting customer-controlled agents via MCP server integration  
• Pascal to emphasize data security and user impersonation approach for agent data access control  
• Thierry to request meeting extension to 90 minutes with Patrick and Ludovic Morion  
• Starburst team to arrive 30 minutes early for security and technical setup at Monday meeting  
• Pascal to prepare hotspot connectivity backup for Monday meeting in Paris  
• Pascal to mention Starburst's existing BNP Group projects and one-year-plus engagement as reference

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• BNP Paribas CIB paused Starburst project one week ago pending strategic architecture review for AI agent data consumption.  
• Project originally focused on ESC/impact use cases with POC completed June 2024; now evaluating broader AI platform implications.  
• Data sharing team moved from analytics consulting to AI platform under Patrick Shabble; Monday meeting includes Patrick and Ludovic Morion (CIB architecture head).  
• Key discussion points: data mesh approach, semantic layers, agent-to-data connectivity, and data governance for AI agents.  
• Critical requirement: data must remain on-premises; agents use user impersonation for access control, not service accounts.  
• Starburst should position as data provider supporting customer-controlled agents via MCP server integration.  
• Demo should focus on fraud detection or KYC use cases with banking-relevant data products and agent workflows.  
• Competitive landscape includes Databricks and Snowflake evaluation; Starburst's scalability and on-prem capabilities are differentiators.  
• Existing data products from GHC Missions POC available to demonstrate; BNP Group has other Starburst engagements ongoing.  
• Meeting scheduled Monday morning in Paris; Starburst team to arrive early for security and technical setup.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/0AE15B2A0F764C69A385E88E80FC37A0)

----
# Strategic Data Platform Discussion with BNP Paribas CIB

Monday, 30 June 2026

## Meeting Context & Background

- **Two-year journey**: POC completed in June 2024, followed by lengthy procurement process with legal teams
- **Current status**: Project paused two weeks ago by CIB Architecture to assess strategic data solutions for AI initiatives
- **Organizational shift**: Data sharing team moved from Analytics Consulting (Sylvain Brod) to AI Platform (Patrick Chabble's scope)
- **Active usage**: BNP currently using Starburst instance with licenses borrowed from group for ESG/impact purposes
- **Strategic pivot**: Focus shifting from ESG use case to broader AI agent data consumption strategy

## CIB's AI Agent Strategy & Requirements

- **Primary goal**: Building agents across CIB with focus on data mesh architecture for AI journey
- **Critical constraint**: All data must remain on-premises; cannot leave bank infrastructure
- **Key use cases**: KYC (Know Your Customer) and fraud detection identified as major priorities
- **Existing MCP integrations**: Already connecting to Jira tickets and Confluence for agent workflows
- **Architecture evaluation**: CIB Architecture assessing Databricks, Snowflake, and Starburst as strategic options
- **Data governance focus**: Need for squad-based data governance and clear data product ownership model

## Technical Requirements & Integration Points

- **Model connectivity**: Must connect to on-prem instances of both open source and proprietary models (not external LLMs)
- **Text-to-SQL capabilities**: Need context-aware query generation with semantic understanding
- **Agent control preference**: 80% likelihood CIB wants complete agent control with Starburst as data provider only
- **MCP server integration**: Ability to connect existing MCP servers (e.g., Jira) to data products is critical
- **Security model**: User impersonation required rather than service accounts for agent data access
- **Scalability**: Kubernetes-based scaling and license management essential for enterprise deployment
- **Data product layer**: Semantic layer on top of data products to enable agent navigation

## Next Steps & Meeting Preparation

- **Monday meeting extended**: Request to extend from 15 minutes to 1.5 hours with Patrick Chabble and Ludovic Morion (CIB Architecture Head)
- **Demo focus**: Personalize demo for banking use case (transactions, fraud detection, or KYC) rather than generic examples
- **Key talking points**: Emphasize data mesh approach, semantic layers, MCP server connectivity, and user impersonation security model
- **Presentation strategy**: Minimize basic platform overview (already covered with Ludovic on June 8th), focus on AI agent enablement
- **Reference points**: Mention one-year+ engagement with BNP Group open data team and recent BCEF contract
- **Logistics**: Arrive 30 minutes early for Pantin office security; bring mobile hotspot for connectivity backup