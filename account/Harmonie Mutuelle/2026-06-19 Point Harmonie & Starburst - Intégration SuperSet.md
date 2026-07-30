 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f465@2x.png) **Attendees:**  
• Antoine Boudot — Ingénieur Système DevOps & Big Data  
• Christophe Xavier — Senior Enterprise Account Executive  
• Franck Gille — Responsable GAP Filière Données — Expérience Clients - Offres — Distribution Et Souscription  
• Mathieu Wingel — Responsable D'Quipe  
• PLANCHENAULT Philippe  
• Pascal Gasp

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to set up latest Starburst instance with test data for performance evaluation  
• Antoine to provide configuration details and prerequisites for Warp Speed deployment on new cluster  
• Franck to schedule presentation on Starburst features and Elite version benefits for next Wednesday  
• Franck and Antoine to coordinate timeline for Starburst version upgrade and workload isolation planning  
• Christophe to clarify licensing options for Elite version and POC terms with Harmonie Mutuelle  
• Team to evaluate Starburst capability for OLAP use case before committing to Apache Pinot  
• Franck to send meeting invitation to Sébastien Laporte and Pierre Santon for feature presentation  
• Pascal to provide CNAM case study example demonstrating Starburst for real-time analytics use case  
• Team to schedule follow-up discussions on SAS migration strategy and Starburst modernization options

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Christophe Xavier joined Starburst as new account manager in January, replacing previous contact Thierry for Harmonie Mutuelle partnership.  
• DataLab V2 is nearly production-ready with Starburst, Kafka, OpenShift, and Superset; migration from legacy DataLab V1 still ongoing with user adoption gradual.  
• Current Starburst version is 435E5, significantly outdated; decision made to upgrade to latest version by September for production and October for other environments.  
• Kerberos authentication compatibility issue prevents immediate version upgrade; support ticket opened but not yet escalated for resolution.  
• Harmonie Mutuelle requires near-real-time OLAP capabilities for 2TB data warehouse with 10 dashboards and 3-4 users; target response time is 1-2 seconds.  
• Apache Pinot was selected for OLAP but team proposes testing Starburst first with tuning and Warp Speed feature before committing to new technology.  
• Starburst Ingest feature enables streaming ingestion from Kafka directly to Iceberg tables, reducing pipeline complexity for real-time data requirements.  
• New Starburst instance will be created on latest version with Standard license initially; Elite license upgrade considered if performance testing justifies additional cost.  
• Feature presentation scheduled for next Wednesday to demonstrate Starburst capabilities, Elite version benefits, and compare against Pinot alternative.  
• Team to evaluate Starburst performance through POC before deciding between Starburst optimization or Apache Pinot implementation for analytics platform.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/94D7B7693E304E679E9F98A079576030)

----
# Starburst Platform Modernization and OLAP Requirements Discussion with Harmonie Mutuelle

Friday, 19 Jun 26

## Current Platform Status and Migration Progress

- **DataLab V2 migration nearly complete** - platform in production with ongoing Power BI user transitions
- Running **Starburst version 435E5** on OpenShift bare metal infrastructure with PostgreSQL backends and Hive Metastore
- Architecture includes Iceberg framework on S3 storage for performance optimization, with replication between Tours and Nancy datacenters
- **Critical decision from COSSI DataLab**: Disconnect from legacy DataLab V1 by September (pre-prod) and October (prod), enabling Starburst version upgrades
- Current blocker for upgrades was Kerberos authentication dependency on legacy Hortonworks stack
- Superset deployment underway with Redis caching and Celery workers for asynchronous processing

## OLAP Performance Requirements and Technology Evaluation

- **Business need**: Near real-time analytics on 2TB data warehouse containing 3 years of health insurance claims (prestations)
- Target response time of 1-2 seconds across 10 dashboards for 3-4 concurrent users
- Development team proposed Apache Pinot for OLAP workload, but stakeholders prefer validating Starburst capabilities first
- **Two use cases identified**:
    - Real-time data ingestion via Kafka streams with quasi-instantaneous dashboard navigation
    - Interactive data exploration for analysts and strategic teams (similar to Business Objects experience)
- Pascal recommended testing current Starburst capabilities before introducing new technology, citing successful CNAM SNDS project performance

## Proposed Technical Approach and Architecture

- **Starburst Ingest feature** can handle streaming ingestion from Kafka topics directly into Iceberg tables, eliminating separate pipeline needs
- Pascal confident 2TB dataset with proper tuning will meet performance requirements using distributed query splitting and indexing
- **Warp Speed capability** (Elite license tier, 30% premium) recommended for dynamic filtering and complex navigation scenarios
- Proposed architecture: Dedicated Starburst cluster for OLAP workload isolation, separate from analytical applications
- Future consideration of **Trino Gateway/Control Plane** for traffic routing across multiple clusters with single endpoint
- Automatic Iceberg table maintenance (compaction, optimization) now handled natively by Starburst

## Next Steps and Timeline

- **Wednesday, June 24 at 2:15 PM**: Technical presentation covering new Starburst features, version upgrade benefits, and Elite tier capabilities
    - Attendees: Franck, Philippe, Bachir, Antoine, Ludovic, Mickaël, Mathieu, Sébastien Laporte, Pierre Santon, Erwan
- Antoine to coordinate with Mathieu on capacity planning for new Starburst instance deployment with latest version
- Pascal to provide tuning recommendations and technical specifications for Warp Speed node requirements
- Parallel POC planned: Test latest Starburst version with Standard license tuning, then evaluate Elite features against Pinot implementation
- Establish regular cadence for discussing platform modernization opportunities, including potential SAS migration support
- Recording will be available for those unable to attend live presentation