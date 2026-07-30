**Attendees:**
- PANSIER Patrick — La Banque Postale AM (LBPAM), Direction Data
- Sébastien Ubeda — La Financière de l'Échiquier (LFDE, filiale en cours de fusion avec LBPAM), Responsable IT
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SE

**Action Items:**
- Thierry — Planifier la prochaine étape avec Patrick (présentation positive, pas de next step explicitement acté en fin de réunion)

**Meeting Summary:**
- Présentation Starburst élargie suite au dîner avec Patrick — Sébastien Ubeda (LFDE) invité car fusion des SI LBPAM + LFDE prévue en Q4
- Patrick souhaitait que Sébastien comprenne ce que la plateforme peut apporter avant la phase d'organisation / fusion des systèmes
- Stack LFDE : SQL Server, Power BI on-premise, cubes SSAS (migration MDX → Tabular en cours), consommation Excel + Power BI sur cubes
- Pain points LFDE : migration des droits AD (granularité), chiffrage à froid, données sensibles clients privés (HLFDE), flux de données redéversés (pas API)
- Pain points LBPAM (rappel Patrick) : scalabilité de l'architecture actuelle, cubes rafraîchis toutes ~10 min → contrainte opérationnelle, 2 SI disjoints dans des data centers différents (VPN/firewall différents), besoin d'un point d'entrée unique
- Pascal a présenté : data federation, lakehouse/medallion, séparation compute/storage, cross-cluster federation, RBAC/masking/RLS AD, data products, AIDA
- Démonstration live warpspeed2 : catalogue multi-cloud (AWS/Azure/GCP), data products marketplace, agent AIDA conversationnel
- Réactions très positives — Patrick : "c'est une stratégie de migration OU une stratégie d'accès à la donnée" — Sébastien : "ça ouvre beaucoup de possibilités, hyper intéressant"
- Sébastien a dû partir à 55 min (comité) — pas de next step acté avant sa sortie

*(No Chorus recording — session Zoom interne)*

---------

# Présentation Starburst LBPAM et La Financière de l'Échiquier

Jeudi, 24 Juillet 2026

## Contexte — Fusion LBPAM + LFDE

Patrick a invité Sébastien Ubeda (Responsable IT de La Financière de l'Échiquier) car une fusion des deux SI est planifiée. En Q4, ils vont travailler sur l'organisation des applications et la fusion des 2 SI. Patrick veut que Sébastien comprenne ce que Starburst peut apporter dans ce contexte avant de démarrer ce chantier.

## Stack technique — La Financière de l'Échiquier (Sébastien)

- **Sources** : SQL Server (principal)
- **BI** : Power BI on-premise (pas Azure), cubes SSAS (migration MDX → Tabular en cours)
- **Consommation** : Excel ad hoc sur cubes + Power BI au-dessus des cubes
- **Volumes** : dizaines de millions de lignes, max centaines de millions (gestion privée = historique long) — pas énorme
- **Non-structuré** : pas encore traité
- **Chantier en cours** : migration droits/rôles avec granularité AD — droits gérés dans l'AD, pas dans les bases directement
- **Sujets sécurité** : chiffrage à froid, données sensibles clients HLFDE (gestion privée), protection renforcée requise
- **Flux** : données en flux redéversés depuis golden sources centralisées (pas d'API, contrairement à LBPAM)

## Stack technique — LBPAM (Patrick, rappel depuis réunion précédente)

- SQL Server (structuré) + MarkLogic (non-structuré) intégré via API
- Exposition via stack Python complète, gestion droits complexe
- Besoin d'accès en langage naturel exprimé lors du dîner

## Pain Points clés — Architecture & Fusion

**Patrick :**
- Question scalabilité : l'architecture actuelle permet-elle d'adresser tous les use cases futurs ?
- Cubes rafraîchis toutes ~10 min pour tenir les transactions → contrainte opérationnelle
- 2 SI dans des data centers différents, VPN et firewall différents → accès inter-DC complexe
- Objectif : point d'entrée unique basé sur le SI LBPAM
- Cible : architecture agnostique de la migration/fusion sous-jacente

**Sébastien :**
- Use case concret exprimé : liste unifiée des produits des 2 entités (cross-DC) — est-ce faisable en une seule requête ?
- Réponse Pascal : oui — la vue fait un LEFT + RIGHT, les 2 requêtes partent en parallèle, les résultats sont mergés

## Pitch Pascal — Points clés présentés

### 1. Data Federation comme stratégie de transition
Starburst ne force pas à migrer l'architecture existante. Il se positionne comme un gateway unique qui masque la complexité des SI existants. Migration progressive : on "cache la misère" par dessus, on accède à tout en SQL, et on modernise progressivement jusqu'à la cible finale.

### 2. Architecture Lakehouse / Médaillon
- Séparation compute/storage → coût non lié au volume stocké
- Architecture médaillon : Bronze (brut) → Silver (préparé) → Gold (exposé)
- Format Iceberg pour les modifications de données en lake (résout le problème data warehouse → lake)

### 3. Cross-cluster Federation (cas fusion de SI)
- Un cluster Starburst par data center
- Les 2 clusters sont connectés — le consommateur côté LBPAM voit les assets LFDE comme une extension locale
- Pas de transfert de flux entre DC sauf le résultat de la requête — le compute reste au plus près de la donnée
- Sécurité : propagation du rôle AD de l'utilisateur connecté vers le cluster distant → les règles de sécurité de l'entité distante s'appliquent

### 4. Sécurité unifiée
- RBAC depuis l'Active Directory
- Data masking par profil
- Row-level security (ex: accès limité aux clients d'une région selon le profil)
- Reporting / auditing de tous les flux

### 5. Data Products & Marketplace
- Couche sémantique métier : vues/objets métier qui découplent la consommation des tables physiques
- Data Products organisés en marketplace → consommateurs s'abonnent, les policies de sécurité descendent automatiquement sur les clusters
- Permet une urbanisation progressive du SI Data
- Référentiel produit cross-entités = use case immédiat pour Sébastien ("je crée mon référentiel produit comme data product")

### 6. AIDA — Agent IA conversationnel
- Posé sur les data products → conversationnel en langage naturel
- L'agent utilise les droits de l'utilisateur connecté (pas de droits absolus) → sécurité préservée
- Capable d'analyse complète, dashboard automatique, propositions d'investigations complémentaires
- Modèle IA : pluggable sur le modèle souverain du client (pas de lock sur un LLM externe)
- Déployé dans l'infrastructure client (on-prem ou cloud)

## Réactions

**Patrick :** Voit Starburst comme une **stratégie de migration** (accélérer la convergence des SI) ET/OU une **stratégie d'accès à la donnée** (même sans migration, uniformiser l'accès). Très positif, réceptif au discours.

**Sébastien :** Questions techniques précises (SQL avancé, use case cross-DC produits, philosophie data products). Très intéressé. A dû quitter à 55 min pour un comité. Dernière phrase avant de partir : "c'est un sujet qu'on a to treat in this moment avec Patrick" → la fusion SI est bien le sujet chaud.

## Next Steps (non actés)

- Aucun next step explicitement acté lors de la réunion (Sébastien parti tôt, réunion terminée sans conclusion formelle)
- Thierry doit relancer Patrick pour confirmer la suite (démo approfondie ? POC ? follow-up technique ?)
