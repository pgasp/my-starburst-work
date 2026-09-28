**Attendees:**
- Ali Salehabadi — ADP, Responsable département Digital & Data (Direction du Numérique et Transformation)
- Speaker 3 (non identifiée nommément dans le transcript, probablement Ghislaine) — ADP, Responsable pôle Data au sein de la DSI (équipe d'Ali), arrivée récemment
- Adrien Bourdais — ADP, expert technique Data (équipe de Ghislaine)
- Alexandre [Expert] — ADP, développeur / chef de projet (équipe de Ghislaine)
- Speaker 6, Speaker 7 — participants ADP additionnels, non identifiés nommément dans le transcript
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, Solutions Architect

**Action Items:**
- Thierry / Starburst à envoyer à ADP un questionnaire de sizing/coûts
- Ali (ADP) à faire compléter le questionnaire par les équipes pour obtenir une estimation de coût
- Thierry à organiser une session de suivi (~1h) la semaine prochaine sur la partie Data Products + IA (AIDA), avec Adrien, Alexandre, Ghislaine et Alice (ADP)
- ADP à proposer un ou deux créneaux pour cette session de suivi

**Meeting Summary:**
- Contexte ADP : stack legacy SAP (BO, BODS) ; virage cloud ces dernières années (Azure Data Factory, Power BI) ; tendance actuelle de retour vers l'on-prem (déploiement de stockage S3-compatible Pure Storage) pour raisons de coûts (préférence Capex vs Opex) et de souveraineté/confidentialité de certaines données (exposition à des lois extraterritoriales)
- Stratégie cible : les nouveaux projets démarrent on-prem, extension vers le cloud seulement si besoin — inverse du fonctionnement actuel (cloud par défaut)
- Sources de données ADP : mix Oracle, PostgreSQL, SQL Server, fichiers Excel/CSV, API
- Pas de connecteur SAP ECC/BW natif chez Starburst — Pascal recommande, pour SAP spécifiquement, un pipeline intermédiaire vers le data lake plutôt qu'un connecteur dédié (documentation SAP fermée) ; un connecteur sur-mesure reste possible si le volume de données le justifie (référence : connecteur Informix développé en ~1,5 semaine)
- Pas de Kubernetes chez ADP actuellement — confirmé que Starburst peut tourner sur VMs/bare metal (Linux préféré), avec supervision manuelle du scaling plutôt que l'auto-scaling natif K8s
- Démo live Pascal : fédération Starburst sur un cluster unique interrogeant Oracle + SQL Server + S3 en une seule requête ; gestion de profils utilisateurs (BIAC — sécurité au niveau colonne/ligne, data masking, référence client CNAM) ; vues matérialisées (requête passée de 11s à <1s) ; format Iceberg (time travel, snapshotting, rétention par défaut 7 jours)
- Argument réversibilité / absence de lock-in : cœur moteur = Trino open source, format Iceberg ouvert — pas de dépendance à un format propriétaire même en cas d'arrêt du contrat
- Modèle commercial : abonnement, contrats initiaux de 3 ans facturés annuellement, coût basé sur le nombre de vCPU (coordinateur + workers) par cluster (prod/préprod/dev) ; le coût inclut licence logicielle, support 24/7, mises à jour mineures/majeures ; offre "Onboarding Guide" pour les nouveaux clients
- ADP a demandé un exercice de chiffrage concret avant d'aller plus loin techniquement — accepté par Thierry (envoi d'un questionnaire de sizing)

*(No Chorus recording — transcript fourni manuellement par Pascal, pas de lien Chorus associé)*

---------

# Présentation de la solution Starburst pour l'hybridation des données

Jeudi, 17 sept. 26

## Contexte et besoins ADP

Ali Salehabadi introduit le contexte : stack legacy SAP (BO/BODS), virage pris ces dernières années vers des technologies Microsoft (Azure Data Factory, Power BI), mais tendance actuelle de retour vers l'on-prem — infrastructures S3-compatibles (Pure Storage, stockage seul, pas de compute) en cours de déploiement. Deux moteurs à ce retour : la préférence ADP pour le Capex plutôt que l'Opex (ADP se définit comme "une boîte d'infrastructures"), et la volonté de mieux maîtriser des données confidentielles/sensibles à cause de lois extraterritoriales.

Stratégie cible confirmée par Ali : un projet qui démarre part désormais d'abord on-prem, et va sur le cloud seulement si besoin — l'inverse du fonctionnement actuel où le cloud est le choix par défaut.

Sources de données actuelles : mix hétérogène — Oracle, PostgreSQL, SQL Server, fichiers Excel/CSV, API. Pascal note que cette hétérogénéité "tire vraiment la valeur de Starburst".

## Positionnement Starburst / Trino

Thierry retrace l'origine de Trino (ex-Presto, développé par Facebook puis fork Starburst avec l'arrivée d'anciens de Facebook et Teradata) — moteur open source le plus utilisé au monde (repris chez AWS/Athena, GCP, Microsoft, Dell, HP, Cloudera...), Starburst en étant la version entreprise. Positionnement : moteur d'accès unique (single point of access) à toutes les données via SQL, fédération sur data lake / data warehouse / NoSQL / streaming, agnostique de la plateforme (on-prem, cloud, hybride).

## Architecture et fonctionnement

Pascal détaille : plateforme = moteur massivement parallèle avec auto-scaling (natif si Kubernetes, sinon supervision manuelle sur VMs/bare metal). Principe de "gateway" sur la donnée : découplage technique entre consommateurs et sources, puis couche sémantique (vues / objets métiers) pour découpler fonctionnellement, puis urbanisation (regroupement logique des objets métiers). BIAC pour la sécurité : contrôle d'accès fin par champ/table, data masking, filtrage par profil (row-level) — référence client citée : la CNAM (filtrage par caisse sur données de santé sensibles).

Positionnement AI : la plateforme prépare le terrain pour poser des agents (MCP, agent Starburst natif) — la qualité de la couche sémantique conditionne le taux d'hallucination des agents. Accès systématiquement authentifié (pas de service account anonyme), sécurité identique quel que soit le point d'entrée (dashboard, MCP, agent).

## Connecteurs

Pas de connecteur SAP ECC/BW natif. Pascal : pour ce type de source "hyper métier", Starburst développe des connecteurs sur mesure quand le volume de données le justifie réellement (exemple donné : connecteur Informix développé en ~1,5 semaine). Pour SAP spécifiquement, la documentation technique fermée rend un connecteur dédié coûteux — recommandation : descendre la donnée via un pipeline intermédiaire dans le data lake plutôt que construire un connecteur.

## Démo live

Démonstration sur un cluster Starburst unique :
- Connexion SSO (Okta, MFA)
- Gestion de profils utilisateurs — bascule entre un profil sysadmin (accès large) et un profil restreint (accès limité à certaines sources : S3, Mongo, Postgres, SQL Server, Oracle)
- Requête SQL fédérée jointant Oracle (30k lignes), SQL Server (1,5M lignes) et S3 (20M lignes) en une seule requête — 24M lignes brassées
- Explication de l'optimiseur de requêtes : réordonnancement des jointures (petite table en premier), pushdown des filtres vers les systèmes sources
- Requête sur un dataset ~1,9 milliard de lignes exécutée en 11s avec seulement 2 workers + 1 coordinateur (32 vCPU) — grâce à un indexeur propriétaire sur le data lake
- Vues matérialisées : la même requête, une fois matérialisée, passe de 11s à moins d'une seconde ; rafraîchissement paramétrable (ex. toutes les heures), avec la même interface de consommation côté utilisateur final (pas d'impact applicatif)
- Ali soulève un point d'attention : distinction usages transactionnels (postops) vs analytiques — Pascal confirme la possibilité de vues matérialisées en mode delta, avec une gouvernance à définir (fréquence de rafraîchissement selon criticité) pour ne pas risquer d'impacter la prod
- Format Iceberg expliqué : dépassement de la limitation historique des data lakes (impossibilité de modifier une donnée sans recalculer l'intégralité) via le transactionnel sur fichiers ; capacité de time travel / snapshotting (rétention par défaut : 7 jours, a un coût de stockage)

## Modèle commercial

Abonnement sous forme de contrats initiaux de 3 ans, facturés annuellement, basé sur le nombre de vCPU (coordinateur + workers, par cluster prod/préprod/dev). Le tarif inclut licence, support 24/7, mises à jour mineures et majeures. Offre "Onboarding Guide" pour l'accompagnement à la mise en place initiale chez les nouveaux clients.

Point réversibilité (question posée en fin de session) : à l'échéance des 3 ans, en cas de non-renouvellement, l'accès à la plateforme s'arrête, mais aucun lock-in — cœur moteur Trino open source, données stockées au format Iceberg (ouvert, lisible par n'importe quel outil compatible), donc pas de dépendance à un format propriétaire type Oracle/Parquet fermé.

## Prochaines étapes

Ali demande un exercice de chiffrage concret (types de données, volumes, coût estimé) avant d'aller plus loin — Thierry confirme l'envoi d'un questionnaire de sizing. Une session de suivi (~1h) est à caler la semaine prochaine avec Adrien, Alexandre, Ghislaine et Alice côté ADP, pour approfondir la partie Data Products et IA (AIDA) — ADP à proposer des créneaux.
