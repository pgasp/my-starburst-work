
 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• David Claude  
• Lucie Canuet — Project Manager  
• Mathieu Demousselle — Manager — Service Delivery  
• Pascal Gasp  
• Stéphane De Graeve — Chef De Projet MŒ  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to stop the ongoing table copy process to prevent unnecessary duplication  
• Pascal to run SQL query on tracking table to identify non-partitioned tables that were copied  
• Tobienne to document the copy process, scripts used, and how to relaunch for future reference  
• Pascal to share the query used for partition verification with Stéphane  
• David to explore running Python scripts from JupyterHub instead of within Jupyter notebooks  
• Robin to work on Kerberos configuration validation in the test environment  
• Stéphane to test the Kerberos environment once setup is complete and validate connection strings  
• Stéphane to place order for permanent object storage before May deadline  
• Coumar to provide minimal documentation on LDAP2PG script implementation and integration points  
• Lucie to coordinate with marketing team on deployment celebration event timing in mid-April

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Data copy process for non-partitioned tables is underway; some tables were incorrectly copied due to catalog scope issues  
• Partition verification queries confirmed monthly partitioning on date columns; additional tables need validation  
• Team identified need to stop current copy job and clean up incorrectly copied tables before proceeding  
• Python script maintainability concern raised; exploring option to call Python from JupyterHub instead of embedding in notebooks  
• Kerberos authentication testing environment installed; validation in progress with connection string testing planned  
• OVH object storage high-performance setup still in discussion; NIC configuration flagged as potential issue  
• End-of-month deployment target remains tight; multiple configuration tasks pending including LDAP2PG, object storage, and user rights  
• System not ready for user testing yet; estimated 10-21 days needed for users to begin testing and converting use cases  
• Deployment celebration event proposed for mid-April with Q&A session for business stakeholders to address test findings  
• LDAP2PG script documentation required covering prerequisites, integration points, and configurable parameters for Claranet handoff

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/5C4195ECFD1346EA93FEAB7C6043DFDD)


-------
# Starburst Data Deployment Progress Review with Claranet UK and INCa

Wednesday, 10 Mar 26

## Deployment Status Update

• **Data copying progress**: Non-partitioned tables currently being copied with Pascal and Mathieu coordinating the process • **Partition verification needed**: 107 tables require pivoting verification with Pascal due to optimization recommendations • **Query optimization implemented**: Pascal demonstrated improved querying using year/month partitioning instead of full date queries for better performance • **Partition copying issue identified**: Some partitions were inadvertently copied due to script running against wrong catalogs without proper ERP RF identification

## Technical Issues and Resolutions

• **Script execution problem**: Current copying scripts need to be stopped to avoid unnecessary duplication of already-copied partitions • **Tracking table cleanup required**: SQL queries needed in tracking table to identify and drop incorrectly copied non-partitioned tables • **Documentation request**: Stéphane requested comprehensive documentation of all copy scripts and procedures for future relaunches when new object storage is installed • **Script maintainability concerns**: Pascal emphasized need to convert Jupyter notebook scripts to proper Python scripts for better maintenance and execution

## Infrastructure and Access Management

• **OVH object storage delays**: Still experiencing issues with high-performance object storage setup due to standard vs enterprise NIC configuration problems • **Kerberos testing environment**: David and Robin installed test environment this week, with Robin working on validation recipes for Kerberos configuration • **LDAP2PG integration pending**: Awaiting Goumar's script documentation for Active Directory synchronization with PostgreSQL • **User access not ready**: No user testing possible yet due to incomplete service accounts, object storage, and data copying

## Next Steps

• **Pascal to provide query examples** to Stéphane for benchmark adaptation and testing • **Mathieu to continue OVH discussions** for object storage resolution and place definitive orders before May deadline • **Documentation deliverables**: Goumar to document LDAP2PG scripts with prerequisites, parameters, and integration guidelines • **Deployment celebration planning**: Starburst team proposed deployment cake celebration for mid-April, pending completion of user testing phase • **Timeline adjustment**: End-of-March completion target appears challenging due to remaining infrastructure and configuration work