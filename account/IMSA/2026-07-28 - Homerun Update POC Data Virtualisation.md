# IMSA (via Sopra Steria) — POC Data Virtualisation

*Update: July 28, 2026*

**Status: 🟢 POC Active — Technical validation phase (Informix connector)**

---

## Done

- S3, Oracle, PostgreSQL connectors operational
- CDP/Kerberos connectivity operational
- Business workshops completed: 3 sessions (July 16, 21, 23)
- **Native Informix connector v1.0.0 built and deployed** — replaces the JDBC wrapper v1.8.0. Full pushdown stack: join, predicate, aggregation, LIMIT, `system.query` PTF. Response times on Informix table joins: **a few seconds** vs minutes with generic JDBC (no pushdown). Technical differentiator vs Dremio: same zero-server-side-change advantage, now with full pushdown.
- **Performance benchmark (Cloudera vs Starburst)**: 14M-row query — Starburst (3 workers × 8 vCPU = 24 vCPU) equivalent to or faster than Cloudera (27 nodes). Strong TCO argument: same throughput at 5× lower compute.

## In Progress

- Jérémy (ETL team) testing business queries via `sep_informix` catalog without encapsulation — first results expected shortly

## Risks

- Node sizing below SEP floor: 12 vCPU / 64 GB — benchmark results may be skewed (to be raised formally)
- Oracle connector join pushdown potentially inactive: `join-pushdown.strategy=AUTOMATIC` requires table statistics — without them, joins are not pushed. To investigate with Lyazid Djafri (BI/Oracle team).

## Next Steps

- Jérémy: validate ETL AIELs against `sep_informix` (no encapsulation required)
- Lyazid: investigate Oracle connector join pushdown — run EXPLAIN on slow query, consider EAGER strategy or ANALYZE TABLE
- Raise node sizing before benchmark phase
