 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
Flavien Aubert, Responsable Plate-Forme Big Data  
Franck DE MOURA  
Frederic Barthe, Solution Paas Technical Leader  
GALATAUD Nicolas  
Hermann Yves  
Pascal Gasp  
Thierry Salmon-Legagneur, ET Du Sud Account Executive (France, Europe)  
[luc.gracianette@labanquepostale.fr](mailto:luc.gracianette@labanquepostale.fr)

:noted: **Meeting Summary:**  
  
Meeting Summary:  
1. Meeting between Starburst Data Inc and La Banque Postale to discuss data platform modernization and analytics capabilities.  
2. La Banque Postale exploring data warehouse solutions with focus on cloud migration, security, and scalability requirements.  
3. Discussion covered data catalog integration, connector capabilities, and multi-cluster deployment architecture considerations.  
4. La Banque Postale team expressed concerns about security, data governance, and compliance in cloud environments.  
5. Technical discussion included Presto, Impala, and open-source components for data processing and query optimization.  
6. Participants discussed use cases including data sharing, warehouse modernization, and self-service analytics capabilities.  
7. Demo and technical documentation were referenced as next steps for evaluation.  
8. La Banque Postale team included stakeholders from Big Data platform, technical leadership, and solution architecture roles.  
9. Conversation touched on deployment options including on-premises and cloud infrastructure considerations.  
10. Meeting focused on understanding La Banque Postale's technical requirements and organizational constraints for platform selection.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/03A0674241A84991B3EAD792A819EEB7)

----
# Starburst Data Platform Demo with La Banque Postale

Tuesday, 12 Nov 25

## Current Data Architecture & Challenges

• La Banque Postale operates a complex big data platform with multiple technologies including Impala for query processing • Current stack includes various data sources and systems that need better integration and modernization • Team is evaluating options for improved scalability, performance, and data accessibility across the organization • Existing setup has limitations around query performance and data federation capabilities • Security and governance requirements are critical given banking industry regulations

## Starburst Platform Overview & Capabilities

• Pascal demonstrated Starburst's distributed SQL query engine built on Trino (formerly Presto) • Platform provides unified access to multiple data sources through a single SQL interface without data movement • Key differentiators include superior performance compared to traditional solutions like Impala • Supports both on-premises and cloud deployments with Kubernetes/OpenShift compatibility • Offers comprehensive connector ecosystem for various data sources and formats • Built-in security features including role-based access control and data masking capabilities

## Technical Architecture & Integration

• Starburst can integrate with existing La Banque Postale infrastructure including current data warehouse systems • Platform supports various deployment models - can complement existing Impala setup during transition • Demonstrated query federation across multiple data sources in real-time • Showed data catalog functionality with automatic metadata discovery and lineage tracking • Security implementation includes fine-grained access controls and audit capabilities • API-first approach enables integration with existing BI tools and applications

## Next Steps & Follow-up

• **Thierry** to coordinate technical deep-dive session focused on La Banque Postale's specific use cases • **Pascal** to provide detailed technical documentation and architecture recommendations • **La Banque Postale team** to evaluate Starburst against current Impala performance benchmarks • Schedule follow-up meeting to discuss pricing, licensing, and implementation timeline • Explore pilot project opportunities to demonstrate value with real La Banque Postale data sets