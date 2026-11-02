**Attendees:**
- Pascal Gasp — Starburst, Solutions Architect
- Thierry Salmon-Legagneur — Starburst, responsable secteur public (AE)
- Stéphane Lopez — IMSA, Directeur des Opérations du SI des Services Partagés (Data, Finance/compta/fiscalité, SIRH, socle fonctionnel : GED, workflow, habilitations métiers)
- Brahim Bennour — IMSA, Direction des Services Partagés, en charge de sujets Data (décisionnel + technique, évolution des produits)
- Nicolas Lesueur — IMSA, Architecte data, ligne produit Data

**Action Items:**
- Thierry to envoyer le contrat standard Starburst (en anglais) pour relecture anticipée
- Stéphane to vérifier en interne si un contrat en anglais est acceptable (préférence juridique pour un contrat en français)
- Stéphane to débriefer avec Nicolas (et « Marine » — nom à confirmer) l'analyse du risque de souveraineté
- IMSA to revenir vers Starburst après le tour d'horizon des solutions — débrief promis dans tous les cas (y compris en cas de non-sélection)
- Thierry / Pascal to préparer une proposition intégrant les demandes contractuelles de Stéphane (voir § Exigences contractuelles) — _non formalisé pendant le call, à confirmer_

**Meeting Summary:**
- Objet : éléments de licence/tarif et **souveraineté**, nécessaires au dossier de décision ; le POC Starburst est considéré comme terminé
- Calendrier : 2e POC (2e outil) démarré ; **choix de l'éditeur et contractualisation d'ici fin 2026**
- **Souveraineté = critère potentiellement bloquant** (Stéphane : « s'il n'y a pas de souveraineté… on s'arrête là ») — le caractère américain de Starburst est identifié comme le point faible de l'offre
- Estimation budgétaire présentée : 192 vCPU, contrat 3 ans, **~238 k$/an max** (via centrale d'achat, marge incluse) + Guided Deployment **~47 k$ HT** — facturation en dollars
- Stéphane veut des éléments de cadrage **réalistes** (représentatifs du prix post-négociation), pas un prix d'appel
- Exigences contractuelles : contrat **5 ans**, grille de prix vCPU pour la croissance, **cap sur le renouvellement**, **clause de changement de contrôle** (rachat de Starburst)

*(Transcript fourni par Pascal — `IMSa.txt`, transcription automatique de qualité moyenne)*

---------

# Point Licence Starburst — IMSA

Mercredi, 15 Oct 26

## Contexte et calendrier

- IMSA modernise sa plateforme data ; la brique data virtualisation est jugée « très, très importante ».
- POC Starburst réalisé et terminé. Le modèle de licence fait partie des critères de décision.
- **Deuxième POC (deuxième outil) démarré.** Objectif : outil identifié et **contrat signé avec l'éditeur retenu d'ici fin d'année**.
- Concurrence : Denodo seul concurrent restant ; **Dremio sorti** suite à son acquisition par SAP — _information communiquée par Pascal, non évoquée explicitement dans le transcript_.
- IA : Stéphane ne connaît pas assez le produit pour se prononcer sur l'apport IA ; ce n'était pas l'objet du POC.

## Souveraineté — position IMSA

Stéphane Lopez : dans le contexte géopolitique actuel, un composant stratégique du SI d'origine américaine est devenu « presque bloquant ». Risque cité : une décision du gouvernement américain interdisant la vente/l'usage hors des États-Unis. Il veut savoir comment Starburst adresse ce risque — si la réponse n'est pas satisfaisante, ce sera un motif de rejet indépendamment de la qualité du produit.

Questions posées :
1. **Dépendance technique** : la plateforme fonctionne-t-elle de façon autonome on-prem, ou une clé/un composant central peut-il couper l'usage (analogie avec les avions américains) ?
2. **Réversibilité** : que perd-on en passant de Starburst à Trino ?

## Souveraineté — réponses Starburst

- **Self-managed, on-prem** : aucune donnée ne transite vers Starburst, pas de SaaS, aucune visibilité de Starburst sur les données.
- **Zéro dépendance technique** : la licence est fournie pour la durée du contrat ; pendant cette durée, aucune décision américaine ne peut couper l'usage. À l'échéance, sans renouvellement de licence, le produit ne peut plus être utilisé.
- **Cœur open source Trino** : Starburst suit les releases Trino. Références citées : DGFiP (Trino), CNAM (Cœur Data, projet 5 ans avec Starburst), BNP, Crédit Agricole (souveraineté adressée il y a 2 ans, axe hybridation), OVH (data platform bâtie sur Trino), Ministère des Armées (discussion avancée, même question de souveraineté).
- **Formats ouverts** : les données restent dans les sources existantes ou dans le data lake en formats ouverts (Iceberg) — pas de lock-in comme avec un Oracle.
- **Réversibilité vers Trino — ce qui est perdu** : la couche sécurité (BIAC, à réimplémenter), l'intégration/déploiement (exemple d'un assureur client : 1 mois d'effort sur Trino vs 1 semaine avec Starburst), le support éditeur (retour à la communauté). Architecture hybride Starburst + Trino possible.
- **Seul point de verrou identifié (soulevé par Nicolas)** : la **couche sémantique / Data Products**, propriétaire Starburst. Réponse Pascal : un Data Product équivaut à un schéma + vues ; en sortie on perd la documentation et la simplicité d'usage de l'UI, pas les objets.
- Ouverture illustrée par le **connecteur Informix** développé pendant le POC.

## Modèle de licence et estimation

- Facturation **au nombre total de vCPU** (coordinateurs + workers), **tous environnements confondus** — aucune limite sur le nombre d'environnements, répartition libre.
- Contrats **3 ans** facturés annuellement, prix fixe sur la durée. Inclus : support 24/7, toutes mises à jour mineures et majeures.
- Pas de réflexion en cours chez Starburst sur un autre modèle (ex. consommation) selon Thierry — le contrat fige les conditions (question de Brahim).
- **Dimensionnement estimé : 192 vCPU** (enveloppe volontairement prudente, ajustable ; validée par Pascal/Nicolas d'après le POC — démarrer petit puis grossir) :

| Environnement | Architecture | vCPU |
|---|---|---|
| Production | 1 coordinateur + 3 workers × 32 vCPU | 128 |
| Pré-production | 1 coordinateur + 3 workers × 8 vCPU | 32 |
| Dev + Qualification (mutualisés) | 1 coordinateur + 3 workers × 8 vCPU | 32 |

- **Estimation : ~238 k$/an maximum** sur 3 ans, via centrale d'achat (marge distributeur incluse). _Transcription ambiguë (« 238.240 par an ») — chiffre exact à vérifier avec Thierry._
- **Facturation en dollars** côté Starburst ; conversion en euros par le distributeur (écart ~10 % évoqué).
- **Centrales d'achat** : Starburst référencé **UGAP** et **RESAH** (transcrit « raisin ») ; IMSA préfère éviter l'UGAP (marges élevées, peu réactive) et peut passer par d'autres centrales.

## Services

- **Guided Deployment** (post-signature, quasi systématique) : mise en place dans le contexte IMSA (droits, connecteurs) et transfert de compétences — **~47 k$ HT** via le circuit de distribution (marge large).
- Starburst n'est pas une ESN : services d'éditeur uniquement.
- **Connecteur Informix** : mis à disposition après contractualisation. Deux options : IMSA le maintient, ou Starburst le maintient via une **enveloppe de services de 5 à 10 jours** (mises à jour du connecteur).

## Exigences contractuelles exprimées par IMSA (Stéphane Lopez)

- Ne pas se contenter d'une commande 3 ans via centrale : **contrat de 5 ans**.
- **Grille de prix vCPU** pour la croissance du volume intégrée au contrat (éviter un prix d'entrée bas suivi d'une évolution hors de proportion).
- **Conditions de renouvellement plafonnées (cap)** à l'issue du contrat.
- **Clause de changement de contrôle** : contrat valable même en cas de rachat de Starburst (expérience passée d'engagements non repris).
- Objectif : **8 à 10 ans de visibilité** — 5 ans est jugé court, le plein volume étant atteint vers la fin du contrat.

Réponses Thierry : contrats jusqu'à **5 ans** possibles (7 ans demandés par le Ministère des Armées, non accordés à ce jour) ; le coût des vCPU additionnels sur la durée est quasi systématiquement inclus ; clauses de renouvellement possibles.

## Contrat — langue

- Starburst propose d'envoyer son contrat standard (en anglais) pour relecture anticipée.
- Stéphane : les juristes IMSA préfèrent un contrat en français (valeur juridique des termes) — à vérifier en interne ; Microsoft, IBM, etc. fournissent des contrats en français.

## Prochaines étapes

- IMSA finit son tour d'horizon, puis soit un 2e tour avec Starburst (sujets financiers ou compléments techniques), soit un débrief expliquant la non-sélection.
- Décision attendue rapidement — choix avant fin 2026.

## Points d'attention (Pascal)

- La souveraineté est **le** risque de l'opportunité : préparer un argumentaire écrit (clause de continuité de licence, réversibilité Trino, formats ouverts, références secteur public) pour l'analyse interne de Stéphane/Nicolas.
- Pendant le call, Thierry a indiqué « on n'a pas pour le moment tout ce qui est IA sur Starburst », alors qu'AIDA a été configuré pendant le POC (cf. [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]) — message à clarifier si l'IA devient un critère.
- Clauses demandées (5 ans, grille de croissance, cap de renouvellement, changement de contrôle, contrat en français) → à valider avec Deal Desk / Legal Starburst.
