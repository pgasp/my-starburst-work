 ![:busts_in_silhouette:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f465@2x.png) **Attendees:**  
• Pascal Gasp  
• Sacha Bertrand — Business Development Representative  
• Thierry Salmon-Legagneur — ET Du Sud Account Executive (France — Europe)  
• VAN FRACHEM Cedric  
• [thomas.delavallade@thalesgroup.com](mailto:thomas.delavallade@thalesgroup.com)

 ![:dart:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f3af@2x.png) **Action Items:**  
• Sacha to contact two Thales representatives who indicated advanced discussions with Starburst  
• Thierry to attempt phone contact with Thales representatives before sending emails  
• Pascal to extract action items and key points from morning transcript  
• Starburst team to send presentation slides to Thomas  
• Schedule follow-up session with Thales data architects to discuss Trino versus Starburst differentiation  
• Thierry to propose meeting date in early June for architect discussion  
• Thierry to send Starburst User Club invitation for June 9th event in Paris  
• Thomas to identify and confirm availability of data architects for June meeting  
• Thierry to provide information on Starburst support options for Ministry of Defense projects

 ![:speech_balloon:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4ac@2x.png) **Meeting Summary:**  
• Thales Services Numériques is an IT services company within Thales Group, serving defense, energy, aerospace, and banking sectors with custom solutions.  
• Thomas leads data and AI strategy, overseeing technical direction across infrastructure, cybersecurity, software, and data domains.  
• Thales uses two primary data architectures: cloud-native solutions on GCP/Synapse and on-premises Kubernetes-based stacks with custom data components.  
• CAST is the internal data stack deployed for defense ministry projects, incorporating open-source components including Trino for data federation.  
• Starburst is the enterprise version of Trino, offering optimized query performance, built-in security features, and data product capabilities.  
• Starburst enables hybrid on-premises and cloud analytics, supporting data federation across multiple environments with sovereign compute placement.  
• Starburst includes AI agent capabilities for conversational data access, allowing end-users to query data products without SQL knowledge.  
• Thomas seeks internal documentation comparing Trino and Starburst strengths to guide technical teams on appropriate use cases.  
• Strong interest exists at Ministry of Defense level for Starburst adoption, particularly for advanced analytics and AI integration.  
• Follow-up sessions planned with data architects in June to discuss technical differentiation and potential integration opportunities.

 ![:video_camera:](https://a.slack-edge.com/production-standard-emoji-assets/15.0/apple-medium/1f4f9@2x.png) [Watch on Chorus](https://chorus.ai/meeting/28EBA3E00F5E46D2A4C63273FEE5A351


------
# Starburst Data Platform Discussion with Thales Services Numériques

Wednesday, 12 May 26

## Company Context & Architecture Overview

• **Thales Services Numériques structure**: ESN branch serving 40% internal Thales group needs and 60% external clients

- Focus on critical information systems requiring sovereignty and cybersecurity
- Four business units: Defense & Public Sector, Energy & Civil, Aerospace, and Banking/Insurance
- Thomas Delavallade serves as Data/AI technical referent within technical strategy team

• **Current data infrastructure**: Two main deployment approaches

- Full cloud solutions prioritizing Azure Synapse and GCP services
- On-premises/hybrid architectures using Kubernetes-centric stacks with internally developed CAST platform
- CAST platform: Rationalized big data distribution over Kubernetes, deployed for Ministry of Defense via ATA joint venture

• **Existing Trino usage**: Already implementing Trino for data federation across multiple client engagements

- Used in defense projects through CAST platform
- Deployed for energy sector clients requiring cross-system data access
- Architects report high satisfaction with current Trino performance

## Starburst Value Proposition & Technical Differentiators

• **Core positioning**: Enterprise version of Trino with enhanced performance and integrated security

- 75% performance improvement over open-source Trino through optimized Cost-Based Optimizer
- Gateway architecture providing single access point across all data sources with user profile-based security

• **Security enhancements**: Built-in security layer vs. Trino's implement-yourself approach

- Role-based access control (RBAC) and upcoming Attribute-based access control (ABAC) by end of year
- Row-level security (RLS), data masking, and automated audit trail generation
- Multi-instance deployment for data segregation and high availability

• **AI integration capabilities**: Conversational AI agent (AIDA) for business user data interaction

- Transforms traditional BI workflows into conversational analytics
- Bring-your-own-model approach supporting Bedrock API and OpenAI formats
- Data products architecture contextualizes AI models to reduce hallucination risk from 80% to minimal levels

## Strategic Alignment & Use Cases

• **Hybrid cloud architecture support**: Addresses Thales's migration strategy to Sens sovereign cloud

- Cross-cloud analytics enabling secure data sharing between on-premises and cloud environments
- Migration security through federated architecture during transition periods
- Sovereign computing with proximity-based data processing and filtered result sharing

• **Partnership ecosystem**: Integration with hardware vendors (Dell, Scality, NetApp) for accelerated deployments

- Constructors building solutions with Starburst for enhanced data lake performance
- Modernization pathway from legacy Cloudera/Hortonworks stacks to object storage architectures

• **Prescription influence**: Thomas's role enables recommendation to delivery teams and indirect client influence

- Technical strategy team consolidates vendor positioning across four technical domains
- Potential prescription effects for both internal Thales Global Services decisions and external client recommendations

## Next Steps & Engagement Plan

• **Technical deep-dive session**: Schedule architect-focused meeting for second week of June

- Include Thomas's Bordeaux-based architect (experienced with Stackado-to-Trino migration)
- Invite Paris-based architect (Frédéric) with appropriate technical mindset
- Focus on specific differentiators and licensing model clarification

• **User Club event invitation**: June 9th afternoon Paris event featuring user presentations and roadmap

- Opportunity for direct peer interaction and use case discussions
- Technical presentations and networking with existing Starburst customers

• **Ministry of Defense coordination**: Explore synergies with advanced Starburst discussions at Ministry of Veterans Affairs

- Potential collaboration opportunities given shared defense sector focus
- Leverage existing Artemis program connections and ATA joint venture relationships