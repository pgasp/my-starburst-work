**Attendees:**
- Stéphane Chabault — Starburst, AE
- Pascal Gasp — Starburst, SA
- Contact CNAV — CNAV, équipe data/SI (Speaker 3 — nom non identifié dans le transcript)

**Action Items:**
- Pascal to préparer une démo CNAV personnalisée (use cases : reconstitution vue 360° assuré + détection fraude sur pièces justificatives) pour le **3 juillet 14h00–15h30**
- Pascal to prendre 5 min avec le contact CNAV avant la démo pour affiner le scénario exact
- Stéphane Chabault to s'assurer que Franck, David et Lionel (CNAV) sont bien inscrits sur l'invitation du 3 juillet

**Meeting Summary:**
- Réunion courte (Franck, David, Lionel absents — invitation renvoyée pour le 3 juillet 14h–15h30)
- Deux cas d'usage CNAV identifiés pour la démo : (1) reconstitution de la vue fiscale et sociale de l'assuré, (2) détection de fraude sur pièces justificatives
- Stack : Oracle (SI opérationnels), Teradata (plateforme décisionnelle), SAS — S3/Parquet en stockage secondaire
- Système clé : RGCU (Référentiel Général des Carrières Uniques) — ~14–15M individus, ~100 trimestres chacun — opéré par la CNAV, partagé avec MSA, Agirc-Arrco et autres régimes
- Pascal propose une démo avec agent conversationnel AIDA sur un scénario personnalisé CNAV — contact CNAV valide la richesse du contexte pour construire un scénario percutant

*(Pas d'enregistrement Chorus)*

---------

# Cadrage Cas d'Usage — Préparation Démo CNAV

Jeudi 26 juin 2026

## Contexte de la réunion

Réunion raccourcie : Franck, David et Lionel (CNAV) n'ont pas reçu l'invitation à temps. Stéphane Chabault a renvoyé l'invitation pour le **vendredi 3 juillet, 14h00–15h30** avec tous les participants CNAV.

En attendant, Pascal et le contact CNAV (équipe data) ont utilisé le temps disponible pour cadrer les cas d'usage et préparer le scénario de démo.

## Cas d'usage 1 — Reconstitution vue 360° de l'assuré (« conseiller retraite augmenté »)

**Objectif métier :** reconstituer l'ensemble des éléments de carrière et de revenus d'un assuré pour calculer ses droits à la retraite correctement, et détecter les trous de carrière.

**Sources de données croisées :**
- RGCU — Référentiel Général des Carrières Uniques (trimestres cotisés, salaires déclarés via DSN)
- Revenus : salaires, indemnités maladie (Cnam), prestations branche famille, pensions de réversion, service militaire, retraite progressive
- Système interne CNAV : Circa/RCA (gestion et régularisation des carrières)

**Cas concrets discutés :**
- Calcul retraite sur les **25 meilleures années** (incluant indemnités maternité)
- Détection de trous de carrière (ex. 6 mois sans DSN en 2013) → campagne proactive → portail de régularisation en ligne
- Retraite progressive : assuré encore salarié + touche une pension partielle → revenus multiples à croiser

**Complexité :** données historiques sur 40 ans, régimes multiples (MSA, Agirc-Arrco, CNAV), complétude progressive du RGCU (petits régimes pas encore migrés).

## Cas d'usage 2 — Détection de fraude sur pièces justificatives

**Objectif métier :** identifier les bulletins de salaire ou pièces justificatives frauduleux utilisés pour déclarer des trimestres manquants.

**Pattern de fraude identifié :**
- Même type de bulletin de salaire (fausse entreprise, faux SIRET) utilisé dans plusieurs caisses
- Détection par corrélation de patterns sur les justificatifs soumis via le portail de régularisation

**Candidat naturel :** l'équipe fraude CNAV — ils ont une liberté vis-à-vis de la donnée et voient des cas que les autres métiers n'imaginent pas.

## Stack technique CNAV

| Couche | Technologie |
|---|---|
| SI opérationnels (RGCU, Circa/RCA) | Oracle |
| Plateforme décisionnelle | Teradata |
| Analytique / SAS | SAS |
| Stockage secondaire | S3 / Parquet |
| DSN (déclarations employeurs) | Flux mensuel injecté dans RGCU |

**Volumétrie RGCU :** ~14–15 millions d'individus × ~100 trimestres = grosse base Oracle, mais volume gérable selon le contact CNAV.

## Scénario de démo retenu

Pascal va construire un scénario de démo avec agent conversationnel AIDA illustrant :
- La fédération de sources (RGCU + revenus multi-branches)
- La reconstitution automatique du dossier assuré
- Une question naturelle : *"Quels sont les 5 risques de non-paiement ou de calcul incorrect de retraite ?"*

**Avant la démo du 3 juillet :** prendre 5 min avec le contact CNAV pour affiner le scénario sur un vrai cas métier CNAV.

## Prochaine étape

- **3 juillet 2026 — 14h00–15h30** : démo avec Franck, David, Lionel (CNAV) + Stéphane Chabault + Pascal
- Invitation envoyée par Stéphane Chabault
