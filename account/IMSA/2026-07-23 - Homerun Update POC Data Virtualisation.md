# IMSA (via Sopra Steria) — POC Data Virtualisation

*Update: July 23, 2026*

**Status: 🟢 POC Active — Business validation phase**

---

## Done

- S3, Oracle, PostgreSQL connectors operational
- Informix connector validated (v1.8.0): custom JDBC wrapper built and deployed by Sopra Steria — handles `jdbc:informix-sqli` rewrite + cross-DB synonym resolution. Technical differentiator vs Dremio: Dremio requires CData driver + DRDA listener activation (refused by IMSA); our wrapper works with existing onsoctcp setup, zero server-side changes.
- CDP/Kerberos connectivity operational: IBM driver v4.10.13 deployed via Artifactory, `hdfs-site.xml` configured, network flows K8s → CDP opened
- CDP access strategy defined: impersonation / service account decision made
- Business workshops completed: 3 sessions (July 16, 21, 23) — POC in business use case validation phase

## Risks

- Node sizing below SEP floor: 12 vCPU / 64 GB — benchmark results may be skewed

## Next Steps

- Complete business use case validation
- Raise node sizing formally before benchmark phase
