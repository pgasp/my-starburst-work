

# Galaxy control plane & GDPR — Proposal response + talking points

---

## 1. Proposal response (written section for the RFP)

### Data residency and GDPR compliance

Starburst Galaxy operates a two-plane architecture that separates data processing from platform management:

**Data plane — EU only.** All query execution, data access, and result processing takes place within EU-based infrastructure (Microsoft Azure, European region). Uniko's data — property listings, CRM records, event streams, financial data — never leaves the European Union. Data residency is enforced at the infrastructure level, not through configuration or policy alone.

**Control plane — US-hosted, metadata only.** Galaxy's control plane, responsible for cluster management, user authentication, and platform operations, is hosted in the United States. This plane does not process or store Uniko's business data. What it handles is operational metadata: cluster status, access management, and platform telemetry.

**Legal basis for control plane transfers.** The transfer of operational metadata to the US control plane is governed by Standard Contractual Clauses (SCCs) as defined under GDPR Article 46. Starburst's Data Processing Agreement (DPA), available on request, documents this mechanism in full and defines the respective responsibilities of Starburst as data processor and Uniko as data controller.

**Practical implications for Uniko:**
- Uniko's end-user data and analytical datasets remain in the EU at all times
- Access logs and audit trails are covered under the DPA and SCC framework
- Query parameterisation is recommended to prevent inline PII from appearing in query strings, which pass through the control plane
- Starburst holds SOC 2 Type II certification, supporting the broader security and compliance posture

This architecture is consistent with the approach taken by all major managed cloud data platforms. Starburst's differentiation is transparency: the data plane / control plane boundary is clearly documented, contractually defined, and technically enforced — not a policy assumption.

---

## 2. Live talking points (for the customer conversation)

Use these if Uniko's legal, compliance, or technical team raises the question in a meeting. Deliver in this order — stop as soon as they're satisfied, don't over-explain.

---

**Opening — acknowledge it before they ask:**

> "One thing I want to address proactively, because it comes up with every GDPR-conscious customer: Galaxy has a US-based control plane. I want to be transparent about what that means and what it doesn't mean for you."

---

**The core distinction (say this clearly, once):**

> "There are two separate layers. Your data — everything Uniko generates and analyses — lives and is processed entirely in the EU. That never moves. The US control plane only handles platform operations: spinning clusters up and down, managing user access, monitoring platform health. It never touches your business data."

---

**If they ask about the legal basis:**

> "The transfer of that operational metadata to the US is covered by Standard Contractual Clauses — SCCs — which is the standard GDPR mechanism for third-country transfers. It's in Starburst's DPA, which we can share before you finalise your legal review."

---

**If they push on audit logs or query strings:**

> "Good question — audit logs are covered under the DPA. On query strings, our recommendation is parameterised queries as standard practice, which means no PII ever appears inline in a query. That's something we'd include in the implementation guidelines from day one."

---

**If they compare to Snowflake or Databricks:**

> "Every major managed platform — Snowflake, Databricks, Confluent — has the same US control plane architecture. What's different here is that we're telling you upfront, and the boundary is contractually defined. Some vendors are less clear about this."

---

**Closing — reframe to the strength:**

> "The reason this matters less for Galaxy than for a traditional warehouse is that we don't centralise your data anywhere. With Snowflake, your data is in their platform. With Galaxy, it stays in your Azure environment. The US control plane manages the engine, not your data. That's a fundamentally different exposure."

---

**If they say they need to review with legal:**

> "Absolutely — we'll share the DPA and the SCC documentation. If your legal team has specific questions about the transfer mechanism or the audit log scope, we can arrange a session with Starburst's DPO directly."

---

## 3. Key facts to confirm before the meeting

| Item | What to verify | Where to find it |
|---|---|---|
| DPA + SCC documentation | Current version, confirm SCC mechanism | Starburst legal / Glean |
| EU Azure regions supported | Which specific regions for data plane deployment | Galaxy docs / product team |
| Audit log scope | Do logs contain query strings or query IDs only | SE team / SP |
| SOC 2 Type II certificate | Current validity date | Starburst security page / Glean |

---

*Internal SA reference — Pascal Gasp, Starburst Data, South EMEA*
