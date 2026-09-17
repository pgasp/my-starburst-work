# Platform Sizing Questionnaire — CA Egypt (CAE)

_Pascal Gasp · Starburst Data · August 2026_
_To be completed by Tamer Hanna / CAE technical team_

---

Dear Tamer,

Following our recent discussion on the overall cost of the platform (license and infrastructure), we'd like to revisit the assumptions behind our June 22 sizing proposal. That proposal was built on estimates from the RFP documentation and business case — several of those assumptions (availability tier, environment scope, growth commitment) have a direct impact on both license and infrastructure cost, since Starburst is licensed per vCPU and the Kubernetes footprint scales with it.

This questionnaire (15 minutes) lets us confirm which assumptions still hold and which can be relaxed, so we can bring back a revised, right-sized recommendation.

Where we already have an estimated value from your documentation, it's shown in *italics* — please confirm or correct it. Section 6 is new and specifically targets the levers most likely to reduce total cost.

---

## 1. Users & Load

**1a. How many people use the platform at the same time during peak hours?**
*(Previous estimate: 10–15 business users, initial phase)*

> Answer:

**1b. Who are the primary users? (check all that apply)**
- [ ] Business users / report consumers (BI dashboards)
- [ ] Data analysts / data scientists (ad-hoc SQL)
- [ ] Data engineers / developers (pipelines)
- [ ] Estimated split: ____% business / ____% technical

**1c. How do you expect the number of concurrent users to grow over the next 1–3 years?**
*(Previous estimate: ~10–20 Year 1, ~20–40 Year 2, ~40–60 Year 3)*
- [ ] Stable — no significant growth expected
- [ ] Gradual growth — specify: Year 2 ______ / Year 3 ______
- [ ] Rapid growth (enterprise-wide rollout) — specify timeline: __________
- [ ] Unknown / too early to estimate

---

## 2. Speed Expectations

**2a. How fast do queries need to complete?**
*(Previous target: BI dashboards 2–10s, interactive queries <30s, batch <1h)*
- [ ] Interactive — under 5 seconds
- [ ] Acceptable — 5 to 30 seconds
- [ ] Batch — minutes are acceptable

**2b. Do users often run the same queries or open the same reports repeatedly?**
- [ ] Yes — mostly fixed dashboards
- [ ] No — queries vary widely
- [ ] Both

---

## 3. Data

**3a. Approximate volume of data to be queried:**
*(Previous estimate: 65–70 TB total data lake)*

> Answer: __________ GB / TB

**3b. Do users typically query only a recent slice of data, or the full history?**
- [ ] Recent slice — mostly the last ______ months / years
- [ ] Full history
- [ ] Both, depending on the query

**3c. How fast is your data growing?**
*(Previous estimate: ~25% per year)*
- [ ] Stable  [ ] ~20–25% per year  [ ] >50% per year  [ ] Unknown

---

## 4. Infrastructure

**4a. Where will this platform run?**
- [ ] On-premises 
- [ ] Cloud — provider: [ ] AWS  [ ] Azure  [ ] GCP
- [ ] Hybrid

**4b. What data sources will be connected?**
- [ ] Data lake / object storage (S3, ADLS, GCS, HDFS…)
- [ ] Relational databases (Oracle, PostgreSQL, SQL Server, MySQL, Informix…) → list: ____________________
- [ ] Both

**4c. How many environments are needed?**
*(Previous scope: PROD, DR, UAT, DEV)*
- [ ] Production only
- [ ] Production + DR
- [ ] Production + DR + UAT
- [ ] Production + DR + UAT + DEV
- [ ] Other: __________

---

## 5. Availability & Continuity

**5a. If the platform has an incident, how long can it be unavailable before it becomes a serious problem?**
*(Previous target: ≥99.9% availability, Active/Passive Warm DR)*
- [ ] Not at all — must stay up at all times
- [ ] Up to 15–30 minutes — automatic failover acceptable
- [ ] Up to a few hours — manual intervention acceptable
- [ ] No specific requirement

**5b. Any regulatory or contractual availability obligations (Egyptian banking regulator, Group CA standards)?**
- [ ] Yes — specify: __________
- [ ] No / Unknown

---

## 6. Cost Optimization — Confirm Before Finalizing

_This section targets the specific assumptions driving the current 448→608 vCPU footprint. Since license and Kubernetes infrastructure both scale with vCPU count, relaxing any of these reduces both cost lines at once._

**6a. Is the DR requirement a regulatory obligation with a defined RTO/RPO (Egyptian banking regulator or Group CA standard), or an internal target?**
- [ ] Regulatory obligation — specify RTO/RPO: __________
- [ ] Internal target, negotiable
- [ ] Not yet confirmed internally

**6b. Would a Cold DR (on-demand provisioning, recovery within a few hours) be acceptable instead of Warm standby (always-on, automatic failover)?**
*(Current proposal: Active/Passive Warm. Important distinction: with Warm standby, the DR infrastructure must be provisioned at 100% of Production capacity — this applies to every component in the stack (Kafka, Starburst, Spark, MinIO, Informatica), not just Starburst, and is what guarantees a working failover regardless of vendor. However, the Starburst license floats between the active and passive side and is only billed on the instance that is actually active at any given time — so Warm DR doubles the infrastructure footprint, but does not double the Starburst license cost. A Cold DR would further reduce the infrastructure footprint, but would not change the Starburst license cost, which is already not duplicated today.)*
- [ ] Yes, Cold DR is acceptable
- [ ] No, Warm standby is required
- [ ] To be confirmed with risk/compliance

**6c. Does UAT need to match Production's node shape and worker count for performance validation, or would a smaller UAT be sufficient?**
*(Current proposal: UAT = 128 vCPUs, same 32 vCPU/128GB shape as PROD)*
- [ ] UAT must match PROD (performance regression testing is critical)
- [ ] Smaller UAT is acceptable — functional/pipeline validation only
- [ ] Not yet decided


---

## Additional Context

**Anything else we should know (security constraints, air-gap, LDAP/SSO/Kerberos, network topology across DCs)?**

> Answer:

---

_Please return this questionnaire to pascal.gasp@starburstdata.com — we'll confirm or update the sizing recommendation within 48h of receipt._
