 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Didier Dédé — Architecte Technique  
• François Painlong — Responsable Programme Et Domaine Information Technology ESG Crédit Agricole SA  
• Pascal Gasp  
• Sacha Bertrand — Business Development Representative  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Thierry to request BNP CIB contact reference for potential customer sharing between banking entities  
• Send user club invitation for June 9 afternoon event at Maison des Centraliens in Paris  
• François to synchronize internally with Didier Dédé regarding meeting outcomes and Starburst implementation  
• François to contact Gilles Barthes for synchronization on FLH and EDFG data federation implementation

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Starburst is an open-source SQL query engine built on Trino, enabling data federation across multiple heterogeneous data sources without moving data.  
• Flexible Lakehouse architecture decouples compute from storage, allowing cost-efficient scaling and independent management of data and processing resources.  
• Data products are contextualized, documented views that enable business users to consume data through semantic layers rather than raw tables.  
• Starburst supports hybrid on-premises and cloud deployments with Stargate component enabling secure cross-cluster federation while maintaining data sovereignty.  
• Security is enforced through role-based access control, attribute-based access control, row-level security, and data masking at the federation layer.  
• Credit Agricole's ESG data initiative requires consolidating internal and external data sources across multiple entities with varying storage technologies.  
• EDFG project establishes data contracts and marketplace for inter-entity data sharing, with each entity deploying independent Starburst clusters.  
• AI agents can query data products conversationally, respecting user permissions and enabling exploratory analysis without requiring SQL knowledge.  
• Data mesh architecture recommended over centralized cluster, with each business domain owning and managing its data products independently.  
• Materialized views and caching strategies optimize performance for frequently accessed data products while maintaining real-time query capabilities.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/EE08F567479141D78E74004FB53557F6)


--------------

# ESG Data Management and Starburst Platform Discussion with Crédit Agricole CIB

Friday, 17 Apr 26

## Current ESG Data Challenges at Crédit Agricole

• **Data fragmentation across business units** - ESG data scattered between risk, finance, and RSE departments with no unified governance • **External data provider integration issues** - Currently using one small ESG data provider centrally, while CASIB uses three (S&P, True Cost, Bloomberg) with manual file-based ingestion • **Lack of data quality controls** - External ESG data enters systems without validation, causing quality issues discovered only during reporting calculations • **Siloed approach to ESG requirements** - Each business need (regulatory reporting, carbon trajectory tracking, risk integration) handled separately without systematic data warehouse approach

## Starburst Platform Capabilities and Architecture

• **Data federation without movement** - Queries data where it sits across multiple sources (Oracle, PostgreSQL, MongoDB, Data Lakes) using SQL interface • **Hybrid cloud/on-premise connectivity** - Stargate component enables secure cross-cluster queries while maintaining data sovereignty and applying security filters at source • **Open source foundation** - Built on Trino (Apache licensed) ensuring reversibility and avoiding vendor lock-in with standard data formats (Iceberg, Delta Lake) • **Enterprise security features** - Role-based access control, data masking, row-level security, and audit trails across all connected data sources • **Data product creation** - Transforms technical data sources into business-oriented, documented datasets ready for consumption and AI integration

## Integration with EDFG and Group Strategy

• **EDFG marketplace positioning** - Each entity will deploy Starburst clusters to create data products that connect to the group's federated data exchange platform • **Contract-based data sharing** - Data products exposed through EDFG marketplace with formal contracts, access controls, and automated rights propagation • **Flexible Lake House synergy** - Starburst integrates with Kajip's FLH offering while also supporting standalone federation use cases across CA entities • **Mesh architecture approach** - No central master cluster; each domain owns and governs its data products while enabling cross-entity consumption through contracts

## Next Steps and Implementation Path

• **Connect with Gilles Barthes at Kajip** - Coordinate ESG data requirements with ongoing EDFG implementation and FLH roadmap • **User club invitation for June 9th** - Afternoon session in Paris with client case studies, roadmap presentation, and networking with similar ESG use cases • **Internal synchronization with Didier Dédé** - Share platform capabilities and align with Casa's data architecture team on ESG-specific cluster requirements • **Evaluate ESG-specific data products** - Define which external data sources and internal datasets should be productized for group-wide consumption through EDFG