 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Mehdi Gabbas — Responsable Données  
• Pascal Gasp  
• Sacha Bertrand — Business Development Representative  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to send presentation slides to Mehdi  
• Schedule follow-up meeting for March 25 at 2 PM to discuss POC findings  
• Mehdi to meet with statistics director tomorrow to discuss use case and POC scope  
• Mehdi to coordinate with DSI director on Starburst integration approach and POC launch  
• Thierry to recalculate pricing estimate based on 128 vCPU configuration  
• Starburst team to prepare POC proposal for CNSA's statistical data use case

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• CNSA is planning cloud migration with hybrid on-premises strategy, maintaining dual environments during transition period.  
• Current data infrastructure includes PostgreSQL, SQL Server, S3 storage; planning to add Iceberg and additional storage solutions.  
• CNSA uses Business Objects, Air Studio, Power BI Desktop for analytics; considering SuperSets implementation.  
• Key requirement: SSO integration with Keycloak portal for transparent user authentication across Starburst and databases.  
• Prospect interested in data federation capability to combine raw data from multiple sources for statistical analysis.  
• CNSA has significant untapped data assets with no current value extraction; data scientists need platform to combine and create datasets.  
• Mehdi previously led CNAM's Big Data program; familiar with Starburst implementation at CNAM and INCA.  
• Estimated annual cost for two-environment deployment: €65,000-€100,000 based on 128 vCPU minimum configuration.  
• POC will focus on statistical use case: transforming raw data into valuable datasets for public health analysis.  
• Decision timeline depends on March 25 discussion with statistics director and DSI; POC launch contingent on cadrage phase completion.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/14294C7850C04590A5ADDB592CA4A2B8)

-----
# Starburst Data Platform Demo and Technical Discussion with CNSA

Wednesday, 10 Mar 26

## Current Infrastructure and Migration Context

• CNSA is executing a comprehensive move to cloud strategy with OVH as their target platform • Currently running mixed environment with Business Objects, Power BI Desktop, and planning to implement SuperSets for analytics • Existing data sources include SQL Server (being phased out), PostgreSQL, and S3 storage • Challenge: Legacy systems store key-value data inappropriately in relational databases, creating performance bottlenecks • Migration approach: Maintaining parallel on-premise and cloud environments during transition period • SSO integration requirement through centralized portal (currently Keycloak, targeting OpenID)

## Starburst Platform Capabilities and Architecture

• **Core Value Proposition**: Single SQL access point to federate all data silos without data movement or copying • **Technology Foundation**: Built on Trino (formerly Presto), originally developed at Facebook for high-performance data lake access • **Deployment Flexibility**: Full on-premise installation compatible with OVH cloud infrastructure • **Security Features**: Role-based access control, row-level security, data masking, and upcoming attribute-based access control (ABAC) • **Performance Optimization**: Cost-based optimizer, dynamic filtering, and intelligent query planning across distributed systems • **Hybrid Architecture Support**: Stargate architecture enables secure cross-environment data federation during migrations

## Technical Integration and User Experience

• **Authentication**: Supports user impersonation and delegated authentication - no need for separate service accounts • **Data Virtualization**: Creates semantic layers and data products without storing actual data (stateless architecture) • **Developer Tools**: SQL interface, Python/Jupyter integration, and AI-powered query assistance • **Existing Client Success**: Currently deployed at CNAM for big data platform and SNDES data extraction (DEMEX) • **BI Tool Compatibility**: Native integration with Business Objects, Power BI, and other JDBC/ODBC tools • **Scaling**: Auto-scaling clusters with separate compute and storage for workload isolation

## Next Steps and POC Planning

• **Immediate Actions**: Mehdi to discuss statistical use case with data director tomorrow for potential POC framework • **Technical Requirements**: Minimum 2 environments (prod/pre-prod) requiring 128 vCPUs total • **Estimated Investment**: €65,000-€100,000 annually for base configuration with unlimited users • **Follow-up Meeting**: March 25th at 2 PM to review POC decision and technical integration requirements • **Documentation**: Pascal to provide technical presentation materials for internal review • **Use Case Focus**: Statistical data processing combining raw data sources into labeled datasets for analytics team