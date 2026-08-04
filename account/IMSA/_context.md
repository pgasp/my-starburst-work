# IMSA — Context
_Consolidé : 2026-07-09 — 2 fichiers traités_

## Pipeline
- **Statut** : 🟡 POC en cours — pas d'abonnement actif → [[IMSA.md]]
- **Probabilité** : ~67% de sélection → [[IMSA.md]]
- **Compétiteurs** : Starburst vs Dremio vs Nodo (Denodo) — 3 solutions "dans un mouchoir de poche" → [[2026-07-02 - iMSA POC - Synchro Avancement Connexions.md]]

## Dernière interaction
- 2026-07-28 — [[2026-07-28 - Session Installation et Tests Connecteur Informix Natif.md]] — connecteur natif Informix opérationnel, join pushdown validé, v1.0.0 livrée
- "Milestone atteint : premier SELECT sur données CDP exécuté avec succès"

## Connecteur Informix — Historique des approches
- **Driver IBM natif** : KO avec SEP — tiret dans sous-protocole `jdbc:informix-sqli` rejeté par `BaseJdbcConfig`
- **Driver CData** : KO — supporte uniquement DRDA (drsoctcp), serveur Informix IMSA n'a que onsoctcp
- **Wrapper JDBC IBM v1.8.0** (stratégie actuelle) : réécrit `jdbc:informix:` → `jdbc:informix-sqli:` + gestion synonymes cross-DB (SELECT * WHERE 1=0, cache par connexion). JAR wrapper : https://github.com/pgasp/informix-jdbc-wrapper-starburst/releases/download/v1.8.0/informix-jdbc-wrapper-1.8.0.jar — Driver IBM 4.10.13 : https://repo1.maven.org/maven2/com/ibm/informix/jdbc/4.10.13/jdbc-4.10.13.jar

## Licences & Features
- **AIDA** : licence confirmée (2026-08-04) — Data Products + AI-powered discovery activables post-POC

## Open Action Items
- [ ] **Nicolas** — Demande d'ouverture de flux : ports HMS et HDFS data nodes depuis K8s prod vers Cloudera prod → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- [ ] **Nicolas** — Uploader `jdbc-4.10.13.jar` sur l'Artifactory accessible depuis K8s prod (remplacer ancienne version driver IBM) → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- [ ] **Clément** — Ajouter `hdfs-site.xml` dans la config Starburst pour résoudre le hostname HA Cloudera (`RTCDB5059R-HA`) → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- [ ] **Clément** — Résoudre l'accès Artifactory pour le téléchargement du wrapper JAR Informix (ancienne URL MSANET80 fermée) → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- [ ] **Khadija** — Vérifier que la policy Ranger HDFS SASVA est propagée sur tous les paths `/data/` nécessaires → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- [ ] **Pascal** — Clarifier la stratégie d'accès données CDP : impersonation users AD vs service account dédié Starburst → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- [ ] **Pascal** — Suivre la résolution du driver IBM Informix avec Clément (version 4.10.13 à déployer) → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- [ ] **Lionel / Nicolas** — Définir la stratégie d'accès CDP : impersonation (propagation Kerberos par user) ou service account dédié → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- [ ] **Clément** — Renseigner host/port/database/INFORMIXSERVER Informix dans catalog-values.yaml → [[2026-07-07 - POC Starburst - CData Informix Driver Setup.md]]
- [ ] Relancer IMSA sur la livraison de l'endpoint Ingress SSL → [[2026-06-24 - Point Avancement POC IMSA.md]]

## Contacts identifiés
- Nicolas Lesueur — IMSA, chef de projet / sponsor technique POC
- Lionel Naessens — IMSA, équipe BI / Dig Dash
- Jérémy Pascal — IMSA, équipe ETL / AIELs
- Clément — IMSA, infrastructure K8s / DevOps
- Lyazid Djafri — IMSA, équipe BI / Oracle (identifié 2026-07-28 via Teams, requête Oracle/DigDash)
- Khadija Boumahdi — IMSA, Ingénieure Infrastructure / Cloudera Admin

## Contexte technique
- POC on-prem Kubernetes — sources : Informix, Oracle, PostgreSQL, Hive/CDP (Kerberos), S3/Ozone → [[2026-06-08 - POC Architecture Document iMSA.md]]
- S3 + catalogue Starburst : opérationnels depuis semaine du 2026-06-23 → [[2026-07-02 - iMSA POC - Synchro Avancement Connexions.md]]
- Compétition : Dremio + Nodo (Denodo) POCs prévus sept-oct 2026 — Starburst est le premier POC → [[2026-07-02 - iMSA POC - Synchro Avancement Connexions.md]]
- Cloudera en décommissionnement progressif (5 ans) — Migration NiFi VM → K8s en cours → [[2026-07-02 - iMSA POC - Synchro Avancement Connexions.md]]
- Sizing actuel : 12 vCPU/64GB RAM par nœud (VMs ESX) — recommandé : 32 vCPU min → [[2026-07-02 - iMSA POC - Synchro Avancement Connexions.md]]
- Kerberos CDP : fichiers Cloudera prod collectés (core-site.xml, hive-site.xml, keytab SASVA, krb5.conf) — montés en K8s secrets → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- HMS accessible après décommentage config Thrift SASL Kerberos dans catalog-values (hive.metastore.authentication.type=KERBEROS) → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- Premier SELECT sur données CDP exécuté avec succès (table `dev_ref_par_regle_norme`) → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- Hostname HA Cloudera (`RTCDB5059R-HA`) non résolvable depuis K8s → besoin `hdfs-site.xml` → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- Stratégie accès CDP non décidée : impersonation Kerberos par user AD vs service account keytab SASVA → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- Nouveau contact : Khadija Boumahdi — IMSA, Ingénieure Infrastructure / Cloudera Admin → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]

## Fichiers récents (30j)
[[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]], [[2026-07-07 - POC Starburst - CData Informix Driver Setup.md]], [[2026-07-07 - Informix CData Driver Configuration.md]], [[2026-07-03 - POC Starburst - Debug Connecteur Informix.md]], [[2026-07-02 - iMSA POC - Synchro Avancement Connexions.md]], [[2026-06-24 - Point Avancement POC IMSA.md]]
