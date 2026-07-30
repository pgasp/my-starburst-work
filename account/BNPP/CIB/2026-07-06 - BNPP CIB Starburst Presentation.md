# BNPP CIB — Starburst Presentation

**Date :** 7 juillet 2026, 10h00–11h00
**Lieu :** Les Grands Moulins de Pantin — 9 rue du Débarcadère, 93500 Pantin
**Deck :** [Starburst Presentation — Google Slides](https://docs.google.com/presentation/d/1ffMHxHj-HYJsaWYgm-s23jNdM1vxg_ufCEBSiQQJagQ/edit)

## Participants

| Nom                      | Société         | Rôle                             |
| ------------------------ | --------------- | -------------------------------- |
| Pascal Gasp              | Starburst       | Solutions Engineer               |
| Thierry Salmon-Legagneur | Starburst       | Account Executive                |
| Patrick CHABLE           | BNP Paribas CIB | Responsable AI Platform          |
| Ludovic MAURILLON        | BNP Paribas CIB | Chef Enterprise Architecture CIB |
| Peter MEEHAN             | BNP Paribas CIB | Enterprise Architect CIB         |
| Goulven CHARLES          | BNP Paribas CIB | CDO CIB                          |
| Joao Manuel ALVES        | BNP Paribas CIB | Directeur d'Agence               |

## Action Items

- [ ] **CIB** — Revenir vers Starburst avec questions complémentaires et/ou proposition de prochaines étapes
- [ ] **Pascal** — Suivre avec Thierry si pas de retour CIB d'ici 2 semaines

## Synthèse

### Contexte et demande CIB

La demande principale de CIB était de comprendre comment Starburst peut aider dans la mise en place des Data Products et d'une plateforme IA agentique.

### Slides présentées

| Slide | Titre |
|---|---|
| Founding story | Histoire Presto/Trino → Starburst |
| FSI use cases | Exemples investment banking (AML, Fraud, Analytics, AI/ML, Agentic workforce…) |
| Platform overview | Inputs → Query Engine → Data Products → AI / Analytics |
| Federated by design | Architecture multi-cluster Stargate (Country A/B/C) |
| AI Aspirations. Data Roadblocks. | Courbe de maturité data → IA |
| Decoupling Data Storage from Consumers | **Démarche en 3 phases** (voir ci-dessous) |
| AIDA | AI Data Assistant — interface conversationnelle sur données gouvernées |
| Extend Enterprise Intelligence to custom agents | MCP Server + BYOLLM |
| Demo | Démo live Data Product + couche agentique |

### Démarche Starburst — 3 phases (slide "Decoupling Data Storage from Consumers")

1. **Fondation / Single Point of Access** — Unifier les accès aux silos de données ; découplage **technique** entre les consommateurs et les sources. Les consommateurs n'accèdent plus directement aux sources, ils passent par Starburst.
2. **Découplage fonctionnel** — Création d'objets métiers (vues / vues matérialisées). Les consommateurs ne travaillent plus sur les tables et catalogues bruts, mais sur des objets métiers exposés via des vues.
3. **Data Product / Urbanisation SI Data** — Regroupement des objets métiers via un **tenant logique**. Création d'un objet "chapeau" (le Data Product) qui regroupe, documente et contextualise ces objets métiers → urbanisation du SI Data et création de contextes métiers réutilisables.

### Démo Data Product + couche agentique

Présentation et démo de :
- **Starburst Data Product** et la plateforme Starburst
- **Couche agentique** (slide "Extend Enterprise Intelligence to custom agents") :
  - Starburst est la **fondation** aussi bien en termes d'accès à la donnée qu'en termes de sécurité
  - La couche agentique met à disposition des utilisateurs une couche d'**impersonation** : les utilisateurs conservent leurs droits sur la plateforme même s'ils passent par un agent

**Starburst MCP Server** — expose l'ensemble des ressources Starburst à une couche agentique externe :
  - Recherche de Data Products
  - Exécution de requêtes
  - Recherche de catalogues
  - À venir : accès à AIDA pour des scénarios **agent-to-agent**

**Deux chemins d'intégration possibles avec Starburst :**
1. **Agent Starburst (AIDA) + BYOLLM** — utilisation de l'agent Starburst avec le LLM on-prem du client, intégré dans la couche agentique existante
2. **MCP Server** — si le client dispose déjà d'une couche agentique, intégration directe via le MCP Server Starburst dans cet environnement

### Questions posées par CIB

- **Data Products** : questions sur ce que recouvre la notion de Data Product
- **Data Contract** (question posée par **Peter MEEHAN**) :
  - Starburst ne propose pas à ce jour de notion de Data Contract à proprement parler
  - Starburst s'appuie sur le **Data Product** et le **Data Product as Code** — formalisation YAML de la définition du Data Product — pour couvrir ce besoin de Data Contract
  - Starburst est **contributeur de l'initiative OSI (Open Semantic Inter-Exchange)**, qui travaille sur l'alignement entre le format "Data Product as Code" (YAML Starburst) et le format publié par OSI
  - Starburst attend la **stabilisation de cette initiative OSI** avant de l'intégrer formellement dans sa roadmap

### Next step

CIB revient vers Starburst pour d'éventuelles questions complémentaires et pour définir les prochaines étapes d'un travail commun.
