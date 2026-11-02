# IMSA (via Sopra Steria) — POC Data Virtualisation

*Update: October 19, 2026* (previous update: August 4, 2026)

**Status: 🟡 POC completed — vendor decision & contract expected by end of 2026; Starburst vs Denodo only (Dremio out after SAP acquisition).**

---

- **Technical:** all POC scope validated — native Informix connector (full pushdown, ~7× faster joins), Oracle pushdown, CDP/Kerberos, Iceberg/S3 (federated query 22s vs 7min all-Oracle), BIAC masking/row filter/REST API, first Data Products layer; AIDA activation left open.
- **Oct 15 commercial call** (S. Lopez, Dir. Ops SI Services Partagés; B. Bennour; N. Lesueur): sized at 192 vCPU (prod 128 / preprod 32 / dev+qualif 32), est. ~$238k/yr over 3 yrs via RESAH/UGAP + Guided Deployment ~$47k.
- **Risk:** sovereignty is a potential blocker (US vendor) — IMSA wants a 5-yr contract with vCPU growth price grid, capped renewal, change-of-control clause, ideally French-language contract; Denodo positioned stronger on semantic layer.
- **Next:** Thierry sends standard contract for legal review; Pascal/Thierry to deliver written sovereignty position (license continuity, Trino reversibility, open formats, public-sector refs) and validate requested clauses with Deal Desk/Legal.

Sources: [[2026-08-07 - Recap Complet POC Starburst IMSA.md]] · [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
