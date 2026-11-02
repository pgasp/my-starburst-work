 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Mehdi Gabbas — Responsable Données  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Mehdi Gabbas to coordinate with the statistics director on project strategy and use case definition  
• Mehdi Gabbas to prepare a clear use case and value proposition demonstration for next meeting  
• Thierry Salmon-Legagneur and Pascal to prepare demonstration with XML-to-JSON conversion and use case example  
• Thierry Salmon-Legagneur to send calendar invitation for April 15 meeting at 10:30-11:30 AM

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• CNSA's previous POC launch meeting with statistics director was unexpectedly large with 30 attendees instead of planned 3-4, requiring strategy reassessment.  
• Mehdi Gabbas needs two weeks to align with statistics director on project scope and clear use case before proceeding with Starburst partnership.  
• CNSA currently uses PostgreSQL for data storage with limited SQL-based analytics; new OVH platform will support S3 and additional database types.  
• Current data pipeline receives XML files from MDPH (departmental disability agencies), processes through ODS/DataWarehouse/DataMart; Starburst could streamline this workflow.  
• Starburst's SQL layer and potential predictive modeling capabilities align with CNSA's need to enable more users beyond current limited analytics usage.  
• Technical discussion clarified that Starburst requires JSON or Parquet format; XML files from MDPH need conversion preprocessing before platform ingestion.  
• CNSA prefers parallel data pipeline reading raw files from S3 deposit queue, avoiding reliance on existing complex transformation pipeline.  
• Mehdi Gabbas committed to demonstrating value-added use case with end-to-end pipeline proof-of-concept to secure director buy-in for Starburst implementation.  
• Meeting scheduled for April 15 at 10:30-11:30 AM to present use case demonstration and discuss next steps with CNSA leadership.  
• Starburst team to prepare XML-to-JSON conversion approach and concrete use case example based on CNAM reference for April 15 presentation.

------
 **Meeting recap**  
 
# POC Strategy Discussion with CNSA Data Team


Tuesday, 25 Mar 26

## Current Project Status

• Initial POC launch meeting with statistics director encountered unexpected scope expansion - planned for 3-4 attendees but 30 people showed up • Team needs to reassess strategy and approach after the overwhelming response revealed broader organizational interest • Mehdi requires additional time to debrief with the statistics director and refine the use case presentation • Current data analysis and statistics functions at CNSA are described as "very fragile" with limited user adoption

## Technical Infrastructure Assessment

• CNSA currently uses AirStudio with minimal user engagement for basic queries • All data currently stored in PostgreSQL, but new OVH platform includes S3 capabilities for expanded database options • Raw data arrives as XML files from MDPH (Maisons Départementales de l'Handicap) • Existing data pipeline: XML → ODS → DataWarehouse → DataMart • Starburst solution would require XML to JSON conversion as direct XML processing isn't natively supported

## Strategic Value Proposition

• Starburst could facilitate broader usage by adding SQL layer accessibility for users familiar with SQL but not R • Solution would introduce predictive modeling and AI capabilities alongside existing tools • Potential to create parallel processing chain reading raw files directly from S3 deposit area • Value demonstration needed to show benefits of bypassing current "black box" data pipeline

## Next Steps

• **Mehdi** to spend two weeks developing refined strategy and specific use case with statistics director • **Team** to schedule follow-up meeting for April 15th at 10:30 AM (extended to 1 hour for potential demo) • **Mehdi** to determine if statistics director can join April 15th session • **Starburst team** to prepare POC demonstration with end-to-end pipeline example using CNSA context