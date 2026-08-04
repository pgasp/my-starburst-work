# 2026-08-03 — Session Data Filtering + BIAC API (PM)

**Date** : 2026-08-03 (15h02 – 15h57)
**Compte** : IMSA
**Format** : Visio / partage d'écran

## Participants
- Pascal Gasp (Starburst, SE)
- Nicolas Lesueur (IMSA — Chef de projet / sponsor technique POC)
- Lyazid Djafri (IMSA — BI / DigDash)

---

## Action Items

- [x] **Lyazid** — Relancer les deux requêtes Oracle en parallèle (DigDash direct + via Starburst) → **fait le 03/08 à 16h58 — résultat : 6min39.6s vs 6min39.7s ✅**
- [ ] **Pascal** — Envoyer `sep-poc-values.yaml` et `catalog-values.yaml` à Nicolas (pour la config de demain)
- [ ] **Pascal** — Ajouter un critère API/automatisation dans les scénarios de test POC (API BIAC pour la gestion des habilitations)
- [ ] **Pascal** — Envoyer à Nicolas le lien vers le Swagger BIAC (`<cluster_url>/open-api`)

---

## Résumé de séance

Session PM en deux parties : (1) analyse des temps de réponse Oracle DigDash vs Starburst avec Lyazid, (2) finalisation du data filtering interrompu le matin + démo de l'automatisation BIAC via Claude.

---

## 1. Performance Oracle — DigDash direct vs Starburst

Lyazid a rejoint pour partager ses mesures comparatives sur la même requête (table Oracle NAD, 94 millions de lignes, résultat : 183 000 lignes / 27 MB).

| Run | DigDash → Oracle direct | DigDash → Starburst → Oracle |
|-----|-------------------------|-------------------------------|
| 1re requête | 7min08 | **9min** |
| 2e requête | 7min04 | **7min54** |

**Analyse du plan Starburst** :
- Pushdown intégral confirmé : toute la requête (SELECT, JOIN, filtres) est poussée vers Oracle sans réécriture par Trino.
- Overhead Starburst mesuré : ~4 secondes (scheduling) + ~90 ms (plan analysis) — négligeable.
- Temps d'exécution pur : 7min53 côté worker (= Oracle qui répond).
- Explication de l'écart 9 min (1re requête) : Oracle probablement sous charge à ce moment-là — non imputable à Starburst.

**Rappel contexte** : avant configuration pushdown, Starburst réécrivait la requête (découpe + exécution Trino) → temps très dégradés. Pushdown activé = plan Oracle inchangé.

**Connexion DigDash → Starburst** : déjà configurée dans le fichier de paramétrage DigDash (driver Trino natif), aucun paramétrage supplémentaire requis. Compte Oracle utilisé : `sodm00` (compte générique commun).

**Test parallèle post-session (Teams, 16h58)** — Lyazid a relancé les deux requêtes simultanément :

| Scénario | Temps |
|---|---|
| DigDash → Oracle (direct) | **6 min 39.6 s** |
| DigDash → Starburst → Oracle | **6 min 39.7 s** |

**✅ Scénario validé** : à iso-conditions (charge Oracle identique), les temps sont parfaitement équivalents. L'overhead Starburst est négligeable (~100 ms). Les écarts précédents s'expliquaient uniquement par la variabilité de charge Oracle entre les tests séquentiels.

**Extrait log DigDash** (connexion Starburst) :
- URL: `jdbc:trino://starburst.nord.bdi.imsa.msanet:443/?SSL=true&SSLVerification=NONE`
- Total time: 399 712 ms (= 6min40s) — DS time: 18 488 ms — Rows time: 381 223 ms
- Note: `To put the cache` visible dans les logs → DigDash met en cache le résultat **après** l'exécution, pas avant. Pas de cache significatif pendant les tests.
- Requête: 3 tables Oracle (`DM_L3_ENET_SUIVI_URL`, `ST_ORGANISME_D`, `ST_L3_ENET_URL`), filtres `URL LIKE` multiples, ORDER BY.

---

## 2. Data Filtering — finalisation (suite session matin)

La session du matin avait été interrompue par une mise à jour Mac de Pascal avant la validation du row filter.

**Bug résolu** : expression row filter initialement rédigée avec le nom de table qualifié (`table.colonne`) → BIAC n'accepte que le nom de colonne seul (`code`). Correction appliquée.

**Distinction clé clarifiée** (Nicolas avait une confusion) :
- **Manage Masks/Filters** (section BIAC) → gère la *définition* des masques/filtres (créer, modifier, supprimer).
- **Add Row Filter** dans un privilège → *applique* le filtre sur des données pour un rôle donné.

**Configuration finale validée** :
1. Rôle `data filtering` → privilège sur catalogue Informix, **toutes les tables**, SELECT.
2. Row filter ajouté dans le privilège : `code = '0063'`.
3. Rôle assigné au groupe `Admin`.
4. Test ✅ : requête retourne uniquement les lignes filtrées.

**Note** : le row filter s'applique spécifiquement aux tables déclarées dans le privilège. Tables non incluses = non filtrées. Architecture intentionnelle (filtre ciblé, pas universel).

---

## 3. BIAC REST API — Démo automatisation

Pascal a montré comment piloter la plateforme Starburst via API REST (Swagger), puis via Claude Code.

**Accès Swagger** : remplacer `/ui` par `/open-api` dans l'URL du cluster.  
Périmètre couvert : column masking, row filtering, data products, rôles, habilitations — tout ce qui est faisable dans la console graphique est disponible en API.

**Démo live** (cluster warpspeed2, skill `/starburst-biac`) :
- Création d'un rôle `ingénieur` en langage naturel via Claude.
- Assignation du rôle à un utilisateur via API.
- Suppression du rôle.
- → Toutes les opérations passent par l'API BIAC, persistées directement sur le cluster.

**Réaction Nicolas** : très intéressé — aujourd'hui IMSA gère les habilitations Cloudera via fichiers Excel envoyés manuellement à une équipe dédiée. L'automatisation est un objectif mais c'est "un travail de longue haleine" (culture pas encore là, mais identifié comme levier).

**Référence client** citée par Pascal : INCA — PS team avait transcrit les règles d'un fichier Excel en Python via l'API BIAC, sans changer les habitudes de l'équipe métier.

**Suggestion** : ajouter un critère d'évaluation "automatisation via API" dans les scénarios de test du POC.

---

## 4. Contexte IA chez IMSA

- Évaluation LLM en cours : Claude + Mistral en lice (potentiellement d'autres).
- Pas encore de choix validé — décision au niveau entreprise, pas individuel.
- Nicolas n'a pas la liberté d'utiliser individuellement un outil AI coding (souscription entreprise obligatoire).
- Une fois le LLM retenu, des abonnements seront mis en place.

---

## Clôture

Nicolas a écourté la session à 1h (fin 15h57 au lieu de 17h initialement prévu — autres activités).  
Bilan session : filtres + masking compris et validés, niveau d'information suffisant pour avancer.
