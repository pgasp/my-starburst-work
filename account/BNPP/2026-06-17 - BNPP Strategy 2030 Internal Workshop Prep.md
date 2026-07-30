**Attendees:**
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SA
- Steve Williamson — Starburst, RVP EMEA
- David Worth — Starburst, PSM (Professional Services)
- Max Fomenko — Starburst, PSM & RSA

**Action Items:**
- David Worth + Max Fomenko → Préparer framework document (approche utilisée avec BofA, Wells Fargo, UBS) avant le 25 juin
- Thierry → Traiter le sujet Denodo avec Son en premier, puis proposer dates workshop (semaine du 29 juin)
- Thierry → Envoyer deck BNPP Workshop à l'équipe avant la revue interne du 25 juin
- Thierry → Revenir vers Son avec composition de l'équipe Starburst + proposition première session
- Pascal → Participer à la revue interne du **25 juin à 13h30** (FR)
- David → Sync avec Emma sur la perspective produit (look & feel vs data products route)

**Meeting Summary:**
- Suite au déjeuner avec Xuan-Son NGUYEN (CTO PA3i), PA3i a ouvert une fenêtre pour participer à leur planification stratégique 2030 — opportunity à saisir maintenant sur 2026-2027.
- Son veut travailler sur 3 axes : Data, Agentic AI & Automation, Tech & Infra — avec objectifs de réduction des coûts groupe et amélioration du time-to-delivery.
- Migrations ciblées : Teradata, SAS (logiciel), Hadoop → Cloud, DataStage — nécessite une vue groupe consolidée + assessment coût/migration + business value assessment/ROI.
- Cardif = showcase pour la migration SAS (déjà à l'étape 1 : ODBC → Starburst comme query engine sur le datalake).
- Databricks présent dans la stratégie 2028-2030 (pression investment rounds BNP) — stratégie Starburst : se positionner en partenariat avec Databricks, pas en compétition.
- Son veut supprimer Denodo du groupe — opportunité à adresser.
- ELA : Son juge $2-3M trop élevé — Thierry envisage €1-1.5M/an si le scope migration le justifie.
- Steve souligne que Son n'est pas encore un champion transparent (pas de partage de coûts/volumes) — nécessite de construire la confiance avant d'obtenir les chiffres (analogie HSBC/Thomas).
- Prochaine étape : David + Max préparent un framework "voici comment on a abordé ça avec d'autres grandes banques", à présenter à Son semaine du 29 juin.

*(No Chorus recording — réunion interne)*

---

# BNPP Strategy 2030 — Internal Workshop Preparation

Mercredi 17 juin 2026

## Contexte stratégique PA3i / Son

- Xuan-Son NGUYEN (CTO PA3i) a ouvert la porte suite au déjeuner avec Emma et Thierry — accès à la documentation interne PA3i (⚠️ **4 premiers slides confidentiels BNP — usage interne uniquement**)
- PA3i veut co-construire une feuille de route jusqu'en 2030 avec Starburst
- 3 axes stratégiques : **Data · Agentic AI & Automation · Tech & Infra**
- Objectifs : réduction coûts groupe + amélioration time-to-delivery
- Son est en phase de cadrage interne — pas encore champion transparent, joue son propre jeu politique

## Périmètre migrations ciblées

- **Teradata** — BCEF = principal utilisateur (retail banking France, volumes massifs)
- **SAS** (logiciel, pas SaaS) — BCEF + Cardif + Risk
- **Hadoop → Cloud** — en grande partie déjà fait
- **DataStage** — dans le scope
- Vue groupe nécessaire : toutes les entités ont des stacks différentes (Teradata + SAS, XYZ, etc.)

## SAS Migration — état actuel

3 étapes identifiées :
1. **Étape 1** (en cours) — Starburst comme query engine via ODBC sur le datalake → Cardif déjà engagé
2. **Étape 2** (août LTS) — Connecteur SAS productisé avec Emma → accès aux fichiers SAS existants derrière Starburst
3. **Étape 3** — À définir

Cardif = **showcase** pour la migration SAS : entité pilote, 1 des 4 sociétés ayant validé le connecteur ODBC (contact direct Laurent Poulin Engineering).

## Positionnement Databricks

- BNP/PA3i a investi dans Databricks (rounds financiers) → pression sur le groupe pour l'adopter
- Databricks dans la roadmap 2028-2030 de PA3i
- **Stratégie Starburst : se positionner en partenaire de Databricks, pas en concurrent** — coexistence et optimisation (David : "coexist and optimized strategy, we've done before")
- Fenêtre d'action pour Starburst : **2026-2027** avant l'arrivée de Databricks

## AI & AIDA

- Travail avec ITG sur sujet **ITAM (IT Asset Management)** — MCP server
- Sujet **ZAP** également en cours avec ITG
- Éléments apportables à un ELA si couverture migration complète

## ELA

- Discussion ELA déjà engagée l'année dernière — Son avait jugé $2-3M trop élevé
- Rouverture du sujet si le scope migration (Teradata + SAS + Hadoop) le justifie
- Thierry envisage €1-1.5M/an comme cible réaliste
- Son reste ouvert ("why not") si ça s'inscrit dans la migration

## Challenge : manque de transparence de Son

- Son ne partage pas encore les coûts/volumes actuels — analogie HSBC (Thomas était transparent, Son ne l'est pas encore)
- Steve : construire la confiance avant d'avoir les chiffres → montrer de la valeur d'abord
- Pascal : poser la question lors du prochain workshop — *"êtes-vous prêts à partager les chiffres pour qu'on puisse construire le ROI ?"*
- Exemples à utiliser : Bank of America, Wells Fargo, UBS — David + Max préparent le framework

## Next Steps

| Date | Action | Responsable |
|------|--------|-------------|
| Avant 25/06 | Deck BNPP Workshop envoyé à l'équipe | Thierry |
| Avant 25/06 | Framework document (approche BofA/WF/UBS) | David + Max |
| **25/06 — 7h30 NY / 13h30 FR / 12h30 Max** | Revue interne | David, Max, Thierry, Pascal |
| Semaine du 29/06 | 1ère session avec Son (après Denodo) | Thierry + équipe |
