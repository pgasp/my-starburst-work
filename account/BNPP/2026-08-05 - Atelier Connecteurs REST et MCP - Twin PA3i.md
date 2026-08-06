**Attendees:**
- Pascal Gasp — Starburst, SE
- Dominique — Starburst, AE
- Vinh-Thuy Tran — BNP Paribas PA3i (vinh-thuy.tran@bnpparibas.com) — pilote plateforme agent Twin
- BARAKBA Abdou — BNP Paribas (abdou.barakba@externe.bnpparibas.com) — infrastructure / déploiement
- BRUYERE Quentin — BNP Paribas (quentin.bruyere@externe.bnpparibas.com) — projet knowledge graph

**Action Items:**
- **Pascal** — Synchro jeudi 08-08 avec spécialiste connecteur Starburst, puis organiser intro vendredi 08-08 15h30-16h avec Abdou (invite envoyée par Abdou)
- **Pascal** — Étendre la licence SEP trial PA3i (expire ~15 août) → soumettre demande en interne
- **Pascal** — Clarifier faisabilité du JWT passthrough Starburst → ServiceNow (token relay end-to-end) — retour attendu par Vinh-Thuy et Abdou
- **Abdou** — Ouvrir les flux réseau (proxy Bisproxia) pour permettre à Starburst d'atteindre l'API ServiceNow
- **Abdou** — Préparer liste des référentiels disponibles à injecter dans l'instance Starburst pour l'Expérimentation 2
- [x] **Abdou / Pascal** — Envoyer des fichiers .sas7bdat au product management Starburst — **résolu 2026-08-06 : fichiers fournis par Dominique DO, transférés à l'équipe Engineering Connector, déposés dans `account/BNPP/technical assets/sas files/`**
- **Vinh-Thuy** — Organiser réunion avec Nicolas Reiner (contact BNPP ServiceNow) + Abdou + Dominique pour cadrer l'Expérimentation 1

**Meeting Summary:**
- Quentin présente le projet knowledge graph Twin (ServiceNow Discovery + Service data) — graphe trop grand → division en 7 sous-graphes via Grafllo (manifests JSON)
- Starburst positionné comme interface SQL centralisée + registry MCP pour les agents Twin
- TigerGraph **mis de côté** par Vinh-Thuy — pas de chemin technique direct identifié (pas d'API REST exposée, pas de connecteur Trino natif)
- Connecteur REST Starburst confirmé compatible ServiceNow (Open REST API) — disponible depuis SEP 480, passé en public en août
- Pascal explique l'architecture Data Product pour les agents : fédération SQL/REST → vue sémantique documentée → agent query via MCP
- Deux expérimentations validées : (1) ServiceNow via connecteur REST Starburst, (2) SQL referential standard
- Enjeu JWT / RLS : Vinh-Thuy veut propagation JWT end-to-end (user → agent → Starburst → ServiceNow) ; Pascal propose alternativement le filtrage RLS côté Starburst via BIAC (juridiction en paramètre de requête)
- Licence trial SEP expire ~15 août — Pascal s'engage à l'étendre

*(No Chorus recording — call Teams interne BNPP)*

---------

# Atelier Connecteurs REST et MCP — Twin PA3i

*Mardi 05 août 2026 · 10h34–11h39*

## Contexte et rappel du besoin (Quentin)

Le projet Twin construit un **knowledge graph** regroupant les données ServiceNow Discovery et Service :
- Nœuds : serveurs, clusters, softwares, incidents, changes, network
- Objectif : naviguer entre les impacts infra et applicatifs

Le graphe devient trop volumineux → division en **7 sous-graphes** via la technologie **Grafllo** (fichiers manifeste JSON décrivant nœuds, edges et sous-périmètres). L'ambition est d'exposer l'ensemble comme une interface unifiée — d'où l'idée de Starburst comme couche SQL centralisée + MCP pour les agents.

Vinh-Thuy (qui arrive en milieu de réunion) recadre le besoin : l'enjeu n'est pas uniquement les référentiels SQL, mais **tous les types de sources** (REST APIs, logs, referentiels, ServiceNow, etc.) que ses agents doivent consommer. Il cherche un **MCP Registry global** — Starburst pourrait couvrir la partie SQL + REST, mais pas l'ensemble.

## Limites de Starburst — ce qu'on ne peut pas faire

- **TigerGraph** : pas d'API REST exposée identifiée, pas de connecteur Trino natif → **mis de côté** par Vinh-Thuy ("on met de côté pour l'instant la partie Tiger, je pense pas que ça soit le bon chemin")
- **YAML / manifestes Grafllo** : pas de connecteur natif — possible uniquement via JSON dans S3 avec mapping SQL
- **Sources non-SQL non-REST** : Starburst ne peut pas couvrir des sources qui n'exposent pas de SQL ni de REST standardisé

## Architecture Data Products + MCP pour les agents (Pascal)

Deux modes de fonctionnement via MCP :

**Mode 1 — Data Product** :
1. L'agent appelle le MCP Server Starburst avec ses critères métier
2. Le MCP retourne les Data Products correspondants (avec description colonnes, contexte sémantique)
3. L'agent génère la requête SQL sur le Data Product → Starburst exécute → appelle les APIs en fédéré → restitue le résultat

**Mode 2 — REST Direct** :
1. Connecteur REST Starburst se connecte à l'API (ex. ServiceNow)
2. La réponse REST est exposée comme une table SQL
3. Jointure possible avec d'autres sources (ex. : ServiceNow incidents ⊕ logs S3 → Data Product unifié)

Avantage clé : **la couche sémantique reste maîtrisée par BNPP** — dictionnaire, taxonomie, représentation métier — sans dépendre du fournisseur (vs ServiceNow qui expose son propre MCP avec sa sémantique).

## Connecteur REST Starburst — état et disponibilité

- Projet initialement porté par un ingénieur Starburst, puis repris et intégré dans le package
- **Disponible depuis SEP 480** — disponible sur l'instance actuelle d'Abdou
- **En release publique prévue pour août 2026**
- Testé par Pascal sur API SIRENE (Banque de France) — fonctionne
- ServiceNow confirme son support Open REST API → **connecteur compatible**
- Prérequis : un **swagger valide** conforme au standard REST

## Problématique JWT / authentification (Vinh-Thuy)

Vinh-Thuy utilise SSO + JWT pour propager l'identité utilisateur tout au long de la chaîne agent :
`Utilisateur → Interface Twin → Agent → Starburst → ServiceNow`

Il veut que chaque appel ServiceNow soit fait **avec le JWT de l'utilisateur final** — pour que ServiceNow filtre selon les droits de cet utilisateur.

Pascal identifie deux options :

| Option | Description | Complexité |
|---|---|---|
| **Token passthrough** | Starburst transporte le JWT et le relaie à ServiceNow | Élevée — Starburst + ServiceNow doivent partager la chaîne d'auth JWT |
| **RLS Starburst (BIAC)** | Starburst ajoute automatiquement la clause de filtrage (juridiction/entité) à partir du profil utilisateur dans BIAC | Plus simple — le filtrage est fait côté Starburst, ServiceNow reçoit uniquement la requête filtrée |

Pascal penche pour l'option RLS mais ne peut pas trancher sans investigation technique. Abdou propose une variante intermédiaire : passer la clé de filtrage (juridiction) directement dans la requête SQL → Starburst l'injecte dans l'appel API ServiceNow.

→ **Action ouverte** : Pascal confirme la faisabilité du JWT passthrough côté Starburst.

## Urbanisation data et maturité Data Products (Vinh-Thuy + Pascal)

Vinh-Thuy reconnaît que ses clients (équipes internes BNPP) ne sont **pas encore matures** pour définir leurs Data Products — ils découvrent les agents, les données sont dispersées et contradictoires entre référentiels. Il cherche donc une approche flexible, incrémentale.

Pascal recommande l'**urbanisation du récit data** : définir les périmètres métiers et les fonctions à exposer (approche microservices) — puis constituer les Data Products comme des vues SQL documentées, facilement reconfigurables. La flexibilité est l'avantage clé : modifier un Data Product = modifier une vue SQL + sa doc.

Vinh-Thuy identifie un cas d'usage concret : agents de **contrôle qualité / normalisation** sur les référentiels (détection d'incohérences entre sources), en utilisant Starburst comme gateway de fédération pour que les agents fassent `SELECT A, SELECT B, COMPARE` sans network entre les agents.

## Expérimentations planifiées

### Expérimentation 1 — ServiceNow via REST Starburst
- Connecter Starburst à l'API ServiceNow via le connecteur REST (Open API)
- Créer un Data Product "listing incidents"
- Connecter les agents Twin via MCP Starburst
- Prérequis : ouverture flux réseau Bisproxia, instance ServiceNow de test (Nicolas Reiner)

### Expérimentation 2 — Référentiel SQL standard
- Injecter un ou plusieurs référentiels BNPP dans l'instance Starburst
- Connecter les agents Twin via MCP
- Valider le chemin nominal agent → Data Product → SQL → réponse
- Prérequis : liste des référentiels disponibles (Abdou)

## Licence SEP trial

La licence SEP trial de PA3i expire autour du **15 août 2026**. Pascal s'engage à la faire prolonger auprès de son management avant d'entrer en vacances. Abdou enverra une invite pour un point de lancement vendredi 08-07 15h30-16h avec Pascal + spécialiste connecteur Starburst.

## Side topic — Fichiers .sas7bdat pour le Product Management Starburst

En début de réunion, Abdou signale une demande du product management Starburst : des fichiers `.sas7bdat` d'exemple (données publiques ou anonymisées) avec **des formats complexes / cas limites** (encodage, dates non-standard, etc.) pour alimenter le développement du connecteur SAS. Abdou s'engage à chercher avant ses vacances.
