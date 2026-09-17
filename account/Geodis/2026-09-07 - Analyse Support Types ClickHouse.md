# Analyse Support Types ClickHouse (Int128, Int256)

**Date** : 2026-09-07
**Contexte** : Point technique soulevé par Hicham concernant l'impossibilité de requêter les tables ClickHouse contenant des colonnes de type `Int128`, `Int256`, `UInt128` et `UInt256` via le connecteur Starburst/Trino.

---

## 1. Conclusion de l'analyse
**Hicham a parfaitement raison.** 
Le connecteur actuel ne supporte pas ces types, et le moteur Trino lui-même ne dispose pas de types de données natifs suffisamment larges pour stocker des entiers exacts de 128 et 256 bits. 

## 2. Détails techniques

### A. Limites du connecteur (Code source Trino)
L'analyse du code source du connecteur (`io.trino.plugin.clickhouse.ClickHouseClient`) révèle que le mapping des types de données s'arrête explicitement aux entiers 64 bits :
- `Int64` est mappé vers le type natif `BIGINT` (entier signé sur 64 bits).
- `UInt64` est mappé vers `DECIMAL(20, 0)` pour accommoder les valeurs non signées sans risque d'overflow.
- **Il n'y a aucune instruction ni mapping** pour `Int128`, `UInt128`, `Int256` ou `UInt256`.

### B. Limites fondamentales du moteur Trino
Le problème va au-delà du simple connecteur ; il s'agit d'une limite architecturale des types de Trino :
- Le type entier le plus grand dans Trino est le `BIGINT` (64 bits).
- Le type de données exact offrant la plus grande capacité est le `DECIMAL(p, s)` avec une précision maximale de `p = 38`. 
- Un `DECIMAL(38, 0)` permet de coder environ 126 bits d'information. C'est donc **physiquement insuffisant** pour accueillir un `Int128` (128 bits) et a fortiori un `Int256` (256 bits), ce qui causerait inévitablement des troncatures et des pertes de données silencieuses ou des erreurs d'overflow.

## 3. Impact
Lorsqu'une requête Starburst cible une table contenant ces types :
1. Soit la requête échoue avec une erreur `NOT_SUPPORTED` (Type non supporté).
2. Soit la colonne est ignorée/rejetée lors de la phase de découverte du schéma (introspection).

## 4. Recommandations & Solutions de contournement (Workarounds)

Pour permettre à Starburst d'exploiter ces données sans bloquer les cas d'usage de Geodis, les solutions suivantes peuvent être proposées à Hicham :

### Solution 1 : Vues ClickHouse avec CAST (Recommandée)
La méthode la plus robuste consiste à créer des vues dédiées à Starburst directement dans ClickHouse. Ces vues doivent convertir (cast) les colonnes problématiques en chaînes de caractères (`String`).
```sql
CREATE VIEW geodis.table_pour_starburst AS 
SELECT 
    id,
    colonne_normale,
    CAST(col_int256 AS String) AS col_int256_str
FROM geodis.table_source;
```
*Avantage* : 100% compatible, aucune perte d'information (le texte conserve la précision exacte), lisible par Trino en tant que `VARCHAR`.

### Solution 2 : Option JDBC `unsupported-type-handling`
Il est possible de tester au niveau de la configuration du catalogue Starburst l'activation de la propriété suivante :
`unsupported-type-handling=CONVERT_TO_VARCHAR`
*Note* : Cette approche dépend fortement de la façon dont le driver JDBC natif de ClickHouse remonte ces types au moteur. Si le driver JDBC ne sait pas lui-même gérer ou remonter la metadata proprement vers le framework Trino, cette option ne suffira pas. La Solution 1 reste la plus fiable.

## Action Items suggérés
- [ ] Confirmer techniquement le point à Hicham en validant son diagnostic.
- [ ] Recommander la mise en place de vues côté ClickHouse avec un `CAST(... AS String)` comme standard de design pour l'intégration de ces tables dans le Data Mesh Starburst.
