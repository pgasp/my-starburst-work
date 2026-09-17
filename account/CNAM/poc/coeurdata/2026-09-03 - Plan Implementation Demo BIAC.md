Mercredi 3 septembre 2026 — Plan préparé par Pascal, à partir du transcript de l'atelier du 02/09 (`nabu_data/2026_09_02_10_36/transcript.md`), du fichier `POC_DATA_données sensibles_V0.6.xlsx` et des requêtes `POC 0- Croisement SNIIRAM et SIAM Erasme_V0.2.sql`.

## 1. Objectif

Construire une **démo sur un cluster Starburst interne (sandbox, ex. warpspeed2)** pour valider le modèle d'habilitations (BIAC) avant de l'implémenter sur le vrai POC CNAM (accès Oracle Évreux/Dijon). Ce n'est **pas** le POC final — c'est une répétition technique sur données synthétiques pour lever les risques d'implémentation avant de toucher aux vraies sources.

## 2. Besoin fonctionnel (extrait du transcript du 02/09)

Deux profils d'accès aux **mêmes 7 tables** (celles des 4 requêtes du POC) :

| Profil | Comportement |
|---|---|
| **Profil "libre"** | Accès à tout, sur tout, sans restriction — colonnes non masquées, non chiffrées |
| **Profil "limité aux requêtes"** | Accès à tout, mais certaines colonnes sont masquées et d'autres chiffrées/hashées |

Dans les deux cas, **aucune limitation fonctionnelle Starburst** : jointures, SELECT, GROUP BY, UNION ALL — tout doit fonctionner normalement pour les deux profils.

**Exigence de validation explicite** (le point le plus important du transcript) : vérifier que les transformations (masquage/hash) **n'altèrent pas les résultats** de façon inattendue — l'exemple donné est la troncature d'un code commune/département qui change la granularité d'un agrégat sans que l'utilisateur s'en rende compte. **C'est le cœur de ce que la démo doit prouver, pas juste "est-ce que le masquage s'affiche".**

Point annexe (hors périmètre de cet atelier) : réflexion en cours côté CNAM sur des **rôles unitaires "partageables"** (mapping profils → rôles techniques) — pas à implémenter dans cette démo, juste à garder en tête pour la restitution de vendredi prochain.

## 3. Modèle de sensibilité (fichier `POC_DATA_données sensibles_V0.6.xlsx`)

Grille de lecture (7 niveaux, code couleur) :

| Couleur | Signification | Restitution au profil "limité" |
|---|---|---|
| 🟢 Vert | Peu sensible, utilisable | Affiché tel quel |
| 🔴 Rouge | Fortement sensible, à bloquer | Non affiché |
| 🟠 Orange | À désensibiliser (clés de jointure/dénombrement) | Transformé (ex. hash) |
| ⬜ Gris | Donnée technique, peu de valeur | Non affiché |
| 🔵 Bleu | Clé de jointure de la requête | Affiché |
| 🟦 Teal | Filtrage caisse selon le profil | Affiché (**+ sert de colonne de row-level security**) |
| 🟡 Jaune | Complément d'info MOA nécessaire avant de trancher | Non affiché (par défaut, en attendant arbitrage) |

Répartition par table côté **Erasme (Dijon)** — seul côté classifié à ce jour :

| Table | Vert | Rouge | Orange | Bleu | Jaune | Gris | Teal | Total colonnes |
|---|---|---|---|---|---|---|---|---|
| `VACT` | 75 | 2 | 9 | 1 | 17 | 3 | 1 | 108 |
| `VPRN_BDO` | 13 | 2 | 11 | 2 | 4 | 0 | 1 | 33 |
| `VPRA` | 65 | 10 | 1 | 3 | 10 | 0 | 1 | 90 |
| `VPIJ` | 27 | 2 | 6 | 1 | 12 | 4 | 1 | 53 |

⚠️ **Point ouvert critique** : le fichier ne contient **aucune classification pour les 3 tables SNIIRAM côté Évreux** (`DA_PRA_R`, `RF_PFS_R`, `RF_PSC_R`) — elles sont listées (colonnes ajoutées en v0.2) mais sans couleur affectée. Sans cette classification, impossible de configurer le masquage complet du "profil limité" sur l'ensemble du périmètre. **À lever avec Emilie Letullier / Kader Kassed avant ou pendant la démo** — en attendant, la démo peut avancer sur les colonnes Évreux réellement utilisées dans les 4 requêtes (liste connue via `CNAM-POC-Colonnes-Requises.md`) en les traitant provisoirement comme "vert" (visibles), à corriger dès la classification reçue.

**Colonnes JAUNE (12 à 17 par table)** : traitées par défaut comme "non affichées" jusqu'à arbitrage MOA — la démo doit les masquer par prudence (position conservatrice), pas les afficher par défaut.

## 4. Risque technique central à valider dans la démo

Plusieurs colonnes **ORANGE (hash/transform)** apparaissent dans les requêtes en **WHERE, GROUP BY ou SELECT agrégé** — pas seulement en simple restitution :

- `EXNDRD_ACT` (VACT, requête 1) : filtre `TO_CHAR(..., 'YYYYMM') = '201701'` **et** ORANGE
- `PRNDSD_PRN` / `PRNDSF_PRN` (VPRN_BDO, requête 2) : filtre + `MIN`/`MAX`/soustraction pour durée moyenne, marqués **JAUNE** (donc potentiellement masqués)
- `RAPDAT_PRN`, `MATDSI_PRN`, etc. : ORANGE mais pas utilisés directement dans les requêtes POC (à vérifier)

**Question à trancher techniquement dans la démo** : est-ce que le masquage/hash BIAC s'applique **avant ou après** l'évaluation des prédicats WHERE et le calcul des agrégats (GROUP BY, MIN/MAX) ?
- Si le masque s'applique seulement à la restitution finale (comportement attendu de BIAC), les filtres et agrégats internes utilisent la vraie valeur → les résultats sont corrects, seule la valeur affichée change.
- Si le masque s'applique en amont (rare, mauvaise config), un filtre sur une colonne masquée casse la requête ou change son résultat.

**Bonne nouvelle** : toutes les colonnes utilisées comme **clé de jointure** sont classées BLEU (jamais masquées) — donc les jointures cross-catalog elles-mêmes ne sont pas à risque. Le risque porte sur les filtres/agrégats sur colonnes ORANGE ou JAUNE utilisées ailleurs qu'en jointure (ex. `EXNDRD_ACT`, `PRNDSD_PRN`, `PRNDSF_PRN`).

C'est exactement le point que Christophe/l'atelier a demandé de vérifier : "que la transformation n'altère pas les résultats."

## 5. Architecture de la démo

- **Cluster** : sandbox interne Starburst (ex. `warpspeed2`, cf. `dataproduct/servers/.env.warpspeed2`) — pas le cluster CoeurDATA réel ni les vraies sources Oracle CNAM
- **Données** : jeu synthétique reproduisant la structure des 7 tables (mêmes noms de colonnes, mêmes types déclarés dans le fichier sensibilité), avec des valeurs plausibles mais fictives — **pas de vraies données SNIIRAM/Erasme**
- **Deux "catalogs"** simulant Évreux et Dijon (peut être deux schémas dans un même catalog Postgres/Iceberg pour la démo, la distinction cross-catalog n'a pas besoin d'Oracle réel pour valider le modèle BIAC)
- **BIAC** : 2 rôles (`poc_profil_libre`, `poc_profil_limite`) avec grants différenciés

## 6. Plan d'implémentation par phases

### Phase 0 — Cadrage des données à générer
- Périmètre : les 7 tables (`DA_PRA_R`, `RF_PFS_R`, `RF_PSC_R` côté Évreux ; `VACT`, `VPRN_BDO`, `VPRA`, `VPIJ` côté Dijon)
- Colonnes : prioriser les colonnes réellement utilisées dans les 4 requêtes (`CNAM-POC-Colonnes-Requises.md`) + un échantillon représentatif de chaque couleur de sensibilité (pour tester le masquage sur des colonnes non utilisées dans les requêtes aussi, par complétude)
- Volumétrie synthétique : petite (quelques milliers de lignes par table) — la démo valide un **modèle d'habilitation**, pas une performance

### Phase 1 — Génération du dataset synthétique
- Utiliser le skill `/starburst-dataset` pour générer les scripts Python de création + chargement des 7 tables, avec les types/contraintes issus du fichier sensibilité
- Inclure des valeurs volontairement répétées sur les colonnes ORANGE (ex. même `EXNDRD_ACT` sur plusieurs lignes) pour pouvoir vérifier que le hash est déterministe et que les agrégats (COUNT, GROUP BY) restent corrects après masquage

### Phase 2 — Déploiement sur le cluster sandbox
- Charger les tables sur `warpspeed2` (ou cluster sandbox équivalent)
- Vérifier la jointure cross-schéma/catalog sans restriction (profil "libre" doit tout voir)

### Phase 3 — Configuration BIAC (skill `/starburst-biac`)
- Créer les 2 rôles : `poc_profil_libre` (GRANT ALL sur les 7 tables, aucun mask) et `poc_profil_limite`
- Column masks pour `poc_profil_limite`, par couleur :
  - 🟢 Vert / 🔵 Bleu / 🟦 Teal → pas de mask (visible)
  - 🔴 Rouge / ⬜ Gris / 🟡 Jaune → mask retournant `NULL`
  - 🟠 Orange → mask appliquant une fonction de hash déterministe (ex. `sha256` ou équivalent Trino)
- Row-level security sur les colonnes Teal (`CAIEXE_ACT`, `CAIORG_PIJ`, `PRACAI_PRA`, `GESCAI_PRN`) : filtrer selon la ou les caisses assignées à l'utilisateur de test

### Phase 4 — Cas de test (le cœur de la validation)
Pour chacune des 4 requêtes du POC (`POC 0- Croisement SNIIRAM et SIAM Erasme_V0.2.sql`), exécuter en parallèle avec le profil libre et le profil limité, et comparer :

| Test | Ce qu'on vérifie |
|---|---|
| Comptages (`COUNT`, `COUNT(DISTINCT)`) | Identiques entre les deux profils, même si les colonnes sources sont masquées |
| Agrégats (`SUM`, `AVG`, `MIN`, `MAX`) | Identiques, y compris sur les colonnes JAUNE/ORANGE utilisées en agrégat (ex. durée moyenne `PRNDSF_PRN - PRNDSD_PRN`) |
| GROUP BY sur colonne ORANGE | Le nombre de groupes est identique ; seule la valeur affichée du groupe change (hash au lieu de la valeur réelle) |
| Filtre WHERE sur colonne ORANGE/JAUNE (ex. `EXNDRD_ACT`) | La requête retourne le même volume de lignes filtrées pour les deux profils |
| Colonnes ROUGE/GRIS | Retournent `NULL` (ou équivalent) pour le profil limité, valeur réelle pour le profil libre |
| Row-level security caisse | Le profil limité ne voit que les lignes de sa/ses caisse(s) assignée(s) ; le profil libre voit tout |
| Jointures cross-catalog | Fonctionnent identiquement pour les deux profils (clés BLEU jamais masquées) |
| UNION ALL (requête 4) | Fonctionne sans erreur pour les deux profils |

### Phase 5 — Documentation des résultats
- Tableau récapitulatif des écarts éventuels observés (s'il y en a) — notamment sur les colonnes ORANGE/JAUNE utilisées en filtre/agrégat
- Si un écart est détecté (ex. un filtre casse à cause du masquage), documenter la cause technique et la solution (ex. appliquer le mask uniquement en sortie, pas en amont du plan de requête)

### Phase 6 — Restitution
- Préparer les éléments pour l'atelier de vendredi prochain (mentionné dans le transcript) : démonstration du modèle à deux profils fonctionnant sur données synthétiques, points ouverts (classification SNIIRAM manquante, colonnes JAUNE à arbitrer), et première ébauche de discussion sur les "rôles unitaires partageables" évoqués par Christophe

## 7. Points à lever avant de démarrer

1. **Classification de sensibilité SNIIRAM (Évreux)** manquante — à demander à Emilie Letullier / Kader Kassed
2. **Arbitrage des colonnes JAUNE** — combien de temps avant la démo peut-on attendre cette réponse MOA ? Sinon, les traiter en position conservatrice (non affichées)
3. **Confirmation du nom exact de la vue `VPIJ` vs `VIJP`** (déjà noté dans `CNAM-POC-Colonnes-Requises.md`)
4. **Cluster sandbox à utiliser** — confirmer `warpspeed2` ou un autre environnement dédié
5. **Fonction de hash à utiliser pour les colonnes ORANGE** — à valider techniquement (déterminisme requis pour les jointures/groupby, mais ces colonnes ne sont pas utilisées en jointure donc le risque est limité au GROUP BY)

## Fichiers sources de ce plan

- Transcript atelier 02/09 : `/Users/pascal.gasp/nabu_data/2026_09_02_10_36/transcript.md`
- Sensibilité des données : `account/CNAM/poc/coeurdata/POC_DATA_données sensibles_V0.6.xlsx`
- Requêtes POC (v0.2) : `account/CNAM/poc/coeurdata/queries/POC 0- Croisement SNIIRAM et SIAM Erasme_V0.2.sql`
- Colonnes requises (référence croisée) : `account/CNAM/poc/coeurdata/CNAM-POC-Colonnes-Requises.md`
