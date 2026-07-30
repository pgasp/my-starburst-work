# Script Démo CNAV — Starburst AIDA
_Pascal Gasp · 3 juillet 2026 · 14h00–15h30_

**Participants CNAV :** Franck, David, Lionel
**Starburst :** Pascal Gasp (SA), Stéphane Chabault (AE)
**Durée :** 90 min — 2 actes + Q&A

---

## Accroche d'ouverture *(5 min)*

> *"Vous avez 14–15 millions d'assurés, ~100 trimestres chacun, répartis sur Oracle, Teradata et SAS. Quand un conseiller veut reconstituer un dossier ou qu'un contrôleur cherche une fraude, combien de temps ça prend aujourd'hui ?"*

Laisser la réponse venir. Puis :

> *"Ce qu'on va vous montrer aujourd'hui, c'est un conseiller retraite qui pose une question en français — et obtient l'analyse en quelques secondes, sans écrire une ligne de SQL."*

---

## Acte 1 — Vue 360° assuré : le conseiller retraite augmenté *(35 min)*

### Mise en contexte *(3 min)*

> *"On a modélisé vos données RGCU — trimestres, DSN, prestations sociales, barème de calcul — dans un Data Product Starburst. Toutes les sources sont fédérées. AIDA raisonne dessus en langage naturel."*

**Data Product :** `assure-carriere-retraite-360` — domaine `Caisse_National_Assurance`

**Sources fédérées :**
- `mysql` → référentiel assurés (Oracle en prod)
- `iceberg` → carrière trimestres, prestations sociales (S3/Parquet)
- `postgresql` → barème calcul pension

---

### Question 1 — Risques de mauvais calcul *(8 min)*

**Saisir dans AIDA :**
> *"Quels sont les 5 assurés avec le plus grand risque de mauvais calcul de pension parmi les dossiers en cours ?"*

**Ce qu'AIDA fait :** joint `carriere_assure` + `assures`, filtre `risque_mauvais_calcul = TRUE` et `statut_dossier = 'en_cours'`, agrège par assuré, retourne le top 5 avec trimestres manquants estimés.

**Talking point :**
> *"Ce flag `risque_mauvais_calcul` agrège trois signaux : trou non résolu, source incomplète, incohérence SAM. Un conseiller voit ça en 3 secondes — aujourd'hui ça demande un batch SAS la nuit."*

---

### Question 2 — Trous de carrière non légitimes *(8 min)*

**Saisir dans AIDA :**
> *"Montre-moi les assurés avec des trous de carrière non justifiés depuis plus de 6 mois."*

**Ce qu'AIDA fait :** filtre `trou_detecte = TRUE`, `trou_legitime = FALSE`, `duree_trou_mois > 6`, remonte l'assuré, l'année, la source de cotisation.

**Talking point :**
> *"Ces trous sont exactement votre campagne proactive — au lieu d'attendre que l'assuré parte à la retraite avec un dossier incomplet, vous le contactez maintenant. Le portail de régularisation en ligne prend le relais."*

---

### Question 3 — Simulation pension individuelle *(10 min)*

**Saisir dans AIDA :**
> *"Pour Martin Dupont, reconstitue sa carrière complète et estime sa pension selon le barème de sa génération."*

**Ce qu'AIDA fait :** joint `carriere_assure` + `calcul_pension` sur l'année de naissance, calcule total trimestres, SAM estimé, taux applicable (décote/surcote).

**Talking point :**
> *"Là on croise trois sources en temps réel — l'historique RGCU, les DSN, et le barème légal. Ce type de simulation prend aujourd'hui une journée pour un conseiller. Ici c'est instantané et traçable."*

---

### Question bonus si le temps le permet *(5 min)*

**Saisir dans AIDA :**
> *"Quels assurés ont simultanément des prestations invalidité actives ET des trous de carrière non légitimes non résolus ?"*

**Talking point :**
> *"Ce croisement n'existe nulle part dans vos outils actuels — il faudrait un expert SAS pour l'écrire. AIDA le fait en une phrase. Ce sont exactement les cas les plus complexes, et les plus coûteux si mal calculés."*

---

## Interlude — Gouvernance des données : Row-Level Security par CARSAT *(7 min)*

> *"Avant de passer à la fraude, une question que vous allez vous poser : si AIDA peut tout voir, comment on s'assure qu'un conseiller CARSAT Île-de-France ne voit que les assurés de sa caisse ?"*

### Démonstration RLS en live

**Étape 1 — Connexion admin (Pascal)** : poser la question sans restriction

**Saisir dans AIDA :**
> *"Combien d'assurés avec des trous de carrière non légitimes, par caisse CARSAT ?"*

→ Résultat : toutes les CARSAT sont visibles (IDF, PACA, Nord, etc.)

---

**Étape 2 — Connexion `conseiller_carsat_idf`** : changer d'utilisateur dans le portail Starburst

**Saisir la même question dans AIDA :**
> *"Combien d'assurés avec des trous de carrière non légitimes, par caisse CARSAT ?"*

→ Résultat : **uniquement CARSAT-IDF** — aucune modification de la question, aucun filtre visible dans AIDA.

**Talking point :**
> *"Le filtre n'est pas dans AIDA. Il est dans le Data Product, appliqué par Starburst au niveau de la vue `assures` via la colonne `caisse_carsat`. L'utilisateur ne peut pas le contourner — même s'il écrit du SQL directement. C'est la gouvernance centralisée : une règle, appliquée partout, transparente pour l'utilisateur."*

**Ce qui se passe techniquement :** la politique RLS est configurée via **BIAC** (Built-In Access Control Starburst) — `caisse_carsat = 'CARSAT-IDF'` injectée automatiquement dans chaque requête du rôle `conseiller_idf`. Aucune modification du Data Product ni de l'application cliente.

**Talking point gouvernance :**
> *"Ça répond directement à votre contrainte RGPD : chaque agent ne voit que les données de son périmètre. Et si une CARSAT change de périmètre, vous modifiez une règle dans Starburst — pas dans chaque application."*

---

## Transition *(2 min)*

> *"On vient de voir le conseiller retraite augmenté, et la gouvernance qui l'encadre. Deuxième cas d'usage — côté contrôle : la détection de fraude sur pièces justificatives."*

---

## Acte 2 — Détection de fraude sur justificatifs *(30 min)*

### Mise en contexte *(3 min)*

> *"Vous avez identifié un pattern : des faux bulletins de salaire avec le même template graphique, soumis dans plusieurs CARSAT sur des périodes différentes. Aujourd'hui, comment vous le détectez ?"*

Laisser répondre. Puis :

> *"On a modélisé vos dossiers de régularisation, vos pièces justificatives, les signaux fraude automatiques, et le référentiel Sirene. Tout croisé, en temps réel."*

**Data Product :** `fraude-justificatifs-retraite` — domaine `Caisse_National_Assurance`

**Sources fédérées :**
- `iceberg` → dossiers régularisation, justificatifs
- `mysql` → signaux fraude
- `postgresql` → référentiel Sirene (INSEE)

---

### Question 1 — Alertes actives ce mois *(7 min)*

**Saisir dans AIDA :**
> *"Quels dossiers de régularisation présentent des signaux de fraude actifs ce mois-ci ?"*

**Ce qu'AIDA fait :** joint `signaux_dossiers` + `dossiers_regularisation`, filtre `alerte_active = true`, `score_risque >= 70`, `date_depot >= début du mois courant`.

**Talking point :**
> *"Le score de risque va de 0 à 100. Au-dessus de 70, c'est une alerte prioritaire. Vos contrôleurs voient la liste chaque matin — pas besoin d'extraire un fichier Excel."*

---

### Question 2 — SIRET inconnus du référentiel Sirene *(8 min)*

**Saisir dans AIDA :**
> *"Montre-moi les bulletins de salaire suspects avec un SIRET inconnu du référentiel Sirene."*

**Ce qu'AIDA fait :** requête sur `justificatifs_sirene` (LEFT JOIN Sirene), filtre `siret IS NULL` — c'est-à-dire les justificatifs dont le SIRET ne matche aucun établissement Sirene.

**Talking point :**
> *"C'est le signal le plus fort. Un SIRET qui n'existe pas dans Sirene — ou qui correspond à une entreprise fermée avant la période déclarée — c'est quasi-systématiquement une fraude. On croise directement la base INSEE en temps réel."*

---

### Question 3 — Templates réutilisés cross-CARSAT *(8 min)*

**Saisir dans AIDA :**
> *"Quelles caisses CARSAT concentrent le plus d'alertes de fraude actives sur les 6 derniers mois ?"*

**Ce qu'AIDA fait :** agrège `signaux_dossiers` par `caisse_carsat`, filtre `alerte_active = true` et `date_detection >= -6 mois`, retourne nb alertes, nb dossiers, score moyen.

Enchaîner avec :
> *"Et les templates de documents réutilisés — combien de fois le même faux bulletin a circulé ?"*

**Saisir dans AIDA :**
> *"Montre-moi les templates de justificatifs détectés dans plusieurs caisses."*

**Talking point :**
> *"Un template qui apparaît dans 3 CARSAT différentes sur 6 mois — c'est une fraude organisée. Aujourd'hui vous le voyez comment ? Avec Starburst, le pattern est détecté automatiquement dès la soumission."*

---

## Clôture & Q&A *(15 min)*

### Message de synthèse

> *"Ce que vous avez vu aujourd'hui, c'est Starburst qui fédère vos sources existantes — Oracle, Teradata, S3 — sans les déplacer, sans ETL, sans reconstruire votre SI. AIDA pose les questions que vos équipes posent aujourd'hui en langage naturel.*
>
> *Le Data Product, c'est la couche sémantique qui rend ça possible — et qu'on peut construire en quelques jours sur vos vraies données."*

### Questions à poser à CNAV

- Qui serait le sponsor métier pour un PoV ? Franck ? David ?
- L'équipe fraude est-elle autonome sur la donnée, ou dépend-elle de la DSI ?
- Quelle est la timeline pour un éventuel projet data — budget 2026 ou 2027 ?
- Y a-t-il déjà une initiative LLM / IA en cours à la CNAV ?

---

## Checklist avant la démo

- [ ] Cluster warpspeed2 accessible — data chargée (`cnav-assure-360-data.py` + `cnav-fraude-justificatifs-data.py` exécutés)
- [ ] Data Products déployés et visibles dans le portail Starburst
- [ ] AIDA activé et configuré sur le cluster
- [ ] Tester les 5 questions AIDA en amont — vérifier les résultats
- [ ] Prendre 5 min avec le contact CNAV avant 14h pour affiner le scénario
