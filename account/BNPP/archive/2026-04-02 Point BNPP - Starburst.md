 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Cyrille Dupuydauby — Group For Bnpp Technical Reference Head Architect  
• Dominique Do — Architecte  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)  
• [annie.papazian@externe.bnpparibas.com](mailto:annie.papazian@externe.bnpparibas.com)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to provide Trino REST API documentation link to Dominique  
• Dominique to submit JDBC driver approach to ITJ and CDF for security compliance review  
• Dominique to contact Thierry Laborde regarding MarkTech project architecture and next steps  
• Organize meeting between Sofiane and Pascal to clarify Spark SQL and Starburst integration requirements  
• Hamza to provide analysis and enablement for ETGA regarding MarkTech architecture implementation  
• Hamza to estimate additional vCPU requirements for current entities and future use cases  
• Hamza to coordinate with Cyrille and Amy to gather client usage data and prepare capacity proposal  
• Thierry to verify Starburst contract terms and vCPU limits with Cyrille next week

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• BNP Paribas is implementing MarkTech program to deploy Adobe Analytics in SaaS mode on Azure for marketing campaign management across multiple entities.  
• Adobe tool requires secure access to BNP customer data for real-time population selection and validation without exposing full datasets outside the bank.  
• Proposed architecture uses Starburst to expose Trino REST API endpoints, allowing Adobe to query data through private link with MTLS encryption.  
• Each entity maintains segregated Adobe instances with dedicated Starburst clusters; data remains on-premises during selection phase, only final results exported.  
• Starburst Gateway recommended as security layer to enforce rate limiting, row-level security, and control data exposure to external Adobe platform.  
• JDBC driver over HTTPS preferred by Adobe team as more practical than REST API; both approaches supported through Starburst's HTTP networking capability.  
• Entities must expose business views rather than raw tables to decouple from underlying storage and allow flexibility in data platform choices.  
• Testing timeline estimated for early May pending Starburst AI feature availability; MarkTech project requires CDF security approval and ITJ architecture review.  
• Current Starburst license covers 1,500 vCPU through November 2025; capacity planning needed to estimate additional vCPU for MarkTech and other initiatives.  
• Hamza to gather client usage projections and coordinate with offering team to prepare revised licensing proposal by June for budget adjustment.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/73351C6E30E14387B17974399CDF4590)

------

# MarTech Architecture Discussion with BNP Paribas

Friday, 02 Apr 26

## Project Context & Requirements

• **MarTech Program Overview**: BNP Paribas implementing new campaign management tool (Adobe Analytics) moving from on-premise to SaaS on Azure

- Sponsored by Thierry Laborde (Group #2 executive)
- Will be deployed across multiple entities: Fortis, BNL, BCNA, BCEF, CARDIF, Personal Finance
- Each entity gets segregated Adobe instance with own client data

• **Core Challenge**: Adobe (external SaaS on Azure) needs access to BNP internal client data for campaign selection without exposing sensitive customer information

- Marketing teams need to define client selection criteria interactively
- System must return data samples for validation before final campaign execution
- Final results exported as files, not live data sharing

• **Security Constraints**: CDF (cybersecurity) requires MTLS protocol and API-only exposure - no direct database access permitted to external systems

## Proposed Technical Architecture

• **Starburst as Data Gateway**: Position Starburst to expose internal data through REST APIs rather than direct database connections

- Leverages existing Starburst deployments at each entity (except PF which uses Dremio)
- Provides data source agnosticism - can connect to DataHub, Teradata, Oracle as needed per entity

• **API Exposure Strategy**:

- REST API endpoints for database discovery, data structure queries
- Support for SELECT, INSERT, DELETE operations (no UPDATE needed)
- Interactive sample data retrieval for campaign validation
- Temporary table creation/deletion for Adobe's selection process

• **Network Architecture**: Private link connection between Azure (Adobe) and BNP infrastructure with APG gateway for security and flow control

## Technical Implementation Options

• **JDBC vs REST API Debate**:

- **Pascal's Recommendation**: Use JDBC driver over HTTPS rather than pure REST API
- JDBC driver actually uses HTTP/REST underneath, providing easier integration for Adobe
- Maintains protocol compliance (HTTPS/TLS) while simplifying Adobe's development effort
- Allows standard SQL operations without custom API integration work

• **Gateway Benefits**:

- APG can limit query results (e.g., max 1000 records per query)
- Row-level security profiles can be applied for Adobe access
- Standard administration tools and monitoring
- Flow control and rate limiting capabilities

• **Data Exposure Strategy**: Recommend exposing business views rather than raw tables to maintain flexibility and security

## Next Steps & Action Items

• **Dominique** to validate JDBC-over-HTTPS approach with IT security (CDF) and architecture teams • **Pascal** to provide detailed JDBC driver documentation and implementation guidance • **Dominique** to assess volumetrics and determine if existing Starburst clusters can handle Adobe workload or need dedicated instances • **Hamza** to evaluate Starburst Gateway implementation timeline and requirements • **Team** to schedule follow-up technical deep-dive once security approval obtained

• **Timeline**: Project targeting CFS IT review next month, with implementation dependent on security validation and Gateway availability