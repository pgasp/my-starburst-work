 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)  
• [yann.glineur.cherrypick@adp.fr](mailto:yann.glineur.cherrypick@adp.fr)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to send questionnaire on workload details and data volume metrics to Yann  
• Pascal to prepare ROI analysis and case study of Synapse-to-Starburst migration client  
• Pascal to draft Starburst value proposition and use cases specific to ADP context  
• Yann to collect ADP environment details: data volume, SLAs, parallel queries, environment count  
• Yann to prepare presentation for CTO on May 4 with Starburst architecture and cost analysis  
• Yann to verify ADP environment count and Synapse deployment across all environments  
• Pascal to send article on Data Vault modeling methodology to Yann

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Starburst team met with Yann from Groupe ADP to discuss Power BI migration challenges and Synapse cost optimization opportunities.  
• ADP migrating from Business Objects to Power BI with poor planning; users dissatisfied; production cutover scheduled May 5.  
• Current Synapse usage costs ADP 300-400K euros annually; Starburst could eliminate this through direct query and federation capabilities.  
• ADP planning partial cloud-to-on-premises repatriation; Starburst hybrid architecture enables transparent federation across cloud and on-premises storage.  
• Key Starburst benefits identified: avoid data copying, reduce Synapse costs, enable direct query, centralize security, support gradual migration.  
• Yann has 25 years data/AI experience, previously worked with Trino at CDGFIP, recently started at ADP managing Power BI transition.  
• ADP has approximately 5000-6000 monthly data refreshes split between BO and Power BI; estimated 70% adhoc, 30% batch workloads.  
• Starburst enables semantic layer approach with materialized views and aggregates, improving performance without copying data across systems.  
• Hybrid architecture requires two clusters (on-premises and cloud) for security and transparent data federation during migration.  
• Yann to present findings to ADP CTO May 4; Starburst team providing ROI analysis, questionnaire, and use case documentation.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/C3634B730C5C49E2AD50E30661D2C79F)

-----
# Starburst Data Migration Discussion with Groupe ADP

Friday, 24 Apr 26

## Current State Assessment

• **Migration Status**: ADP is 60-70% migrated from BO to Power BI, with production cutover scheduled for May 5th • **User Resistance**: Significant pushback from end users due to poor migration execution - direct transposition without proper analysis • **Cost Issues**: Current Synapse workloads costing €300-400k annually just for data warehouse operations and Power BI extraction • **Performance Problems**: Power BI datasets are enormous due to full data loading instead of direct query, causing consumption issues • **Technical Debt**: Migration included 50-60% of unused reports without proper usage analysis or data model optimization

## Strategic Cloud-to-OnPrem Initiative

• **Cost-Driven Decision**: ADP moving from OPEX to CAPEX model, planning partial return to on-premises infrastructure • **Hybrid Architecture Need**: Requirement for seamless federation between cloud and on-prem environments during transition • **Storage Strategy**: Purchasing on-prem S3-compatible storage to replace expensive cloud workloads • **Synapse Elimination**: Priority to remove Synapse from equation while maintaining Power BI functionality through direct query

## Starburst Value Proposition

• **Cost Reduction**: Potential to eliminate €400k annual Synapse costs while providing better performance • **Hybrid Capability**: Native federation between cloud and on-prem data sources without data copying • **Security Rationalization**: Single security layer across all data consumers (Power BI, Databricks, future tools) • **Migration Safety**: Progressive, transparent migration capability without business disruption • **Data Reusability**: Semantic layer approach enabling multiple consumption patterns beyond just Power BI

## Next Steps

• **Technical Sizing**: Pascal to send questionnaire for workload analysis (concurrent users, data volumes, SLA requirements) • **ROI Documentation**: Starburst team to provide client case study showing Synapse-to-Starburst migration benefits • **Architecture Proposal**: Development of hybrid federation architecture supporting ADP's cloud-to-onprem strategy • **Pricing Estimate**: Target delivery by Monday evening for Yann's May 5th presentation to CTO • **Environment Assessment**: Confirm 3-4 environment setup (Dev/Rec/Prod) for proper sizing