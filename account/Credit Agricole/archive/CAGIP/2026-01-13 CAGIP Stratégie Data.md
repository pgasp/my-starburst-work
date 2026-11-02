 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
DOUSSOT Jerome (CA-GIP)  
DUPONT Sonia (PRESTATAIRE CA-GIP)  
Gilles Barthe  
PETIT Eric (CA-GIP)  
Pascal Gasp  
Thierry Salmon-Legagneur, ET Du Sud Account Executive (France, Europe)  
XAMBO Benjamin (CA-GIP)

:noted: **Meeting Summary:**  
  
Action Items:  
1. Pascal to prepare product demonstration and catalog documentation for Crédit Agricole team  
2. Starburst team to clarify delivery timeline and implementation approach for data platform  
3. Schedule follow-up meeting to present use case examples and technical architecture details  
4. Provide documentation on data catalog capabilities, security features, and integration options  
5. Confirm next steps and decision timeline with Crédit Agricole stakeholders  
Meeting Summary:  
6. Crédit Agricole Group Infrastructure Platform exploring data catalog and platform solutions for enterprise data governance.  
7. Team discussed data platform architecture, catalog capabilities, and integration with existing infrastructure and cloud environments.  
8. Key concerns include security, data governance, flexibility across multiple data technologies, and implementation complexity.  
9. Crédit Agricole evaluating data product marketplace, metadata management, and self-service analytics capabilities.  
10. Discussion covered technical requirements for on-premises and cloud deployment options with data governance controls.  
11. Team interested in understanding catalog maturity, documentation features, and business use case alignment.  
12. Multiple stakeholders present from Crédit Agricole infrastructure team with varying technical and business perspectives.  
13. Potential deployment involves data platform portal, catalog implementation, and integration with existing SAP and analytics tools.  
14. Timeline and budget considerations mentioned but not finalized; further technical discussions needed.  
15. Next phase requires detailed use case presentation, technical architecture review, and implementation roadmap discussion.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/C981D5AD2E5C4BD6B51E64D9330458B4)

-----


### **1. Technical Architecture & Infrastructure**

The team is discussing the implementation of a new Data Platform and Portal, focusing heavily on how it connects different environments and tools.

- **Cloud vs. On-Premise:** Thierry and Gilles actively question how the platform distributes across Cloud and On-Premise environments. Pascal confirms they are dealing with both traditional cloud and on-premise setups (mentioning "glue on prem" and "notebooks on prem").
    
- **Core Query & Catalog Tools:** **Starburst** is the primary engine discussed by Pascal and Benjamin for connecting data sources, creating a catalog, and querying without moving the data. Pascal also briefly asks about comparing it to **Dremio** and mentions **Athena** and **Impala**.
    
- **Processing & Storage:** **Spark** is explicitly named by Pascal for data processing and preparation. **EMR** (Elastic MapReduce) is briefly mentioned by Gilles. **SAP** is mentioned multiple times as a backend or production system.
    
- **Databases:** Pascal lists **MySQL** and **Postgres** when discussing the agnostic nature of their custom tech stack.
    
- **Logging & Telemetry:** When discussing platform security and monitoring, Benjamin and Pascal confirm the use of **Splunk** and **Elastic**.
    
- **Development Languages:** **Java** and **SQL** are mentioned as the primary methods for interacting with the data, along with extensive use of **APIs** to expose data and prepare scripts.
    

### **2. The Data Catalog & Marketplace**

A massive portion of the meeting revolves around how data is organized, secured, and presented to users.

- **Catalog Functionality:** Pascal describes the Starburst catalog's role in rationalizing data models. They discuss features like a "search bar," viewing table schemas, and setting up security limits at the local catalog or table level to prevent unauthorized duplication.
    
- **Data Products & Marketplace:** Benjamin and Thierry discuss moving toward "Data Products" and a "Data Marketplace." The goal is to expose normalized data sets through this marketplace so that different business domains can easily consume them.
    
- **User Accessibility:** Pascal mentions wanting to use **"agent conversationnel"** to make querying easier for users who might not be highly technical, alongside traditional SQL for those who are.
    

### **3. Business Strategy & Usage**

The speakers are trying to bridge the gap between technical infrastructure and actual business value.

- **Assessing Maturity:** Gilles and Benjamin repeatedly mention the "maturity" of the users and the organization. They are trying to figure out if the business is ready for this platform and how to tailor the strategy to their current level.
    
- **Focus on Quick Wins:** Pascal emphasizes the need to push for a "quick win" on the commercial side to prove the platform's value to consumers and the business, rather than just focusing on backend engineering.
    
- **Third-Party Integration:** Eric Petit briefly brings up "third-party site hierarchy" and "onboarding" third-party data.
    

### **4. Concrete Next Steps & Action Items**

Throughout the transcript, the team formulates a plan for what to do next.

- **Contextual Demos:** Pascal and Benjamin agree that they need to create specific, "contextual demos" for the business. They want to avoid generic technical showcases and instead focus on specific use cases (like the catalog and commerce advantages).
    
- **Sharing Documentation:** Benjamin explicitly states he will share the "documentation" and "design patterns" offline so the team can align.
    
- **Confirming Needs:** Thierry and Benjamin agree they need to confirm specific developer positions, use cases, and budget contexts moving forward.