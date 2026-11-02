 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)  
• [yann.glineur.cherrypick@adp.fr](mailto:yann.glineur.cherrypick@adp.fr)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to complete sizing exercise and provide recommendations before 10:30 AM meeting  
• Thierry to send supplementary slides on Synapse to Starburst migration before 10:30 AM  
• Yann to provide updated information post-meeting if sizing materials cannot be delivered beforehand

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Groupe ADP currently spends approximately €250,000 annually on Synapse with three projects deployed, largest being SPA project representing 80% of volume.  
• SPA project processes approximately 1 terabyte of data globally across source retrieval, processing, fact table recalculation, and Power BI exports.  
• Current architecture involves 5-6 hours cumulative processing time with roughly 10 parallel workloads; approximately 2,000 Power BI users registered with 100 concurrent peak usage.  
• Migration from Business Objects to Power BI datasets created architectural issues; direct query restrictions on Synapse cause platform crashes due to oversized datasets.  
• Only 20% of Power BI users require direct query access for historical data; estimated 20-30 simultaneous direct query users in initial phase.  
• Three environments exist: production, staging, and development; production deployed several months ago with 90% usage on Power BI, 10-20% remaining on Business Objects.  
• Additional projects are candidates for Starburst or on-premises platform migration; baggage project could add approximately 20% additional volume but overlaps with SPA data.  
• Yann has meeting scheduled for 10:30 AM today to present findings; requires sizing exercise and migration reference materials from Starburst team.  
• Current Synapse workload represents moderate data volume compared to other enterprise implementations; growth potential exists as additional projects migrate to platform.  
• Team to conduct detailed sizing analysis and provide migration strategy recommendations based on ADP's current architecture challenges and future scaling requirements.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/CA560672DFA24181B6AF2EC1319E25FE)

----
# Starburst Data Migration Discussion with Groupe ADP

Monday, 04 May 26

## Current Azure Synapse Environment Assessment

• **Current spend**: €250k annually on Azure Synapse (slightly lower than initial €300-400k estimate) • **Data processing volume**: Approximately 1TB daily across all projects and operations • **Active projects**: 2-3 projects currently running on Synapse platform • **Processing workload**: 5-6 hours cumulative processing time with roughly 10 parallel treatments • **Environment setup**: Three environments - production, staging (recette), and development

## SPA Project Analysis and Migration Challenges

• **Primary workload**: SPA project represents 80% of total decisional project volume at ADP • **Data scope**: Crosses baggage, flights, and passenger data - core airport operations • **Current architecture issues**:

- Replaced Business Objects universes with Power BI datasets inappropriately
- Migration approach copied BO structure to Power BI without proper adaptation
- DirectQuery disabled due to Synapse limitations, creating oversized datasets • **Platform stability problems**: Experiencing system crashes due to enormous dataset sizes • **User base**: 2,000 registered Power BI users with peak concurrent usage of ~100 users

## Power BI Integration and Query Requirements

• **DirectQuery transition**: Planning to move 20% of current dataset users to DirectQuery mode • **Concurrent query load**: Estimated 20-30 simultaneous DirectQuery users maximum initially • **Current usage split**: 90% on Power BI, 10-20% still using Business Objects for problematic reports • **Growth potential**: Additional projects identified as candidates for future platform migration • **Historical data access**: DirectQuery needed primarily for users requiring extensive historical data

## Next Steps and Immediate Actions

• **Sizing exercise**: Pascal to complete technical sizing analysis based on provided requirements • **Client presentation**: Meeting scheduled for 10:30 AM today (timing confusion resolved) • **Migration documentation**: Request for additional slides on Synapse-to-Starburst migration examples • **Follow-up**: Thierry to provide sizing estimates and supporting materials before client meeting • **Future expansion**: Platform designed to accommodate additional ADP projects beyond current SPA focus