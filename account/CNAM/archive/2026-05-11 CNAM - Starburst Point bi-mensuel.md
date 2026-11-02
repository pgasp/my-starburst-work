 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• ALLAIRE PAUL (CNAM / Evreux)  
• Alexandre Douillet — Architecte SI  
• COCHET BENOIT (CNAM / Evreux)  
• DANIEL ARNAULD (CNAM / Evreux)  
• Mickael Lechapelier — Manager Opérationnel  
• Pascal Gasp  
• Stephane Henry — Responsable Applications  
• Stéphane Monlibert — Architecte Technique  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)  
• [cedric.closier@assurance-maladie.fr](mailto:cedric.closier@assurance-maladie.fr)  
• and 1 more attendees

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Thierry to send user club registration link and ensure CNAM team registers for June 9 event  
• Pascal to follow up with Antonio for VDD meeting summary and script documentation  
• Pascal to coordinate with VDD team on use case implementation and Iceberg prototype planning  
• Stéphane Henry to request DMEX deployment status update and certificate resolution timeline  
• Stéphane Henry to confirm next week's meeting with DMEX team regarding Kerberos certificate  
• Thierry to contact Olivier Lafrosse regarding Core Data strategy validation and next steps  
• Thierry to send email to Cécile Favre regarding Matisse project status and Starburst integration  
• Alexandre to provide Starburst Catalog and Polaris architecture documents to Starburst team  
• Stéphane Henry to inform team when DMEX deployment completes for Cyclades project meeting  
• Starburst marketing team to follow up on user forum initiative with new marketing leadership

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Starburst presented Core Data strategy to CNAM, proposing two implementation scenarios: building from existing data marts or starting from source systems with iterative approach.  
• CNAM team expressed concerns about timeline and MOA availability; strategy requires validation from Laurence Ouvray, Claire Lecourtier, and Christophe Béchmy before proceeding.  
• Architecture review highlighted Starburst Catalog and Polaris as key components; team debated open-source support model and existing Validance solution for data governance.  
• VDD team working on Spark/Python/SQL integration use case; planning Iceberg prototype in early June to address data partitioning and performance concerns.  
• DMEX deployment progressing but blocked by Kerberos certificate issue; next meeting scheduled for following week to resolve authentication and security configuration.  
• Cyclades project aims to replace MEPS with Starburst; depends on DMEX deployment completion and requires coordination with project leadership.  
• Matisse project identified as new Starburst opportunity; Philippe Blanc wants to access Matisse data in Erasme without moving data, leveraging Starburst virtualization.  
• User club event scheduled for June 9; Starburst team to promote attendance and gather feedback from advanced users and prospects.  
• Service contract signature pending; Pascal managing platform adoption through transparent communication on capabilities and limitations with business teams.  
• SNI RAM data separation project approved, starting September; expected to improve data freshness and enable real-time consumption through Starburst.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/48098E60C962463B8F25931191A17C80)

-----
  
Tuesday, 11 May 2026

## Current Implementation Status

• **DMEX Deployment Progress**: Certificate issues with Kerberos authentication are blocking final deployment

- Stephane Henry following up on certificate regeneration with proper Oracle database access
- Security implementation with role-based access controls remains as final step
- Target resolution: next week pending certificate fixes

• **VDD Team Engagement**: Pascal conducted successful session with Antonio's business team

- Team now understands platform capabilities and Iceberg benefits for large file processing
- Identified use case: file ingestion with Spark positioning and SQL treatment optimization
- Next scoping session scheduled for early June pending service contract signature

• **User Club Registration**: Thierry promoting June 9th Starburst User Club event

- Fourth/fifth edition featuring customer presentations, technical sessions, and roadmap updates
- Registration link shared for CNAM team participation

## Core Data Strategy Development

• **Two Strategic Scenarios Under Review**:

- **Reverse Approach**: Start with existing data marts as data products, then build backwards to sources
- **Traditional Approach**: Build complete source-to-consumer pipeline from ground up

• **Architecture Decisions Pending**: Alexandre awaiting response from Olivier Lafosse on strategic direction

- Presentation to Architecture Committee scheduled for July 7th
- Need to define physical vs virtual storage strategy for Core Data implementation
- Catalog integration strategy between national catalog (GEMO) and decisional catalog

• **Devoteam Partnership**: Sopra team showing strong technical understanding of proposed architecture

- François Xavier presenting coherent catalog strategy with Data Galaxy, Starburst, and Polaris
- Some concerns raised about Polaris open-source management and additional DGT workload

## Platform Expansion Opportunities

• **Cyclades Integration**: Potential to replace MEPS with Starburst for same data sources and security constraints

- Would leverage existing DMEX infrastructure and user populations
- Alexandre to coordinate with Anne (project director) once DMEX deployment completes
- Could create snowball effect for Erasmus and operational system requests

• **SNDS/SNIRAM Separation**: New project validated to begin September 2026

- Will enable proper data isolation and direct access beyond SNDS portal
- Addresses business team concerns about portal-only access limitations

• **Matisse System**: Philippe Blanc (Erasme manager) requesting Matisse data access within Erasme

- Starburst positioned as solution to avoid data movement while maintaining medical data security
- Profile-based access control would enable secure cross-system visibility

## Next Steps

• **Immediate Actions**:

- Stephane Henry to provide DMEX certificate update by next week
- Pascal to coordinate VDD scoping session pending service contract
- Alexandre to follow up with Olivier Lafosse on Core Data strategy approval

• **Strategic Follow-ups**:

- Thierry to reach out to Clémence Martin via Olivier Lafosse for strategy acceleration
- Architecture review of Polaris vs existing catalog solutions
- Cyclades team presentation once DMEX deployment completes

• **Timeline Targets**:

- DMEX completion: pending certificate resolution
- Core Data strategy decision: before July 7th Architecture Committee
- SNDS/SNIRAM separation project: September 2026 start