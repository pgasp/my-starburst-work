 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Dominique Do — Architecte  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to verify MTLS configuration details and provide technical clarification  
• Schedule architecture design session with Dominique, Nabil, and Dominique Duhaillon  
• Pascal to provide documentation on MTLS and API Gateway integration  
• Hamza to verify current timeout configuration on Starburst user queries  
• Hamza to review query parameter handling and pagination mechanisms in Starburst  
• Schedule meeting with Pascal on Tuesday April 28 at 2 PM for technical discussion  
• Dominique to coordinate with Nabil and Dominique Duhaillon on functional architecture requirements  
• Hamza to provide resource support for APG performance and Starburst integration work

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Team discussed MTLS authentication configuration between Apigee and Starburst with certificate-based mutual TLS negotiation.  
• Clarified API connectivity approach: Trino REST API behind Apigee with JDBC exposure to clients via MTLS.  
• Pagination handling differs between JDBC connector (automatic) and REST API (manual client-side management required).  
• Timeout strategy requires alignment between Apigee and Starburst to prevent phantom processes; no current user-level timeouts configured.  
• BNP Paribas MarTech campaign volumes range from 10,000 to 10 million rows; asynchronous processing approach was rejected.  
• Starburst can export query results as CSV or Parquet files to SFTP for downstream consumption by Adobe systems.  
• Functional architecture design needed with business stakeholders to define exposed data views and contracts for entities.  
• Team will schedule April 27 meeting with enterprise architects to clarify data product structure and view definitions.  
• Retail entity volumes confirmed: 2 million customers (Nelly), 8-10 million (BCEF), additional volume (BFortis).  
• Pascal unavailable April 21-27; Dominique unavailable late April through May 9; coordination needed for upcoming technical sessions.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/0701CE2AC3624E43A39B387416E1DA93)

-------
# Technical Architecture Discussion with BNP Paribas ITG

Tuesday, 13 Apr 26

## Technical Integration Requirements

• **MTLS Authentication**: BNP Paribas requires mutual TLS (MTLS) authentication as their standard - 99% of systems don't accept anything else

- Starburst confirmed MTLS is supported through standard Java SSL negotiation between Trino client/JDBC and API Gateway
- API Gateway acts as protocol termination point, forwarding internally via HTTPS to Starburst
- Security team raised concerns about Adobe's MTLS compatibility

• **API Architecture**: Planning to expose Trino via REST API behind API Gateway with JDBC URN exposure

- Clients will attack via JDBC URN while backend uses Trino REST API
- Two-layer SSL termination: Adobe to API Gateway, then API Gateway to internal Starburst zone

• **Query Timeout Management**: Discussion on timeout positioning at API Gateway vs Starburst level

- Recommendation to let API Gateway handle timeouts while Starburst detects client disconnection and cancels queries automatically
- Prevents phantom processes running indefinitely after client disconnection

## Data Volume and Performance Considerations

• **Campaign Data Scale**: Marketing campaigns range from 10,000 to millions of records

- Clients won't extract full datasets but will query across millions of records
- Pattern involves CREATE TABLE AS SELECT operations, then querying results with TOP 10/100 samples

• **Pagination Handling**: JDBC connector manages pagination automatically with next() calls

- REST API requires manual pagination management by client
- JDBC wrapper includes pagination indicators and query identifiers

• **Asynchronous Processing**: Initial request for async query support was abandoned by client team

- Too complex to manage - prefer synchronous CREATE TABLE AS SELECT approach
- Results stored in Starburst, then sampled via standard SELECT queries

## Export and Integration Workflow

• **File Export Capability**: Starburst supports exporting query results to CSV/Parquet files in data lake

- Files can be pushed to SFTP gateway for Adobe consumption on Azure
- Considering push vs pull model - push preferred to avoid Adobe polling for completion status

• **Volume Estimates**: Retail banking data volumes confirmed

- 2 million clients (one bank), 8-10 million (another), slightly more for third entity
- Transaction data processing included in scope alongside customer categorization

## Next Steps

• **Architecture Workshop**: Schedule session with Nabil and Dominique Duhaillon (Enterprise Architecture) for functional design - planned for April 27th • **Technical Deep Dive**: Pascal and Dominique to meet April 28th at 2pm for detailed technical planning • **MTLS Documentation**: Pascal to provide technical notes on MTLS/API Gateway configuration • **Resource Allocation**: Hamza to provide additional team member to support API Gateway and performance work • **Business Views Design**: Need to define standard business view contracts before entity implementation to accelerate deployment