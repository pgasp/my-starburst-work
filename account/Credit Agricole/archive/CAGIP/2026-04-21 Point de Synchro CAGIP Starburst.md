 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Gilles Barthe  
• Pascal Gasp  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Thierry to propose alternative date for Crédit Agricole Egypt presentation with Tamerana and Mohamed Elnagar  
• Gilles to follow up with cluster teams (VPC and CASA) regarding Egypt project participation  
• Thierry to send technical documentation on Informatica integration to Crédit Agricole Egypt  
• Gilles to request Professional Services days from Starburst for testing and workshops  
• Gilles to initiate internal discussion with procurement about Starburst license upgrade to Agentic tier  
• Pascal and Mohamed to create sandbox environment with Starburst 4.8.0 containing AIDA  
• Gilles to meet with Arnaud (CASA) on Thursday to discuss virtualization offering and architecture  
• Thierry to coordinate demo presentation with Pascal and Mohamed for CASA meeting week of May 11-13  
• Gilles to prepare presentation for June 9 event on Crédit Agricole Group data platform strategy  
• Gilles to request internal communications approval for June 9 external presentation  
• Gilles to follow up with CMI contacts (Vincent Orban, Aurélien Couder) regarding data platform project  
• Thierry to create spreadsheet tracking all Starburst projects across Crédit Agricole entities  
• Thierry to confirm with Gilles regarding CASA virtualization offering and management responsibility  
• Thierry to provide trial license for AIDA to support CASA sandbox environment testing

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Crédit Agricole Egypt presentation with Infatech completed; 28 participants including DSI, CTO, CSO attended. Follow-up technical meeting scheduled for same day at 4:30 PM.  
• Starburst proposed as alternative to BigQuery for Egypt project; Informatica integration documentation provided. Additional presentation scheduled with separate Egypt contacts pending date confirmation.  
• Gilles managing multiple Crédit Agricole data platform initiatives: Insurance, LCL, CATS, and CASA. Insurance project has end-of-year deadline with significant organizational pressure.  
• Gilles requesting 10-20 days of Starburst Professional Services to support Insurance platform development and workshops. Proposes phased approach starting May-June with full deployment by September.  
• CASA/EDFG project requires data virtualization and federation offering. Starburst positioned as core component; Gilles to clarify offering structure and management responsibility with Arnaud.  
• Cloud-on-premises demo environment needed for Insurance platform. Pascal and Mohamed working on LDAP integration; certificate issue resolved. MVP approach prioritized over complete Argo deployment.  
• Starburst licensing strategy: migrate existing deployments to Agentic tier. Multiple clusters planned across entities (Compliance, CASA, BALCAT). Procurement discussions initiated for volume licensing.  
• CASA/EDFG emphasizes data contracts and producer-consumer model. Starburst virtualization and Stargate address federation needs across public cloud, private cloud, and on-premises infrastructure.  
• Gilles to present Crédit Agricole Group data platform strategy at June 9 external event. Presentation covers platform composition, EDFG project, and strategic direction. Approximately 70% customers, 30% advanced prospects.  
• Multiple Crédit Agricole entities at various engagement stages: KSIB (Singapore interest), Compliance (Trino cluster needs replacement), CMI (early-stage discussions), CMTP (2027 timeline for migration).

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/6139093BE7C54C379286C5F4C3E5F553)


-----
# Data Platform Strategy and Implementation Progress with Crédit Agricole Teams

Monday, 21 Apr 26

## Current Project Status and Opportunities

• **Crédit Agricole Egypt presentation completed** with 28 attendees including DSI, CTO, CSO, and Head of Data

- Strong engagement with technical questions from leadership team
- Follow-up technical meeting scheduled for today at 4:30 PM to discuss sizing and architecture
- Infatech partnership progressing well as primary integrator

• **Separate Egypt opportunity emerging** through Tamerana and Mohamed Elganadar contacts

- Initial presentation scheduled for next Sunday (Pascal unavailable due to racing commitments)
- Proposed alternative date of April 29th pending confirmation
- Direct engagement without Infatech involvement

• **Cluster team engagement challenges** - no response from VPC and CASA clusters despite offers to support

- Gilles to follow up with both cluster teams
- Limited energy investment from central teams on Egypt opportunities
- Centralized Paris focus may be limiting satellite market attention

## Insurance Platform Development Acceleration

• **Two-day bootcamp completed** with insurance team revealing significant scope and urgency

- 50 data domains identified across insurance holding structure
- End-of-year deadline creating executive pressure and resource allocation demands
- Accenture leading implementation with knowledge transfer concerns

• **Technical requirements emerging** for hybrid cloud/on-premise architecture

- IAM and authorization models need alignment between GCP policies and Starburst capabilities
- Data encryption requirements in MinIO integration
- Data governance and lineage integration with existing catalogs
- Data product concepts will be essential despite current BigQuery focus

• **Resource scaling planned** - Gilles requesting 10-20 days of professional services

- Testing partnership model before larger deployment
- Tarek joining team May 11th to increase capacity
- September go-live target requiring July onboarding completion

## Technical Infrastructure and Platform Readiness

• **LDAP integration resolved** - certificate positioning issue identified and fixed with SPI support

- Mohamed and Pascal collaboration successful on authentication challenges
- Platform ready for broader deployment once cloud infrastructure secured

• **GCP deployment planning** with Product Manager Landing Zone meeting scheduled before end of April

- MVP approach recommended for initial cluster deployment
- Parallel tracks: basic platform deployment and proper urbanization/architecture
- Argo workflow integration planned but not blocking initial deployment

• **AIDA demonstration capabilities** requiring 480 version with trial licensing

- Separate sandbox cluster needed for AI features demonstration
- Agentique licensing migration planned to consolidate all deployments
- Infrastructure access remains key blocker for cloud deployment acceleration

## Next Steps and Action Items

• **Gilles to send professional services request** to Gauthier immediately following this meeting • **Pascal and Mohamed to accelerate GCP cluster deployment** targeting May completion for insurance demos • **Thierry to arrange Egypt follow-up** for April 29th pending client confirmation and Gilles availability • **Gilles to discuss virtualization offering** with Arnaud on Thursday, potential demo week of May 11-13 • **Compliance team Starburst deployment** to be prioritized given current Trino infrastructure issues • **June 9th client presentation** - Gilles to request internal approval and prepare Crédit Agricole platform strategy presentation • **AIDA trial licensing coordination** between Thierry and Pascal for demonstration readiness