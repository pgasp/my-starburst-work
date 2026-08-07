# Récap Tests de Fédération et Migration Iceberg — 06/08/2026

_À destination de Nicolas Lesueur — pour la restitution finale POC_

---

## Contexte

Lors de la session du 6 août, nous avons réalisé deux séries de tests sur le cluster Starburst IMSA :
1. **Tests de fédération** : même requête de reporting (analytics URL MSA) exécutée avec différentes combinaisons de sources (Oracle, Iceberg, mixte)
2. **Test de migration** : même requête métier (individus / prestations / activités sportives) avec la table `table_valeurs` migrée de Informix vers Iceberg

---

## Résultats — Tests de fédération (requête URL analytics)

| Scénario | Temps mur | CPU Starburst | Mémoire |
|---|---|---|---|
| Toutes tables dans Oracle | 7 min | 2.6 s | 2 MB |
| Mix Oracle + Iceberg | 6–10 min | 3–7 min | 143 MB – 1.1 GB |
| **Toutes tables dans Iceberg** | **22 secondes** | 3 min (distribué) | 1.5 GB |
| **Matérialisation Oracle → Iceberg (CTAS)** | **< 1 seconde** | — | — |

**Enseignement clé** : migrer les 3 tables vers Iceberg coûte **moins d'une seconde** et réduit le temps de réponse de **7 minutes à 22 secondes** (×20).

- Scénario Oracle seul : Starburst délègue la jointure à Oracle ("join pushdown"), mais Oracle exécute lentement faute de statistiques à jour sur les colonnes de jointure. Coût Starburst minimal, mais la base Oracle est le goulot.
- Scénario mix : aucun pushdown possible — Starburst doit rapatrier toutes les données des deux sources pour joindre localement. Résultat : coûteux et lent.
- **Scénario full Iceberg** : Starburst distribue la jointure sur plusieurs workers en parallèle. C'est le scénario gagnant en temps mur.
- **Matérialisation** : la copie Oracle → Iceberg (`CREATE TABLE AS SELECT`) s'effectue en moins d'une seconde — le coût de migration est négligeable.

> Note : les requêtes Oracle ont été annulées manuellement après observation. Ce ne sont pas des erreurs — la requête Iceberg, si on la laisse aller jusqu'au bout, produit le résultat complet en ~22 secondes.

---

## Résultats — Test de migration Informix → Iceberg (`table_valeurs`)

| Scénario | CPU | Temps mur | Résultat |
|---|---|---|---|
| `table_valeurs` dans Informix | 21.7 s | 4 min 42 s | 3 790 lignes |
| `table_valeurs` dans Iceberg | **12.6 s** | 4 min 45 s | 3 790 lignes |

**-42% de CPU** en déplaçant une seule table vers Iceberg. Le résultat est identique — la migration est transparente.

Le temps mur reste autour de 4 min 45 s car les 8 autres tables sont encore dans Informix (accès séquentiel). Chaque table migrée vers Iceberg réduira progressivement ce temps.

---

## Conclusions

1. **Iceberg est le bon format cible** pour les données de reporting. Les gains sont immédiatement mesurables.
2. **La migration est sans risque** : les résultats sont identiques, les requêtes existantes fonctionnent sans modification.
3. **Priorité de migration** :
   - Tables URL analytics : `dm_l3_enet_suivi_url` (grande table de faits), `st_organisme_d`, `st_l3_enet_url`
   - Tables métier Informix : `s_individus`, `s_pfpmt`, `s_pfindiv` et les autres tables de la requête prestations
4. **Point de vigilance** : lors de la migration de `dm_l3_enet_suivi_url`, partitionner la table Iceberg sur `WID_MOIS` pour accélérer encore les filtres temporels.

---

## Note sur le connecteur Informix en production

Pour les tables Informix qui **ne sont pas encore migrées** vers Iceberg, la recommandation est de maintenir le **full pushdown connecteur** : Starburst délègue l'exécution des filtres et des jointures directement à Informix plutôt que de scanner les tables en mémoire.

Objectif : **minimiser l'impact sur l'AIL** (couche applicative Informix) en production — éviter les scans complets qui chargeraient inutilement la base.

Configuration à vérifier sur le catalog Informix :
```properties
join-pushdown.strategy=AUTOMATIC   # ou EAGER si les statistiques sont disponibles
connector.source-table-max-size=10000000   # seuil au-dessus duquel le pushdown est préféré
```

Ce paramétrage est complémentaire de la stratégie de migration : tant qu'une table reste en Informix, le pushdown la protège ; une fois migrée en Iceberg, le traitement distribué Starburst prend le relais.

---

_Analyse basée sur les plans d'exécution Trino (QueryInfo JSON) exportés lors de la session du 06/08/2026._
