# Millennium bcp — Context
_Consolidé : 2026-11-10 — 3 fichiers traités_

## Résumé Exécutif
La fiche compte Millennium bcp n'est pas renseignée (champs SFDC « à compléter »), aucune donnée de pipeline n'est donc reprise. La dernière note (17/09) porte sur le wrapper JDBC SAS (PI-1668), sans compte rendu d'interaction client. Les blocages relevés concernent l'upgrade Apache Ranger avant la LTS de novembre, le pushdown SingleStore et la fragilité du connecteur SAS. _(synthèse générée — à vérifier)_

## Pipeline
- **Stage** : _aucune donnée trouvée_ (fiche non renseignée) → [[Millennium bcp.md]]
- **ARR** : _aucune donnée trouvée_ → [[Millennium bcp.md]]
- **Close date** : _aucune donnée trouvée_ → [[Millennium bcp.md]]
- **Opportunité** : _aucune donnée trouvée_ → [[Millennium bcp.md]]

## Dernière interaction
- 2026-09-17 — [[2026-09-17 - SAS JDBC Wrapper (PI-1668).md]]
- _aucune donnée trouvée_ (pas de section Action Items / Meeting Summary)

## Open Action Items
- [ ] Résoudre l'upgrade Apache Ranger (2.8/2.9) avant la LTS de novembre — sécurité, priorité haute → [[2026-09-17 - Research Brief.md]]
- [ ] Faire avancer PI-1822 (pushdown SingleStore) — risque de contournement de Starburst si non traité → [[2026-09-17 - Research Brief.md]]
- [ ] Sécuriser/finaliser le connecteur SAS (ou solution PS dédiée) — risque d'adoption majeur → [[2026-09-17 - Research Brief.md]]
- [ ] Suivre l'issue de la revue d'architecture Deloitte → [[2026-09-17 - Research Brief.md]]
- [ ] Renforcer l'engagement au-delà d'Abel — vers l'organisation CIO/CDO (signal CRM "cold/neutral", pas d'implication direction récente) → [[2026-09-17 - Research Brief.md]]

## Points de blocage
- Millennium BCP (Banco Comercial Português) est un **client Enterprise actif** depuis 2021, pas un prospect — AE Christophe Xavier, SA principal Victor Coustenoble. Renewal + Expansion signé le 29/07/2026 (~$160K/an, TCV $480K/3 ans). Risques ouverts : upgrade sécurité Apache Ranger, pushdown SingleStore non résolu, connecteur SAS fragile (contournement vers Databricks/Python), et une revue d'architecture en cours avec Deloitte qui orientera la suite. Prochaine action recommandée : clarifier avec Christophe/Victor si ce compte doit être repris par toi avant toute action supplémentaire. → [[2026-09-17 - Research Brief.md]]
- Intérêt AI/QRY (text-to-SQL) démontré via une démo PUE — bloqué en attente d'un jeu de données de test → [[2026-09-17 - Research Brief.md]]
- Faire avancer PI-1822 (pushdown SingleStore) — risque de contournement de Starburst si non traité → [[2026-09-17 - Research Brief.md]]
- Sécuriser/finaliser le connecteur SAS (ou solution PS dédiée) — risque d'adoption majeur → [[2026-09-17 - Research Brief.md]]
- **Accroche :** Si reprise confirmée — prioriser l'upgrade Ranger (sécurité, deadline LTS nov.) et le pushdown SingleStore, les deux points bloquants les plus urgents identifiés. → [[2026-09-17 - Research Brief.md]]

## Milestones
- | **Renouvellement** | ~2029-07-29 (contrat 3 ans signé 29/07/2026) | → [[2026-09-17 - Research Brief.md]]
- **Accroche :** Si reprise confirmée — prioriser l'upgrade Ranger (sécurité, deadline LTS nov.) et le pushdown SingleStore, les deux points bloquants les plus urgents identifiés. → [[2026-09-17 - Research Brief.md]]
- Construire un **wrapper JDBC** (pas un connecteur natif) — même logique que le wrapper Informix chez IMSA avant le connecteur natif `trino-informix`. Justification : le problème ici est une discordance de découverte de schéma (`getSchemas()` vs `getCatalogs()`), pas un manque de pushdown — un wrapper léger suffit probablement, pas besoin d'un connecteur complet (que Produit a déjà écarté pour Q3). → [[2026-09-17 - SAS JDBC Wrapper (PI-1668).md]]

## Stack Technique
- Millennium veut connecter Starburst à son SAS IOM Server via le driver JDBC officiel SAS (`com.sas.rio.MVADriver`). Ça fonctionne dans DBeaver (les librefs apparaissent comme schémas), mais pas via le connecteur Generic JDBC de Starburst (aucun schéma remonté). Jira : [PI-1668](https://starburstdata.atlassian.net/browse/PI-1668) — reporter Victor Coustenoble, assignee Ahmed Niyaz, statut PM Triage / P4, non priorisé Q3. → [[2026-09-17 - SAS JDBC Wrapper (PI-1668).md]]
- **Statut** : v0.1.0 — Phase 1 uniquement (tracer transparent, aucun changement de comportement). Point d'extension scaffoldé (`MetadataFixInvocationHandler`, propriété `sas.wrapper.schemaSource=catalogs`) pour le futur fix, **non implémenté** tant que l'hypothèse getSchemas→getCatalogs n'est pas confirmée sur un vrai environnement SAS IOM. → [[2026-09-17 - SAS JDBC Wrapper (PI-1668).md]]
- 4. Si besoin, déployer le même jar dans le catalogue Generic JDBC SEP (remplacer `generic-jdbc.driver-class`) pour comparer avec la séquence qui échoue → [[2026-09-17 - SAS JDBC Wrapper (PI-1668).md]]
- | **Produit évalué** | SEP, ODBC — stack client : Azure AKS, SingleStore, Databricks, SAS, Kafka, SQL Server, DB2, Power BI, OpenMetadata | → [[2026-09-17 - Research Brief.md]]
- Plus grande banque commerciale du Portugal, en pleine transformation digitale — sortie des mainframes vers une nouvelle plateforme data où Starburst/Trino joue un rôle de virtualisation central → [[2026-09-17 - Research Brief.md]]
- Connecteur SAS : difficulté de création automatique de schémas via le driver JDBC SAS — les équipes contournent vers Databricks/Python → [[2026-09-17 - Research Brief.md]]
- Jira product idea PI-1822 "[Millennium] More pushdown capabilities in SingleStore connector" — non résolu, en triage TNT → [[2026-09-17 - Research Brief.md]]

## Matrice RACI locale
- AE Starburst : Christophe Xavier — SA principal Starburst : Victor Coustenoble → [[2026-09-17 - Research Brief.md]]
- IT Architect, lead projet transformation (champion technique principal) : Abel Mascarenhas — Head of transformation/data/architecture : Nuno Ricardo Reis Gonçalves — plateforme Trino/Starburst : Ricardo Cardinhos — partenaire intégrateur LinkRedGlue : Martim Grosner → [[2026-09-17 - Research Brief.md]]
- PI-1668 : reporter Victor Coustenoble, assignee Ahmed Niyaz → [[2026-09-17 - SAS JDBC Wrapper (PI-1668).md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
_aucune donnée trouvée_
