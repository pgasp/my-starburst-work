 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
Ali Neill  
CLARKE Stephen  
Lee Campbell, Senior Business Analyst  
Pascal Gasp  
Sacha Bertrand, Business Development Representative  
Thierry Salmon-Legagneur, ET Du Sud Account Executive (France, Europe)  
[dizem.ozalpsari@uk.bnpparibas.com](mailto:dizem.ozalpsari@uk.bnpparibas.com)

:noted: **Meeting Summary:**  
  
Action Items:  
1. Thierry to send meeting recording link to BNP Paribas team for broader distribution  
2. Dizem to propose follow-up meeting slots after January 6 to discuss data architecture approaches  
3. Collect all technical questions from BNP Paribas team and send before next session  
4. Schedule second meeting to address data architecture trade-offs and legacy system decommissioning strategy  
Meeting Summary:  
5. BNP Paribas has used Starburst as data access standard for three years across multiple entities and use cases.  
6. Client team includes certified enterprise architect and technical leads evaluating platform for comprehensive IFS data architecture review.  
7. Key concern: semantic layer complexity and implementation requirements beyond out-of-box functionality for their environment.  
8. Client has legacy Sybase databases in critical paths requiring connectivity; modernization timeline uncertain but necessary.  
9. Discussed multi-team segregation via roles, profiles, and workload management to prevent resource cannibalization in shared clusters.  
10. Client interested in caching strategies to handle performance issues on slow backend systems without impacting end users.  
11. Proposed modernization approach: semantic layer abstraction enabling gradual migration from legacy systems while maintaining regulatory compliance.  
12. SaaS integration strategy presented: maintain regulatory algorithms in SaaS while migrating non-critical data to object storage.  
13. Client team expressed strong interest; budget availability unclear but leadership indicated willingness to explore if value demonstrated.  
14. Recording will be shared for team distribution; follow-up meeting needed to address architectural trade-offs and decommissioning approach.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/89AFFC3AC954486C89DE7EE9F3BA7C02)


-----
# Starburst Data Platform Demo with BNP Paribas IFS Team

Friday, 05 Dec 25

## Platform Overview & Architecture

• **Starburst positioning**: Enterprise data platform built on open-source Trino, serving as gateway between data consumers and various data sources without requiring data movement • **Current BNP adoption**: Standard platform for 3+ years, primarily supporting Hadoop migration to cloud plus Airflow integration across multiple entities • **Core value proposition**: Decouples compute from storage, enabling independent scaling and cost optimization compared to traditional data warehouses • **Banking sector presence**: Deployed at major institutions including HSBC, Citibank, Bank of America, and Société Générale

## Technical Capabilities & Use Cases

• **Data federation**: Single SQL interface to query across Oracle, PostgreSQL, object storage, and legacy systems (including Sybase) without data replication • **Semantic layer implementation**: Business abstraction layer using views and data products to hide technical complexity from end users • **Performance optimization**: Materialized views for caching frequently accessed queries, demonstrated 12-second response time improvement from background refresh strategy • **Security & access control**: Fine-grained permissions at column/table/schema level with role-based access and data masking capabilities • **Migration strategy**: Gradual modernization approach moving cold data from expensive data warehouses to object storage while maintaining transparent access

## Legacy System Integration Discussion

• **Sybase connectivity**: Confirmed JDBC support available but with performance limitations due to single-threaded nature • **SAS file modernization**: Strategy to place Starburst between SAS files and consumers, enabling gradual migration while preserving regulatory algorithms • **Workload management**: Resource allocation controls to prevent query cannibalization across teams using different user profiles and compute channels • **Multi-tenant architecture**: Role-based segregation with hierarchical access controls, supporting complex organizational structures

## Next Steps

• **Follow-up technical session**: Dizem to send calendar slots for detailed data architecture discussion (post-January 6th) • **Question compilation**: Team to collect and submit technical questions via email before next meeting • **Recording distribution**: Pascal to provide demo recording link for broader team sharing • **Architecture consultation**: Deep dive on data master study approaches and enterprise implementation best practices