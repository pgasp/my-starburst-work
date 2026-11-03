# Partner — Context
_Consolidé : 2026-11-03 — 1 fichiers traités_
_Compte multi-entités : Claranet, Datanexion, Devoteam (archivé) — pas de fiche `Partner.md` unique, Pipeline agrégé depuis `<Sous-partenaire>.md`_

## Résumé Exécutif
Deux partenariats actifs : Claranet (partenaire officiel hébergement/intégrateur, annoncé le 11/09/2026, déjà actif via INCA, deal conjoint antérieur Clariane, piste infra/exploitation évoquée dans le contexte ADP) et Datanexion (SI/intégrateur, sizing pour un client bancaire en juillet 2026). Aucune action ouverte récente (< 90 jours) ; Devoteam est archivé. _(synthèse générée — à vérifier)_

## Pipeline
- **Claranet — Statut** : 🤝 Partenaire → [[Claranet/Claranet.md]]
- **Claranet — Type** : Partenaire officiel — hébergement / intégrateur, annoncé publiquement le 11/09/2026 → [[Claranet/Claranet.md]]
- **Claranet — Produit** : SEP (hébergement client) — Opportunité / ARR / AE : — ; SFDC : [à compléter] → [[Claranet/Claranet.md]]
- **Datanexion — Statut** : 🤝 Partenaire — SI / intégrateur (à confirmer dans SFDC) → [[Datanexion/Datanexion.md]]
- **Datanexion — Opportunité** : Client bancaire (sizing en cours — pas d'opp SFDC ouverte connue) → [[Datanexion/Datanexion.md]]
- **Datanexion — AE** : Thierry Salmon-Legagneur → [[Datanexion/Datanexion.md]]

## Dernière interaction
- 2026-07-21 — [[Datanexion/2026-07-21 - Cluster Sizing Recommendation.md]]
- "Phase 1 — cluster unique. Pour 130 utilisateurs BI simultanés avec SLA cible < 5 s :"

## Open Action Items
_aucune donnée trouvée_ (les 3 items précédents proviennent de fichiers Datanexion des 03/07 et 21/07/2026, > 90 jours)

## Points de blocage
- "Thierry a réaffirmé la position : ne pas déployer Prod sur Starburst + Dev sur Trino OSS — deux systèmes différents = risque opérationnel et divergence de comportement. Guy a pris note." → [[Datanexion/2026-07-03 - Sizing Session Guy Tsanga.md]]
- "⚠️ Coordinator 16 vCPU / 64 GB en dessous du recommandé (32/128) pour 130 sessions BI simultanées. Monitorer JMX coordinator en priorité pendant le POV. [COORD-RISK]" → [[Datanexion/2026-07-21 - Cluster Sizing Recommendation.md]]
- "DR et HA sont traités en Phase 2 — impact licence à valider avec l'AE avant signature." → [[Datanexion/2026-07-21 - Cluster Sizing Recommendation.md]]

## Milestones
- "Phase 2 : DR + ad-hoc SQL (non scopés Phase 1)" → [[Datanexion/Datanexion.md]]
- "Si hot data < 2 To → Warp Speed pourrait réduire le cluster prod de 30–40 % et absorber la pression réseau. Tier Elite requis — impliquer l'AE pour le trade-off financier." → [[Datanexion/2026-07-21 - Cluster Sizing Recommendation.md]]

## Stack Technique
- Architecture cible Datanexion : SAP IQ → MinIO (Iceberg) → Starburst Enterprise (SEP on-prem) → [[Datanexion/Datanexion.md]]
- Sizing Phase 1 livré 2026-07-03 : 576 vCPUs (Option 1 Balanced) / 240 vCPUs (Option 2 Lean) → [[Datanexion/Datanexion.md]]
- "Sécurité centralisée dans Tableau (compte de service unique vers Starburst, RLS fonctionnel au niveau portefeuille/agence)" → [[Datanexion/2026-07-03 - Sizing Session Guy Tsanga.md]]
- "Pas de connecteur SAP nécessaire : la donnée atterrit déjà sur MinIO, Starburst interroge les tables Iceberg directement" → [[Datanexion/2026-07-03 - Sizing Session Guy Tsanga.md]]
- Claranet : infrastructure hébergée en France sur la Claranet OpenShift Cloud Platform (IaaS Kubernetes) → [[Claranet/Claranet.md]]
- "Starburst apporte : fédération de requêtes cross-sources sans déplacement/duplication de données, moteur Trino open source" → [[Claranet/Claranet.md]]
- Partenaire intégrateur/hébergeur déjà actif via le compte INCA (hébergé via Claranet) → [[Claranet/Claranet.md]]
- "Cible : secteurs régulés (finance, administration publique, santé)" → [[Claranet/Claranet.md]]
- "3 piliers souveraineté : cadre légal/localisation (hébergement France, juridiction UE), opérations/contrôle d'accès (administration France), continuité technologique (composants open source, réversibilité)" → [[Claranet/Claranet.md]]
- "Certifications visées : ISO 27001, ISO 27701 ; sectorielles HDS (santé), PCI DSS (paiement)" → [[Claranet/Claranet.md]]
- "Deal conjoint antérieur : **Clariane** (2025-2026) — Order Form négocié entre Thierry et Clément Mary (retrait de l'onboarding/jours de services de la proposition finale)" → [[Claranet/Claranet.md]]
- "Piste évoquée (2026-09-17, contexte ADP) : Claranet pourrait couvrir la partie infra/exploitation (hébergement, supervision VM, scaling) pour des clients sans Kubernetes ni automatisation infra mature" → [[Claranet/Claranet.md]]

## Matrice RACI locale
- Data & AI practice leader — Claranet : Clément Mary (contact principal, initie le partenariat et les demandes de session) → [[Claranet/Claranet.md]]
- Claranet, cités sur le deal Clariane : Valentin Pauchet, Vincent Damiens, Sylvain Masset, Johan Le Bars → [[Claranet/Claranet.md]]
- Architecte / responsable projet — Datanexion : Guy Tsanga (interlocuteur technique principal) → [[Datanexion/Datanexion.md]]
- AE Starburst (Claranet + Datanexion) : Thierry Salmon-Legagneur → [[Claranet/Claranet.md]], [[Datanexion/Datanexion.md]]
- SA Starburst : Pascal Gasp → [[Claranet/Claranet.md]], [[Datanexion/Datanexion.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (`Claranet/Claranet.md` modifié le 2026-09-18, hors fenêtre 30j)
