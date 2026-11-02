 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Olivier Gadeyne — Solution Designer In Asset Servicing  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Thierry to follow up with Dizem on demo scheduling and current status  
• Starburst team to share presentation slides with Olivier  
• Olivier to align with Dizem on appropriate organizational level for data product initiative  
• Olivier to coordinate with Malek (IT lead) regarding Oracle Exadata migration and storage optimization  
• Pascal to provide architectural support when Olivier is ready for POC or implementation discussions

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• BNP Paribas evaluating data federation and virtualization approach to decouple compute from storage across multiple data silos  
• IADS department migrating from Hadoop-based DataHub V1 to Oracle Exadata this month; migration involves tens of terabytes of historical fund performance data  
• Organization has two parallel initiatives: internal industrialization with Dizem and broader ecosystem data sharing requiring alignment on architecture  
• Key stakeholders include Malek (IT infrastructure owner), Thomas (CDO), and Dizem team; previous POC attempt did not advance due to organizational readiness  
• Prospect interested in data federation across Oracle, PostgreSQL, and object storage to avoid data movement and enable secure partner access  
• Concern about cost-benefit of comprehensive platform versus targeted best-of-breed solutions for initial use cases with limited ROI  
• Data catalog and security policy propagation across federated clusters identified as critical architectural requirement for multi-entity data sharing  
• Prospect exploring hybrid cloud architecture with on-premises and cloud clusters requiring federated access without exposing sensitive data across boundaries  
• Interest in exposing data products through APIs to external partners while maintaining data governance and avoiding unnecessary data replication  
• Olivier to structure discussion with Dizem on optimal organizational scope to avoid siloed data products and ensure enterprise-wide benefit

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/7A0D92126B954313A0B2EF02422AA830)

-------
# Starburst Data Platform Discussion with BNP Paribas Securities Services

Wednesday, 10 Mar 26

## Current Data Infrastructure & Migration Status

• **Oracle Exadata Migration**: Nearly complete migration from Hadoop-based Data Hub V1 to Oracle Exadata for IADS (Investment Analytics and Data Services) department

- Migration scheduled to complete this month via "Big Bang" approach
- Driven by IT leadership preference for familiar technology stack over previous Hadoop instability
- Historical data spans 30-40 years for performance calculations across fund portfolios

• **Neoxam Partnership**: Signed agreement for Data Prism 360 offering using their MDM/EDM solution

- Vertical finance solution targeting institutional asset owners
- Custom data infrastructure built specifically for this client segment

• **Data Volume**: Several dozen terabytes of time series data for performance analytics

- Deep historical requirements for fund performance calculations
- Complex data sets including liquidative values and complete position hierarchies

## Starburst Platform Capabilities & Positioning

• **Core Value Proposition**: Data federation engine built on open-source Trino, enabling single point of access across multiple data silos without data movement

- Separates compute from storage for cost optimization
- 80% of Trino open-source contributions come from Starburst team

• **Architecture Benefits**:

- Unified SQL interface across heterogeneous data sources (Oracle, S3, Cassandra, Kafka)
- Data tiering capabilities - hot data on Oracle, cold data on object storage
- Stateless design allows multiple clusters on same data sources for workload isolation

• **Security & Governance**: Centralized security policies and user role management across federated data sources

- Regional data access controls regardless of underlying storage location
- Eliminates need for data copying and complex access provisioning

## Data Product Strategy & Cross-Cloud Federation

• **Hybrid Architecture Support**: Demonstrated capability for on-premises and cloud cluster federation

- HSBC case study: BigQuery, Teradata, and Hadoop clusters federated globally
- Compute proximity ensures data processing near source with filtered results only
- Security policies enforced at each cluster level

• **Data Product Implementation**: Semantic layers created within Starburst for business function exposure

- Enables data mesh architecture with containerized data products
- Enterprise data catalog integration for contractualized access management
- Supports both internal consumption and external partner data sharing

• **API Exposure Considerations**: Starburst positioned as backend data layer, not direct client exposure

- Requires API gateway (like Apigee) for protocol security and SQL injection prevention
- Suitable for analytical workloads, not high-frequency transactional systems
- Partners can access data products without separate Starburst licensing

## Next Steps & Technical Validation

• **Architecture Assessment**: Olivier to evaluate Starburst fit within broader data fabric strategy

- Comparison of best-of-breed vs. integrated platform approaches
- Cost-benefit analysis for initial use cases vs. long-term scalability

• **Stakeholder Alignment**: Coordination with Dizem on enterprise-wide vs. departmental implementation scope

- Discussion needed on optimal organizational level for data product deployment
- Avoid creating siloed data products that don't support cross-domain federation

• **Demo Scheduling**: Pending Dizem's availability for product demonstration

- Technical validation of federation capabilities with existing Oracle infrastructure
- Exploration of data catalog integration requirements