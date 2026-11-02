# Partner — Context
_Consolidé : 2026-09-28 — 4 fichiers traités_
_Compte multi-entités : Claranet, Datanexion, Devoteam (archivé) — pas de fiche `Partner.md` unique, Pipeline agrégé depuis `<Sous-partenaire>.md`_

## Résumé Exécutif
Deux partenariats actifs : Claranet (partenaire officiel hébergement/intégrateur, annoncé le 11/09/2026, déjà actif via le compte INCA) et Datanexion (SI/intégrateur Afrique/EMEA, sizing en cours pour un client bancaire — 576 vCPUs Option Balanced / 240 vCPUs Option Lean, Phase 1 cluster unique). Devoteam (collaboration blog post AI, avril 2026) est archivé, sans suite connue. _(synthèse générée — à vérifier)_

## Pipeline
- **Claranet — Statut** : 🤝 Partenaire officiel — hébergement / intégrateur, annoncé publiquement le 11/09/2026 → [[Claranet/Claranet.md]]
- **Claranet — Produit** : SEP (hébergement client) → [[Claranet/Claranet.md]]
- **Datanexion — Statut** : 🤝 Partenaire — SI / intégrateur (à confirmer dans SFDC) → [[Datanexion/Datanexion.md]]
- **Datanexion — Opportunité** : Client bancaire (sizing en cours — pas d'opp SFDC ouverte connue) → [[Datanexion/Datanexion.md]]
- **Datanexion — AE** : Thierry Salmon-Legagneur → [[Datanexion/Datanexion.md]]

## Dernière interaction
- 2026-07-21 — [[Datanexion/2026-07-21 - Cluster Sizing Recommendation.md]]
- "Phase 1 — cluster unique. Pour 130 utilisateurs BI simultanés avec SLA cible < 5 s :"

## Open Action Items
- [ ] Relever la limite QPS au-dessus de 40 — défaut SEP = 40, le cluster semble sous-dimensionné à tort → [[Datanexion/2026-07-21 - Cluster Sizing Recommendation.md]]
- [ ] Taille cible des fichiers Iceberg : 64–512 MB — petits fichiers = overhead indépendant du cluster → [[Datanexion/2026-07-21 - Cluster Sizing Recommendation.md]]
- [ ] Thierry — compiler les inputs sizing → livrer une estimation au client d'ici fin de journée → [[Datanexion/2026-07-03 - Sizing Session Guy Tsanga.md]]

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

## Matrice RACI locale
- Data & AI practice leader — Claranet : Clément Mary (contact principal, initie le partenariat) → [[Claranet/Claranet.md]]
- Architecte / responsable projet — Datanexion : Guy Tsanga (interlocuteur technique principal) → [[Datanexion/Datanexion.md]]
- AE Starburst (Claranet + Datanexion) : Thierry Salmon-Legagneur → [[Claranet/Claranet.md]], [[Datanexion/Datanexion.md]]
_(synthèse générée — à vérifier, si non vide)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (dernier fichier daté : 2026-07-21, hors fenêtre 30j depuis le 2026-09-28)
