**Attendees:**
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SA
- Dominique Do — BNP Paribas *(entité non précisée)*
- PAPAZIAN Annie — BNP Paribas *(entité non précisée)*

**Action Items:**
- Thierry Salmon-Legagneur to prévenir Ravidhu Dissanayake sur le sujet MarTech / exposition API Starburst
- Dominique Do to revenir vers Pascal quand MarTech est prêt à avancer sur la stratégie d'authentification retenue

**Meeting Summary:**
- Sujet principal : projet MarTech BNP — exposer des données Starburst à Adobe (outil externe) via API, potentiellement des millions de lignes
- Deux stratégies d'authentification en débat : (1) MarTech envoie user/password → problème rotation 45 jours + Adobe externe ne peut pas accéder à l'IdP interne ; (2) compte de service longévité — possible mais jugé peu propre sécuritairement par Pascal
- Pascal recommande de masquer la source Oracle derrière un Data Product Starburst avant de l'exposer à MarTech (fédération + matérialisation → performance + abstraction)
- Pascal alerte sur le risque d'utiliser la plateforme DataHub BNP pour cet usage externe — recommande une instance Starburst dédiée pour isoler les workloads Adobe des jobs internes
- Solution retenue pour la pagination de millions de lignes : spooling Starburst (workers sauvent résultats en S3, coordinateur sert la donnée comme une requête SQL classique — pas d'exposition d'endpoints S3 directs)
- En fin de call : AIDA installé et fonctionnel chez l'équipe d'Amza, MCP en déploiement ce jour — équipe impressionnée
- Budget POC : BCEF paiera

*(No Chorus recording — call Zoom direct)*

---------

# BNPP MarTech — Exposition API Starburst

Lundi, 22 Jun 26

## Contexte — Projet MarTech

Dominique Do porte un projet **MarTech** BNP : exposer des données issues de Starburst à **Adobe** (outil marketing externe au groupe).

- Sujet en évolution de scope : initialement exposition d'API standard, maintenant des cas d'usage plus complexes avec des volumes potentiellement très importants (millions de lignes à restituer à Adobe)
- MarTech a déjà été discuté avec Thierry et Pascal lors d'un précédent échange
- Annie PAPAZIAN présente en support

## Problème d'Authentification — API Starburst → Adobe

Deux stratégies identifiées, toutes deux problématiques à ce stade :

**Stratégie 1 — MarTech envoie le user/password**
- Le JDBC se connecte, transmet le bearer token dans le header HTTP → Adobe fait du pass-through
- Problème : Adobe est externe au BNP → ne peut pas accéder à l'IdP interne (Keycloak ou équivalent) pour récupérer des tokens → or les credentials périment tous les 45 jours
- Pas viable en l'état sans mécanisme de renouvellement externe

**Stratégie 2 — Compte de service (service account) Starburst**
- Utilisateur créé directement dans la plateforme avec des credentials longue durée → Adobe s'authentifie sur ce compte
- Pascal : "c'est possible mais ce n'est pas propre" en termes de sécurité (pas d'identité nominative, rotation complexe)
- Dominique : "il faut qu'on regarde les deux stratégies" → décision reportée, Dominique revient vers Pascal quand MarTech est prêt

## Nouvelle Source Oracle + Data Products

MarTech dispose d'une source de données Oracle supplémentaire, en plus d'Athena.

**Pascal recommande :**
> Masquer l'Oracle derrière un Data Product Starburst avant de l'exposer à MarTech.
> - Fédération Oracle ↔ Athena dans Starburst → MatérialisÉ / virtualisÉ
> - MarTech ne voit que le Data Product → pas de lenteur Oracle exposée
> - Permet d'accélérer les requêtes et d'abstraire la complexité source

Dominique est d'accord : MarTech doit exposer des Data Products, pas des tables raw.

## Alerte DataHub — Isolation de Workloads

Pascal alerte sur un risque architectural :

- Travailler sur la **plateforme DataHub** (plateforme BNP interne) pour les requêtes Adobe = mélanger les workloads externes (Adobe) avec les jobs internes du groupe
- Recommandation : **instance Starburst dédiée** pour l'usage externe MarTech/Adobe
- Bénéfices : isolation workload, sécurité renforcée (pas de compte de service partagé sur la plateforme principale), meilleur contrôle gouvernance
- Dominique : sujet de gouvernance déjà traité dans la BCS (instance de gouvernance BNP) — décision initiale de ne pas avoir une deuxième instance Starburst, mais le sujet est en reconsidération

## Solution Spooling — Pagination Millions de Lignes

Besoin : restituer potentiellement des millions de lignes à Adobe de façon efficace.

**Options analysées :**

| Mécanisme | Description | Verdict |
|---|---|---|
| UNLOAD | Écrit les résultats sur S3, expose les endpoints fichiers | ❌ Expose les endpoints S3 — non retenu |
| Spooling (S3 direct) | Mécanisme secondaire — accès direct aux fichiers S3 par le client | ❌ Non retenu non plus |
| **Spooling via coordinateur** | Workers sauvent les résultats en S3 → coordinateur sert la donnée comme une requête SQL classique | ✅ Recommandé |

**Fonctionnement du spooling (expliqué par Pascal) :**
- Client envoie la requête SQL → Starburst exécute
- Chaque worker, une fois terminé, sauve son fragment sur S3
- Le coordinateur est le point de sortie unique de la donnée → le client tire via JDBC comme une requête classique
- Avantage vs ancien comportement sérialisé : la requête peut s'exécuter indépendamment de la vitesse de lecture du client

**Recommandation Pascal :** intégrer via le JDBC Connector — plus propre qu'un développement custom sur l'exposition des fichiers S3.

## AIDA — Update Équipe d'Amza

En fin de call, Pascal informe Dominique de l'avancement sur la partie agentique :

- **AIDA installé et fonctionnel** chez l'équipe d'Amza
- **MCP** en cours de déploiement ce jour (22 juin)
- Réaction de l'équipe d'Amza : très positive ("ils sont tous tombés dans les pommes")
- Dominique : n'avait pas eu le update — fait confiance à Thierry sur ce volet

## Budget POC

Confirmation fin de call : **BCEF paiera le budget POC**.
