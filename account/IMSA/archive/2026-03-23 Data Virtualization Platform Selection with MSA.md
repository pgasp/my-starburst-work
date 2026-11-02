

Tuesday, 23 March 2026

## Current Architecture & Migration Challenge

• MSA has accumulated 20 years of legacy data infrastructure with multiple siloed systems that have never been successfully decommissioned • Current environment includes InfoCentre, legacy systems, SDNAD platform, and CDP (Cloudera Data Platform) with 32 nodes expanding to 50 nodes • 50TB of data on CDP with over 100 databases, plus additional Oracle and PostgreSQL systems • 6,000 users across national MSA headquarters and regional offices (agricultural insurance branches) • User base includes business analysts in regional offices, data scientists, statisticians, and legacy Cognos users transitioning to new platforms • Challenge: Cannot determine exact migration scope due to 20 years of accumulated technical debt and potential data duplication

## Virtualization Strategy & Technical Requirements

• Sopra Steria conducting vendor evaluation for data virtualization solution to enable gradual decommissioning of legacy systems • Strategy involves virtualizing four main data silos before migrating to modern data platform on S3 storage • Technical environment includes Spark processing, SAS (being phased out), custom Windows-based tools, and Informatica/Talend data pipelines • Security requirements include Kerberos authentication with pass-through capabilities from top to bottom layers • Governance project running in parallel using Informatica CDGC tool • Future trajectory includes Iceberg format adoption (currently using ORC files with potential Hudi consideration)

## Vendor Evaluation Process

• Six vendors being evaluated: Starburst, Dremio, Denodo, Apache Drill, Trino (open source), and Indexima • Two-week response period for detailed questionnaire (97 questions) covering technical capabilities, security, virtualization features, and pricing models • Evaluation criteria weighted across multiple dimensions: application richness, security implementation, virtualization capabilities, and semantic layer features • Client specifically wants to see Trino comparison to understand trade-offs versus commercial Starburst offering • Financial considerations important but not eliminatory - focus on technical capability to ensure successful decommissioning • Sovereignty concerns due to MSA's quasi-governmental status requiring careful vendor selection and reversibility guarantees

## Next Steps

• **Pascal Gasp** to provide detailed sizing questions and technical specifications for accurate capacity planning • **Paul Huynh** to distribute standardized sizing questionnaire to all vendors for fair comparison • **All vendors** to submit completed questionnaires by April 6th for analysis and scoring • **Sopra Steria** to select two finalists for POC phase testing materialized views, ad-hoc queries, and dashboard performance • POC timeline: Results expected end of April/early May 2026 with vendor selection following technical validation • **Thierry Salmon-Legagneur** to coordinate Starburst's technical response and potential POC participation including licensing and architectural support**