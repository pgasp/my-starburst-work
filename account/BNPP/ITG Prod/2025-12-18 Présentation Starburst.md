 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
Guillaume Nocent, Senior Staff Engineer & Manager, Team  
Olivier Ferreira, Lead Sre Data Architect  
Pascal Gasp  
Thierry Salmon-Legagneur, ET Du Sud Account Executive (France, Europe)  
Yann Privé, DevSecOps Engineer  
ZORO Bi Taudray Jean Daniel

:noted: **Meeting Summary:**  
  
Action Items:  
1. Pascal to prepare detailed use case documentation for BNP Paribas evaluation  
2. Starburst team to schedule follow-up demo focusing on security and data governance features  
3. Provide POC proposal with timeline and resource requirements for BNP Paribas review  
4. Olivier Ferreira to clarify specific performance requirements and connector needs  
5. Guillaume Nocent to document BNP's data architecture and integration preferences  
Meeting Summary:  
6. BNP Paribas exploring federated query solution for multi-cloud and on-premises data access across Impala, Presto, and other sources.  
7. Key stakeholders include Olivier Ferreira (Lead SRE Data Architect), Yann Privé (DevSecOps Engineer), and Guillaume Nocent (Senior Staff Engineer).  
8. BNP requires robust security, data masking, row-level filtering, and compliance with banking regulations for sensitive data.  
9. Organization evaluating data mesh and data product architecture with emphasis on self-service analytics and governance.  
10. Prospect interested in cloud-agnostic solution supporting both cloud and on-premises deployments without vendor lock-in.  
11. Data catalog, lineage tracking, and metadata management are critical requirements for data governance and discovery.  
12. BNP considering performance optimization, query federation, and cost efficiency across heterogeneous data sources.  
13. Team expressed interest in understanding connector capabilities, API-based onboarding, and integration with existing tools like Tableau.  
14. Security and access control mechanisms must support fine-grained permissions and audit trails for compliance.  
15. Next steps include detailed POC proposal, technical deep-dive on security features, and evaluation timeline discussion.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/25126CE14B874F53837C20F164A7FC5F)

----
# Starburst Data Platform Discussion with BNP Paribas

Monday, 16 Dec 25

## Current Data Architecture & Challenges

• BNP Paribas currently uses Impala for data processing but experiencing performance limitations and scalability issues • Team managing complex data warehouse environments with multiple data sources requiring federation capabilities • Current setup involves on-premises infrastructure with plans to migrate to cloud environments • Need for better data governance, security controls, and unified access across different data sources • Existing analytics workflows rely heavily on Tableau for visualization and reporting • Performance bottlenecks identified in current Impala implementation, particularly with large-scale queries

## Starburst Platform Capabilities Presented

• Pascal demonstrated Starburst's distributed SQL query engine built on Trino (formerly Presto) • Platform offers data federation across multiple sources without data movement - query in place capability • Strong integration with major cloud providers (AWS, Google Cloud, Azure) and on-premises systems • Advanced security features including row-level security, column masking, and role-based access controls • Built-in data catalog functionality for metadata management and data discovery • Cost-based query optimization and intelligent caching to improve performance • Elastic scaling capabilities - can scale compute resources up/down based on demand • Native connectors for various data sources including relational databases, data lakes, and cloud storage

## Technical Architecture Discussion

• Starburst separates compute from storage, allowing independent scaling of resources • Platform supports both batch and interactive query workloads • Data mesh architecture capabilities enabling decentralized data ownership with centralized governance • API-driven approach for programmatic access and integration with existing tools • Support for standard SQL interface making it accessible to existing analyst teams • Cluster management features for workload isolation and resource allocation • Integration capabilities with existing BI tools like Tableau, PowerBI, and other analytics platforms

## Next Steps & Follow-up

• **Pascal** to provide detailed technical documentation and architecture diagrams for BNP Paribas review • **Thierry** to coordinate proof-of-concept planning session with BNP Paribas technical team • **Guillaume and Olivier** to evaluate Starburst's connector capabilities against current data source requirements • **Yann** to assess security and compliance features alignment with BNP Paribas standards • Schedule technical deep-dive session to discuss specific use cases and performance benchmarking • Plan pilot implementation timeline and scope definition for early 2026