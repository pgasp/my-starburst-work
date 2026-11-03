# BNPP — Context
_Consolidé : 2026-11-03 — 7 fichiers traités_

## Résumé Exécutif
BNPP est un compte SEP actif (ARR $550,710, fin de contrat 29 nov. 2027). Chez PA3i, le technical win AIDA est acquis et la licence d'extension du PoC courait jusqu'au 23 octobre 2026 pour convertir le business win côté IT Asset Management ; les blocages ouverts portent sur la Data Product Protection d'AIDA (pas de croisement de plusieurs DP), le support TLS du connecteur Generic JDBC et, hors PA3i, le risque de contagion Fortis → Denodo et les sujets Cardif. Côté CIB, une session Data Products a été préparée avec Joao (détails dans [[CIB/_context.md]]). _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Abonnement actif — Starburst Enterprise Platform (SEP) → [[BNPP.md]]
- **ARR** : $550,710 — **TCV** : $1,652,130 — **Durée** : 36 mois — Fin : 29 nov. 2027 → [[BNPP.md]]
- **SFDC** : [BNP Paribas - Renewal 11/30/2024](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000000jHnxYAE/view) → [[BNPP.md]]
- **Négociation PA3i** : Négociation licence engagée par Thierry (licence AI plafonnée à +10,7%, 1 500 → 2 000 vCPU, cible ELA an 3). → [[BNPP.md]]

## Dernière interaction
- 2026-10-12 — [[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]] (CIB — voir [[CIB/_context.md]])
- "**Pascal** — Préparer la démo end-to-end sur un cas bancaire (fraude corporate / AML), sources multiples (S3/Iceberg + PostgreSQL), virtualisation + vues matérialisées → Data Product"

## Open Action Items
- [ ] **Pascal** — Préparer la démo end-to-end sur un cas bancaire (fraude corporate / AML), sources multiples (S3/Iceberg + PostgreSQL), virtualisation + vues matérialisées → Data Product → [[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- [ ] **Pascal** — Ajouter une slide « natif vs intégré » sur les 7 étapes (domaine → datasets → ownership → sémantique → contrat/lineage → consommation) → [[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- [ ] **Pascal** — Ajouter une slide sur les deux patterns d'intégration au catalogue d'entreprise (MCP vers le catalogue / agent client qui fédère catalogue + Starburst MCP) → [[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- [ ] **Pascal / Thierry** — Ajouter une slide sur le cas BNPP ITSM (agent maison + Starburst MCP), proposée par Thierry — citation nommée validée par Pascal le 13/10 → [[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- [ ] **Pascal** — Présenter en anglais ; Thierry ne prend pas la parole → [[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- [ ] Proposition (non actée formellement pendant le call) — Vinh-Thuy Tran : mettre en place un point hebdomadaire de ~30 min entre les équipes → [[2026-09-30 - Starburst DataProduct OpenApi.md]]
- [ ] **Pascal** — 🔴 Accompagner ITGP STA / PA3i sur les deux chantiers de l'extension (OpenAPI ServiceNow + Jira, scoping ACL utilisateur via MCP) — fenêtre de 1 mois, licence expirant le **23 octobre 2026** → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- [ ] **Pascal** — Vérifier le statut réel du support **TLS sur le connecteur Generic JDBC** (bloquant à l'origine du contournement OpenAPI) — roadmap produit / version cible → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- [ ] **Thierry** — Poursuivre la négociation licence avec Xuan-Son NGUYEN ; l'extension sert de levier pour convertir le technical win en business win → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- [ ] **À clarifier** — Confirmer que « **ITGP STA** » (nommé dans le doc PA3i) correspond bien à l'équipe métier **IT Asset Management** → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
_(+ 9 items non affichés — 2026-09-24 - Homerun Update POC AIDA: 3, 2026-09-23 - Blocage AIDA Data Product Protection - Catalogue OpenAPI: 3, 2026-09-17 - Prolongation du PoC Starburst et Stratégie de Licences: 3)_

## Points de blocage
- AIDA ne peut pas croiser plusieurs data products dans une même session — deux jeux de données à analyser ensemble doivent être dans le **même** DP → [[2026-09-23 - Blocage AIDA Data Product Protection - Catalogue OpenAPI.md]]
- Deux use cases prioritaires visent une source de données qui **nécessite le support TLS sur le connecteur Generic JDBC** de Starburst — non disponible dans la version actuelle. → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- Enjeu politique PA3i : Hamza et Toan veulent rester le point d'entrée unique entre Starburst et l'équipe métier de Manu, pour ne pas fragiliser le narratif de plateforme PA3i et la défense budgétaire en interne. → [[2026-09-17 - Prolongation du PoC Starburst et Stratégie de Licences.md]]
- Risque identifié si le client enchaîne plusieurs agents entre eux sans fédération réelle via Starburst : le problème de performance est simplement déplacé, pas résolu → [[2026-09-17 - Prolongation du PoC Starburst et Stratégie de Licences.md]]
- Signal de risque : Son évoque la possibilité d'utiliser Trino open source si la valeur ajoutée de SEP n'est pas démontrée → [[2026-09-01 - Meeting Prep - Call Son BVA One-Pager.md]]
- Risque de contagion : si d'autres entités adoptent le même discours, l'expansion groupe est menacée (Fortis → Denodo) → [[BNPP.md]]
- Bloquant : alignement avec **Dizem** sur le bon niveau organisationnel pour déployer les data products (éviter les silos) (BCEF / IADS) → [[BNPP.md]]
- **Risque explicite** (Cardif) : si aucune solution d'ici la rentrée → le projet abandonnera la CTDF et reviendra à une alimentation directe SECOIA–Maestro → [[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]]
- ETL Mutu Informatica PowerCenter — Bloquant 🔴 → [[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]]
- Cloud Management access activation, upgrade HMS et mise à jour du cache : en attente de réponse PA3i → [[BCEF/2026-07-10 - BCEF Point de Suivi.md]]

## Milestones
- **Échéance licence** : **23 octobre 2026** (accordée par Korbi suite à la demande de Thierry du 18/09) → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- Proposed ramp: +500 vCPU this year (1,500 → 2,000), +800 the year after, toward **5,000 vCPU in year 3**, converging on an **ELA in year 3** → [[2026-09-24 - Homerun Update POC AIDA.md]]
- **RM-1050** — "AI-Agent: Domains & Multiple Data Products (CASTLE integration)" — […] ciblé roadmap FY27 Q3 "November LTS" (non engagé, sujet à changement) → [[2026-09-23 - Blocage AIDA Data Product Protection - Catalogue OpenAPI.md]]
- CIB : préparation de la session « BNPP CIB - Starburst Data Products » du ven. 16/10 (11h30–12h30) → [[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- BCEF : Phase critique, 15+ applications onboardées simultanément, deadlines métier fermes (programme Martec) → [[BNPP.md]]

## Stack Technique
- Déploiement cloud privé IBM (Kubernetes), Ranger en migration vers BIAC → [[BNPP.md]]
- PA3i a réécrit les Helm charts et déploie une image light Starburst (raisons sécurité) → TCO élevé, agilité réduite → [[BNPP.md]]
- CIB Analytics Consulting : architecture déployée SEP on Kubernetes (marketplace CIB), S3/Iceberg/Hive Metastore, connecteur Oracle, Data Products Starburst → [[BNPP.md]]
- BCEF a migré Hadoop → COS (Datahub V2). Starburst en place comme couche de fédération → [[BNPP.md]]
- IADS : fédération Oracle Exadata + object storage sans mouvement de données, Starburst backend + API gateway (Apigee) → [[BNPP.md]]
- Connexion Starburst → Unity Catalog : référencer Unity comme catalog REST/Iceberg, lecture ET écriture désormais possibles → [[2026-07-09 - Point Technique Dominique Dao.md]]
- Abdou / Sofiane — Déposer les deux JARs dans `/usr/lib/starburst/plugin/generic-jdbc/` : driver TigerGraph original + wrapper Pascal → [[2026-07-22 - Workshop POC AIDA - Connecteur TigerGraph PA3i.md]]
- Thesis : decouple compute/storage at scale, federate sources openly (Apache Iceberg, zero lock-in), activate AI in a governed way (Semantic Layer + Data Products + AIDA, under the same BIAC entitlements) → [[2026-09-08 - Prep Sheet Justin Borgman x Son.md]]
- Nouveauté Starburst : exécution possible sur GPU (partenariat Nvidia) pour valoriser la capacité GPU inactive → [[2026-09-14 - Meeting Justin Borgman x Son.md]]
- Discussion repartitionnement Iceberg sur `client_aoc` (455M lignes) — Pascal doit envoyer la commande ALTER TABLE → [[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]]
- Architecture Cardif : plateforme CTDF, pattern Raw → Refine → Optimize, stockage COS/S3 + Iceberg, orchestration Airflow, gouvernance Collibra — pas encore de BIAC, Ranger toujours en place → [[CARDIF/2026-09-07 - Kickoff PS Performance PyStarburst.md]]
- MarTech POC : connexion Adobe (Azure) → Starburst via APG avec authentification MTLS → [[BCEF/2026-07-10 - BCEF Point de Suivi.md]]
- Chaque session AIDA est scopée à **un seul** data product. Protection activée (réglage par défaut) → AIDA refuse tout SQL hors du périmètre de ce DP → [[2026-09-23 - Blocage AIDA Data Product Protection - Catalogue OpenAPI.md]]
- Pour le push-down complet en langage natif, passer par une Polymorphic Table Function (PTF) encapsulée, puis exposer une vue sur cette PTF — jamais la PTF brute aux utilisateurs → [[2026-09-30 - Starburst DataProduct OpenApi.md]]
- Recommandation : construire une couche d'objets métiers (vues) au-dessus des appels API avant tout Data Product → [[2026-09-30 - Starburst DataProduct OpenApi.md]]
- Data Product de démo : `dataproduct/BNPP/CIB/bnpp-cib-fraude-corporate-dp.yaml` → [[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]

## Matrice RACI locale
- Service Offer Manager QaaS : Cyrille Dupuydauby → [[BNPP.md]]
- PA3i Product Owner AIDA POC : Hamza CHTIOUI ; PA3i Solutions Architect : Toan (Khanh-Toan Tran) → [[BNPP.md]]
- CTO AI & IT Innovation (PA3i), négociation licence côté client : Xuan-Son NGUYEN → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- Global CTO Groupe, budget owner de l'extension de licence : Jean-Michel Garcia → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- Lead et implémentation du use case : ITGP STA ; gestion plateforme : ITGP PA3I04 → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- Validation de la licence d'extension (Starburst) : Korbi → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- Data Architect (org Xuan-Son), influenceur migration SAS : Dominique DO → [[BNPP.md]]
- CIB, champion : Joao Manuel Alves (détails [[CIB/_context.md]]) → [[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]]
- AE Starburst : Thierry Salmon-Legagneur ; SA Starburst : Pascal Gasp → [[BNPP.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
[[CIB/2026-10-12 - BNPP CIB Preparation DP avec Joao.md]], [[2026-09-30 - Starburst DataProduct OpenApi.md]], [[BNPP.md]]
