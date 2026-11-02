**Attendees:**
- Pascal Gasp — Starburst, Sr. SA
- Christophe Xavier — Starburst, AE
- Ravidhu Dissanayake — Starburst, SA
- Andrea Gomes — SNCF Connect & Tech, Data Services Lead

**Action Items:**
- Christophe Xavier to attend User Group Starburst mardi 9 juin — La Maison des Centraliens, à partir de 16h30 (Andrea envoie l'invitation)
- Pascal + Christophe to organiser une session dédiée AIDA / Data Products avec Emmanuel Guidès (et potentiellement Alex)

**Meeting Summary:**
- Andrea a présenté la réorganisation effective depuis mars : création d'un pôle Data au sein de la Direction Technique — 3 sous-pôles : Gouvernance, Data Services (Andrea), Data Plateforme (Emmanuel Guidès)
- Data Services = équipe agile produisant des data products cœur (données clients, ventes) pour que les métiers puissent bâtir leurs propres produits d'agrégation
- Phase 1 (migration technique Postgres → Starburst + Iceberg) terminée — usage actuel limité : alimentation des dashboards Clic via DBT + Starburst
- Phase 2 (H2 2026 / Q3) : embarquer les analystes métiers sur la même stack (DBT + Starburst), mettre en place un cadre de gouvernance (accès Mathieu Roi actuellement non encadré)
- Produit "Pilotage de vente" en cours de finalisation — couvre Train, Carte Commerciale, Bus ; premiers utilisateurs attendus mi-Q3
- Pascal a présenté AIDA (interface conversationnelle sur Data Products) — Andrea intéressée pour la cible ; recommandé de commencer par le catalogage natif Starburst avant de choisir un data catalog externe
- Pascal a demandé à Andrea ce qu'elle faisait mardi → Andrea a révélé le User Group Starburst (9 juin, La Maison des Centraliens, Paris) ; Christophe a demandé à être invité, confirmé après 16h30

*(No Chorus recording — call Zoom interne)*

---------

# Point Produit Data — Andrea Gomes

Jeudi, 04 Juin 26

## Réorganisation Data (depuis mars 2026)

Nouveau pôle Data créé au sein de la Direction Technique de SNCF Connect & Tech :

| Sous-pôle | Responsable | Périmètre |
|---|---|---|
| Gouvernance | — | Cadre, normes, accès |
| **Data Services** | **Andrea Gomes** | Produits data cœur, préparation de la donnée |
| Data Plateforme | Emmanuel Guidès | Infrastructure, plateforme technique |

## État de l'usage Starburst (phase 1 → phase 2)

**Phase 1 — Migration technique (terminée)**
- Abandon Postgres → Starburst + Iceberg
- Les traitements existants ont été migrés ; stack conservée telle quelle dans un premier temps
- Usage actuel : alimentation des dashboards **Clic** via DBT + Starburst — encore léger (~6%)
- Problème en cours : Mathieu Roi (BI) dispose d'accès directs non encadrés → risque de requêtes non optimisées en production

**Phase 2 — Productisation & embarquement métiers (H2 2026)**
- Remplacement progressif du monolithe par des **data products** périmètrés
- Domaines identifiés : **Client/Utilisateur** + **Ventes** (train, carte commerciale, bus)
- Produit en cours : *Pilotage de vente* — premiers utilisateurs prévus mi/fin Q3
- Objectif Q3 : embarquer les data analystes métiers sur DBT + Starburst (aujourd'hui sur DataIQ et Clic)
- Mise en place d'un cadre de gouvernance (validation des requêtes, revue avant mise en prod)
- Nouveau poste prévu Q3 : *Connaissance Client* — agrégat complexe (reconstitution aller/retour client même si achetés comme allers simples séparément)

## Discussion AIDA

Pascal a présenté la fonctionnalité AIDA (interface conversationnelle sur les Data Products Starburst) :
- Permet de questionner la donnée en langage naturel directement sur les Data Products
- Peut drafter des analyses, générer des dashboards
- Nécessite des Data Products documentés + des règles de sécurité/RBAC en place

Andrea intéressée pour la cible. Points notés :
- Ne pas attendre un data catalog externe pour commencer : catalogage natif Starburst suffit dans un premier temps (bidirectionnel avec les outils tiers)
- Prérequis : finaliser la gouvernance + avoir des Data Products stables
- Suite à organiser avec **Emmanuel Guidès** (Data Plateforme) et potentiellement **Alex**

## User Group Starburst — 9 juin 2026

- **Lieu :** La Maison des Centraliens, Paris
- **Horaires :** Sessions à partir de 13h30
- **Christophe Xavier :** a demandé à être invité → confirmé, arrivée après **16h30** (Andrea envoie l'invitation)
- **Programme :** 4 clients speakers sur transformation data + VP Product Starburst US
- Pascal suggère qu'Emmanuel Guidès soit également invité
