# Research Brief — Millennium BCP
_Généré le : 2026-09-17_

## Synthèse rapide
Millennium BCP (Banco Comercial Português) est un **client Enterprise actif** depuis 2021, pas un prospect — AE Christophe Xavier, SA principal Victor Coustenoble. Renewal + Expansion signé le 29/07/2026 (~$160K/an, TCV $480K/3 ans). Risques ouverts : upgrade sécurité Apache Ranger, pushdown SingleStore non résolu, connecteur SAS fragile (contournement vers Databricks/Python), et une revue d'architecture en cours avec Deloitte qui orientera la suite. Prochaine action recommandée : clarifier avec Christophe/Victor si ce compte doit être repris par toi avant toute action supplémentaire.

## Statut SFDC
| Champ | Valeur |
|---|---|
| **Statut** | ✅ Client actif — Renewal + Expansion gagné 2026-07-29 |
| **ARR** | ~$160K/an (Net ACV expansion : $48K ; TCV $480K sur 3 ans) |
| **Renouvellement** | ~2029-07-29 (contrat 3 ans signé 29/07/2026) |
| **Produit évalué** | SEP, ODBC — stack client : Azure AKS, SingleStore, Databricks, SAS, Kafka, SQL Server, DB2, Power BI, OpenMetadata |
| **Dernière réunion** | Renewal win communiqué le 2026-07-29 ; cas support actif "PostgreSQL 18 compatibility" clos en sept. 2026 |
| **AE** | Christophe Xavier (SA principal : Victor Coustenoble) |

## Contacts clés
| Nom | Rôle | Notes |
|---|---|---|
| Abel Mascarenhas | IT Architect, lead projet transformation | Champion technique principal, contact support/sécurité |
| Nuno Ricardo Reis Gonçalves | Head of transformation/data/architecture, reporte au CIO | Stakeholder senior |
| Ricardo Cardinhos | Field/infra engineer | Gère la plateforme Trino/Starburst, travaille avec LinkRedGlue |
| Gonçalo Cruz | — | Upgrades, auth Power BI, opérations plateforme |
| Martim Grosner | LinkRedGlue (partenaire intégrateur) | A relancé la question de compatibilité PostgreSQL |
| Christophe Xavier | AE Starburst | christophe.xavier@starburstdata.com |
| Victor Coustenoble | SA principal Starburst | — |

## Ce qu'on sait (interne)

### Activité CRM (SFDC via Glean)
- Compte SFDC "Millennium BCP" (Enterprise, Global 2000) — Owner Christophe Xavier, dernière mise à jour 2026-09-17
- Opportunité "Millennium BCP FY27Q2 Renewal" — Renewal + Expansion, gagné 29/07/2026, Net ACV $48,000, TCV $480,000, Produit SEP
- Cas support "PostgreSQL Version compatibility" — résolu
- Cas support "Security" (Apache Ranger) — reste **ouvert**, priorité haute (upgrade Ranger 2.8/2.9 avant LTS de novembre)
- Jira product idea PI-1822 "[Millennium] More pushdown capabilities in SingleStore connector" — non résolu, en triage TNT
- Jira RM-1282 "[Citi-CTS, Orange] Upgrade Ranger to 2.8 release" — lié au besoin Millennium

### Contexte (Google Drive — notes Victor Coustenoble/Gregory Tonks, 2025-2026)
- Client historique (3-4 ans), 2 QBRs déjà tenues, "assez exigeants"
- Plus grande banque commerciale du Portugal, en pleine transformation digitale — sortie des mainframes vers une nouvelle plateforme data où Starburst/Trino joue un rôle de virtualisation central
- Défis SingleStore : besoin de pushdown pour éviter les contournements applicatifs
- Connecteur SAS : difficulté de création automatique de schémas via le driver JDBC SAS — les équipes contournent vers Databricks/Python
- Intérêt AI/QRY (text-to-SQL) démontré via une démo PUE — bloqué en attente d'un jeu de données de test
- Revue d'architecture en cours avec **Deloitte** — orientera la prochaine phase d'adoption Starburst

### Actions ouvertes
- [ ] Résoudre l'upgrade Apache Ranger (2.8/2.9) avant la LTS de novembre — sécurité, priorité haute
- [ ] Faire avancer PI-1822 (pushdown SingleStore) — risque de contournement de Starburst si non traité
- [ ] Sécuriser/finaliser le connecteur SAS (ou solution PS dédiée) — risque d'adoption majeur
- [ ] Suivre l'issue de la revue d'architecture Deloitte
- [ ] Renforcer l'engagement au-delà d'Abel — vers l'organisation CIO/CDO (signal CRM "cold/neutral", pas d'implication direction récente)

## Intel externe (Web)

### Signaux marché
- Résultats financiers solides : bénéfice net semestriel 2026 en hausse de +12,7% (€565,8M) ; T1 2026 +26% — bonne santé financière du groupe, budget IT probablement non contraint
- Forte orientation cloud-native/plateforme : usage de Radius (CNCF), migration vers Crossplane (SLA infra passé de 8 jours à 8 minutes), Kubernetes multi-région (k8gb) — culture technique mature, alignée avec l'approche Starburst
- Aucun signal spécifique trouvé sur un projet Starburst public ou une actualité 2026 directement liée à la donnée/analytics

### Recrutement
- Non recherché (hors périmètre de cette recherche — à faire si utile pour qualifier des postes data ouverts)

## Signaux de qualification
| Signal | Statut |
|---|---|
| Budget identifié | ✅ (renewal + expansion déjà signés) |
| Champion technique | ✅ Abel Mascarenhas |
| Cas d'usage défini | ✅ Fédération/virtualisation (SAS, Azure data lake, SingleStore) |
| Timeline | ✅ Ranger avant LTS nov. 2026 ; SAS/SingleStore en cours |
| Compétition | Databricks (complémentaire mais capte des workloads via contournement), Deloitte (revue d'architecture externe en cours) |

## Prochaine action recommandée
**Action :** Clarifier avec Christophe Xavier / Victor Coustenoble si ce compte doit être repris par toi (Pascal) — avant toute autre action, car ils sont AE/SA de dossier actuellement.
**Avec :** Christophe Xavier (AE), Victor Coustenoble (SA)
**Accroche :** Si reprise confirmée — prioriser l'upgrade Ranger (sécurité, deadline LTS nov.) et le pushdown SingleStore, les deux points bloquants les plus urgents identifiés.

## Sources
- Fiche locale (`Millennium bcp.md`, créée aujourd'hui, vide avant cette recherche)
- Glean search : "Millennium bcp Chorus", "Millennium bcp Salesforce", "Millennium bcp Starburst"
- Glean chat : synthèse compte
- Web : recherche presse/tech 2026
