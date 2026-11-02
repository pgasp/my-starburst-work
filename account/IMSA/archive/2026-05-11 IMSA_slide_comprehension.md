# Starburst Enterprise — Réponse iMSA : Vue d'ensemble

## Message chapeau

Starburst Enterprise est une plateforme de virtualisation de données souveraine, open-source (Trino), déployable on-premise ou sur cloud SecNumCloud, répondant à la totalité des critères fonctionnels, techniques, sécurité et commerciaux de l'iMSA — référencée UGAP, avec PoV gratuit et références dans la sphère publique française.

---

## Synthèse par axe

### Commercial
- Modèle capacitaire vCPU (non lié aux utilisateurs) — 192 vCPU pour 4 env. (prod + pré-prod + dev/quali)
- ~120 000 €/an HT — contrat 3 ans, tarif fixe, facturation annuelle
- Référencé **UGAP** ✓ — **PoV gratuit** 2-4 semaines inclus
- Références secteur public : **CNAM**, **INCA**

### Souveraineté
- Basé sur **Trino open-source** (Apache 2.0) — zéro vendor lock-in
- Déploiement **100% on-premise** ou cloud souverain (SecNumCloud 3.2 : OVHcloud, NumSpot, Cloud Temple)
- Non soumis **Cloud Act / Patriot Act** en on-prem (moteur stateless, aucun accès éditeur)
- Équipe France dédiée + partenaire **Sopra Steria** + User Group francophone (9 juin 2026)

### Technique
- Natif **Kubernetes** (Helm Charts officiels) — compatible Rancher, OpenShift, Tanzu
- 30+ connecteurs : Oracle 11/12/19/21, PostgreSQL, Kafka, Elasticsearch, MongoDB, Hive 3.1, Ozone, Minio, S3 NetApp…
- Formats ouverts : **Iceberg, Delta, Hudi**, Parquet, ORC, Avro
- **HA + FTE** (fault-tolerant execution), HPA auto-scaling, **Warp Speed** (cache SSD), OpenLineage

### Sécurité & Gouvernance
- SSO **Keycloak** (OIDC/SAML) + LDAP/AD + **HashiCorp Vault** natif
- **RBAC/ABAC** + Row-Level Security + Column Masking (RGPD)
- Apache Ranger compatible — Audit logs → SIEM souverain
- Multi-tenancy logique & physique — Linéage OpenLineage vers Collibra, DataHub, DataGalaxy

### Fonctionnel
- **Data Products / Data Mesh** natif — jointures SQL cross-sources hétérogènes
- Vues + Vues matérialisées (REFRESH complet/incrémental via Airflow, Control-M)
- BI : Tableau, Power BI, **DigDash**, Qlik… via JDBC/ODBC
- Python (**PyStarburst**), Jupyter, RStudio — UDFs SQL & Java
- Transformations à la lecture (zéro ETL supplémentaire)

---

*Source : Réponse AO Starburst pour iMSA — [Google Sheet](https://docs.google.com/spreadsheets/d/1KSWf7EJQPcu2knvCxAYQkS05FQJXc7Ay/edit?gid=908681312)*
*Créé le : 2026-05-11*
