 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Gilles Barthe  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Gilles to present Starburst implementation experience at June 9 user conference  
• Gilles to confirm presentation details with Julien and obtain external communication approval  
• Thierry to present AIDA (AI Data Assistant) feature to Gilles and his assistant  
• Thierry to contact Arnaud regarding EDFG workshops and demo delivery  
• Gilles to meet with BPI (Private Banking) contact on April 7 to explore partnership  
• Gilles to provide feedback on Crédit Agricole Egypt RFP and BPI meeting outcomes  
• Thierry to report back on Crédit Agricole Egypt engagement and provide updates  
• Thierry to contact Arnaud for EDFG workshop updates and demo results

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Crédit Agricole has finalized Starburst offering since December; multiple entities showing interest with projects maturing throughout 2026.  
• EDFG initiative launching weekly workshops with Arnaud de Valois; first session Thursday to demonstrate Starburst capabilities and clarify RFP requirements.  
• Starburst developing Data Product methodology whitepaper based on US and Asian banking implementations to address DFG's strategic gap.  
• DFG lacks business-level use case clarity; Starburst positioned as pragmatic partner to bridge gap between technical infrastructure and actual business needs.  
• Crédit Agricole infrastructure spans three cloud environments (AWS, GCP, on-premise); Starburst federation strategy enables unified data access across all zones.  
• Data reversibility and minimizing data duplication across cloud providers identified as critical challenges requiring architectural solutions.  
• Gilles managing 30 FLH clusters (24 production, 4 internal); new clusters delivered with Starburst; legacy Trino clusters migrating progressively based on business priority.  
• Cluster provisioning requires 5-day minimum adoption support per environment; infrastructure automation gaps (DNS, networking, certificates) create manual verification overhead.  
• Crédit Agricole Assurance organization challenges delaying project clarity; projects expected to mature May-June with major build phase June-December.  
• Crédit Agricole Egypt RFP under evaluation; BPI (Private Banking) meeting scheduled April 7 to explore partnership despite internal directive to deprioritize.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/1A856D9992DD4E7C8481A5AA233FF0AD)

------
# Data Federation Platform Implementation with Crédit Agricole Group Infrastructure Platform

Monday, 31 Mar 26

## Current Platform Status and Deployment Progress

• **FLH Platform Availability**: Platform is now fully operational and ready for deployment across entities

- 30 Kubernetes clusters currently deployed (24 FLH clusters, 6 MinIO clusters)
- 20 production clusters serving business units, 4 internal clusters for CA-GIP operations
- Standard deployment includes Dev, Pre-prod, and Prod environments per entity

• **Migration Timeline**: Moving from Trino to Starburst across existing clusters

- New deployments will include Starburst from launch
- Existing clusters will migrate based on business requirements and priorities
- Mohamed Biyan dedicated full-time to Starburst implementations

• **Team Expansion**: Tarek joining team in early May to strengthen development capacity

- Critical for handling increased Starburst deployment velocity
- Will support both new implementations and platform migrations

## EDFG Initiative Momentum and Strategic Alignment

• **Workshop Series Launch**: Arnaud de Valois initiating weekly/bi-weekly workshops starting this Thursday

- Gilles to demonstrate Starburst capabilities built with Mohamed and Pascal
- Focus on advancing EDFG/DataMarketPS implementation strategy
- Will provide clarity on the mysterious RFP process and requirements

• **Data Product Methodology Development**: Starburst creating comprehensive methodology document

- Based on implementations with major banking groups (US, Asia, UK)
- Will be anonymized to remove client-specific references (Bank of America, HSBC, etc.)
- Covers core data products, derived products, and enterprise sharing strategies
- Addresses the gap between DFG's strategic vision and practical implementation needs

• **Multi-Cloud Federation Strategy**: Three-point presence approach across GCP, AWS, and On-Premises

- Stargate deployment on each cluster to enable true data federation
- Addresses data sovereignty and reversibility requirements
- Minimizes data movement and duplication across cloud providers

## Entity Engagement and Business Development

• **Insurance Division Progress**: Morning alignment session revealed organizational challenges

- Multiple stakeholders creating coordination complexity
- Projects typically clarify requirements between March-June for June-December delivery
- Reversibility requirements driving Stargate evaluation requests

• **CATS New Initiative**: Data/AI Studio POV project restarting

- Integration of DataIQ with FLH platform
- Delivery scheduled for end of May/June timeframe
- Builds on previous year's successful pilot that was temporarily paused

• **Compliance Team Engagement**: Thierry meeting with CA-GIP Compliance on April 10th

- Current Trino cluster will migrate to Starburst to meet compliance requirements
- Key stakeholders: Benoît Lecadre, Joël Descônes, and extended compliance team

## Next Steps and Strategic Actions

• **June 9th User Conference**: Starburst User Club at Maison des Centraliens, Paris

- Gilles to coordinate with Julien on potential presentation of group-wide FLH implementation
- Opportunity to share Crédit Agricole's data federation success story

• **AIDA Product Briefing**: Starburst AI Data Assistant demonstration scheduled for next week

- Potential naming conflict with internal CA project also called "AIDA"
- Will clarify commercial model (Elite version inclusion vs. separate offering)

• **Egypt Opportunity Follow-up**: Gilles meeting with BPI team on April 7th despite internal guidance to deprioritize

- Exploring potential entry point through Private Banking International cluster
- Thierry coordinating with Mohamed El Ganagar and CTO for RFP response support

• **Q4 Licensing Strategy**: Mature entity requirements throughout 2026 for comprehensive group contract

- Current 300 licenses may be consumed by various entities during maturation phase
- Anticipate significant licensing discussion in Q4 based on proven use cases and expanded adoption