 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• BRISARD Guillaume  
• CZAJKOWSKI Thierry  
• MOREAU Laurent (DGA TECH)  
• MOREL Bastien  
• PAINDAVOINE Paul-Arnaud  
• Pascal Gasp  
• RETHORE François  
• SCHNEIDER Nicolas (DGA TECH)  
• Sacha Bertrand — Business Development Representative  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)  
• and 1 more attendees

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to clarify semantic layer implementation and relationship with DBT models  
• Starburst team to provide details on AIDA licensing model and pricing structure  
• Starburst team to confirm OIDC propagation support to S3 and Polaris catalog  
• Starburst team to investigate OPA integration support and bug-fix commitment levels  
• Starburst team to provide comparison details between S3 Tables and Iceberg maintenance capabilities  
• Starburst team to clarify data sharing policy federation across independent clusters with different catalogs  
• Starburst team to provide information on Starburst Catalog multi-cluster policy centralization approach  
• Starburst team to send documentation on dynamic catalog security implementation versus Trino approach

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• France Travail evaluating Starburst for modern data stack modernization toward data mesh, cloud-native, self-service architecture.  
• Team includes data platform, engineering, and infrastructure experts who previously participated in Starburst POC with Pôle emploi.  
• Key requirement: manage authentication across hybrid environment with Kerberos on-premise and S3 cloud storage with different access models.  
• France Travail planning to use Polaris as metadata catalog, not Starburst Catalog; seeking confirmation on compatibility and feature parity.  
• Prospect considering OPA for authorization policies; Starburst clarified limited support for OPA bugs versus full support for Ranger.  
• France Travail exploring Iceberg for data lake with potential S3 Tables evaluation; interested in automated maintenance capabilities.  
• Team questioned data sharing and federation approach for hybrid on-premise and cloud clusters with independent metadata catalogs.  
• Prospect concerned about policy federation complexity when clusters have separate catalogs and different security requirements.  
• Interest in semantic layer implementation for federation; confusion exists between DBT modeling and Starburst semantic layer concepts.  
• AIDA AI agent product launching May 2026; licensing model and pricing still under development, to be clarified later.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/88E965A3B7174279B99C4F28E097AA41)

------
# Starburst Data Platform Presentation with France Travail

Thursday, 11 Mar 26

## Product Overview & Differentiation

• **Starburst positioning**: Enterprise version of Trino with enhanced security, performance, and governance features

- 70-80% of Trino community commits come from Starburst team
- Maintains compatibility with Trino releases while adding enterprise capabilities

• **Key differentiators from open-source Trino**:

- Cost-based optimizer delivering 50% performance improvements
- Warp Speed indexing and caching for data lake optimization
- Built-in authentication mechanisms (Kerberos pass-through, JWT, OIDC)
- Role-based access control (RBAC) with upcoming attribute-based access control (ABAC)

• **Performance enhancements**:

- Automatic Iceberg table maintenance and compaction
- Query spooling for faster data extraction
- Multi-cluster management with load balancing and zero-downtime upgrades

## Technical Architecture & Integration

• **Multi-cluster deployment strategy**:

- Gateway component enables single endpoint for multiple Starburst clusters
- Routing rules based on user profiles, application types, or workload characteristics
- High availability through load balancing and rolling upgrades

• **Catalog management options**:

- Starburst Catalog for centralized metadata and security policy management
- Compatible with Polaris catalog (France Travail's chosen approach)
- Dynamic catalog creation without cluster restarts

• **Security integration challenges**:

- OPA integration supported but not officially maintained by Starburst
- Ranger integration fully supported as preferred authorization method
- Kerberos pass-through capabilities for end-to-end authentication

• **Data federation capabilities**:

- Stargate component enables secure cross-cluster data access
- Compute stays local to data sources, reducing network traffic
- Security policies applied at source cluster level before data sharing

## Advanced Features & AI Integration

• **Data product management**:

- Semantic layer creation through views and data products
- Cross-cluster data sharing with automated policy propagation
- Schema discovery tools for rapid metadata extraction

• **AI and analytics capabilities**:

- PyStarburst for lazy-loading DataFrames (similar to PySpark)
- Model Control Protocol (MCP) for LLM integration
- AIDA project: AI agent for agent conversationnel, dashboarding, and data visualization
- Role-based access control extends to AI model usage

• **Connector ecosystem**:

- Great Lake Connector for unified access to Iceberg, Delta Lake, and Parquet
- Enhanced ODBC/JDBC drivers with spooling capabilities
- Native connectors for NetEzza and other enterprise systems

## Next Steps & Technical Validation

• **Immediate actions**:

- Starburst team to clarify Kerberos pass-through support with Polaris catalog integration
- Technical validation of OPA integration stability and support model
- Review Pure Storage partnership opportunities for on-premise deployment

• **Evaluation considerations**:

- Compare Starburst's automatic Iceberg maintenance vs S3 Tables capabilities
- Assess licensing model for AI features (AIDA launching May 2026)
- Validate multi-cluster architecture alignment with France Travail's hybrid cloud strategy

• **Follow-up timeline**:

- Technical deep-dive session on data federation and security integration
- Demonstration of PyStarburst and AI capabilities
- Commercial discussion on licensing tiers and AI feature pricing