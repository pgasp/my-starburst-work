**Attendees:**
- Pascal Gasp — Starburst, SA
- Abdou Barakba — BNPP PA3i/ITAM (externe)
- Christophe Larriau-Labrée — BNPP
- Daniel Taing — BNPP
- Faycal Bai — BNPP (externe)
- Khanh-Toan Tran — BNPP PA3i, Solutions Architect
- Quentin Bruyere — BNPP (externe)
- Sofiane Haciane — BNPP (externe)
- Vinh-Thuy Tran — BNPP

**Action Items:**
- Aucune action item explicite avec owner/échéance identifiable dans la transcription (voir note qualité ci-dessous)
- Proposition (non actée formellement pendant le call) — Vinh-Thuy Tran : mettre en place un point hebdomadaire de ~30 min entre les équipes

**Meeting Summary:**
- Démo par Abdou/Quentin d'un POC sur le connecteur OpenAPI (catalogue ITSM/ITAM) : requêtes, matérialisation de vues, publication en Data Product
- Pascal recommande de ne pas exposer directement les appels API dans un Data Product — risque de perte de cadrage de conception
- Recommandation : construire une couche d'objets métiers (vues) au-dessus des appels API avant tout Data Product
- Pour le push-down complet en langage natif, passer par une Polymorphic Table Function (PTF) encapsulée, puis exposer une vue sur cette PTF — jamais la PTF brute aux utilisateurs
- Sur la matérialisation : éviter de piloter les dépendances de rafraîchissement via le scheduler natif Starburst ; préférer un orchestrateur externe (Airflow) qui connaît les dépendances entre vues
- Principe général : tout ce qui se formalise en SQL doit être poussé dans Starburst (pushdown) ; dès que la transformation devient trop complexe pour du SQL, sortir vers Airflow/dbt plutôt que de forcer
- Positionnement discuté : Starburst = couche d'abstraction technique ; l'équipe BNPP ITAM construit le vrai gain métier (analyse + construction des data products adaptés business) — écart identifié entre abstraction technique et produit métier, remonté par Pascal en interne (Product Management)

*(No Chorus recording — transcript fourni directement par Pascal, fichier .docx)*

⚠️ **Note qualité** : la transcription source est fortement dégradée (reconnaissance vocale automatique avec de nombreux passages incompréhensibles, noms d'outils/boutons déformés). Cette note synthétise uniquement les points compris avec un niveau de confiance raisonnable ; plusieurs échanges techniques plus fins (détails de requêtes, boutons UI précis, exemples de code) n'ont pas pu être restitués fidèlement et ont été omis plutôt que devinés.

---------

# Starburst DataProduct OpenApi

Mercredi, 30 sept. 2026

## Contexte

Session de travail technique entre Starburst (Pascal) et l'équipe PA3i/ITAM BNPP (Abdou, Quentin, Christophe, Daniel, Vinh-Thuy, Toan, Faycal, Sofiane) autour du connecteur OpenAPI pour le catalogue ITSM/ITAM (incidents, etc.), avec l'objectif de le faire fonctionner proprement dans un Data Product Starburst.

## Démo du POC existant

Abdou et Quentin présentent un travail déjà réalisé : requêtes sur le connecteur OpenAPI (sans schéma natif), matérialisation de vues, tentative de publication en Data Product. Des exemples de requêtes sont montrés (ex. récupération des derniers incidents actifs), avec des retours de volumétrie importants évoqués (de l'ordre de plusieurs milliers d'enregistrements).

## Recommandation architecturale de Pascal

Point central de la session : ne pas aller directement des appels API vers le Data Product.

- **Couche technique** : interfaces natives avec les systèmes sources (API, connecteurs)
- **Couche objets métiers** : vues construites au-dessus de la couche technique, représentant les entités manipulables (ex. "get all incidents")
- **Data Product** : consomme les vues de la couche métier, jamais directement les appels API

Objectif : garder une séparation de conception claire pour éviter le "foutoir" dans les Data Products, et permettre de décider indépendamment si une vue est matérialisée ou non (vue logique/dynamique vs matérialisée).

### Polymorphic Table Functions (PTF)
Pour les cas nécessitant un push-down complet en langage natif de la plateforme source : encapsuler l'appel dans une PTF côté Starburst, puis exposer une vue par-dessus cette PTF pour la consommation — ne jamais exposer la PTF brute aux utilisateurs finaux.

## Matérialisation et orchestration

- Pascal déconseille d'utiliser le scheduler/matérialisation natifs Starburst pour piloter des rafraîchissements avec dépendances entre vues (risque d'incohérence si une étape échoue).
- Recommandation : orchestrateur externe (Airflow) qui connaît et gère les dépendances (ex. rafraîchir les données client avant d'agréger au niveau cube).
- Principe de répartition du travail :
  - Tout ce qui est formalisable en SQL → pousser dans Starburst (pushdown natif, c'est le principe même de la plateforme)
  - Transformations trop complexes/tordues pour du SQL → sortir vers Airflow/dbt, ne pas forcer dans Starburst

## Positionnement stratégique

Échange avec Vinh-Thuy Tran sur la valeur respective des couches :
- Starburst = plateforme d'abstraction technique
- L'équipe BNPP ITAM comble le gap entre cette abstraction technique et les produits de données réellement adaptés aux besoins métier — identifié par Pascal comme "le vrai gain" sur lequel l'équipe BNPP travaille
- Pascal indique avoir remonté ce retour en interne (Product Management Starburst)

## Suite proposée

Vinh-Thuy Tran propose un point de suivi hebdomadaire (~30 min) entre les deux équipes pour garder le fil sur les sujets techniques spécifiques. Non confirmé comme acté pendant le call — à valider.
