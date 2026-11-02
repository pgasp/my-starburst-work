# BNPP — Context
_Consolidé : 2026-09-28 — 45 fichiers traités_

## Résumé Exécutif
BNPP est un compte actif (ARR $550,710, fin de contrat 29 nov. 2027) avec un double front stratégique : PA3i (technical win AIDA acquis en sept. 2026, licence PoC étendue jusqu'au 23 octobre 2026 pour convertir en business win côté IT Asset Management) et un risque de churn confirmé sur Fortis (bascule vers Denodo). Plusieurs points bloquants techniques restent ouverts (support TLS sur le connecteur Generic JDBC, ETL Mutu Informatica PowerCenter chez Cardif). _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : ✅ Abonnement actif → [[BNPP.md]]
- **Type de licence** : Starburst Enterprise Platform (SEP) → [[BNPP.md]]
- **ARR** : $550,710 → [[BNPP.md]]
- **TCV** : $1,652,130 → [[BNPP.md]]
- **Durée** : 36 mois — Fin : 29 nov. 2027 → [[BNPP.md]]
- **SFDC** : [BNP Paribas - Renewal 11/30/2024](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK000000jHnxYAE/view) → [[BNPP.md]]

## Dernière interaction
- 2026-09-24 — [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- "**Pascal** — 🔴 Accompagner ITGP STA / PA3i sur les deux chantiers de l'extension (OpenAPI ServiceNow + Jira, scoping ACL utilisateur via MCP) — fenêtre de 1 mois, licence expirant le **23 octobre 2026**"

## Open Action Items
- [ ] **Pascal** — Organiser une session avec Abdou / Hamza / Toan pour clarifier le besoin exact derrière la demande de croisement DP + catalogue OpenAPI → [[2026-09-23 - Blocage AIDA Data Product Protection - Catalogue OpenAPI.md]]
- [ ] **Pascal** — Une fois le besoin clarifié, évaluer DP composite vs désactivation Data Product Protection comme solution → [[2026-09-23 - Blocage AIDA Data Product Protection - Catalogue OpenAPI.md]]
- [ ] **Pascal** — Vérifier avec Product/Eng le calendrier réel de RM-1050 (Multiple Data Products) avant de s'appuyer dessus dans une réponse client → [[2026-09-23 - Blocage AIDA Data Product Protection - Catalogue OpenAPI.md]]
- [ ] **CIB** — Revenir vers Starburst avec questions complémentaires et/ou proposition de prochaines étapes → [[CIB/2026-07-06 - BNPP CIB Starburst Presentation.md]]
- [ ] **Pascal** — Suivre avec Thierry si pas de retour CIB d'ici 2 semaines → [[CIB/2026-07-06 - BNPP CIB Starburst Presentation.md]]

## Points de blocage
- **Pascal** — Vérifier le statut réel du support TLS sur le connecteur Generic JDBC (bloquant à l'origine du contournement OpenAPI) — roadmap produit / version cible → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- Enjeu politique PA3i : Hamza et Toan veulent rester le point d'entrée unique entre Starburst et l'équipe métier de Manu — risque identifié si le client enchaîne plusieurs agents sans fédération réelle via Starburst → [[2026-09-17 - Prolongation du PoC Starburst et Stratégie de Licences.md]]
- TigerGraph : mentionné comme point bloquant passé ("l'histoire avec le Tiger Graph qui était coincé") — cohérent avec l'abandon déjà noté le 2026-08-05 (pas d'API REST exposée) → [[2026-09-17 - Prolongation du PoC Starburst et Stratégie de Licences.md]]
- Signal de risque : Son évoque la possibilité d'utiliser Trino open source si la valeur ajoutée de SEP n'est pas démontrée → [[2026-09-01 - Meeting Prep - Call Son BVA One-Pager.md]]
- Risque de contagion : si d'autres entités adoptent le discours "Denodo plus user-friendly", l'expansion groupe est menacée → [[BNPP.md]]
- Bloquant : alignement avec **Dizem** sur le bon niveau organisationnel pour déployer les data products (IADS) → [[BNPP.md]]
- Deuxième blocage découvert en fin de session : le driver TigerGraph n'implémente pas les méthodes `DatabaseMetadata` → potentiel dead end pour une intégration complète → [[2026-07-22 - Workshop POC AIDA - Connecteur TigerGraph PA3i.md]]
- **Risque explicite** (Cardif) : si aucune solution d'ici la rentrée → le projet abandonnera la CTDF et reviendra à une alimentation directe SECOIA–Maestro → [[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]]
- ETL Mutu Informatica PowerCenter — Bloquant 🔴 → [[CARDIF/2026-07-22 - Atelier Optimisation Requêtes Starburst Insights.md]]
- Cloud Management access activation, upgrade HMS et mise à jour du cache : en attente de réponse PA3i → [[BCEF/2026-07-10 - BCEF Point de Suivi.md]]

## Milestones
- **Échéance licence** : 23 octobre 2026 (accordée par Korbi suite à la demande de Thierry du 18/09) → [[2026-09-24 - Extension PoC Starburst AI PA3i.md]]
- Next Steps : Frame the test scenarios for both extension workstreams with Hamza and Toan so success criteria are agreed up front, not at the deadline → [[2026-09-24 - Homerun Update POC AIDA.md]]
- **Targeted Next Steps** : ROI review to be build with real BNPP numbers → [[2026-09-08 - Prep Sheet Justin Borgman x Son.md]]
- Fenêtre de décision Son mise à jour : mi-sept – fin déc. 2026 → [[2026-09-08 - Prep Sheet Justin Borgman x Son.md]]
- BCEF : Phase critique, 15+ applications onboardées simultanément, deadlines métier fermes (programme Martec) → [[BNPP.md]]
- **Pascal** — deadline licence 23 oct. 2026 sur l'accompagnement ITGP STA / PA3i → [[BNPP.md]]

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

## Matrice RACI locale
- Service Offer Manager QaaS : Cyrille Dupuydauby → [[BNPP.md]]
- PA3i Product Owner AIDA POC : Hamza CHTIOUI → [[BNPP.md]]
- PA3i Solutions Architect : Toan (Khanh-Toan Tran) → [[BNPP.md]]
- CTO AI & IT Innovation (PA3i) : Xuan-Son NGUYEN → [[BNPP.md]]
- Data Architect (org Xuan-Son), influenceur migration SAS : Dominique DO → [[BNPP.md]]
- AE Starburst : Thierry Salmon-Legagneur → [[BNPP.md]]
- SA Starburst : Pascal Gasp → [[BNPP.md]]
_(synthèse générée — à vérifier, si non vide)_

## Fichiers récents (30j)
[[2026-09-08 - Prep Sheet Justin Borgman x Son.md]], [[2026-09-14 - Meeting Justin Borgman x Son.md]], [[2026-09-17 - Prolongation du PoC Starburst et Stratégie de Licences.md]], [[2026-09-23 - Blocage AIDA Data Product Protection - Catalogue OpenAPI.md]], [[2026-09-24 - Extension PoC Starburst AI PA3i.md]], [[2026-09-24 - Homerun Update POC AIDA.md]], [[CARDIF/2026-09-07 - Kickoff PS Performance PyStarburst.md]]
