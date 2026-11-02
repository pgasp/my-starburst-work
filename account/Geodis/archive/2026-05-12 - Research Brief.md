# Research Brief — Geodis
_Généré le : 2026-05-12_

## Synthèse rapide
Geodis est un client sain ($179K ARR, renouvellement mars 2028) avec 60+ Data Products en production et une direction fortement engagée sur l'IA depuis l'AI Day de novembre 2025. Le risque principal est technique : le bug KEDA (scaling production) est escaladé depuis mars 2026 sans réponse Engineering, ce qui fragilise la relation avec Hicham. L'opportunité immédiate est de débloquer KEDA + Databricks/Iceberg et de capitaliser sur la dynamique AI pour qualifier AIDA.

---

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Statut** | ✅ Abonnement actif |
| **ARR** | $179,155 |
| **TCV** | $537,465 |
| **Renouvellement** | Mars 2028 |
| **Produit évalué** | SEP on-prem |
| **Dernière réunion** | 2026-04-22 (workshop) |
| **AE** | Christophe Xavier |

> Opportunité renewal ouverte : [Geodis Renewal](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000GKryEYAT/view) — S2 Scope, pipeline ouvert.

---

## Contacts clés

| Nom | Rôle | Notes |
|---|---|---|
| **Hicham GUELAI** | Data/IT Tech Lead | Contact opérationnel principal — hicham.guelai.ext@geodis.com |
| **Delio AMATO** | Data | Présent sur les sessions on-site — delio.amato@geodis.com |
| **Antoine THORIN** | Data | Inclus sur Starburst AI |
| **Tanguy REMY** | Data | Inclus sur Starburst AI |
| **WW VP Architecture** | Sponsor stratégique | Identifié post-AI Day — nom à confirmer |
| Christophe Xavier | AE Starburst | Account Owner |
| Pascal Gasp | SA Starburst | — |
| Saravanan Prasadh | Onboarding Engineer Starburst | Support technique actif |
| Wojciech Biela | Engineering Starburst | Support Privacera case 21489 |

---

## Ce qu'on sait (interne)

### Appels récents (Chorus)

- **2026-04-22** — Workshop Starburst/Geodis (Christophe, Pascal, Saravanan, Hicham) :
  - **Databricks Iceberg / Unity Catalog** : crash à la création de tables (conflit propriétés de compression) — Geodis juge le support Starburst insuffisant, risque concurrentiel si non résolu
  - **Migration Trino Gateway → Starburst Portal** : validation OAuth, auth multi-cluster, routing UI, règles d'exclusion — limitation : token pass-through OAuth vers Databricks non supporté
  - Multi-cluster : besoin single URL, meilleur web UI via gateway, synchronisation des politiques

- **2026-04-17** — Pascal repropose un point à Hicham, le connecte avec Saravanan pendant ses congés

### Activité CRM (SFDC via Glean)

- Support case ouvert (17 avril 2026) : **Object Storage Connector** — assigné à Kartik Agarwal (Customer Support), tag Jira_Escalated, env. Dev
- KEDA ([PI-1466](https://starburstdata.atlassian.net/browse/PI-1466)) : **rejeté par Product — "For Later Consideration" P4** (5 mai 2026). Daniel Codeluppi (PM) confirme que le cas scale-down avec tasks actives ne rentre pas dans le roadmap actuel. FTE non applicable (overhead BI confirmé par Pascal). Seul workaround non exploré : augmenter `gracefulShutdownExpirationTime`
- Case 21489 (Privacera/Ranger externe) : ouvert fév. 2026, Wojciech Biela en copie
- Bug Portal Query Editor : logout immédiat signalé par Saravanan avr. 2026 — workaround DBeaver
- Expansions passées : Amesia Expand + Data Products → Closed Lost / Auto-disqualified

### Actions ouvertes

- [x] **Pascal** — Communiquer à Hicham la décision Product sur KEDA (PI-1466 "For Later Consideration", pas de roadmap) — proposer le workaround `gracefulShutdownExpirationTime` ✅ 12 mai 2026
- [ ] **Pascal** — Poster note interne sur Case #22318 dans SFDC (ENG-3816 In Review, pas de FR) + informer Hicham du timeline H1 FY27 🔴
- [ ] **Pascal** — Reporter case #22318 à Korbi au prochain 1:1 : investigation complète menée (3 threads Slack + Jira), ENG-3816 In Review sprint Connectors 2026-04-29, pas de FR nécessaire, note interne postée sur le case 🟡
- [x] **Pascal** — Iceberg V3 livré depuis novembre 2025 ✅
- [x] **Pascal** — Suivre case 21489 Privacera avec Wojciech 🟡
- [ ] **Christophe** — Identifier et recontacter WW VP Architecture post-AI Day 🟡
- [ ] **Pascal + Christophe** — Qualifier opportunité AIDA sur les 60 Data Products 🟡

---

## Intel externe (Web)

### Signaux marché

- **Data Mesh adopté** : Geodis a officiellement adopté le principe Data Mesh — 20+ Data Products planifiés sur 6 domaines pour 2026. Aligne parfaitement avec le positionnement Starburst sur la fédération et les Data Products ([GEODIS blog](https://geodis.com/us-en/blog/technology-automation/how-geodis-redefining-their-data-practices-build-future-logistics))
- **3,5% du CA en tech** : investissement tech significatif en 2024 — signal de maturité et de capacité budgétaire ([Global Trade Mag](https://www.globaltrademag.com/driving-the-future-geodis-strategic-vision-for-sustainable-logistics-by-2027/))
- **FlyExpress lancé mai 2026** : nouveau service livraison next-day — signal de croissance et de besoin accru en data temps réel ([CEP Research](https://www.cep-research.com/2026/05/11/geodis-launches-flyexpress-for-next-day-deliveries/))
- **Stack Cloudera** : Geodis utilise Cloudera Public Cloud en parallèle — contexte à surveiller pour la cohérence avec SEP on-prem ([Cloudera](https://www.cloudera.com/customers/geodis.html))

### Recrutement

- Pas de signal de recrutement data spécifique identifié — Geodis internalise fortement (AI Day avec 100 collaborateurs internes)

---

## Plateforme Geodis

| Dimension | Détail |
|---|---|
| Produit | SEP on-prem (OpenShift/Azure) |
| Sécurité | Ranger Cloudera externe (Privacera) |
| Stack data | Kafka + Confluent Cloud, NiFi, DataHub, MongoDB Atlas, Spark, Hive, Flink, Dataiku |
| BI | Power BI, Qlik Sense |
| Data Products | ~60 en production (fort candidat AIDA) |

---

## Signaux de qualification

| Signal | Statut |
|---|---|
| Budget identifié | ✅ Contrat actif $179K — renouvellement mars 2028 |
| Champion technique | ✅ Hicham Guelai |
| Sponsor stratégique | ❓ WW VP Architecture identifié post-AI Day — nom à confirmer |
| Cas d'usage défini | ✅ 60 Data Products, AIDA qualifié, Data Mesh en cours |
| Timeline expansion | ❓ Pas d'opportunité expansion ouverte active |
| Compétition | Cloudera (stack parallèle), Databricks (Unity Catalog en test) |

---

## Prochaine action recommandée

**Action :** Communiquer la décision KEDA à Hicham — pas de fix sur le roadmap (PI-1466 For Later Consideration P4), proposer le test de `gracefulShutdownExpirationTime` comme workaround intermédiaire
**Avec :** Hicham Guelai, Christophe Xavier
**Accroche :** Être transparent sur la décision Product, proposer le workaround non encore testé, et maintenir la relation en avançant sur les autres sujets (Databricks/Iceberg, AIDA).

> Ensuite : qualifier AIDA sur les 60 Data Products — le WW VP Architecture post-AI Day est la porte d'entrée pour une conversation expansion.

---

## Sources

- Fiche locale : `Geodis.md` + `2026-05-06 - Status Geodis.md`
- Glean Chorus : Workshop 22 avr. 2026, KEDA thread mars 2026
- Glean SFDC : Renewal opportunity, support cases
- Web : GEODIS blog, Global Trade Mag, CEP Research, Cloudera
