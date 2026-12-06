# Power BI Report Server (PBIRS) — Modes de connexion et blocage DirectQuery avec Starburst

_Recherche du 2026-11-05 — sources : doc Microsoft, Confluence PM Starburst, Slack interne, notes du vault._
_MAJ 2026-11-17 : options D (SSAS, doc Microsoft) et E (PolyBase, retour terrain Pascal) ; § 6 doc Microsoft sources de données Report Server ; § 7 infos internes Glean ; recommandation alignée sur la réponse CA Bank Polska._

## TL;DR
- Sur **PBIRS**, Starburst n'est accessible qu'en **ODBC générique → mode Import** (cache + refresh planifié).
- **DirectQuery impossible** : PBIRS ne charge pas les connecteurs custom Power Query (`.mez`), or le DirectQuery Starburst passe par le connecteur Starburst ; et l'ODBC est en DirectQuery ❌ dans PBIRS.
- **Pas d'OAuth** dans PBIRS → pas de SSO Entra ; l'identité du lecteur n'arrive pas à Starburst (sauf rapports paginés `.rdl` avec Kerberos).
- Microsoft ne fera pas évoluer PBIRS pour de nouveaux connecteurs. Seule voie DirectQuery + SSO : **Power BI Service + Gateway on-prem**.

## 1. Modes de connexion PBIRS
Source : [Microsoft — Power BI report data sources in PBIRS](https://learn.microsoft.com/en-us/power-bi/report-server/data-sources) (MAJ 2025-07).

| Mode | Principe | Starburst |
|---|---|---|
| Import (cached data) | Données copiées dans le .pbix, refresh planifié | ✅ ODBC : cached ✅, scheduled refresh ✅ |
| DirectQuery | Requête SQL à la source à chaque visuel | ❌ ODBC : Live/DirectQuery ❌ |
| Live connection | Connexion à un modèle SSAS/AAS | N/A |

- Sources DirectQuery acceptées par PBIRS (liste fermée) : SQL Server, SSAS, Azure SQL, Azure AS, Synapse, Oracle, PostgreSQL, SAP BW, SAP HANA, Teradata.
- « All data sources in a Power BI Desktop report must support configuring scheduled refresh. »
- « Power BI Report Server doesn't support OAuth-based authentication » (refresh et DirectQuery).
- Auth ODBC pour le refresh : Anonymous, Username/password, Windows.

## 2. Les blocages
1. **Connecteurs custom non supportés** — Confluence [Power BI Report Server](https://starburstdata.atlassian.net/wiki/spaces/PM/pages/4234805250) : on peut publier un .pbix en DirectQuery, mais « Power Query connectors are not available in RS, so reports built with DirectQuery mode won't work ». Les rapports Import créés avec le connecteur Starburst s'affichent, mais leur source ne peut être ni modifiée ni rafraîchie ; seuls les rapports ODBC générique se rafraîchissent.
2. **ODBC = Import uniquement** dans PBIRS (Xuesong Gao, PM, 2025-04-21 : « only ODBC connector/extract is supported »).
3. **Pas d'évolution Microsoft** — Xuesong Gao (2025-11-12) : « Power BI Report Server will not get feature enhancement to support new connectors. » Note BNPP du 2026-05-05 : Microsoft refuse de développer un connecteur Report Server.
4. **Identité** — Confluence [Power BI ODBC Connector](https://starburstdata.atlassian.net/wiki/spaces/PM/pages/4217995317), pour un .pbix ODBC publié :
   - *Anonymous* → compte de service RS ;
   - *Windows* → compte AD fixe saisi dans la source (Kerberos) ;
   - *Basic* → au final, credential du compte de service.
   → Pas de passthrough de l'utilisateur lecteur : BIAC par utilisateur perdu.
   Driver ODBC v3 : SSO Windows annoncé sur PBIRS (Slack, 2025-03).

## 3. Retours terrain
- **Golomt Bank** (2025-11) : rapports DirectQuery publiés sur PBIRS KO, Import OK.
- **ENBD** (2025-03) : ~1 000 rapports PBIRS sur SEP, via driver ODBC Starburst.
- **BNPP** : demandes répétées (Cardif 2025-06 et 2025-09, Prométhée/ITG 2026-05, relance Victor Coustenoble 2026-01 → idée de lister les clients demandeurs pour peser sur Microsoft). Voir [[2026-05-05 Starburst PowerBI RS]].
- **Thales** (2024-09/11) : question refresh PBIRS + test driver ODBC avec Sébastien Gelot.
- **CATS** (~2023) : rebond SQL Server PolyBase vers Starburst testé, pushdown des requêtes vers Starburst non garanti (source : Pascal, 2026-11-17).

## 4. Options à proposer
| Option | DirectQuery | Identité utilisateur dans Starburst | Statut |
|---|---|---|---|
| A. Import + refresh planifié (ODBC) | Non (fraîcheur = dernier refresh) | Non (compte de service / AD fixe) | Supporté — défaut |
| B. Rapports paginés `.rdl` (Report Builder + ODBC) | Requête live à chaque rendu | **Oui** (« Use current Windows user », Kerberos + délégation) | Documenté Confluence ; rapports tabulaires, pas de visuels interactifs |
| C. Power BI Service + Gateway on-prem + connecteur Starburst | **Oui** | **Oui** (SSO) | Supporté ; sort de PBIRS, transit Azure (analyse de risque) |
| D. Rebond SSAS Tabular (Import ODBC depuis Starburst, PBIRS en Live connection) | Live sur SSAS seulement (ODBC = in-memory uniquement, fraîcheur = dernier traitement du modèle) | RLS dans SSAS, pas BIAC (Starburst voit le compte de traitement SSAS) | _Hypothèse, non testée avec Starburst_ |
| E. Rebond SQL Server PolyBase (table externe ODBC → Starburst, PBIRS DirectQuery sur SQL Server) | Techniquement oui | Non (credential PolyBase unique) | Testée (CATS, ~2023) : pushdown non garanti |

**Détail option D (SSAS)** — doc Microsoft :
- SSAS Tabular n'accepte l'ODBC (« ODBC query ») que pour les modèles **in-memory** ; DirectQuery limité à SQL Server / Azure SQL / Synapse, Oracle et Teradata ([Data sources supported in SSAS tabular 1400+](https://learn.microsoft.com/en-us/analysis-services/tabular-models/data-sources-supported-ssas-tabular-1400)). → Pas de DirectQuery jusqu'à Starburst : fraîcheur = dernier traitement (process) du modèle.
- Au traitement, SSAS se connecte à la source avec le compte d'impersonation (compte Windows désigné ou compte de service) ; « Impersonate Current User » ne s'applique qu'au DirectQuery ([Impersonation in SSAS tabular](https://learn.microsoft.com/en-us/analysis-services/tabular-models/impersonation-ssas-tabular)). → Starburst voit ce seul compte.
- Sécurité par utilisateur via les rôles SSAS (membres Windows, row filters DAX, `USERNAME()`) ([Roles in SSAS tabular](https://learn.microsoft.com/en-us/analysis-services/tabular-models/roles-ssas-tabular)). PBIRS : RLS en live connection « assuming Kerberos is configured properly » ([PBIRS data sources](https://learn.microsoft.com/en-us/power-bi/report-server/data-sources)).

**Recommandation** (position au 2026-11-17, reprise dans la réponse à CA Bank Polska) :
- DirectQuery + SSO de bout en bout → C, seule voie (sort de PBIRS).
- PBIRS imposé → A pour les dashboards, B quand l'habilitation par utilisateur est indispensable.
- D (SSAS live) à valider en POC avant toute proposition : live sur SSAS, mais données à la fraîcheur du traitement du modèle.
- E écartée : pushdown non garanti (test CATS ~2023).

## 5. Environnement de test
- Lab EKS (Linux) : pas de PBIRS possible (Windows Server requis).
- Équipe PM : environnement PBIRS (release jan. 2025) sur EC2 eu-central-1 (client PBI Desktop RS, serveur PBIRS, SQL Server backend, SEP Kerberos) — cf. Confluence ci-dessus.

## 6. Doc Microsoft : sources de données Report Server
Source : [Power BI report data sources in Power BI Report Server](https://learn.microsoft.com/en-us/power-bi/report-server/data-sources), ms.date 2025-07-15 (lue en entier le 2026-11-17).
- **Live/DirectQuery ✅** : SQL Server, SQL Server Analysis Services, Azure SQL, Azure Analysis Services, Synapse, Oracle, PostgreSQL, SAP BW, SAP HANA, Teradata. Rien d'autre.
- **ODBC** (et OLE DB) : cached ✅, scheduled refresh ✅, Live/DirectQuery ❌. Auth refresh ODBC : Anonymous, Username/password, Windows.
- « Other data sources available but not listed here » : cached ✅ seulement, ni refresh ni DirectQuery. Denodo, Snowflake, BigQuery, Redshift, Athena, Spark, Impala, Vertica sont dans ce cas (cached seulement, pas de refresh planifié) : aucun de ces moteurs n'a de DirectQuery sur PBIRS, la limite n'est pas propre à Starburst.
- « Some data sources are available in Power BI Desktop that is optimized for use with Power BI Report Server, but they aren't supported when published to Power BI Report Server. »
- « All data sources in a Power BI Desktop report must support configuring scheduled refresh. »
- **Connecteurs custom (`.mez`)** : la page ne les mentionne pas. Leur non-support vient de Confluence PM (§ 2.1).
- **Auth** : pas d'OAuth, ni pour le refresh ni pour le DirectQuery. En DirectQuery/live, SQL Server et SSAS acceptent Username/password, Windows et **Integrated Windows**.
- **RLS** : « Row-level security configured at the data source should work for certain DirectQuery (SQL Server, Azure SQL Database, Oracle, and Teradata) and live connections assuming Kerberos is configured properly ».
- Les rapports DirectQuery doivent inclure « Encrypt=True;TrustServerCertificate=True » dans la chaîne de connexion, ou PBIRS doit définir la variable `PBI_SQL_TRUSTED_SERVERS`.
- Les rapports paginés `.rdl` ont leur propre liste de sources ([Data Sources Supported by Reporting Services](https://learn.microsoft.com/en-us/sql/reporting-services/report-data/data-sources-supported-by-reporting-services-ssrs)).

## 7. Infos internes Starburst (Glean, 2026-11-17)
Clients anonymisés.
- **Impersonation impossible via ODBC sur PBIRS** — Jira [ENG-1508](https://starburstdata.atlassian.net/browse/ENG-1508) « Power BI Report Server (User Impersonation) » (créé 2022-03, statut Won't Do) : « impersonation only works with special data sources, e.g. SQL Server, Analysis Service, not generic ODBC » ; pas de moyen sûr de passer le nom de l'utilisateur web au driver ODBC.
- **Paramètre ODBC d'impersonation** — Jira [ENG-1383](https://starburstdata.atlassian.net/browse/ENG-1383) (Done, demandé par plusieurs clients) : conclusion « Starburst-side impersonation is impossible » depuis PBIRS ; avec l'auth Windows, RS se connecte avec le compte Windows saisi dans la source. Bug Kerberos/impersonation du driver ODBC v2 corrigé en v3.
- **Auth par utilisateur sur PBIRS** — idée [PI-779](https://starburstdata.atlassian.net/browse/PI-779) (créée 2024-05 pour un client, statut Parking lot, P4) : pas planifiée.
- **Spike PBIRS** — Jira [O30-749](https://starburstdata.atlassian.net/browse/O30-749) (2025-04 → 2026-01, Done) : seul le mode Import fonctionne, pas de SSO ; refresh via ODBC uniquement (anonymous, basic, Windows user/password).
- **SSAS + ODBC (option D)** :
  - Case support [ODBC v2.2.0.1002 - Data Corruption Issue](https://starburstdata.lightning.force.com/lightning/r/Case/500VK00000O4HFnYAN/view) (2025-01) : régression v2.2 sur la longueur des colonnes → chaînes tronquées dans SSAS ; version retirée du téléchargement, retour à v2.1. À vérifier côté version de driver si SSAS est retenu.
  - Slack #starburst-business-intelligence ([fil 2026-04](https://starburstdata.slack.com/archives/C034TNDQW56/p1776955669138529)) : un client charge des modèles SSAS Tabular depuis SEP via ODBC v3. Points remontés : `SELECT version(), current_user` exécuté à chaque connexion (correctif O30-738, planifié sprint juin 2026) et erreurs SEP (ex. « Too many queued queries ») non remontées à l'application (O30-1096).
- **Driver** : doc Starburst Power BI, « Version 3 is strongly recommended; version 2 must be 2.0.15.1021 or newer ».
- **Feuille de route** : une opportunité Salesforce d'un prospect (2026-11) indique que le DirectQuery PBIRS serait « on the roadmap for February ». **Non confirmé par le produit**, et en contradiction avec la position PM (§ 2.3). Aucune page produit ou Jira ne le mentionne.

## Sources
- Microsoft : https://learn.microsoft.com/en-us/power-bi/report-server/data-sources
- Microsoft SSAS : https://learn.microsoft.com/en-us/analysis-services/tabular-models/data-sources-supported-ssas-tabular-1400, https://learn.microsoft.com/en-us/analysis-services/tabular-models/impersonation-ssas-tabular, https://learn.microsoft.com/en-us/analysis-services/tabular-models/roles-ssas-tabular
- Retour terrain PolyBase CATS : Pascal, 2026-11-17
- Jira : [ENG-1508](https://starburstdata.atlassian.net/browse/ENG-1508), [ENG-1383](https://starburstdata.atlassian.net/browse/ENG-1383), [PI-779](https://starburstdata.atlassian.net/browse/PI-779), [O30-749](https://starburstdata.atlassian.net/browse/O30-749)
- Confluence PM : [Power BI Integration](https://starburstdata.atlassian.net/wiki/spaces/PM/pages/2722070615), [Power BI Report Server](https://starburstdata.atlassian.net/wiki/spaces/PM/pages/4234805250), [Power BI ODBC Connector](https://starburstdata.atlassian.net/wiki/spaces/PM/pages/4217995317)
- Slack : [fil PBIRS 2025-02 → 2026-01](https://starburstdata.slack.com/archives/C01393YD2D6/p1738790148770989), [fil BNPP PBIRS 2025-04](https://starburstdata.slack.com/archives/C03A62WENHE/p1745270138420009?thread_ts=1744625643.275569&cid=C03A62WENHE)
- Doc Starburst : https://docs.starburst.io/clients/powerbi.html
- Vault : `account/BNPP/archive/ITG FRESH/2026-05-05 Starburst PowerBI RS.md`
