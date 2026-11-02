### 

CNAM Matis - Automatisation

 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f465@2x.png) **Attendees:**  
• Pascal Gasp  
• Stephane Henry — Responsable Applications  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Pascal to prepare demo environment with data products and federation capabilities for July 7 architecture committee  
• Thierry to discuss with Pascal regarding technical questions and demo preparation for architecture committee  
• Pascal to provide documentation or feasibility response on SSO integration and access rule automation  
• Stephane to update Thierry on Matisse project evolution and architecture committee developments  
• Schedule follow-up call with Stephane for Friday after 3:30 PM or Tuesday next week afternoon

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• CNAM managing medical data access with role-based filtering, masking, and SSO integration using Starburst federation capabilities.  
• Matisse project requires automating access rule provisioning and understanding SSO integration with existing CNAM authentication systems.  
• Architecture committee meeting July 7 will evaluate Starburst POC; data perimeter constraints limit cross-dataset testing with current available datasets.  
• SNIRAM and Siameras data sources have geographic misalignment—Normandy vs. Auvergne regions—making meaningful POC data crossing difficult without broader dataset access.  
• DEMEX platform launching September with potential for additional projects including MEPS; scalability requires additional VCPU licensing if workload increases.  
• Starburst federation approach already proven in production; committee needs demonstration to validate capability despite previous successful implementations.  
• Data Office momentum increasing; multiple stakeholders now engaged in exploring Starburst applications across regional health data systems.  
• Access control complexity requires mapping CNAM applicative profiles to Starburst profiles; unclear if direct mapping or directory service needed.  
• JRC project currently accesses only S3-based data; not a multi-source crossing scenario for POC reference.  
• Starburst positioned as core data platform component for CNAM's broader data architecture transformation across multiple regional systems.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/16.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/1DAE00966A134895AEFD708181D193C5)

----
# LDAP Group Provider Configuration Discussion with CNAM

Tuesday, 29 June 2026

## Authentication Strategy & Technical Approach

- **Primary solution identified**: LDAP Group Provider integration with CNAM's Lemon LDAP infrastructure
    
    - Dynamic group synchronization without batch processing requirements
    - Decoupled architecture allowing independent management of AD groups and Starburst platform structure
    - Nested group support confirmed available
- **Alternative approaches evaluated and dismissed**:
    
    - Passport API integration - would create tight coupling between systems
    - Active Directory direct integration - insufficient for CNAM's decentralized structure
    - Keycloak/SCIM providers - not available in CNAM's current IDP setup
- **Two implementation strategies under consideration**:
    
    - Strategy A: Query user's "member of" attribute at authentication to retrieve all associated groups
    - Strategy B: Define specific OU pointer in directory structure to restrict group scope and improve performance
    - Decision on approach pending performance testing due to CNAM's large, decentralized AD structure

## CNAM Infrastructure Context

- **Organizational complexity**: Decentralized structure across ~100 organisms, each managing their own AD segments
    
    - No meta-groups available for simplified management
    - Normalized structure but organized by organism first, then by application
    - Performance and efficiency concerns due to scale
- **Security requirements**: Highly sensitive medical data access (Project Matisse)
    
    - Patient medical records and healthcare data
    - Requires robust access control and audit capabilities
- **Current authentication**: Passport SSO system with Lemon LDAP backend
    
    - No Keycloak or Azure AD/Entra ID implementation
    - API available but batch synchronization preferred to be avoided

## Project Matisse Implementation

- **Scope**: Medical data access platform (also called Hippocrate internally)
    
    - Provides all CNAM organisms access to patient medical data
    - Excludes benefits/claims data - focused exclusively on clinical information
    - Highest sensitivity classification for data security
- **Timeline**: Q3 2026 target
    
    - Currently in pre-project scoping phase
    - Stéphane participating in planning meetings due to Starburst and Airflow requirements
    - Kickoff meeting scheduled July 1st with Cécile and project team
- **Technical components**: Starburst for data access layer, Airflow for orchestration
    
    - Data product architecture under consideration
    - Potential for data extraction workflows
    - AI/ML capabilities discussed for future phases

## Next Steps

- **Pascal to send**: LDAP Group Provider documentation link to Stéphane for detailed review
- **CNAM to provide**: LDAP access credentials and connection details when project timeline confirmed
- **Performance testing required**: Compare both group retrieval strategies (member-of vs OU-based) to determine optimal approach for CNAM's scale
- **July 7th demo**: Stéphane to confirm status with Alexandre regarding scheduled demonstration
- **Workshop needed**: Technical session to configure LDAP connectivity once Matisse project enters active phase