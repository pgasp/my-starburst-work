**Attendees / Acteurs :**
- TRAN Khanh-Toan — BNP Paribas PA3i (auteur de la demande d'extension)
- CHTIOUI Hamza — BNP Paribas PA3i, Product Owner
- Xuan-Son NGUYEN — BNP Paribas, CTO AI & IT Innovation (négociation licence côté client)
- Thierry Salmon-Legagneur — Starburst, AE
- Korbi — Starburst, manager Pascal (validation de la licence d'extension)
- Pascal Gasp — Starburst, SA

**Action Items:**
- **Pascal** — 🔴 Accompagner ITGP STA / PA3i sur les deux chantiers de l'extension (OpenAPI ServiceNow + Jira, scoping ACL utilisateur via MCP) — fenêtre de 1 mois, licence expirant le **23 octobre 2026**
- **Pascal** — Vérifier le statut réel du support **TLS sur le connecteur Generic JDBC** (bloquant à l'origine du contournement OpenAPI) — roadmap produit / version cible
- **Thierry** — Poursuivre la négociation licence avec Xuan-Son NGUYEN ; l'extension sert de levier pour convertir le technical win en business win
- ✅ **Résolu** — Global CTO Groupe = **Jean-Michel Garcia**. Confirmé par la note du 2026-05-06 (« JMG Production » = *Jean-Michel Garcia Production*, où Emmanuel SALZARD porte le programme ITAM / production AI). Le « Cazart » de la note du 2026-09-17 était une inférence erronée de ma part — à corriger dans cette note
- **À clarifier** — Confirmer que « **ITGP STA** » (nommé dans le doc PA3i) correspond bien à l'équipe métier **IT Asset Management**

**Meeting Summary:**
- **Technical win acquis chez PA3i** : l'équipe plateforme valide techniquement la feature AIDA et souhaite l'intégrer à son offre de service. Thierry a engagé les négociations commerciales sur cette base
- **Business win pas encore acquis** : l'équipe métier **IT Asset Management** veut poursuivre son implémentation, notamment l'intégration **OpenAPI → ServiceNow**. Des tests restent à finaliser avant sa validation
- Une **extension de licence** a donc été demandée pendant la phase de négociation. Starburst a exigé une description formelle du use case pour instruire la demande → document produit par **TRAN Khanh-Toan** le 18/09/2026 (`Starburst_AI_PoC_Extention.pdf`)
- Thierry a relayé la demande à **Korbi** le 18/09/2026 (licence courante expirant le soir même). **Licence d'extension accordée, échéance 23 octobre 2026**
- Enjeu porté par Thierry dans sa demande : l'équipe métier concernée remonte directement au **Global CTO du Groupe BNP Paribas**, qui est le budget owner de l'extension de licence en cours de négociation avec Xuan-Son NGUYEN. Convertir le technical win en business win est un levier pour la négociation plus large

---------

# Extension PoC Starburst AI — PA3i

Jeudi, 24 septembre 2026

## Origine de la demande

Le PoC initial Starburst AI est terminé. Le périmètre était globalement bien cadré, mais **deux use cases critiques restent non couverts** en raison de prérequis techniques non identifiés lors du cadrage initial. D'où la demande d'extension d'un mois.

## Périmètre de l'extension (doc PA3i du 18/09/2026)

### 1. Intégration de nouveaux catalogues via le connecteur OpenAPI

Deux use cases prioritaires visent une source de données qui **nécessite le support TLS sur le connecteur Generic JDBC** de Starburst — non disponible dans la version actuelle.

> ⚠️ Le document initial écrivait « SQL support », corrigé par PA3i dans un mail de suivi : il s'agit bien de **TLS support**.

Approche alternative retenue : le **connecteur OpenAPI**. L'équipe projet avait tenté de l'intégrer pendant le PoC initial, mais la complexité et les exigences de configuration n'ont pas permis d'aboutir dans les délais.

Sources à intégrer et valider pendant l'extension :

| Source | Objectif |
|---|---|
| **ServiceNow** | Requêtes et récupération de données pilotées par l'IA sur les modules ITSM |
| **Jira** | Intégration des données de suivi de projet et de gestion des tickets |

### 2. Affinage du contrôle d'accès (ACL) et du scoping des rôles utilisateur

Le PoC initial a permis de comprendre comment Starburst applique les ACL aux rôles utilisateur lors des échanges via **MCP (Model Context Protocol)**. En revanche, le calendrier n'a pas permis d'explorer une nouvelle approche architecturale sur l'interaction de l'**agent externe** avec ce mécanisme.

Objectif de l'extension : concevoir et implémenter un mécanisme PoC garantissant que **l'agent externe communique avec le MCP Starburst en utilisant le scope et les permissions de l'utilisateur final**.

Enjeu : s'assurer que l'IA ne contourne pas les protocoles de sécurité et que la confidentialité des données est respectée selon le rôle organisationnel de l'utilisateur.

## Résultats attendus

1. Capacité de Starburst AI à ingérer et requêter les données ServiceNow et Jira via OpenAPI.
2. Framework de sécurité validé où l'agent externe respecte les ACL au niveau utilisateur à travers le MCP — condition d'une architecture production-ready et conforme.

## Timeline et ressources

- **Durée** : 1 mois à compter de l'activation de la nouvelle licence Starburst AI
- **Échéance licence** : **23 octobre 2026** (accordée par Korbi suite à la demande de Thierry du 18/09)

| Équipe | Rôle |
|---|---|
| **ITGP PA3I04** | Gestion et implémentation de la plateforme |
| **ITGP STA** | Lead et implémentation du use case |
| **Starburst** | Conseil / expertise |

## Contexte commercial

L'extension s'inscrit dans la négociation de licence en cours avec Xuan-Son NGUYEN (cf. [[2026-09-17 - Prolongation du PoC Starburst et Stratégie de Licences]]) : passage vers la licence AI plafonné à +10,7%, progression 1 500 → 2 000 vCPU cette année puis cible ELA en année 3.

Le technical win PA3i est acquis ; le business win de l'équipe IT Asset Management est le maillon manquant, et il pèse d'autant plus que cette équipe remonte au Global CTO Groupe, budget owner de la négociation.

*(Sources : `Starburst_AI_PoC_Extention.pdf` du 18/09/2026 + mail Thierry → Korbi du 18/09/2026 18h33 + contexte fourni par Pascal)*
