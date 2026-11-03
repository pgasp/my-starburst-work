# Carrefour Brazil — Context
_Consolidé : 2026-09-28 — 2 fichiers traités_

## Résumé Exécutif
Carrefour Brazil est en renouvellement (FY27 Q4, $22,869 ARR, échéance 20 décembre 2026) avec un risque de churn élevé lié à un usage quasi nul. La piste de sortie de risque est un workshop de fédération Salesforce + BigQuery à organiser dans l'environnement démo Starburst, mais le client est bloqué depuis 3 mois faute d'environnement de test côté prod. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : 🟡 Open Pipeline — S2 Scope, churn risk élevé (faible usage) → [[Carrefour Brazil.md]]
- **ARR** : $22,869 → [[Carrefour Brazil.md]]
- **Renouvellement** : 20 décembre 2026 → [[Carrefour Brazil.md]]
- **AE** : Nathan Kearns (reprise après le départ de Vanessa Issartel Penel) → [[Carrefour Brazil.md]]
- **SFDC** : [Carrefour Brazil Renewal FY27 Q4](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000PgGq0YAF/view) → [[Carrefour Brazil.md]]

## Dernière interaction
- 2026-07-01 — [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- "Sync interne Vanessa + Wesley — stratégie workshop démo fédération Salesforce + BigQuery. Suivi email Wesley : Elissandro confirme Marketing Cloud + Service Cloud + Data Cloud."

## Open Action Items
- [ ] Wesley — Résultat de la proposition workshop au champion Carrefour Brazil (status post-call 15h 2026-07-01 non confirmé) → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- [ ] Wesley — Collecter les use cases métiers du champion Carrefour Brazil pour la démo Salesforce + BigQuery → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- [ ] Pascal — Vérifier disponibilité instance Salesforce sur cluster demo (warpspeed2) + partager accès Wesley → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- [ ] Organiser AI Workshop avec Pascal + audience Carrefour élargie (demandé client) → [[Carrefour Brazil.md]]
- [ ] Qualifier l'opportunité BigQuery + DBT replacement (sandbox 7M BRL/an → ROI à démontrer) → [[Carrefour Brazil.md]]

## Points de blocage
- Risk Level : 🟡 Yellow — churn risk élevé (faible usage) → [[Carrefour Brazil.md]]
- Gustavo (Digiage Sales) a explicitement mentionné que la faible adoption représente un risque fort → [[Carrefour Brazil.md]]
- Le champion IT chez Carrefour Brazil n'a pas d'environnement lower — les changements se font en prod avec de courtes fenêtres de maintenance → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- Il manque d'autonomie pour connecter des sources (Salesforce, etc.) : dépend de nombreuses équipes internes → slow down massif → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- Depuis 3 mois : aucun progress sur le setup de l'environnement lower → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]

## Milestones
- Wesley a un call avec le champion Carrefour Brazil aujourd'hui à 15h (heure Brazil) — il propose l'option workshop + challenge sur les use cases business → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- Renouvellement : 20 décembre 2026 → [[Carrefour Brazil.md]]

## Stack Technique
- Stack : AWS (S3, Redshift) + GCP (BigQuery principal) + Oracle (décommissionné) + Salesforce → [[Carrefour Brazil.md]]
- GCP-first/GCP-only — AI conversationnel (AIDA) hors scope tant que Google n'est pas évalué → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- Green field : fédération Starburst (plusieurs sources sans déplacer la donnée) → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- Stratégie : workshop dans env demo Starburst (warpspeed2), datasets synthétiques calés sur use cases → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- **Salesforce products confirmés (Elissandro, 2026-07-01)** : Marketing Cloud + Service Cloud + Data Cloud → [[2026-07-01 - Internal Sync - Salesforce Federation Strategy.md]]
- Partenaire : Digiage (Wesley Forti + Gustavo Aranzana Fernandes) → [[Carrefour Brazil.md]]

## Matrice RACI locale
- Contact technique principal / Partner Digiage : Wesley Forti → [[Carrefour Brazil.md]]
- Relation commerciale partner : Gustavo Aranzana Fernandes → [[Carrefour Brazil.md]]
- AE Starburst : Nathan Kearns (ex : Vanessa Issartel Penel, partie) → [[Carrefour Brazil.md]]
- SA Starburst : Pascal Gasp → [[Carrefour Brazil.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (fichiers > 30j)
