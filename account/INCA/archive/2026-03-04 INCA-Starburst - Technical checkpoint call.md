 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• David Claude  
• Kumar Datla — Solutions Architect  
• Lucie Canuet — Project Manager  
• Mathieu Demousselle — Manager — Service Delivery  
• Pascal Gasp  
• Stéphane De Graeve — Chef De Projet MŒ  
• Tobien Traoré — System Administrator & AWS Architect

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• David to configure catalog renaming through configuration values  
• David to implement group provider configuration for LDAP integration  
• Tobien to provide feedback on table linking work in progress  
• Kumar to develop script for role and privilege assignment via REST API  
• Pascal to provide data migration script for testing  
• Tobien to test data migration script with business team  
• Mathieu to manage replication between Iceberg and object storage with technical support ticket  
• Claranet team to handle high-performance object storage setup and configuration  
• Verify data integrity between ADP and Iceberg during migration process  
• Conduct benchmark testing on migrated data using existing use cases

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Claranet requires catalog renaming and creation with object storage for high-performance data management.  
• Technical access groups needed to manage schema-level permissions across multiple catalogs with role-based controls.  
• LDAP group provider configuration is prerequisite for linking external groups to Starburst roles and privileges.  
• Manual UI-based role assignment is impractical; REST API scripting required before production deployment.  
• Data replication planned between France and Germany data centers using Iceberg versioning management.  
• Version management and conflict resolution between Iceberg and object storage replication needs clarification.  
• Test environment established with Postgres; benchmark testing and data migration scripts in development.  
• Data access validation required to ensure users can only access permitted schemas and catalogs.  
• Performance testing planned using existing ADP use cases after successful data migration.  
• Claranet managing infrastructure setup while Starburst provides configuration and scripting guidance.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/CFA5BFB6DD9940D580CECEC8A6C81B12)

------
# Starburst Authentication & Catalog Management with Claranet UK

Thursday, 04 Mar 26

## Current Authentication & Catalog Setup

• **Catalog renaming requirements** - Multiple catalogs need restructuring including SMS/EDI catalog (currently named "berg") to be renamed as "A", and creation of new high-performance object storage catalog for Data Lake project • **Group authentication implementation** - Need to establish LDAP group provider configuration to enable mapping between LDAP groups and Starburst roles for access management • **Technical access groups structure** - 160 technical groups defined to manage schema-level permissions across different catalogs, with groups like "prod administration" and "business administration" • **Manual vs automated approach** - Current UI-based group assignment process too cumbersome for scale; REST API scripting approach preferred for production environment

## Data Replication & Performance Optimization

• **Cross-datacenter replication planning** - Working on data replication between current environment and RBX (North France/Germany datacenter) requiring version management capabilities • **Object storage performance upgrade** - Moving from standard to high-performance object storage solution led by Claranet team • **Iceberg versioning concerns** - Need to resolve potential conflicts between version management for data replication and Iceberg's native versioning system • **Technical support engagement** - Mathieu has opened support ticket for performance optimization, separate Monday meeting scheduled for platform discussion

## Test Environment & Migration Progress

• **Postgres catalog testing** - Test environment successfully installed and Postgres catalog management operational • **Benchmark preparation** - Pascal has created migration scripts for copying data from ADP to new environment, pending testing with Tobien • **Business use case validation** - Existing use cases from ADP/cloud environment will be adapted for benchmarking new Starburst setup • **Access control testing** - Need to validate user permissions, data access restrictions, and tool connectivity (including DBeaver) before business team testing

## Next Steps

• **Kumar** to develop REST API script for automated group/role assignment and work with David on LDAP group provider configuration • **David/Tobien** to implement catalog renaming through configuration files and coordinate with Kumar on technical setup • **Tobien** to test Pascal's migration scripts and complete data copying process for benchmark testing • **Mathieu** to follow up on support ticket for RBX replication and version management conflict resolution • **Business team** to conduct user acceptance testing once technical access controls are validated