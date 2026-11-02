 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• DOUSSOT Jerome (CA-GIP)  
• DUPONT Sonia (PRESTATAIRE CA-GIP)  
• Gilles Barthe  
• PETIT Eric (CA-GIP)  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
  
Meeting Summary:  
1. Meeting transcript is severely corrupted with fragmented, incoherent dialogue making substantive content extraction impossible.  
2. Participants from Crédit Agricole Group Infrastructure Platform and Starburst Data Inc were present but discussion details are unintelligible.  
3. Multiple technical topics appear referenced including data catalog, marketplace, connectors, and data products but context is unclear.  
4. No clear decisions, commitments, or action items can be reliably identified from the garbled transcript.  
5. Meeting requires re-recording or transcript correction to enable accurate summary and next steps documentation.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/E299E234CBDD4BBB8B8A5AA4546BA5FE)

---
# Data Platform Strategy Discussion with Crédit Agricole - Group Infrastructure Platform

Friday, 23 Jan 26

## Current Data Architecture Assessment

• **Existing Infrastructure**: Team currently using multiple data systems including Postgres, EMR clusters, and various data sources across the organization • **Data Catalog Challenges**: Limited visibility into available data products and difficulty discovering relevant datasets across business units • **Integration Complexity**: Multiple connectors needed to access different data sources, creating maintenance overhead • **User Access Issues**: Current system requires technical expertise to query data, limiting self-service capabilities for business users

## Starburst Platform Capabilities Overview

• **Universal Data Access**: Single platform to connect to multiple data sources without data movement or replication • **Data Product Marketplace**: Centralized catalog where teams can discover, access, and consume data products with proper governance • **Query Federation**: Ability to run SQL queries across multiple data sources simultaneously through unified interface • **Security & Governance**: Built-in data policies, access controls, and compliance features for enterprise data management • **Self-Service Analytics**: Business users can access data through familiar SQL interface without requiring deep technical knowledge

## Technical Requirements & Use Cases

• **Connector Strategy**: Need robust connectors for existing Postgres databases, EMR clusters, and cloud data sources • **Data Sharing**: Requirement for secure data sharing between different business units while maintaining proper access controls • **Performance Considerations**: Must handle large-scale queries efficiently across distributed data sources • **Integration with Existing Tools**: Platform should work with current BI tools and analytics workflows • **Scalability**: Solution needs to support growing data volumes and increasing number of users across the organization

## Next Steps

• **Technical Demo**: Pascal to schedule detailed product demonstration focusing on specific CA-GIP use cases within next two weeks • **Architecture Review**: Starburst team to provide technical architecture proposal addressing current infrastructure integration [[Architecture de Donnees federes Groupe]] • **Connector Assessment**: Evaluate specific connector requirements for CA-GIP's data sources and provide compatibility matrix • **Follow-up Meeting**: Schedule technical deep-dive session with broader CA-GIP technical team to discuss implementation approach