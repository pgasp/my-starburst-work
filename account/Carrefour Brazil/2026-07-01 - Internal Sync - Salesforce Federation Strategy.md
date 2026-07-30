**Attendees:**
- Pascal Gasp — Starburst, SA
- Vanessa Penel — Starburst, AE (France)
- Wesley — Starburst, AE (Brazil)

**Action Items:**
- Wesley to propose the workshop option to the Carrefour Brazil contact at his 3 PM meeting (today, 2026-07-01) and send a follow-up email if notable updates
- Wesley to gather business use cases from the Carrefour Brazil contact for the Salesforce + BigQuery federation demo
- Pascal to verify Salesforce instance availability on the Starburst demo cluster and share access with Wesley

*(No Chorus recording — internal Starburst sync)*

---------

# Carrefour Brazil — Internal Sync — Salesforce Federation Strategy

Mardi, 01 Jul 26

## Contexte & stack client

- Carrefour Brazil (appelé localement "Kaif") est un compte **GCP-first / GCP-only** — BigQuery est le DWH principal
- La piste de fédération initiale était **Oracle + BigQuery**, mais Oracle a été décommissionné depuis
- Nouvelle piste : **Salesforce + BigQuery federation** — le champion IT côté client a demandé si c'était faisable
- Pascal a envoyé un email expliquant le fonctionnement du connecteur Salesforce → bien reçu par Wesley

## Positionnement & différenciation

- L'angle AI conversationnel (AIDA) est hors scope pour l'instant : compte GCP-first, ils doivent évaluer Google en priorité
- L'angle **cost saving BigQuery** est mentionné mais reste difficile : Google peut résoudre nativement (capacity limits, vCPU caps) → pas de différenciation forte
- **Seul green field identifié : la capacité de fédération** de Starburst (connecter plusieurs sources sans déplacer la donnée, accélérer la production de data products)

## Blocage côté client

- Le champion IT chez Carrefour Brazil **n'a pas d'environnement lower** — les changements se font en prod avec de courtes fenêtres de maintenance
- Il **manque d'autonomie** pour connecter des sources (Salesforce, etc.) : dépend de nombreuses équipes internes → slow down massif
- Depuis 3 mois : aucun progress sur le setup de l'environnement lower

## Stratégie convenue

- Plutôt qu'attendre que le client configure son propre environnement, **faire un workshop dans l'environnement demo Starburst** : montrer la fédération BigQuery + Salesforce en live
- Pascal peut générer des datasets synthétiques + data products calés sur le use case business dès que Wesley identifie les use cases concrets
- Wesley viendra au workshop avec les business stakeholders pour créer de la demande de leur côté ("wow, I want this")
- Si un POV/licence temporaire est nécessaire, des contraintes internes s'appliquent (business case, scope temps limité, pas de rallonge)

## Prochaines étapes

- Wesley a un call avec le champion Carrefour Brazil **aujourd'hui à 15h (heure Brazil)** — il propose l'option workshop + challenge sur les use cases business
- Si la conversation est notable : Wesley envoie un email à Pascal & Vanessa
- Pascal vérifie la disponibilité d'une instance Salesforce sur le cluster demo (warpspeed2)

## Follow-up Wesley — Email 2026-07-01 (post-call 15h)

Email de Wesley Forti à Vanessa + Pascal (18h56) :

> Elissandro was told the bank has Marketing Cloud, Service Cloud, and Data Cloud for the SF platform.

**Salesforce products confirmés chez Carrefour Brazil :**
- **Marketing Cloud** — gestion campagnes marketing
- **Service Cloud** — support client / ticketing
- **Data Cloud** (ex-Genie) — CDP, unification de profils clients

→ Context clé pour le workshop : les trois clouds Salesforce sont présents → use cases potentiels riches (ex : fédérer Data Cloud + BigQuery pour une vue 360° client, ou Marketing Cloud + transactions BigQuery pour scoring campagne)
