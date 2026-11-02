# Starburst Enterprise — POC Architecture Document
## CNAM — Matis Project
*Version 1.0 — 2026-10-07*

---

## 1. Context and POC Objective

This POC covers the integration of the **Passeport** plugin (CNAM proprietary IAM, SSO) with **Starburst**, and the validation of the mapping between Passeport groups and Starburst **BIAC** (Built-in Access Control) roles.

**This POC is NOT a data-connector evaluation.** The EDSM (Oracle) source is used as a secondary, representative source, but is not the focus of the test — the central objective is the validation of the entitlement model and the masking pattern.

---

## 2. Architecture Overview

### Current state

- Separate, authenticated connections to each Oracle database, one per source — extraction is siloed, not federated.
- A scheduled batch job aggregates the data extracted from these separate connections.
- The aggregated result is then made available to downstream consumers after the batch job completes — availability depends on the batch schedule, not on-demand querying.

### Target state

- Starburst connects to all the Oracle databases through a single federated layer, instead of separate per-source connections.
- SQL queries run directly against Starburst to reconcile ("rapprocher") data across all Oracle sources on demand.
- The reconciled data is shared either as Iceberg tables or as CSV exports.
- The whole environment is constrained by:
  - **RLS** (row-level security) — enforcing each user's data perimeter.
  - **Groups** — managing user profiles and their mapping to Starburst roles.
- **Passeport**: CNAM proprietary IAM, manages SSO authentication and user groups.
- **BIAC**: native Starburst authorization engine — 1:1 mapping between a Passeport group and a Starburst role.
- **Secure view**: join on a cleartext technical identifier, exposing only the masked/encrypted column.
- **Encrypt/decrypt UDF**: (de)cryption function for controlled re-identification; EXECUTE on the decrypt function is restricted via BIAC to an authorized population.

---

## 3. Passeport Plugin — How It Works

This is the actual focus of the POC: a single Starburst plugin that resolves both a user's **groups** (for role mapping) and their **data perimeter** (caisses authorized), sourced entirely from Passeport — avoiding the unmanageable alternative of creating ~400 dedicated AD groups (one per profile × organization).

### Single plugin, two SPI extension points

The plugin is packaged as **one JAR, one `Plugin` class, one classloader** — it implements both the Trino `GroupProvider` SPI (`getGroupProviderFactories()`) and a custom BIAC UDF (`getFunctions()`). Because both are registered from the same `Plugin` instance, they share an in-process singleton with no inter-plugin coordination risk — a pattern confirmed directly in the Trino/SEP source (`Plugin.java`, `PluginManager.java`).

### Components

1. **Group Provider** — on each login, calls the Passeport API endpoint `habilitations/{UPN}/{code_application}`, using the UPN returned by SSO as the user identifier. Parses the response to extract the list of `code_pa` (returned to Trino as the user's groups) and, for each `code_pa`, its associated `perimetre` (authorized caisses).
2. **Shared in-process singleton** — a simple thread-safe map (`upn → perimetre`), written by the Group Provider on every successful resolution and read by the UDF below. No SQL catalog involved: the data is immutable from Starburst's point of view (Passeport is the only writer), so a plain in-memory structure is simpler and avoids an unproven cross-catalog write pattern. Not persisted across coordinator restarts — repopulated as users log back in.
3. **BIAC UDF + row filter** — a custom UDF (e.g. `matis_perimetre(upn)`) reads the singleton for the current user; a BIAC row filter then applies `caisse IN (matis_perimetre(current_user))` on any Matis table/view exposing a caisse column. `EXECUTE` must be granted explicitly on this UDF to any role relying on the row filter.

### Configuration parameters (to be supplied, not open design questions)

- `code_application` — the Passeport application code identifying Matis, configured on the plugin (not discovered dynamically).
- Passeport endpoint (qualification vs. production).
- Cache TTL — tunable based on observed load (up to ~1,600 users discussed), plus a dedicated flush UDF for on-demand revocation (CNAM's known SLA: 15 minutes).

### Fail-safe behavior

If the Passeport API is unavailable, the Group Provider follows the same pattern as Starburst's native `LDAPGroupProvider`: it returns an **empty set** rather than propagating an exception — no hard session failure. The practical effect (access denied) then depends on BIAC's default deny-by-default policy for an unmapped role.

---

## 4. Infrastructure

| Item | Value |
|---|---|
| Platform | Shared production OpenShift (outside the existing SNDS) — isolation via micro-segmentation / secured PODs |
| Deployment template | Same Helm/OpenShift deployment template as the DMEX project |
| K8s version | TBD |
| Namespace | TBD |
| Container registry | TBD |
| Object storage | MinIO (S3-compatible) |
| Air-gapped | TBD |
| SEP version | TBD |
| Coordinator / workers / SDC sizing | TBD |

---

## 5. Security and Entitlements

**Passeport = CNAM proprietary IAM + SSO.** 1:1 mapping between a Passeport group and a Starburst BIAC role.

- LDAP: **not used** on this POC (enabled: false)
- Kerberos: **not used** on this POC (enabled: false)
- Passeport: enabled: true — "CNAM proprietary IAM, SSO, groups mapped 1:1 to Starburst BIAC roles"

Explicitly, this POC **does not cover** an LDAP/Kerberos pattern — all authentication and group mapping go through Passeport.

---

## 6. Data Sources

| Source | Engine | Version | Connector | Auth | Port | Notes |
|---|---|---|---|---|---|---|
| EDSM | Oracle | TBD | oracle | JDBC | TBD | Secondary source, not the focus of the test |
| Iceberg catalog | Iceberg | TBD | iceberg | TBD | TBD | Starburst built-in metastore, backed by MinIO object storage |

---

## 7. POC Schedule

Duration: **2 weeks**, from 2026-10-21 to 2026-10-30.

| Week | Dates | Content |
|---|---|---|
| Week 1 | Wed Oct 21 – Fri Oct 23, 2026 | Kickoff, infrastructure/access validation, execution of T01-T03 (Security/GroupMapping) |
| Week 2 | Mon Oct 26 – Fri Oct 30, 2026 | Execution of T04-T06 (Security/Masking) early in the week, then T07 (Operations), results synthesis and final review on Oct 30 |

---

## 8. Test Scenarios and Success Criteria

### T01 — Simple Profile Assignment
**Domain**: Security/GroupMapping

**Description**:
1. Select a test user not currently mapped to any Passeport group.
2. Assign the user to a single Passeport group known to map 1:1 to a defined Starburst BIAC role.
3. Trigger or wait for the entitlement to propagate to Starburst.
4. Authenticate as the test user via Passeport SSO.
5. Query the catalog/schema/tables granted to the mapped role and confirm access succeeds.
6. Attempt to query catalogs/schemas/tables outside the mapped role's perimeter and confirm access is denied.

**Value Statement**: Confirms the baseline 1:1 mapping between a Passeport group and a Starburst role works as designed.

**Success Criteria**: User sees only the catalog/schema/tables granted to the mapped role; no access to anything outside it.

---

### T02 — Representative Combinatorial Case
**Domain**: Security/GroupMapping

**Description**:
1. Stephane Henry to provide a concrete example of a user belonging to multiple Passeport groups spanning multiple domains and multiple caisses.
2. Reproduce this exact multi-group assignment for a test user in Passeport.
3. Allow propagation of the entitlement to Starburst BIAC.
4. Authenticate as the test user and enumerate the resulting access perimeter (catalogs/schemas/tables/rows/columns).
5. Compare the resulting perimeter against the expected perimeter defined by CNAM business teams for this combination.

**Value Statement**: Validates the design holds for CNAM's actual entitlement complexity, not just the simple case.

**Success Criteria**: Resulting access matches exactly the expected perimeter, no excess union of rights.

---

### T03 — 1:1 Mapping Enforcement
**Domain**: Security/GroupMapping

**Description**:
1. Enumerate the full set of Passeport groups in scope for the POC.
2. For each Passeport group, identify the corresponding Starburst BIAC role.
3. Confirm each Passeport group maps to exactly one Starburst role.
4. Confirm each Starburst role is targeted by exactly one Passeport group (no role shared by multiple groups implying hidden combinatorial logic).
5. Document any exception found.

**Value Statement**: Confirms the chosen design principle (no combinatorial logic inside Starburst/BIAC) is actually enforced.

**Success Criteria**: Every Passeport group maps to exactly one Starburst role and vice versa.

---

### T04 — Encrypted Join via Secure View
**Domain**: Security/Masking

**Description**:
1. Define a secure view that performs a join between two tables using a cleartext technical identifier internally.
2. Expose in the view's output only the encrypted/masked version of the joined result column, not the cleartext identifier.
3. Execute the query as an authorized user and confirm the join completes correctly with pushdown to Oracle.
4. Capture and compare query execution time/plan against an equivalent unmasked join to measure overhead.
5. Confirm the cleartext identifier is never exposed in the output.

**Value Statement**: Confirms the pattern preserves Oracle join pushdown while masking restituted data.

**Success Criteria**: Join executes with pushdown to Oracle; overhead stays in the ~10% range measured on CoeurDATA.

---

### T05 — Restricted Decrypt Function
**Domain**: Security/Masking

**Description**:
1. Identify the decrypt/re-identification UDF used to reverse the masked values.
2. Configure a BIAC grant restricting EXECUTE on this function to a defined authorized group/role.
3. As an unauthorized test user, attempt to call the decrypt function and confirm the call is denied.
4. As an authorized test user (member of the permitted group/role), call the decrypt function and confirm it succeeds and returns the expected cleartext value.

**Value Statement**: Confirms sensitive re-identification is controlled, not open to all users who can see the masked value.

**Success Criteria**: Unauthorized user's decrypt call is denied; authorized user succeeds.

---

### T06 — Encryption Determinism
**Domain**: Security/Masking

**Description**:
1. Select a sample input value subject to masking/encryption.
2. Query the masked value for this input in one session and record the result.
3. Re-run the same query in a new session (possibly as a different user within the same authorized group).
4. Compare the masked values returned across sessions/calls.
5. Repeat for multiple distinct input values to confirm consistent, non-random mapping within the group.

**Value Statement**: Confirms stable, reproducible masked values needed for joins/COUNT DISTINCT-type use cases.

**Success Criteria**: Repeated calls across sessions return an identical encrypted value for the same input and group.

---

### T07 — Entitlement Cache Refresh
**Domain**: Operations

**Description**:
1. Authenticate as a test user and record their current access perimeter in Starburst.
2. Modify the test user's Passeport group membership (add/remove a group).
3. Trigger the entitlement cache refresh mechanism (or wait for the normal refresh interval) without restarting the Starburst cluster.
4. Re-authenticate as the test user and query their access perimeter again.
5. Confirm the new perimeter reflects the updated Passeport group membership.

**Value Statement**: Confirms entitlement changes propagate without requiring a full cluster restart.

**Success Criteria**: After cache refresh, the user's access reflects their new Passeport group(s).

---

## 9. Prerequisites Checklist

| # | Prerequisite | Status |
|---|---|---|
| 1 | Access to shared production OpenShift (namespace, registry) | TBD |
| 2 | Access to MinIO object storage | TBD |
| 3 | K8s version confirmed | TBD |
| 4 | SEP version confirmed | TBD |
| 5 | Coordinator/workers/SDC sizing confirmed | TBD |
| 6 | Network connectivity to EDSM (Oracle), port confirmed | TBD |
| 7 | Passeport integration (SSO endpoints, groups API) available | TBD |
| 8 | Concrete multi-group example provided by Stephane Henry (for T02) | To obtain |
| 9 | Definition of target BIAC roles and their 1:1 mapping with Passeport groups | TBD |
| 10 | Encrypt/decrypt UDF available and deployable | TBD |

---

## 10. Contacts

### Starburst Team

| Name | Role | Email |
|---|---|---|
| Pascal Gasp | Solutions Architect | pascal.gasp@starburstdata.com |
| Thierry Salmon-Legagneur | Account Executive | thierry.salmonlegagneur@starburstdata.com |

### CNAM Team

| Name | Role | Email |
|---|---|---|
| Stephane Henry | Application Manager | stephane.henry@assurance-maladie.fr |
| Elodie Orsini | CNAM Evreux | elodie.orsini2@assurance-maladie.fr |
| Jean-Luc Cervantes | Database Architect | jl.cervantes@assurance-maladie.fr |
| Stephane Monlibert | Technical Architect | stephane.monlibert@assurance-maladie.fr |
| Cecile Favre | CNAM Grenoble | cecile.favre@assurance-maladie.fr |
| Geoffroy Virgili | CNAM Paris | geoffroy.virgili@assurance-maladie.fr |
| Fatima El Mountasser | CNAM Paris | fatima.elmountasser@assurance-maladie.fr |

### Integrator

TBD — no third party identified on this POC.
