
 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Pascal Gasp  
• Paul Huynh  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Paul Huynh to provide decision on which two solutions Sopra Steria will test by end of week  
• Paul Huynh to coordinate with Sopra Steria on use cases and test requirements for POC  
• Thierry Salmon-Legagneur to organize presentation meeting with Sopra Steria on Starburst capabilities  
• Paul Huynh to request involvement of business stakeholders in POC preparation discussions  
• Paul Huynh to provide infrastructure provisioning and resource allocation for POC by April  
• Thierry Salmon-Legagneur to prepare internal POC documentation with client context and requirements  
• Paul Huynh to confirm temporary license availability for two-month POC testing period

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Sopra Steria received three vendor responses to their data platform benchmark. Only Starburst, Trino, and Denodo advanced to testing phase.  
• Sopra Steria will test Trino internally while requesting Starburst and one other vendor for comparative evaluation by end of week.  
• POC scheduled to begin early May with three-week installation phase, followed by use case testing with seven to eight candidate applications.  
• Sopra Steria values Denodo's semantic layer and virtualization capabilities but concerned about Starburst's limited connectors for their event-driven architecture.  
• Client considering Denodo as intermediate solution before potentially consolidating to Trino, though this approach raises architectural concerns.  
• POC timeline: infrastructure provisioning in April, installation May 4-22, testing May-July with temporary license covering two-month evaluation period.  
• Starburst team to present solution capabilities and conduct joint requirements workshop with Sopra Steria before formal POC commencement.  
• Business stakeholders not yet involved in POC planning; Paul Huynh requesting their participation to define relevant use cases and success criteria.  
• Client decision-makers are architects within data cell, not business users, complicating requirements gathering and use case definition.  
• Sopra Steria will decide on final two vendors for testing by end of week; Starburst has approximately 67% probability of selection.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/F1B184533CEB45879959648673EB2140)

---------
# POC Decision and Planning Discussion with Sopra Steria

Wednesday, 14 Apr 26

## Current Selection Status

• Three vendors responded to the RFP: Starburst, Dremio, and Denodo • No clear winner emerged from the technical comparison - all solutions rated similarly • Sopra Steria team appreciated Starburst's detailed responses, particularly regarding Trino integration capabilities • MSA (the end client) will decide by end of week which two of the three vendors to test in POCs • Trino testing will run separately and internally by MSA teams without Sopra Steria involvement

## Client Architecture Strategy

• MSA currently has Trino partially implemented internally but wants to compare with commercial solutions • They're considering Denodo as an intermediate virtualization layer before eventually moving to a pure Trino implementation • Current challenge: struggling Informatica project that may be abandoned in favor of data virtualization approach • MSA has event-driven architecture requirements with Kafka integration needs • Concern about Dremio's limited connector ecosystem, particularly missing Kafka and other specialized connectors

## POC Planning Framework

• Timeline: POC would start first week of May after school holidays • Infrastructure provisioning: 3 weeks allocated for setup and configuration • Testing phase: 1-2 months of actual use case validation • Seven to eight candidate applications identified with existing queries to test • Performance benchmarking planned, including materialized view caching tests • Temporary license needed covering late May through June/early July timeframe

## Next Steps

• **Paul Huynh** to provide vendor selection decision by end of this week • **Thierry Salmon-Legagneur** to arrange client presentation meeting (1.5-2 hours) to demonstrate Starburst capabilities • **Pascal Gasp** to participate in POC technical guidance if Starburst is selected • **Sopra Steria team** to ensure business users are included in POC planning discussions • **All parties** to define detailed use cases and success criteria before POC launch