 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• BRISARD Guillaume  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)  
• [agathe.ravilly@francetravail.fr](mailto:agathe.ravilly@francetravail.fr)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to send PyStarburst documentation link to participants  
• Thierry to send meeting recording and slides to France Travail team  
• France Travail team to evaluate Starburst integration with existing MVP and Trino architecture  
• France Travail to confirm attendance and invite team members to June 9 user club event  
• France Travail to define testing approach and timeline for Starburst integration with semantic layer

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Starburst positioned as data federation gateway decoupling consumers from underlying systems, enabling painless migration and multi-source querying without data movement.  
• PyStarburst enables lazy-loading Python operations, transforming dataframes to SQL server-side, reducing memory requirements and improving data governance for data scientists.  
• Real-time analytics capability allows direct querying of streaming systems and reference tables without ETL pipelines, supporting Kafka, Druid, and other sources.  
• Data masking applied at query render time, audit trails track access, and LDAP integration enables dynamic role mapping without platform updates.  
• Semantic layer implementation through views and data products provides business context, enabling LLM agents to work with curated datasets rather than raw tables.  
• AIDA conversational interface allows non-technical users to query data through natural language, with agent working on data products and respecting user access controls.  
• Starburst supports multiple catalog formats (Unity, Polaris, HMS) and integrates with DBT for semantic layer definition, with bidirectional metadata flow.  
• Smart indexing and caching accelerate queries on large datasets; query analyzer identifies bottlenecks and optimization opportunities in upcoming release.  
• France Travail plans modular architecture supporting multiple SQL engines including Trino and Starburst, prioritizing flexibility and rapid value delivery to users.  
• Semantic layer governance and data enrichment critical for AIDA success; France Travail establishing data hubs to ensure consistent, exploitable datasets.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/20396E57B4A24B2FA4AC896E605FE7ED)

----
# Starburst Data Platform Demo and Technical Discussion with France Travail

Tuesday, 29 Apr 26

## Product Demonstration and Architecture Overview

• Pascal demonstrated Starburst's interface capabilities compared to standard Trino, highlighting enhanced cluster monitoring and query management features • Showcased real-time analytics capabilities with federation across multiple data sources (Oracle, SQL Server, Glue) without data replication • Demonstrated PyStarburst for Python integration with lazy loading - enables data scientists to work with large datasets without pulling all data locally, with compute happening server-side • Presented Smart Indexing and Caching features for DataLake optimization, showing query performance on 1.9 billion records executed in 16 seconds on a modest 2x32 VCPU cluster • Introduced AIDA (AI Data Assistant) - new conversational interface for non-technical users to query data using natural language instead of SQL

## Technical Integration and Architecture Considerations

• Discussed semantic layer implementation - can be driven by DBT with documentation and business context flowing into Starburst • Confirmed bidirectional integration with data catalogs (Collibra, DataGalaxy) and support for Open Lineage for metadata management • Addressed France Travail's preference for "as-code" approach using DBT models rather than declarative interfaces • Explored data product concept as a way to organize datasets with proper governance, ownership, and usage metrics • Confirmed support for all catalog types (Unity, Polaris, Starburst, HMS) without vendor lock-in • Discussed MCP server capabilities for external tool integration (Power BI, Tableau, SuperSet)

## AI and Advanced Analytics Capabilities

• Presented three AI integration approaches: bring-your-own LLM, enhanced AI functions beyond standard Trino, and vector database capabilities for document embeddings • Demonstrated conversational agent working within user security context - queries respect individual user permissions and data access rights • Showed data product-based approach to AI implementation to avoid hallucination issues when scaling beyond small datasets • Introduced new user interface designed for business users rather than technical teams, representing shift from traditional BI model • Confirmed support for on-premises AI models and flexible LLM integration

## Next Steps and Follow-up

• France Travail to continue with current Trino MVP implementation while evaluating Starburst integration points • Team to assess how Starburst fits into modular architecture allowing multiple SQL engines • Agathe and Guillaume to determine testing approach and timeline for Starburst evaluation • Thierry to send meeting recording and presentation materials • Invitation extended for June 9th user club event in Paris - team to confirm attendance and potentially bring additional team members • Pricing discussion noted: Elite license ~$500/VCPU annually, Elite with Agentic Layer ~$700/VCPU annually