# Data Vault — Concept et Modélisation

**Date d'analyse :** 2026-09-15
**Origine :** Méthodologie créée par Dan Linstedt (Data Vault 1.0, années 2000 ; Data Vault 2.0 depuis ~2013, avec Michael Olschimke)
**Statut :** Méthodologie mature, standard de facto pour l'EDW dans les environnements réglementés (banque, assurance, santé, secteur public)

---

## Résumé

Data Vault est une méthodologie de modélisation de données pour l'entrepôt de données, conçue pour être **auditable, historisée à 100 % et agile face aux changements de schéma source**. Elle décompose chaque entité métier en trois types de tables — **Hub** (identité), **Link** (relation), **Satellite** (contexte/attributs) — et impose un modèle **insert-only** : aucune donnée n'est jamais mise à jour ou supprimée dans la Raw Vault.

En une phrase : Data Vault sépare la **structure** (qui/quoi existe, comment c'est relié) de la **description** (comment c'est décrit dans le temps), pour que l'ajout d'une nouvelle source ne casse jamais le modèle existant.

---

## Problème adressé

Les modèles en étoile (Kimball) et 3NF (Inmon) souffrent de deux limites en environnement à sources multiples et changeantes :

- **Fragilité au changement** : ajouter une source ou un attribut oblige souvent à retravailler les tables de faits/dimensions existantes
- **Perte de traçabilité** : un update en place écrase la valeur précédente — pas d'historique natif de « qui a dit quoi, quand, depuis quelle source »

Data Vault répond à ces deux points en imposant l'immutabilité (insert-only, jamais de update/delete dans la Raw Vault) et en isolant les clés métier (Hub) des relations (Link) et des attributs (Satellite), donc chaque nouvelle source ajoute des tables sans toucher aux existantes.

---

## Architecture en couches

| Couche | Rôle | Contenu |
|---|---|---|
| **Staging** | Landing zone | Copie brute des sources, aucune transformation métier |
| **Raw Vault** | Historisation intégrale | Hubs, Links, Satellites — données brutes, non déduites, non nettoyées |
| **Business Vault** | Règles métier | PIT tables, Bridge tables, Satellites calculés — dérivés de la Raw Vault, recalculables à volonté |
| **Information Mart** | Consommation | Modèles en étoile/dimensionnels, vues dénormalisées pour BI |

Point clé : la Raw Vault est la seule couche « source de vérité » — la Business Vault et les Marts sont **jetables et rejouables** à partir d'elle.

---

## Composants du Raw Vault

### Hub
Table d'identité d'une entité métier. Contient uniquement :
- **Business key** (clé métier, ex. `customer_id` source)
- **Hash key** (hash de la business key, ex. MD5/SHA-1 — utilisé comme clé technique de jointure)
- `load_date`, `record_source`

Un Hub ne change quasiment jamais après création d'une ligne — pas d'attribut descriptif.

### Link
Table de relation entre deux ou plusieurs Hubs (association many-to-many native).
- Hash key du Link (hash des hash keys des Hubs reliés)
- FK vers chaque Hub via leur hash key
- `load_date`, `record_source`

### Satellite
Table de contexte/attributs, rattachée à un Hub ou un Link. Porte l'historisation :
- Hash key du parent (Hub ou Link)
- `load_date` (début de validité)
- `hash_diff` (hash du contenu, pour détecter un changement sans comparer champ par champ)
- Les attributs descriptifs eux-mêmes

**Insert-only** : un changement d'attribut = une nouvelle ligne Satellite avec un nouveau `load_date`. La ligne précédente n'est jamais modifiée. La fin de validité se déduit du `load_date` de la ligne suivante (ou via un `load_end_date` selon l'implémentation).

### Structures dérivées (Business Vault)

| Structure | Rôle |
|---|---|
| **PIT (Point-In-Time) table** | Pré-jointe plusieurs Satellites d'un même Hub à une cadence donnée (ex. snapshot journalier) — évite de recalculer les jointures d'historisation à chaque requête |
| **Bridge table** | Pré-jointe plusieurs Hubs/Links pour simplifier les requêtes de reporting multi-hop |

---

## Principes de modélisation Data Vault 2.0

- **Hash keys au lieu de séquences** : permet le chargement parallèle multi-source sans dépendance à un générateur de séquence centralisé, et le rapprochement de clés avant même le chargement
- **Insert-only partout dans la Raw Vault** : aucun UPDATE/DELETE — la traçabilité est native, pas une fonctionnalité ajoutée (contrairement à un SCD Type 2 géré manuellement)
- **Découplage total structure/contexte** : un changement de règle métier ou de nettoyage ne touche que la Business Vault, jamais la Raw Vault
- **Chargement parallélisable** : Hubs, Links et Satellites peuvent être chargés indépendamment et en parallèle, car ils ne dépendent pas les uns des autres pour l'insertion (juste pour la lecture)
- **`record_source`** obligatoire sur chaque ligne : traçabilité systématique de la provenance, exigence forte en audit réglementaire

---

## Avantages / Limites

### Avantages
- Auditabilité native — traçabilité complète de chaque donnée dans le temps, sans logique de CDC/versioning custom
- Résilience au changement de schéma source — ajout d'attribut = ajout d'un Satellite, pas de migration
- Chargement parallèle multi-source — adapté aux architectures avec beaucoup de systèmes sources hétérogènes
- Séparation claire entre données brutes (Raw Vault, jamais recalculées) et logique métier (Business Vault, rejouable)

### Limites
- **Explosion du nombre de tables** — une entité avec 10 attributs sources différents peut générer 5-10 Satellites
- **Requêtes de lecture coûteuses** — reconstituer une vue métier exige de joindre Hub + Link(s) + plusieurs Satellites + gérer la logique de « dernière valeur valide » — d'où la nécessité des PIT/Bridge tables
- **Courbe d'apprentissage** — modélisation contre-intuitive pour des équipes habituées à Kimball/Inmon
- **Volume de stockage** — insert-only + historisation complète = croissance de volume plus rapide qu'un SCD Type 1/2 classique

---

## Pertinence Starburst / Trino

### Points d'attention côté moteur de requête
- La reconstruction d'une vue métier en Raw Vault génère des **jointures multiples Hub/Link/Satellite** — sur Trino, ce sont autant de jointures distribuées ; le coût dépend fortement du choix hash key (bien distribuées ⇒ jointures broadcast/shuffle efficaces)
- Les **PIT et Bridge tables** de la Business Vault sont de bonnes candidates à matérialiser comme **vues Starburst Data Product** ou tables Iceberg pré-calculées, plutôt que recalculées à la volée à chaque requête analytique
- Un client avec une Raw Vault fédérée sur plusieurs systèmes sources (Oracle, SQL Server, fichiers) est un cas d'usage naturel pour SEP comme **couche de virtualisation au niveau Staging/Raw Vault**, si le client ne veut pas physicaliser tout dans un seul entrepôt avant de commencer l'historisation

### Ce qui reste à vérifier avant tout positionnement client
- Aucun fait ci-dessus n'a été confronté à un cas client Starburst réel — si un compte évoque du Data Vault (ex. secteur bancaire/assurance avec forte contrainte d'audit), vérifier l'implémentation concrète (outil de génération : WhereScape, Vaultspeed, dbt + packages Data Vault, etc.) avant toute recommandation

---

## Ressources

- Ouvrage de référence : *Building a Scalable Data Warehouse with Data Vault 2.0* — Dan Linstedt & Michael Olschimke
- Terminologie standard : Hub / Link / Satellite / PIT / Bridge — cohérente entre les principaux outils d'automatisation Data Vault (Vaultspeed, WhereScape, dbt-vault)
