# IMSA (via Sopra Steria) — POC Data Virtualisation

*Update: July 9, 2026*

**Status: 🟢 POC Active — Starburst finalist vs Dremio (Denodo eliminated June 4)**

---

## Done

- S3, Oracle, PostgreSQL connectors operational
- Informix connector unblocked: built custom JDBC wrapper after IBM native driver (regex rejection in SEP) and CData driver (DRDA-only, not supported on IMSA server) both failed. JAR delivered to Sopra July 8.
- POC scope and success criteria defined with IMSA + Sopra (June 16)

## Pending

- Clément (Sopra): upload JAR to Artifactory → update Helm config → deploy Informix catalog
- Nicolas (IMSA): Kerberos keytab + dedicated service account for CDP/HDFS
- Nicolas (IMSA): Ingress SSL endpoint + Ozone activation (no date)
- Keycloak/OIDC configuration (IMSA — no date)

## Risks

- **Dremio + Denodo POCs starting Sept–Oct** — must complete connectivity phase before August break
- **Node sizing below SEP floor**: 12 vCPU / 64 GB (minimum is 16 vCPU) — POC benchmark results may be skewed
- Client-side delivery pace: 4 open items on IMSA/Sopra side with no committed dates

## Next Steps

- July 10: Kerberos/CDP workshop (Starburst consultant + Clément + Nicolas)
- This week: follow up Clément on Informix deployment
- Raise node sizing formally with Nicolas before benchmark phase
- Target: full multi-source connectivity validated before August break
