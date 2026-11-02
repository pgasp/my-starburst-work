
 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• David Claude  
• Kumar Datla — Solutions Architect  
• Lucie Canuet — Project Manager  
• Mathieu Demousselle — Manager — Service Delivery  
• Pascal Gasp  
• Stéphane De Graeve — Chef De Projet MŒ  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Kumar Datla to create cleaned zip file removing Python environment and log files  
• Kumar Datla to schedule meeting with Tobian to validate BIAC script and setup  
• Stéphane De Graeve to send email to Pascal regarding SMDS schema data copy script updates  
• Stéphane De Graeve and Tobian to conduct testing with David on Datadog and Splunk monitoring  
• Mathieu Demousselle to confirm availability for technical meeting with Starburst team tomorrow at 3 PM  
• Lucie Canuet to prepare project change request extending deployment timeline to May 29th  
• Stéphane De Graeve to validate BIAC script functionality and conduct business case testing

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Monitoring setup with Datadog and Splunk confirmed complete; BIAC script deployment completed in test environment only.  
• BIAC deployment package contains unnecessary Python environment libraries increasing file size to 121MB; requires cleanup before production.  
• Testing phase underway for Datadog, Splunk, and BIAC; validation with business users ongoing for Jupyter and WPS functionality.  
• SMDS schema data copy script from PostgreSQL to Iceberg requires review and updates for incremental data loading process.  
• Project timeline extended to end of May due to earlier Kerberos authentication issues causing two-month delay.  
• Claranet team (Tobian and David) responsible for all deployment and installation activities; Starburst provides technical support.  
• Data validation identified as primary concern; multiple tests required before production deployment to ensure accuracy.  
• Jupyter-to-file linking and Windows environment document import functionality still pending; requires coordination with David and Tobian.  
• Project change request needed to extend engagement beyond standard three-month onboarding period due to technical delays.  
• Follow-up technical meeting scheduled for May 6th at 3 PM to review current deployment status and script validation.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/8D6AB9CE0F854752B1D02BE618B81019)

---
# Starburst Data Deployment Progress Review with Claranet UK

Wednesday, 05 May 26

## Project Status Update

• **Monitoring setup completed** - Both Datadog and Splunk configurations are finalized and ready for testing • **BIAC script delivered** - Kumar shared the authorization script with the team, though file size optimization needed • **Testing phase initiated** - Stephane preparing to validate functionality in test environment before production deployment • **Timeline extension required** - Project targeting completion by end of May due to earlier Kerberos authentication delays

## Technical Issues and Resolutions

• **BIAC script file size concern** - Current zip file is 121MB due to included Python environment libraries that aren't needed for deployment

- Kumar to create cleaned version removing VS Code local environment files
- Final script should only contain necessary Python code for installation • **Environment validation needed** - Stephane requires confirmation of what's installed in test vs production environments • **Data synchronization gap** - SMDS table copying from PostgreSQL to Iceberg needs enhancement for ongoing updates beyond initial one-time load

## Testing and Validation Plan

• **Datadog and Splunk testing** - Waiting for David's availability to review index creation and navigation • **BIAC authorization testing** - Stephane prefers testing with Tobian in test environment first to avoid breaking production • **Business case validation** - Need to verify data accuracy and completeness before production deployment • **Object storage duplication** - Gravelin duplication status needs confirmation from technical team

## Next Steps

• **Kumar** - Deliver optimized BIAC script without Python environment libraries by tomorrow • **Kumar and Tobian** - Schedule technical validation meeting for BIAC script functionality • **Stephane** - Send email to Pascal regarding SMDS data synchronization enhancement requirements  
• **Mathieu** - Coordinate technical review meeting with David and Tobian for tomorrow at 3 PM • **Lucie** - Prepare project change request extending timeline to May 29th for management approval