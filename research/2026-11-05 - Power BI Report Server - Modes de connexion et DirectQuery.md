# Power BI Report Server (PBIRS) — Modes de connexion et blocage DirectQuery avec Starburst

_Recherche du 2026-11-05 — sources : doc Microsoft, Confluence PM Starburst, Slack interne, notes du vault._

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

## 4. Options à proposer
| Option | DirectQuery | Identité utilisateur dans Starburst | Statut |
|---|---|---|---|
| A. Import + refresh planifié (ODBC) | Non (fraîcheur = dernier refresh) | Non (compte de service / AD fixe) | Supporté — défaut |
| B. Rapports paginés `.rdl` (Report Builder + ODBC) | Requête live à chaque rendu | **Oui** (« Use current Windows user », Kerberos + délégation) | Documenté Confluence ; rapports tabulaires, pas de visuels interactifs |
| C. Power BI Service + Gateway on-prem + connecteur Starburst | **Oui** | **Oui** (SSO) | Supporté ; sort de PBIRS, transit Azure (analyse de risque) |
| D. Rebond SSAS Tabular (Import ODBC depuis Starburst, PBIRS en Live connection) | Live sur SSAS seulement | RLS dans SSAS, pas BIAC | _Hypothèse, non testée_ |
| E. Rebond SQL Server PolyBase (table externe ODBC → Starburst, PBIRS DirectQuery sur SQL Server) | Techniquement oui | Non (credential PolyBase unique) | _Hypothèse, non testée_ ; pushdown limité |

**Recommandation** : DirectQuery + SSO → C. Si on-prem imposé → A pour les dashboards, B quand l'habilitation par utilisateur est indispensable. D/E à valider en POC avant toute proposition.

## 5. Environnement de test
- Lab EKS (Linux) : pas de PBIRS possible (Windows Server requis).
- Équipe PM : environnement PBIRS (release jan. 2025) sur EC2 eu-central-1 (client PBI Desktop RS, serveur PBIRS, SQL Server backend, SEP Kerberos) — cf. Confluence ci-dessus.

## Sources
- Microsoft : https://learn.microsoft.com/en-us/power-bi/report-server/data-sources
- Confluence PM : [Power BI Integration](https://starburstdata.atlassian.net/wiki/spaces/PM/pages/2722070615), [Power BI Report Server](https://starburstdata.atlassian.net/wiki/spaces/PM/pages/4234805250), [Power BI ODBC Connector](https://starburstdata.atlassian.net/wiki/spaces/PM/pages/4217995317)
- Slack : [fil PBIRS 2025-02 → 2026-01](https://starburstdata.slack.com/archives/C01393YD2D6/p1738790148770989), [fil BNPP PBIRS 2025-04](https://starburstdata.slack.com/archives/C03A62WENHE/p1745270138420009?thread_ts=1744625643.275569&cid=C03A62WENHE)
- Doc Starburst : https://docs.starburst.io/clients/powerbi.html
- Vault : `account/BNPP/archive/ITG FRESH/2026-05-05 Starburst PowerBI RS.md`
