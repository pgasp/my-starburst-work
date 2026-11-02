 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• David Claude  
• Kumar Datla — Solutions Architect  
• Lucie Canuet — Project Manager  
• Mathieu Demousselle — Manager — Service Delivery  
• Pascal Gasp  
• Stéphane De Graeve — Chef De Projet MŒ  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Kumar to complete automation script for role creation and group assignment by next week  
• Kumar to develop remove role functionality for script to handle deleted roles from matrix  
• Stéphane to share Excel metrics matrix with Kumar for API development and automation  
• Kumar to send first version of automation script to Tobian for testing in test environment  
• Stéphane to conduct comprehensive testing across all platforms and document test cases  
• Stéphane to create end-user documentation for Starburst implementation  
• Stéphane to configure production environment parameters similar to test environment setup  
• Kumar to follow up on Kerberos pass-through case with support team and David

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Kerberos authentication is now available in both test and production environments with Active Directory integration configured.  
• Role creation automation script is ready; group assignment and privilege assignment automation still pending development.  
• Access management uses technical roles assigned to Active Directory groups with schema-level permissions for read-only and read-write access.  
• Switch role functionality in Starburst operates on Starburst roles only, not AD groups; users must create wrapper roles to manage AD group access.  
• Excel matrix tracks schema-to-technical-role mappings and user-to-group assignments for both test and production environments.  
• Automation script will read from Excel matrix to create roles, assign groups, and manage schema permissions automatically.  
• ODBC client connectivity through Kerberos is working; pass-through authentication still being investigated with vendor support.  
• Project is in Phase 6; Stéphane can begin comprehensive testing with documented test cases and use cases.  
• Kumar will deliver first automation script version by next week for testing in test environment with Tobian.  
• Production environment configuration will mirror test environment setup once automation script is validated and tested.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/33A9CB39735C4E07B3319F00A3295390)

-------

# Starburst Data Access Management and Automation Development with Claranet


Thursday, 09 Apr 26

## Current Implementation Status

• **Kerberos authentication successfully deployed** across both test and production environments • **Active Directory integration operational** with user and group parameter configuration in place • **Catalog access configured** - production has 2 catalogs, test environment has 1 catalog (data lake) • **Permission matrix system established** using Excel-based tracking for schema access management • **Technical roles created manually** for testing purposes with read/write and read-only access levels • **ODBC connectivity confirmed working** through Kerberos authentication to both data lake and PostgreSQL

## Access Management Architecture Discussion

• **Role hierarchy clarification needed** - distinction between AD groups, technical roles, and admin roles causing confusion • **Switch role functionality limited** to Starburst roles only, not AD groups directly • **Permission assignment workflow** requires creating technical roles first, then mapping to AD groups, then assigning schema privileges • **User creation not required** in Starburst - authentication handled through LDAP/AD integration • **Individual user access supported** alongside group-based permissions using username specification in matrix • **Schema-level permissions** managed through group assignments rather than individual user assignments (confirmed as best practice)

## Automation Script Development Progress

• **Role creation functionality completed** - script can create new roles automatically while preserving existing ones • **Excel matrix integration in progress** - Kumar working to parse permission matrix for automated role assignment • **Pending development items** include AD group assignment to roles and schema privilege automation • **Role removal functionality needed** to handle matrix-driven deletions and maintain synchronization • **User vs group identification** will use 'X' marker for groups, username for individual assignments • **No service interruption design** - script only creates new roles without affecting existing connections

## Next Steps and Timeline

• **Kumar to complete automation script by next week** with first version ready for testing • **Stephane to share updated Excel matrix** with separate tabs for roles/users and roles/groups • **Testing coordination with Tobian** (David will be on holiday during testing phase) • **Production environment setup** to mirror test environment configuration • **Phase 6 testing to begin** with comprehensive platform validation using documented test cases • **End user documentation creation** by Stephane for platform rollout • **Kerberos pass-through issue** remains open with ongoing support case follow-up