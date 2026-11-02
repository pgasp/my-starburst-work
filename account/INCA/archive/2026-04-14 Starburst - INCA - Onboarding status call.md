 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• David Claude  
• Kumar Datla — Solutions Architect  
• Lucie Canuet — Project Manager  
• Mathieu Demousselle — Manager — Service Delivery  
• Pascal Gasp  
• Stéphane De Graeve — Chef De Projet MŒ  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Stéphane to request Tobian install Python script in test environment  
• Stéphane to investigate Jupyter connection issue with Tobian this week  
• Stéphane to test multiple catalogues and SNDS table access configurations  
• Kumar to add logging functionality to Python script for audit trail  
• Stéphane to send email to Tobian confirming availability for script installation meeting  
• Lucie to contact David on April 27 regarding monitoring configuration setup  
• Stéphane to validate updated access matrix with end users before implementation  
• Kumar to validate updated metrics in test environment with Tobian tomorrow

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Python script for role and privilege management completed; Tobian to install in test environment for validation.  
• Bench testing progressing: object storage working with WPS and Starburst across multiple catalogues; Jupyter connection issue remains unresolved.  
• Access control matrix refined; users can create tables in designated schemas with appropriate role assignments; read-only access properly restricted.  
• End users will test WPS connection this week; Jupyter troubleshooting ongoing with Tobian regarding Kerberos token or server configuration.  
• Monitoring strategy clarified: external tools (Datadog) for service monitoring; internal Starburst query overview for user activity tracking.  
• David unavailable for two weeks; monitoring configuration deferred until his return April 27 due to Splunk installation complexity.  
• Production deployment targeted mid to late May after users gain several weeks experience with Starburst in test environment.  
• Script requires Python environment setup and manual execution via main.py; logging functionality to be added for audit trail.  
• Role-to-role assignment matrix structure clarified; technical groups and user roles properly linked in access control configuration.  
• Kerberos implementation previously delayed project; current focus on completing core functionality before production deployment.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/5F7FE4E3C25A4900B38A29D0972A780A)

----
# Starburst Data Platform Testing and Access Management with Institut National du Cancer

Monday, 14 Apr 26

## Testing Progress and Current Status

• **Kerberos authentication successfully resolved** - WPS connection to Starburst now working properly across multiple catalogs including Iceberg and Bosque ODB • **Schema and table creation functioning** - Stephane can create schemas with Starburst and copy tables with WPS in test environment • **Jupyter connectivity issues persist** - Connection problems in production environment, likely parameter-related rather than Starburst-specific • **User pilot testing initiated** - End users will test WPS connections this week following successful setup • **Python script for access management completed** - Kumar delivered RBAC automation script to Stephane and Tobien for installation

## Access Control and Security Configuration

• **Role-based access control testing underway** - Multiple user roles created including DLK Prod Metier Admin and project-specific access levels • **Active Directory integration working** - Technical groups successfully mapped to Starburst roles with appropriate schema access • **Permission validation completed** - Read-only access confirmed for restricted schemas, write access properly limited to authorized user workspaces • **Matrix refinement needed** - Access control spreadsheet requires updates to properly reflect role assignments and user permissions • **Script installation pending** - Tobien needs to install Python environment and test automated role management system

## Monitoring and Infrastructure Planning

• **External monitoring tools integration required** - Datadog and other existing monitoring systems need connection to Starburst services • **User activity monitoring discussion needed** - Internal Starburst query overview available, but export of user activity logs to external systems requires planning session • **David's involvement critical** - Monitoring configuration workshop postponed until David returns from 2-week leave (back April 27th) • **Claranet responsible for implementation** - External monitoring setup will be handled by Claranet team, not directly by INCa

## Next Steps

• **Tobien to install Python script** - Stephane will email Tobien to schedule installation meeting with Kumar • **Jupyter production issues resolution** - Stephane and Tobien to troubleshoot parameter configuration this week • **Access matrix validation** - Stephane to update and validate permission spreadsheet with end users • **Monitoring workshop scheduling** - Lucie to reach out to David after April 27th to plan monitoring configuration session • **Deployment celebration planning** - Target mid-to-late May for project completion event, pending successful user adoption over several weeks