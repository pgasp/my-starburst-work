# Récapitulatif complet POC Starburst — IMSA

_Document de restitution — Juin–Août 2026_

---

## Infrastructure & Cluster

| Élément | Valeur |
|---|---|
| Déploiement | On-prem Kubernetes (cluster K8s de prod) |
| Nœuds POC | 1 coordinateur + 2 workers — 8 vCPU, 12 vCPU allouable |
| Accès réseau | Tous flux ouverts — aucun blocage réseau |
| DNS/TLS | HTTP OK — certificat HTTPS auto-signé utilisé pendant le POC |
| S3 + catalogue Starburst | ✅ Opérationnel dès la semaine du 23 juin |

---

## 1. Connecteur Informix

**Source prioritaire absolue** — cas d'usage : AIELs WinDev (ODBC/JDBC), remplacement futur de l'InfoCentre.

### Approches testées

| Approche | Résultat | Cause |
|---|---|---|
| Driver IBM generic-jdbc (natif) | ❌ KO | Regex SEP rejette le tiret dans `jdbc:informix-sqli` |
| Driver CData | ❌ KO | Protocole DRDA uniquement — serveur Informix IMSA utilise `onsoctcp` |
| Wrapper JDBC IBM v1.8.0 | ✅ Workaround fonctionnel | Réécrit `informix:` → `informix-sqli:`, gestion synonymes cross-DB |
| **Connecteur natif custom** (`trino-informix`) | ✅ **Solution retenue** | Plugin Trino dédié avec pushdown natif |

### Évolution du connecteur natif (toutes sessions juillet–août)

| Version | Date | Fonctionnalité |
|---|---|---|
| v0.1.x → v1.0.0 | 2026-07-28 | Déploiement initial — join/predicate/LIMIT pushdown, `metadata.cache-ttl=10m` |
| v1.3.0 | 2026-07-30 | TIMESTAMP FULL_PUSHDOWN activé |
| v1.4.0 | 2026-07-30 | DATE FULL_PUSHDOWN — INTERVAL → DISABLE_PUSHDOWN |

### Résultats mesurés

| Test | Avant pushdown | Après pushdown | Gain |
|---|---|---|---|
| Requête JOIN 3 tables (session 28/07) | 22 s | **3 s** | ×7 |
| Filtre TIMESTAMP sur `s_stats_int` | 23 569 lignes rapatriées | **778 lignes** | ×30 réduction données |
| Overhead metadata planning | 2.2 s/requête | **0 s** (cache 10 min) | Eliminé |

### Compatibilité clients

| Client | Résultat |
|---|---|
| AIELs WinDev (Jérémy) — requêtes SQL complexes, types de données | ✅ Concluant — aucun type problématique |
| PTF `system.query` (encapsulation SQL) | ✅ Fonctionnel — compatibilité ascendante assurée |
| join-pushdown.strategy=EAGER | ✅ Requis (ANALYZE non supporté par Informix → CBO ne décide pas automatiquement) |

---

## 2. Connecteur Oracle

**Source** : NAD Oracle 19 (`oracle-qualif`, `oracle-prod`) — DigDash, SAS, Lyazid Djafri.

### Test de performance — DigDash direct vs Starburst (2026-08-03)

| Scénario | Temps |
|---|---|
| DigDash → Oracle direct | **6 min 39.6 s** |
| DigDash → Starburst → Oracle | **6 min 39.7 s** |

✅ **Overhead Starburst : ~100 ms** — strictement négligeable. Les écarts mesurés lors des premiers tests (7–9 min) s'expliquaient uniquement par la variabilité de charge Oracle entre requêtes séquentielles.

- Pushdown intégral validé : toute la requête (SELECT, JOIN, filtres) est poussée vers Oracle sans réécriture Trino
- Connexion DigDash → Starburst : driver Trino natif, déjà configuré (`jdbc:trino://starburst.nord.bdi.imsa.msanet:443/?SSL=true`)

### Point d'optimisation restant

Sans `UPDATE STATISTICS HIGH` sur les tables Oracle, le CBO Trino ne dispose pas des statistiques pour choisir le join pushdown automatiquement → join reçu en `AUTOMATIC` peut ne pas pusher et ralentir de ×2. Action : lancer `DBMS_STATS.GATHER_TABLE_STATS` sur les tables NAD utilisées.

---

## 3. Connecteur CDP/Hive Kerberos

**Source** : Cloudera prod, HMS + HDFS. Atelier dédié 2026-07-09 avec expert Kerberos Starburst (Saravanan Prasadh).

### Étapes réalisées

1. Collecte des fichiers Cloudera prod (`core-site.xml`, `hive-site.xml`, `krb5.conf`, keytab SASVA)
2. Montage en K8s secrets + volumes dans le pod Starburst
3. Activation authentification Kerberos dans `catalog-values` (`KERBEROS` sur HMS Thrift SASL)
4. Fix policy Ranger HDFS : ajout droit EXECUTE pour user SASVA sur `/data/` (Khadija)

### Résultats

| Test                                                       | Résultat                                              |
| ---------------------------------------------------------- | ----------------------------------------------------- |
| HMS accessible (show schemas/tables)                       | ✅                                                     |
| Premier SELECT sur données CDP (`dev_ref_par_regle_norme`) | ✅ **Milestone atteint**                               |


**Verdict IMSA (2026-07-30)** : tests CDP jugés suffisants pour le périmètre POC. Pas de nouvelles validations requises.

---

## 4. Iceberg / SeaweedFS S3

| Test | Résultat |
|---|---|
| S3 + catalogue Starburst opérationnel | ✅ Semaine du 23 juin |
| CTAS Oracle → Iceberg (3 tables URL analytics) | ✅ **< 1 seconde** |
| CTAS Informix → Iceberg (`table_valeurs`) | ✅ |
| Tables TPC-H créées depuis `tpch.sf100` (dont lineitem ~1 milliard lignes) | ✅ 2026-08-07 |

---

## 5. Tests de fédération multi-sources (2026-08-06)

Requête réelle IMSA : `dm_l3_enet_suivi_url` + `st_organisme_d` + `st_l3_enet_url` (table de faits ~94M lignes, résultat 183K lignes). 5 configurations testées :

| Scénario                         | Wall      | CPU Starburst     | Mémoire         | Mécanisme                                   |
| -------------------------------- | --------- | ----------------- | --------------- | ------------------------------------------- |
| All Oracle (join pushdown)       | 7 min     | 2.6 s             | 2 MB            | Oracle exécute nativement — lent sans stats |
| Oracle + Iceberg mix             | 6–10 min  | 3–7 min           | 143 MB – 1.1 GB | Pas de pushdown — REPARTITION coûteux       |
| **All Iceberg (join distribué)** | **22 s**  | 3 min (distribué) | 1.5 GB          | ×20 plus rapide                             |
| CTAS Oracle → Iceberg            | **< 1 s** | —                 | —               | Coût de migration négligeable               |

**Conclusion** : migrer vers Iceberg coûte moins d'une seconde et divise le temps de requête par ×20.

---

## 6. Migration Informix → Iceberg (2026-08-06)

Même requête métier (individus / prestations / activités sportives, SELECT DISTINCT sur 8 tables Informix), avec `table_valeurs` migrée vers Iceberg dans un run sur deux :

| Scénario | CPU | Wall | Résultat |
|---|---|---|---|
| `table_valeurs` dans Informix | 21.7 s | 4 min 42 s | 3 790 lignes |
| `table_valeurs` dans Iceberg | **12.6 s** | 4 min 45 s | 3 790 lignes |

**-42% de CPU** en migrant une seule table. Résultat identique — migration transparente.
Le wall time reste ~4 min 45 car les 8 autres tables sont encore en Informix (accès séquentiel). Chaque migration supplémentaire réduira ce temps.

> **Note sur Informix en production** : tant qu'une table reste en Informix, le full pushdown connecteur est maintenu pour protéger l'AIL — Starburst délègue à Informix sans scanner les tables entières.

---

## 7. Benchmark Cloudera vs Starburst (2026-07-28)

| Paramètre               | Valeur                                                                |
| ----------------------- | --------------------------------------------------------------------- |
| Table testée            | 14 millions de lignes                                                 |
| Configuration Cloudera  | 27 nœuds Hive                                                         |
| Configuration Starburst | 3 workers, 8 vCPU chacun (24 vCPU total)                              |
| Résultat                | Équivalent à 2 minutes d'écart                                        |
| **Argument TCO**        | À compute ×5 inférieur, Starburst fait équivalent ou mieux → ROI fort |

---

## 8. Gouvernance et sécurité — BIAC (2026-08-03)

### Data Masking

| Test | Résultat |
|---|---|
| Politique de masquage colonne `LOGIN` (4 premiers chars) | ✅ Validé |
| Assignation à un utilisateur individuel | ✅ |
| Assignation à un groupe AD (`Informix`) | ✅ |
| Masques UDF Java custom | Documenté — ⚠️ impact perf si traitement ligne/ligne coûteux |

### Data Filtering (Row Filter)

| Test | Résultat |
|---|---|
| Row filter sur table Paramètres (`code = '0063'`) | ✅ Validé |
| Assignation rôle → groupe AD (`Admin`) | ✅ |
| Bug BIAC résolu : nom colonne seul (sans qualificateur table) | ✅ Corrigé en session |

### BIAC REST API

- Démo live : création rôle `ingénieur`, assignation utilisateur, suppression — tout via API
- Accès Swagger : `<cluster_url>/open-api`
- **Réaction Nicolas** : très intéressé — IMSA gère aujourd'hui les habilitations Cloudera via fichiers Excel manuels → automatisation API identifiée comme levier clé

---

## 9. Data Products & Couche Sémantique (2026-08-07)

| Test | Résultat |
|---|---|
| Activation Data Products (catalog `data_product`) | ✅ |
| Architecture `dp_user_service` (impersonation) expliquée | ✅ |
| Import YAML data product TPC-H retail | ✅ |
| 4 vues publiées (`customer_profile`, `order_summary`, `sales_lineitem`, `supplier_inventory`) | ✅ |
| Requêtes depuis Query Editor sur `data_product.retail` | ✅ |

---

## 10. AIDA & LLM (2026-08-07)

| Test | Résultat |
|---|---|
| Certificat TLS LLM importé en K8s secret (`llm-local`) | ✅ |
| Connexion Claude 3.5 Sonnet (modèle externe) | ✅ |
| Connexion Qwen 2.5 / Llama | ❌ KO — format model ID à investiguer |
| AIDA visible dans l'UI | ❌ Non en fin de session — config restante à lever |
| Licence AIDA confirmée | ✅ 2026-08-04 |

---

## 11. Clients et outils connectés

| Client | Résultat |
|---|---|
| DigDash → Starburst → Oracle | ✅ Overhead ~100 ms — équivalent Oracle direct |
| AIELs WinDev (via JDBC/ODBC) | ✅ Tests types données concluants |
| DBeaver | ✅ Utilisé tout au long du POC |
| RStudio | Non testé dans le périmètre POC |

---

## Synthèse — Statut par source

| Source                | Connexion       | Pushdown                       | Tests fonctionnels                |
| --------------------- | --------------- | ------------------------------ | --------------------------------- |
| **Informix**          | ✅               | ✅ EAGER                        | ✅ AILs, types, synonymes          |
| **Oracle**            | ✅               | ✅ (pushdown intégral confirmé) | ✅ DigDash, overhead ~100ms        |
| **CDP/Hive Kerberos** | ✅ (partiel)     | N/A                            | ✅ Premier SELECT prod             |
| **Iceberg/S3**        | ✅               | N/A                            | ✅ Materialized vues <1s, perf ×20 |
| **Data Products**     | ✅               | N/A                            | ✅ 4 vues publiées                 |
| **AIDA**              | 🟡 LLM connecté | N/A                            | ❌ UI non visible                  |
| **BIAC**              | ✅               | N/A                            | ✅ Masking + Filtering + API       |

---

## Prochaine session — 27 août 2026

- Connecteur Informatica (Lionel Naessens + Nicolas Lesueur)
- Activation AIDA (config restante)
- Extension licence : demande à soumettre pour couvrir les tests AIDA avec LLM plus performant

_Compétition : POCs Dremio + Denodo (Nodo) prévus sept–oct 2026. Starburst est le premier POC terminé._
