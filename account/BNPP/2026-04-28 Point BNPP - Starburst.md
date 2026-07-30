**Attendees:**
- Dominique Do — Solution and Technical Architect, ITG / A2I - APS
- Pascal Gasp — Starburst, Sr Solution Architect
- Thierry Salmon-Legagneur — Starburst, ET Du Sud Account Executive

**Action Items:**
- Pascal to share full mTLS + Apigee technical documentation with Dominique, Hamza, and Thierry
- Dominique to validate mTLS configuration approach with BNPP security team (Adobe compatibility)
- Dominique to coordinate with Nabil and Dominique Duhaillon (Enterprise Architecture) on functional design
- Hamza to confirm Apigee timeout settings align with Starburst query lifecycle

**Meeting Summary:**
- Technical deep-dive on mTLS and Apigee integration as planned in April 13 session.
- mTLS via JDBC confirmed: Starburst JDBC driver natively supports mTLS using keystore (client cert + private key) and truststore (CA cert) in connection properties; standard JVM SSL handshake on coordinator HTTPS port.
- Apigee as reverse proxy: technically viable as long as Apigee passes `/v1/statement` and `nextUri` calls through without modifying headers/bodies or applying "smart" validation that could break the Trino client protocol.
- Key Apigee constraints: must handle long timeouts, stream responses without buffering, and avoid header/body rewriting.
- Follow-up email sent April 28 with full technical documentation.

*(No Chorus recording — note built from email follow-up and planned agenda)*

---------

# Point BNPP – Starburst Technical Session: mTLS & Apigee

Tuesday, 28 Apr 26

## mTLS — JDBC → Starburst

- JDBC driver natively supports mTLS via keystore and truststore configuration in connection URL or properties.
- JVM SSL handles the handshake: standard client-auth + server-auth on coordinator HTTPS port.
- Starburst can optionally use the **certificate authenticator** for certificate-based identity propagation.

### JDBC connection properties
```
javax.net.ssl=true
javax.net.ssl.keyStorePath=/path/to/keystore.jks
javax.net.ssl.keyStorePassword=<password>
javax.net.ssl.trustStorePath=/path/to/truststore.jks
javax.net.ssl.trustStorePassword=<password>
```

## Apigee as Reverse Proxy

- Apigee placed as reverse proxy in front of the Starburst coordinator.
- Must **transparently pass** all `/v1/statement` and `nextUri` calls — no header/body modification.
- Apigee must **not** apply intelligent validation or rewriting that could break the Trino streaming protocol.

### Critical Apigee requirements
| Requirement | Detail |
|---|---|
| Long timeouts | Starburst queries can run for minutes — Apigee must not time out early |
| Streaming support | Responses are chunked/streamed — no buffering |
| No header rewriting | Trino protocol is sensitive to header integrity |
| nextUri forwarding | Must faithfully relay all pagination URIs |

## Architecture Summary

```
Adobe client
    ↓ mTLS (JDBC/HTTPS)
Apigee (reverse proxy)
    ↓ HTTPS (internal)
Starburst Coordinator
    ↓
Data sources (S3 / BCEF entities)
```

## Next Steps

- **Pascal** to confirm technical documentation received correctly by Dominique (image rendering issue flagged April 28).
- **Dominique** to validate approach with BNPP security team, specifically Adobe mTLS compatibility.
- **Dominique** to loop in Nabil and Dominique Duhaillon for functional architecture workshop.
- **Hamza** to align Apigee timeout settings with Starburst query lifecycle.
