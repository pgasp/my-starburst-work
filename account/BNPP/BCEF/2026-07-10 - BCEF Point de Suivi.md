**Attendees:**
- Amy Traore — BCEF, Ingénieure d'Étude
- CHAABANI Anis — BCEF
- Christophe Grosmaire — BCEF, Architecte & Data Technology Lead
- Lucie Canuet — BCEF, Project Manager
- Pierre Bajac — BCEF, Directeur Projet
- Pascal Gasp — Starburst, Solutions Engineer
- Ravidhu Dissanayake — Starburst, Professional Services
- Thierry Salmon-Legagneur — Starburst, Account Executive

**Action Items:**
- **Ravidhu** — Rechercher des solutions et stratégies de migration de buckets depuis d'autres implémentations bancaires
- **Ravidhu** — Accompagner Christophe sur l'identification de la stratégie et la planification de la migration de buckets
- **Christophe** — Demander l'activation de l'accès Cloud Management et la mise à jour HMS à PA3i
- **Christophe** — Attendre la réponse PA3i sur les demandes de mise à jour du cache et l'activation Cloud Management
- **Christophe** — Clarifier les limites de complexité des stages et les paramètres de configuration avec l'équipe
- **Christophe** — Coordonner avec l'équipe APG sur la configuration MTLS et les détails du mécanisme d'authentification
- **Christophe** — Organiser une démonstration de performance DataStage avec les équipes Cardiff et Starburst dans deux semaines
- **Pascal** — Clarifier le mécanisme d'authentification MTLS et les prérequis de service account avec l'équipe APG
- **Pierre** — Gérer la phase de planification et coordonner les prérequis de l'audit pour la timeline mi-septembre
- **APG** — Déployer les fichiers de configuration API pour permettre la progression du POC

**Meeting Summary:**
- Cloud Management access activation, upgrade HMS et mise à jour du cache : en attente de réponse PA3i
- Migration de buckets identifiée comme sujet critique et complexe — stratégie à définir, validation backup/restore nécessaire
- Stage complexity limits actuellement plafonnées à 150 — l'équipe préfère une configuration structurée avant un ajustement à l'usage
- MarTech POC : connexion Adobe (Azure) → Starburst via APG avec authentification MTLS — stratégie d'isolation et access controls data products en discussion
- DataStage : performance 200 000 lignes/seconde sans spooling — supérieure aux métriques Cardiff — revue de performance détaillée planifiée
- Starburst intégré dans l'offre BNP DataHub ; instances standalone futures possibles mais ownership et timeline non définis
- Audit de l'implémentation BCEF terminé avec succès — findings applicables à d'autres entités BNP
- Prérequis POC confirmés ; phase de planification pilotée par Pierre, cible mi-septembre
- Alignement nécessaire sur la définition des data products (niveau table vs domaine) entre architectes BNP, Starburst et équipes internes
- Programme MarTech sponsorisé par le top management — résultats POC déterminants pour le déploiement sur Arval, Factor et autres entités

*[Watch on Chorus](https://chorus.ai/meeting/F64446BF069F418AAA786718D4C4398D)*

---------

# BCEF — Point de Suivi

Jeudi, 10 Jul 26

## Cloud Management & HMS — En attente PA3i

Christophe a lancé les demandes auprès de PA3i pour :
- Activation de l'accès Cloud Management
- Mise à jour HMS (version actuelle incompatible avec certaines fonctionnalités)
- Mise à jour du cache

Pas de réponse PA3i à ce stade — Christophe monitore.

## Migration de Buckets

Sujet identifié comme critique et complexe. Plusieurs dimensions :
- Stratégie de migration à définir (backup/restore, migration live, etc.)
- Implications architecturales potentielles
- Ravidhu mandaté pour rechercher des retours d'expérience d'autres implémentations bancaires chez Starburst

## Stage Complexity Limits

Limits actuellement plafonnées à 150. Deux approches débattues :
- Ajustement des paramètres de configuration en amont (approche préférée par l'équipe)
- Fine-tuning à l'usage

L'équipe privilégie l'approche structurée. Christophe doit clarifier les paramètres avec son équipe.

## MarTech POC — MTLS & APG

Connexion Adobe (hébergé sur Azure) → Starburst via la couche APG (API Gateway) avec authentification MTLS.

Points ouverts :
- Mécanisme MTLS : certificats mutuels, service accounts — Pascal doit clarifier avec l'équipe APG
- Stratégie d'isolation des données
- Contrôles d'accès sur les data products exposés
- Les fichiers de configuration API doivent être déployés par APG avant toute progression du POC

Programme MarTech sponsorisé au niveau senior — résultats POC structurants pour Arval, Factor et autres entités BNP.

## DataStage — Performance

DataStage a démontré une performance de 200 000 lignes/seconde en lecture sans spooling — au-dessus des métriques Cardiff.
Une revue de performance détaillée est planifiée avec les équipes Cardiff et Starburst dans deux semaines (Christophe organise).

## Audit BCEF & Planning POC

Audit de l'implémentation BCEF finalisé avec succès. Findings identifiés, applicables à d'autres entités BNP.

POC : prérequis confirmés — Pierre pilote la phase de planification avec une cible mi-septembre pour la validation des prérequis et l'allocation des ressources.

## Data Products — Alignement définition

Débat sur le niveau de granularité des data products : table-level vs domaine. Alignement nécessaire entre architectes BNP, équipes internes et Starburst avant de progresser.
