# BNP Paribas (BNPP)

## Contrat Starburst

| Champ | Valeur |
|---|---|
| **Statut** | ✅ Abonnement actif |
| **Type de licence** | Starburst Enterprise Platform (SEP) |
| **ARR** | $550,710 |
| **TCV** | $1,652,130 |
| **Durée** | 36 mois |
| **Début** | 30 nov. 2024 |
| **Fin** | 29 nov. 2027 |
| **Renouvellement** | Nov. 2027 |
| **SFDC** | [BNP Paribas - Renewal 11/30/2024](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000000jHnxYAE/view) |

## Documents Google Drive

- [BNP Paribas Strategy](https://docs.google.com/presentation/d/1IAD44Ni2me8-qLUcDCFGyA3m5a_5EtuY9ewtiurqT4w) — Account strategy, org chart, use cases
- [BNPP ELA Use Cases](https://docs.google.com/presentation/d/1fs0Nuv43reWKYCfH1SpIVKgQFTI31s2E) — ELA concept deck (mars 2026)
- [[RM-995] SAS Take-out at BNPP](https://docs.google.com/document/d/1zkWeHlwRhOCun3omKxw11nrAHwFPNMxD9WLqOTYexzQ) — Product proposal SAS migration
- [2026-06-13 - BNPP PA3i Strategic Alignment Internal](https://drive.google.com/file/d/1RzlmXe0LNxMb2HjGBlcF153eRfL7PCwZ/view) — PA3i strategic alignment, interne (Drive : secondbrain/account/BNPP)

## Contexte

- **PA3i** : team de Xuan-Son NGUYEN en charge d'opérer Starburst pour le groupe (QaaS) — AIDA POC kick-off 11 mai 2026 (Hamza CHTIOUI PO, Toan SA). ⚠️ PA3i a réécrit les Helm charts et déploie une image light Starburst (raisons sécurité) → TCO élevé pour les entités, agilité feature réduite. Aspiration Xuan-Son : Starburst sur étagère sur IBM Private Cloud.
  - **Sept. 2026 — technical win acquis** : PA3i valide techniquement AIDA et veut l'intégrer à son offre de service. Négociation licence engagée par Thierry (licence AI plafonnée à +10,7%, 1 500 → 2 000 vCPU, cible ELA an 3).
  - **Business win en cours** : l'équipe métier **IT Asset Management** (ITGP STA) poursuit son implémentation → **extension de PoC d'1 mois, licence accordée par Korbi jusqu'au 23 octobre 2026**. Périmètre : connecteur OpenAPI vers ServiceNow + Jira (contournement du support TLS manquant sur le connecteur Generic JDBC), et scoping des ACL utilisateur pour l'agent externe via MCP. → [[2026-09-24 - Extension PoC Starburst AI PA3i]]
- Double front actif : **ITG FRESH** (Power BI Gateway) + **PA3i** (AIDA POC)
- **Migration SAS** : portée par **ITGA (IT Group Architecture)** — Dominique DO (Data Architect, org Xuan-Son) est influenceur clé sur le sujet. Opportunité +$500K ARR (€10M budget SAS groupe).
- **Migration Teradata** : ⚠️ Accenture (financé Google) a approché Xuan-Son sur une migration Teradata → BigQuery. Situation défensive — contre-argument Starburst : fédération sur l'existant, zéro mouvement de données, pas de lock-in GCP, compatible cloud privé IBM actuel.
- Déploiement cloud privé IBM (Kubernetes), Ranger (en migration vers BIAC)
- ARR passé de $77K (2021) → $550K (2024) — fort potentiel d'expansion ELA
- Emmanuel SALZARD (JMG Production) : use case agentic platform au-dessus du QaaS

## ⚠️ Alerte — Fortis quitte Starburst (confirmé juin 2026)

- **Fortis sort de Starburst** au profit de **Denodo** pour son projet Data Marketplace — churn confirmé
- Argument Denodo chez les métiers : **perçu comme plus user-friendly** — interface plus accessible sans compétences techniques
- Risque de contagion : si d'autres entités adoptent le même discours, l'expansion groupe est menacée
- Contacts à activer : **Dominique DO** + **Xuan-Son NGUYEN** (CTO AI & IT Innovation) pour contenir la décision
- **Contre-argument clé** : AIDA (agent conversationnel en langage naturel) répond directement au reproche "user-friendly" — les métiers interrogent leurs données sans SQL. Denodo n'a pas d'équivalent natif.

## Entité — BCEF (BNP CE Financement)

Deal PS signé ($25,500) — **Architecture Assessment & Performance Optimization**  
SA lead : **Ravidhu Dissanayake** | AE : Thierry | Contact principal : **Pierre Bajac** (pierre.bajac@bnpparibas.com)

### Contexte

BCEF a migré Hadoop → COS (Datahub V2). Starburst en place comme couche de fédération. Phase critique : 15+ applications onboardées simultanément, deadlines métier fermes (programme Martec). Atelier sur site 2 juin 2026 → [[2026-06-02 - Atelier sur site BCEF]].

### Findings clés (audit 2 juin 2026)

- **Cluster QUAL :** 1 coordinateur + 5 workers, 26–28 vCPU / 290 Gio RAM — bien dimensionné
- **Goulot principal :** COS/S3 mutualisé (Spark + autres charges) → contention indépendante de Starburst
- **"Trous de run" :** file d'attente aux pics (124 req. simultanées) + quelques requêtes dépassant query.max-memory (130 Go) sans spilling activé
- **DESCRIBE lents (jusqu'à 45 s)** sur tables Iceberg → accumulation metadata COS, pas de maintenance Iceberg (ANALYZE, compaction, snapshots)
- **Workload Manager :** branché techniquement QUAL mais non configuré → workshop dédié à planifier
- **Accès données :** BIAC actif + Ranger présent → confirmer lequel est effectivement actif
- **Multi-cluster** + exposition réseau Azure (DMZ) : en cours d'étude

### Actions ouvertes BCEF

| Owner | Action |
|---|---|
| **BCEF** | Activer logs détaillés QUAL + exporter requêtes "trous de run" + plans/DESCRIBE à Ravidhu |
| **BCEF** | Confirmer topologie Postgres : HMS distinct du back-end Starburst ? |
| **BCEF** | Fournir métriques COS / S3 (demande ITG en cours) |
| **BCEF** | Confirmer contrôle d'accès actif QUAL/PROD : BIAC ou Ranger ? |
| **BCEF** | Confirmer OS DataStage (Linux → ODBC V2, Windows → V3) |
| **Ravidhu** | Planifier point cas d'usage + projection de charge (créneaux proposés 8/6, 12/6, 15/6, 16/6) |
| **Ravidhu** | Workshop Workload Manager + atelier plans d'exécution (hors assessment) |
| **Ravidhu** | Session sécurité dédiée (habilitation LDAP/Entra ID, obfuscation) |

---

## Entité — BNP Paribas Cardif

Cardif utilise Starburst via le **modèle QaaS BNPP ITG** — pas d'abonnement direct. Opportunité SFDC "Cardif - expansion" disqualifiée (M0 annulé, oct. 2024).

### Sujets techniques actifs

**ODBC v3 Linux / SAS** (mars → 11 mai 2026)
- MEP driver ODBC v3 (03.02.01.3191) réussie ✅
- Bugs ouverts : crash SAS sur jointures complexes + résultats erronés (colonnes à 0) + problème génération de logs
- Laurent Poulain a fourni plusieurs versions correctives — bugs pas totalement résolus
- 11 mai : Olivier Besnard relance pour organiser un CoPil — Pascal a demandé un point de sync préalable (désynchronisation avec Laurent qui dit n'avoir eu aucun retour)

**Power BI Report Server / DirectQuery** (21 avril 2026)
- Microsoft ne permet pas de connecteur custom DirectQuery sur PBI RS — limitation structurelle
- Solution retenue : ODBC Import + compte de service
- Alternative proposée : Power BI Service + Gateway + connecteur Starburst natif (DirectQuery supporté)

### Contacts Cardif

| Nom | Rôle |
|---|---|
| **Olivier Besnard** | Contact principal — fil ODBC/SAS |
| Jaouad Alaoui | Tests ODBC |
| Radu Cernaianu | BNP Prométhée — Power BI RS |
| Maria A. Gacias Pastor | Équipe Cardif |

## Entité — BNP Paribas CIB

### CIB Analytics Consulting (Portugal)

**Statut : POC ESG conclu avec succès — Juillet 2024. Pas encore converti en deal.**

POC réalisé par l'équipe **Analytics Consulting** de CIB Portugal. L'équipe opère en Data Integrator & Distributor (DID) pour distribuer des données ESG de providers externes (MSCI, CDP, Bloomberg) aux consommateurs internes CIB (GDO, CE, Risk, 2S, CMCC) via Power BI et API.

**Architecture déployée** : SEP on Kubernetes (marketplace CIB), S3/Iceberg/Hive Metastore, connecteur Oracle, Data Products Starburst.

**Résultats POC** :

| Métrique | Avant | Après |
|---|---|---|
| Batch MSCI | 45 min | ~2 min |
| Batch CDP | < 2h | ~11 min |
| Batch Bloomberg | < 2h | ~2 min |
| Batch GHG/EU Taxonomy | 2h | ~5 min |
| Onboarding nouveau provider | 3–6 mois | 1 semaine |

**Points ouverts post-POC** :
- SSO + DataCamp : non intégrés, faisables selon Starburst
- Sizing détaillé requis avant tout achat
- IT CEP : second POC sur leurs use cases propres en cours (cluster AC disponible)
- GB et 2S : contacts initiaux, aucun POC engagé

**REX Data Tour — Janvier 2025** : présenté par Pascal Gasp + Thomas Gilles (Inetum, partenaire). Retour positif sur les bénéfices. Prochaines étapes exprimées : data catalog, historisation, data mesh, simplification IAM.

Note exhaustive : [[2024-2025 - Note exhaustive POC ESG CIB Analytics Consulting]]

#### Contacts CIB Analytics Consulting

| Nom | Rôle |
|---|---|
| **Pierre Terver** | Customer Owner |
| **Goulven Charlès** | Business Sponsor |
| **João Manuel Alves** | Technical Lead |
| **Nuno** | Champion — Team Manager Data Platform |
| **Thomas Gilles** | Partenaire Inetum — Director, Co-Head Data & AI |

---

### CIB UK / IFS (Londres)

**Statut : Démo technique déc. 2025 — follow-up non confirmé.**

L'équipe IFS (International Financial Services) utilise Starburst depuis 3 ans au sein de BNPP UK. Contexte : review d'architecture data complète (IFS data architecture), legacy Sybase en chemin critique, intérêt pour semantic layer et gradual modernization.

Démo du 5 déc. 2025 : présentation data federation, semantic layer, materialized views, workload management, multi-tenant. Budget incertain mais leadership intéressé si valeur démontrée.

**Points clés** :
- Sybase : connecteur JDBC disponible mais performances limitées (single-threaded)
- Semantic layer = abstraction permettant migration progressive depuis les legacy
- Intérêt caching + workload management pour performance sur systèmes backend lents
- Follow-up : Dizem devait proposer des créneaux post-6 janvier 2026 → statut inconnu

#### Contacts CIB UK

| Nom | Rôle |
|---|---|
| **Dizem Ozalpsari** | Contact principal — IFS architecture |
| Ali Neill | Équipe IFS |
| Stephen Clarke | Équipe IFS |
| Lee Campbell | Senior Business Analyst |

---

### CIB Securities Services / IADS (Paris)

**Statut : Démo avr. 2026 — AIs ouverts, alignement Dizem à confirmer.**

Entité IADS (Investment Analytics and Data Services) d'**Olivier Gadeyne** (Solution Designer In Asset Servicing). Migration Hadoop → Oracle Exadata quasi-terminée. Intérêt pour data federation Oracle + S3 + PostgreSQL, data products, exposition API partenaires.

**Points clés** :
- Architecture cible : fédération Oracle Exadata + object storage sans mouvement de données
- Use case : Neoxam Data Prism 360 (MDM/EDM institutionnel) — données time-series 30–40 ans
- Starburst comme backend data layer + API gateway (Apigee) pour exposition partenaires
- Bloquant : alignement avec **Dizem** sur le bon niveau organisationnel pour déployer les data products (éviter les silos)

#### Contacts Securities Services

| Nom | Rôle |
|---|---|
| **Olivier Gadeyne** | Solution Designer In Asset Servicing — contact principal |
| Thomas (CDO) | Sponsor potentiel |
| Malek | IT infrastructure owner |
| Dizem Ozalpsari | Alignement organisationnel requis |

---

## Actions ouvertes

| Owner | Action | Urgence |
|---|---|---|
| **Pascal** | Accompagner ITGP STA / PA3i sur l'extension PoC AI — OpenAPI ServiceNow + Jira, scoping ACL utilisateur via MCP — **deadline licence 23 oct. 2026** | 🔴 |
| **Pascal** | Vérifier le statut du support **TLS sur le connecteur Generic JDBC** (bloquant à l'origine du contournement OpenAPI) | 🟡 |
| **Pascal** | Répondre à David Pedoussaut sur ses 4 questions SAS migration (email ~5 mai, sans réponse) | 🔴 |
| **Pascal** | Point de sync avec Olivier Besnard (Cardif) avant CoPil — aligner sur état bugs ODBC + Laurent Poulain | 🔴 |
| **Pascal + Thierry** | Lancer kick-off PA3i AIDA POC avec Hamza + Toan | 🔴 |
| **Thierry** | Qualifier use case agentic Emmanuel SALZARD (JMG Production) | 🟡 |
| **Thierry** | Identifier contact Fortis (Michael Khyber) + contenir décision Denodo | 🔴 |
| **Cyrille** | Répondre à Fresh sur capacité 2027 — deadline **27 mai** | 🟡 |

## Docs 

Sas Migration [[2026-05-11 - Migrating from SAS with Starburst - CTO Brief]]
SAS Technical Migration [[2026-05-11 - Migrating from SAS with Starburst - Technical Note]]

## Contacts clés

| Nom | Rôle |
|---|---|
| Cyrille Dupuydauby | Service Offer Manager QaaS — recueille les besoins des entités et définit la tarification |
| Hamza CHTIOUI | PA3i — Product Owner AIDA POC |
| Toan (Khanh-Toan Tran) | PA3i — Solutions Architect |
| Emmanuel SALZARD | JMG Production — Agentic Platform |
| David Pedoussaut | ITG STFS Fresh — Big Data Program |
| Dominique DO | Data Architect (org Xuan-Son) — influenceur migration SAS |
| Xuan-Son NGUYEN | CTO AI & IT Innovation |
| Olivier Besnard | BNP Paribas Cardif — ODBC/SAS |
| Radu Cernaianu | BNP Prométhée — Power BI RS |
| Thierry Salmon-Legagneur | AE Starburst |
| Pascal Gasp | SA Starburst |
