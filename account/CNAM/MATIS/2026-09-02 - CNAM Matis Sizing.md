**Attendees:**
- Jean-Luc Cervantes — CNAM, Architecte Base de Données
- Stephane Henry — CNAM, Responsable Applications
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SE

**Action Items:**
- Pascal to trancher parmi les 3 options de PRA/DR que Jean-Luc Cervantes va envoyer par email (Active/Active réparti Évreux/Strasbourg, cluster minimal + scale-up automatique, ou pas de PRA)
- Jean-Luc Cervantes to envoyer un email récapitulatif avec les 3 options de PRA/DR pour le cluster Starburst Matis
- Jean-Luc Cervantes to confirmer si l'OpenShift cible a lui-même un PRA (et si oui, à quel horizon — 2028 mentionné comme hypothèse) et si l'activité Matis doit légalement suivre le PRA (à vérifier avec Cédric côté CNAM)
- Stéphane Monlibert (CNAM) to envoyer cette semaine une note globale de dimensionnement aux achats sur la disponibilité de machines OpenShift hors SNDS production
- Thierry / Pascal to planifier les ateliers annoncés (habilitations/mapping profils, export de données, traçabilité) — cf. [[2026-08-28 - Cadrage Projet Matis.md]]

**Meeting Summary:**
- Atelier de sizing dédié au projet Matis, mené avec le questionnaire de sizing standard Starburst (charge, performance, volume, sources, disponibilité)
- **Utilisateurs / charge** : cible à terme ~200 comptes nommés (2 comptes par CPAM × ~107 départements, France entière), profil quasi exclusivement analystes métier (pas de data engineers/pipelines prévus sur ce cluster — cet usage existe déjà sur une autre solution). Usage principal : construction de tableaux de bord (vues matérialisées) + quelques requêtes ad-hoc
- **Concurrence réelle retenue : 50-60 utilisateurs simultanés** (et non 200) — Jean-Luc argumente que même si 200 comptes se connectent en début de mois (pic mensuel lié à l'enrichissement Erasme), le turnover est rapide car les requêtes s'exécutent vite, donc peu de recouvrement simultané réel. **Corrige l'hypothèse "300-600 accès simultanés" évoquée le 28/08** — ce chiffre concernait la cible à très long terme, pas le dimensionnement de départ
- **Croissance** : le +10%/an discuté ne porte pas sur le volume de données actif mais sur la fenêtre d'historique en ligne, qui s'allonge chaque année (actuellement 25 ans, tendance vers 30 ans sous réserve d'un nouveau décret) — accès à l'historique complet restreint à une population VIP réduite, les autres profils ont une vue restrictive. Sur les utilisateurs, le +10%/an a été retiré du chiffrage : on retient plutôt une cible "rythme de croisière à 3 ans" pouvant atteindre ~100 utilisateurs concurrents. Le chiffre de 400-500 data scientists évoqué en amont (porté par le chef de projet métier) est explicitivement jugé non fiable par Jean-Luc et écarté du sizing pour ne pas sur-dimensionner
- **Performance** : cible idéale 5 secondes pour les requêtes ad-hoc (les dashboards s'appuient sur des vues matérialisées, donc peu sensibles). Tolérance 5-30s acceptable pour des requêtes de type décisionnel. Pas de contrainte batch
- **Volume de données** : actuellement < 2 Go par requête (travail sur la CEPAM/région propre, sans enrichissement Erasme). Avec l'enrichissement Erasme, pourrait monter en 2-10 Go, voire au-delà — mais Jean-Luc estime qu'une requête retournant > 10 Go signale probablement une requête mal construite (produit cartésien) plutôt qu'un besoin légitime. Les croisements lourds (jointures Oracle, machine Exadata 2 To / 500 CPU) seront pré-matérialisés dans le lake plutôt que recalculés à la volée par Starburst
- **Sources de données** : Oracle Exadata (source actuelle) **+ S3** pour les données matérialisées/pré-calculées (notamment les échanges "Table 7") — **corrige l'hypothèse "JDBC seul"** : c'est bien une source mixte Oracle + lake S3
- **Environnements** : convergence sur **2 clusters** — Production, et un cluster combiné Recette fonctionnelle (RFonc, validation métier/MOA) + Recette d'intégration (RFab, tests techniques type habilitations Passeport) — pas de 3ᵉ environnement Dev dédié pour Matis (contrairement à DEMEX qui semble en avoir 3)
- **Disponibilité / PRA** : sujet non tranché en séance faute de temps. Jean-Luc propose 3 options par email à venir :
  1. **Active/Active** — 2 clusters complets (Évreux + Strasbourg), load-balancés, avec un pool de vCPU mutualisé entre les 2 sites (ex. 300 vCPU total → 150/150) plutôt que doublé — option préférée de Jean-Luc, pas de surcoût de licence par doublement mais 2 coordinateurs + 2 sets de workers à prévoir
  2. **Cluster minimal en veille** — ex. 3 workers en prod + 1 worker/1 coordinateur en veille de l'autre côté, avec scale-up automatique via Kubernetes/OpenShift à la demande — pas de doublement de licence
  3. **Pas de PRA** — coupure de service acceptée en cas d'incident
  - Dépend de deux inconnues à lever : (a) l'OpenShift cible dispose-t-il lui-même d'un PRA (aujourd'hui un PRA existe uniquement sur la couche data à Toulouse, via Oracle DataGuard, réplication quasi-synchrone sur fibre 2×5 Gbps — pas encore statué pour la couche d'interrogation/Starburst) ; (b) l'activité Matis a-t-elle une obligation légale de suivre le PRA (à vérifier avec Cédric)
- **Comparatif** : la configuration DEMEX est jugée plus importante que ce qui est envisagé pour Matis, mais Pascal n'a plus le détail budgétaire/vCPU de DEMEX pour comparer précisément
- Sujet connexe (hors sizing) : Thierry a évoqué le besoin d'une évaluation d'effort côté Pascal pour le service d'intégration SSO/Passeport (Group Provider) — déjà couvert par [[2026-08-31 - Matis Group Provider - Estimation Effort.md]]

*(No Chorus recording — transcript audio Zoom/Nabu, qualité dégradée avec de nombreux passages bilingues EN/FR mal transcrits ; les points ci-dessus ont été reconstitués à partir du sens général de la discussion — à valider avec Pascal si des détails divergent)*

---------

# CNAM Matis Sizing — Atelier de sizing

Mardi 2 septembre 2026

## Synthèse des paramètres de sizing retenus en séance

| Paramètre | Valeur retenue en atelier | Statut |
|---|---|---|
| Concurrence | 50-60 utilisateurs simultanés | Confirmé (converge Pascal/Jean-Luc) |
| Cible à 3 ans | ~100 utilisateurs concurrents max | Confirmé (hypothèse de croisière) |
| Profil | Analystes métier — dashboards + ad-hoc | Confirmé |
| SLA | **5-10s** (case cochée "5-30s acceptable", annotée "voir 5 à 10 secondes") | Confirmé — valeur exacte à utiliser pour le sizing : 5-10s, pas 5s seul ni 30s |
| Volume/requête | **< 2 Go** (case cochée sans ambiguïté sur le questionnaire) — 2-10 Go est un **scénario futur** évoqué à l'oral (enrichissement Erasme), pas encore coché/confirmé comme baseline | Confirmé pour l'état actuel ; scénario futur à traiter en sensibilité séparée |
| Croissance | ~10%/an sur la fenêtre d'historique (pas sur le volume actif) | Confirmé |
| Sources | Oracle Exadata + S3 (lake, données matérialisées) | Confirmé — corrige l'hypothèse JDBC seul |
| Environnements | 2 : Production + Recette combinée (RFonc+RFab) | Confirmé |
| DR/PRA | **Active/Passive Warm** (option 2 : cluster minimal en veille + scale-up automatique) | Décidé côté Starburst (2026-09-02, post-atelier) |

Ce tableau remplace les hypothèses de travail du chiffrage indicatif du 2026-09-02 matin (voir `2026-09-02 - Cluster Sizing Matis (indicatif).docx`), qui reposait sur 60 utilisateurs (cohérent), mais aussi sur un SLA de 10s, une source JDBC unique et un scénario cible à 300-600 utilisateurs concurrents — à revoir à la lumière de cet atelier.

## Décision DR/PRA (post-atelier, 2026-09-02)

Option retenue côté Starburst pour la suite du sizing : **Active/Passive Warm** (option 2 de Jean-Luc — cluster minimal en veille + scale-up automatique via Kubernetes/OpenShift), plutôt qu'Active/Active.

**Justification (Pascal)** :
- Le volume d'utilisateurs cible (50-60 concurrents, jusqu'à ~100 à 3 ans) rend un incident cluster réellement pénalisant — écarte l'option "pas de PRA"
- Économiquement plus optimisé que l'Active/Active : pas de doublement de la capacité active en permanence, seule une capacité de veille réduite est maintenue en continu, avec montée en charge à la demande en cas de bascule — sans double facturation de licence dans les deux cas (Active/Active mutualisé ou Warm), mais Warm limite le nombre de vCPU actifs en régime nominal

À valider/confirmer avec Jean-Luc, et à recouper avec les inconnues encore ouvertes ci-dessous.

## Points ouverts

- Confirmer le choix Active/Passive Warm auprès de Jean-Luc (au lieu d'attendre les 3 options — décision prise côté Starburst)
- Confirmation que l'OpenShift cible dispose (ou non) d'un PRA propre, et à quel horizon
- Confirmation de l'obligation légale ou non de suivre le PRA pour l'activité Matis (à voir avec Cédric)
- Note de dimensionnement de Stéphane Monlibert (disponibilité machines OpenShift hors SNDS) — attendue cette semaine

## Chiffrage recalculé (correction 2026-09-03) — mode DR Active/Passive Warm

> ⚠️ **Correction** : le premier recalcul du 2026-09-02 (soir) utilisait par erreur un volume de 5 Go et un SLA de 5s — hypothèses issues d'une digression du transcript sur la croissance *future* liée à l'enrichissement Erasme, et non de la case réellement cochée sur le questionnaire rempli en séance (`Questionnaire Sizing Starburst - CNAM Matis.docx`). Le questionnaire coche sans ambiguïté **< 2 Go** (3a) et **5-30s acceptable, annoté "voir 5 à 10 secondes"** (2a). Ce qui suit corrige le chiffrage sur cette base, et traite le scénario 5 Go/SLA 5s comme un scénario futur séparé plutôt que comme la baseline.

### Scénario A — Baseline actuelle (confirmée par le questionnaire)

**Scoring T-Shirt**

| Métrique | Valeur | Score |
|---|---|---|
| Concurrence | 60 users | L (3 pt) |
| Volume/requête | < 2 Go (case cochée) | S (1 pt) |
| SLA | 5-10s (case cochée + annotation) | M (2 pt) |
| **Total** | **6 pts** | **T-Shirt M → fourchette 5-9 workers** |

Modificateur Ad-hoc → haut de fourchette +1 = 10 workers. Avec croissance +10 % : **workers_with_growth = 11**.

RAM worker dérivée (64 Go, calcul avec volume=2 Go) < plancher Ad-hoc → forcée à **128 Go**. `query.max-memory` = 4 Go (plancher), `query.max-memory-per-node` = 1 Go (plancher).

**Network check** (2 Go × 60 users / SLA 10s, borne haute de "5 à 10s") : 120 Go / 10s × 8 = 96 Gbps → **8 workers**. Avec SLA 5s (borne basse, plus conservatrice) : 192 Gbps → **16 workers**.

**Workers retenus** : `max(3, T-shirt=11, network=8 à 16 selon SLA retenu)` → **11 à 16 workers** selon l'hypothèse SLA. Plus de divergence aberrante avec le T-shirt (fini l'écart ×2-3 du calcul précédent), et aucun dépassement du plafond de 32 workers/coordinateur.

**Recommandation** : retenir **~11-16 workers** comme fourchette de travail pour l'état actuel, en confirmant avec Jean-Luc si le SLA cible réel est plutôt 5s (conservateur, 16 workers) ou 10s (8-11 workers).

### Contexte source — répartition des données et dépendance au pushdown (màj 2026-09-03 : 80% Oracle confirmé)

Hypothèse confirmée par Pascal (corrige la précédente hypothèse de 60-70%) : **80% des données Matis sont dans Oracle**, 20% dans le lake S3. Le sizing compte beaucoup sur le **pushdown du connecteur** vers Oracle pour limiter le travail côté moteur Starburst.

⚠️ **Deux axes d'incertitude indépendants, à ne pas confondre** :
- **Axe SLA** (résolu par la formule network check, sans lien avec %Oracle) : détermine si on retient 11 workers (SLA=10s) ou 16 workers (SLA=5s) — cf. Scénario A ci-dessus
- **Axe pushdown/%Oracle** (jugement qualitatif, pas une formule) : détermine la marge de sécurité additionnelle à prévoir sur la baseline DEMEX (11) en cas de pushdown insuffisant

**a) Recalage vs la référence DEMEX (corrigé)** — Les 176 vCPU DEMEX se répartissent en **128 vCPU production + 48 vCPU hors-production**, pas 176 vCPU de prod comme supposé initialement. En ne comparant que la partie **production** : 128 vCPU / 20 users = **6,4 vCPU/utilisateur concurrent** (et non 8,8).

Application linéaire de ce ratio corrigé à 60 users : 60 × 6,4 ≈ 384 vCPU → **11 workers** (+ 1 coordinateur) — **cohérent avec la borne basse de notre fourchette (SLA=10s)**. **Le scénario "11 workers" est donc bien étayé par la référence DEMEX** — à condition que Matis atteigne une efficacité de pushdown comparable, malgré un taux de données Oracle légèrement plus faible (**80% vs 90% pour DEMEX — écart de seulement 10 points, désormais marginal**).

**Avec 80% Oracle confirmé, le déficit structurel de pushdown vs DEMEX est faible** : la marge de sécurité qualitative recommandée passe de 16 (ancienne hypothèse à 60-70%) à **~12-13 workers** — un correctif modeste sur la baseline de 11, pas le quasi-doublement qu'imposait l'hypothèse précédente. **16 workers reste néanmoins la valeur à retenir si le SLA de 5s est confirmé** (contrainte réseau, indépendante du %Oracle) — les deux raisons de monter à 16 (SLA serré vs pushdown insuffisant) se recouvrent largement, elles ne s'additionnent pas.

*Cross-check complémentaire* : le ratio hors-prod/prod de DEMEX est de 48/128 ≈ 37,5% — cohérent avec la convention de sizing standard (UAT ~30% + DEV ~10% ≈ 40% de la prod), bon signal de cohérence méthodologique globale.

**b) Risque critique — le SLA dépend de l'efficacité réelle du pushdown, pas seulement du nombre de workers** — Le connecteur Oracle JDBC est plafonné à un débit mono-thread d'environ **5 Mo/s** (règle dure du sizing, flag `[JDBC]`). Si le pushdown ne filtre/n'agrège pas efficacement côté Oracle et qu'une requête doit rapatrier ses <2 Go bruts via JDBC : 2000 Mo / 5 Mo/s ≈ **400 secondes**, soit 40 à 80× le SLA cible de 5-10s. **Aucun ajout de workers Starburst ne compense ce goulot** — il est situé côté connecteur source, pas côté compute Starburst. Ce risque reste entier même à 80% Oracle : un taux de données élevé en Oracle ne garantit pas un bon pushdown (dépend des prédicats/agrégations réellement descendus).
- Le sizing (11-13 workers, hors contrainte SLA=5s) suppose implicitement que le pushdown fonctionne bien : filtres/agrégations exécutés côté Oracle, seul un résultat réduit remonte via JDBC.
- **Action recommandée avant tout engagement ferme** : valider ce comportement en POC via `EXPLAIN ANALYZE` sur les requêtes réelles (vérifier que les `TableScan` Oracle appliquent bien les prédicats/agrégations en pushdown, et ne remontent pas de scans complets)
- Si le pushdown s'avère incomplet (ex. jointures cross-catalogue Oracle+S3 empêchant certains prédicats de descendre), le SLA de 5-10s pourrait être inatteignable indépendamment du nombre de workers — c'est le risque le plus structurant du dossier, davantage que le compte exact de workers

### Scénario B — Futur, post-enrichissement Erasme (volume 2-10 Go, non encore confirmé/coché)

Si le volume par requête monte à 5 Go (valeur médiane de la plage 2-10 Go évoquée à l'oral pour l'enrichissement Erasme) avec un SLA de 5-10s :

| Métrique       | Valeur                   | Score                                   |
| -------------- | ------------------------ | --------------------------------------- |
| Concurrence    | 60 users                 | L (3 pt)                                |
| Volume/requête | 5 Go (hypothèse médiane) | M (2 pt)                                |
| SLA            | 5-10s                    | M (2 pt)                                |
| **Total**      | **7 pts**                | **T-Shirt L → fourchette 9-15 workers** |

Modificateur Ad-hoc → 16 workers, +10% croissance → **18 workers**. Network check à SLA 10s → 20 workers ; à SLA 5s → **39 workers** (dépasse le plafond de 32/coordinateur, nécessiterait une DSR + POC JMeter).

Ce scénario reste **une hypothèse à activer plus tard**, pas la base de dimensionnement initial — à ne considérer que si l'enrichissement Erasme est confirmé au calendrier et que sa volumétrie réelle est mesurée.

### Recommandation production — état actuel (80% Oracle confirmé)

Trois chiffres à distinguer, selon l'axe d'incertitude concerné :

| Chiffre                            | Axe                         | Condition                                                                                   |
| ---------------------------------- | --------------------------- | ------------------------------------------------------------------------------------------- |
| **11 workers** (384 vCPUs)         | Baseline stricte            | SLA=10s confirmé + pushdown aussi efficace que DEMEX                                        |
| **12-13 workers** (~416-448 vCPUs) | Marge pushdown (80% Oracle) | SLA=10s confirmé, marge qualitative pour le léger déficit de pushdown vs DEMEX (80% vs 90%) |
| **16 workers** (544 vCPUs)         | Marge réseau (SLA=5s)       | Si le SLA réel est 5s plutôt que 10s — contrainte réseau, indépendante du %Oracle           |

> ⚠️ **Décision de sizing 2026-09-11 (Pascal/Thierry) — remplace la recommandation ci-dessus** : le sizing retenu est **9 workers (320 vCPU = 1 coordinateur + 9×32)**, pris directement au **haut de la fourchette de base du gabarit T-shirt M (5-9 workers, score 6)**, sans appliquer le modificateur ad-hoc (+1) ni le buffer de croissance (+10%) qui donnaient 11. Ces deux ajustements ne sont pas supprimés : ils sont **reportés sur des paliers de montée en charge documentés** (11 / 12-13 / 16, cf. tableau ci-dessus, désormais lus comme des seuils de déclenchement et non comme des scénarios concurrents).
>
> **Hypothèses retenues pour que 9 tienne** :
> - **H1 (mix de charge)** : le socle day-1 est majoritairement du reporting sur vues matérialisées ; l'ad-hoc concurrent réel reste supposé minoritaire face au pic théorique de 60 utilisateurs.
> - **H2 (pushdown)** : le ratio cible de 5,3 vCPU/utilisateur (320/60) est tenable malgré 80% de données Oracle (vs 90% chez DEMEX, ratio 6,4) — pari plus tendu que la référence, à confirmer par le POC `EXPLAIN ANALYZE` (section Risque critique).
> - **H3 (montée progressive)** : les 60 concurrents sont un plafond observé dans la durée, pas un pic jour-1.
> - **H4 (élasticité)** : toute capacité additionnelle est ajoutée en marche via scale-up OpenShift, même mécanisme que la bascule DR — pas de sur-provisionnement day-1.
>
> Le risque de pushdown JDBC reste entier et indépendant du nombre de workers retenu, y compris au palier 16. Voir mémoire `project-cnam-matis-sizing`.

| Composant | Détail (baseline 11) | Détail (marge pushdown 13) |
|---|---|---|
| Nœud | 32 vCPU / 128 Go RAM | 32 vCPU / 128 Go RAM |
| Coordinateur | 1 nœud — 32 vCPU / 128 Go | 1 nœud — 32 vCPU / 128 Go |
| Workers | 11 nœuds (homogènes) | 13 nœuds (homogènes) |
| Total vCPUs | 352 + 32 = 384 | 416 + 32 = 448 |

### DR — Active/Passive Warm (sur la base du scénario A, 80% Oracle)

> ⚠️ **Décision 2026-09-11 (Pascal)** : le tableau ci-dessous (veille = 40% du prod, 5-7 workers) est **remplacé**. Décision retenue : veille fixe à **1 coordinateur + 1 worker (64 vCPU)**, quel que soit le scénario prod (11/13/16) — le reste bascule automatiquement en fonction du trafic réel (scale-up OpenShift à la demande) plutôt que d'être pré-provisionné en veille. Voir mémoire `project-cnam-matis-sizing`.

| | Baseline : 11 workers | Marge pushdown : 13 workers | Marge SLA=5s : 16 workers |
|---|---|---|---|
| ~~Workers en veille (ancien, 40% du prod)~~ | ~~`max(2, ceil(11×0.40))` = 5~~ | ~~`max(2, ceil(13×0.40))` = 6~~ | ~~`max(2, ceil(16×0.40))` = 7~~ |
| **Workers en veille (retenu, 2026-09-11)** | **1 coordinateur + 1 worker (fixe)** | **1 coordinateur + 1 worker (fixe)** | **1 coordinateur + 1 worker (fixe)** |
| Workers en bascule (failover, scale-up auto selon trafic) | jusqu'à 11 | jusqu'à 13 | jusqu'à 16 |
| Licence | Steady-state seulement (64 vCPU en veille) — scale-up automatique OpenShift sans doublement permanent de licence | idem | idem |

### Flags

- **[ASSUMPTIONS]** SLA exact dans la plage 5-10s à confirmer avec Jean-Luc (change le network check de 8 à 16 workers — axe indépendant du %Oracle) — **recommandation peer review (V3)** : faire trancher un SLA unique avant tout engagement commercial
- **[ASSUMPTIONS]** Mode DR Active/Passive Warm **proposé par Starburst, non encore confirmé par CNAM** — décision pendante, distincte d'un DR exclu du chiffrage (cf. correction peer review V6)
- **[ASSUMPTIONS]** Scénario B (volume 5 Go post-Erasme) reste une hypothèse future non confirmée par le questionnaire — ne pas l'utiliser comme baseline tant que le calendrier/volumétrie Erasme n'est pas connu
- **[JDBC]** Source Oracle Exadata — **80% des données confirmées en Oracle** (màj 2026-09-03, corrige l'hypothèse précédente 60-70%) — le SLA 5-10s dépend entièrement de l'efficacité du pushdown ; débit mono-thread JDBC ~5 Mo/s en l'absence de pushdown effectif (400s pour rapatrier 2 Go bruts, largement hors SLA) ; S3 (20%) pour les données matérialisées, pas de contrainte JDBC dessus
- **[COORDINATOR]** Coordinateur dimensionné à 32 vCPU / 128 Go (recommandé, pas le plancher 16/64) — spec explicitement raisonnée, pas héritée du template worker
- **[BENCHMARK]** Référence DEMEX corrigée : 128 vCPU prod / 20 users = 6,4 vCPU/user (48 vCPU restants = hors-prod, exclus du ratio) → recalé à 60 users = **11 workers**, valide la baseline. Avec 80% Oracle (vs 90% DEMEX, écart de 10 points seulement), la marge de sécurité qualitative recommandée passe de 16 à **12-13 workers** — un seul point de référence empirique existe (DEMEX), ce chiffre est un jugement qualitatif, pas une extrapolation formelle
- **[NODE-SPEC]** RAM worker dérivée (64 Go) < plancher Ad-hoc → forcée à 128 Go
- **[DÉCISION-PENDANTE]** Les chiffres (11/13/16) sont volontairement non tranchés en un seul nombre — ne pas les présenter côté client comme un chiffrage final tant que (a) le SLA n'est pas resserré et (b) le pushdown n'est pas validé par POC
- **[COMPLIANCE]** Organisme public de santé (CNAM) — la localisation des données et le mode DR sont potentiellement sensibles côté conformité ; obligation réglementaire de PRA encore à confirmer avec Cédric (CNAM)
- **[POC-REQUIS]** Valider le pushdown Oracle par `EXPLAIN ANALYZE` sur les requêtes réelles avant tout engagement ferme sur le SLA de 5-10s — reste nécessaire même à 80% Oracle, un taux élevé ne garantit pas un bon pushdown

### Peer Review (2026-09-03, repassé dans le skill de sizing)

```
PEER REVIEW — CNAM Matis   T-shirt: M   Workers: 11 (baseline) / 16 (marge sécurité)
V1 WORKLOAD COHERENCE  ✅  Aucun problème — mémoire/plancher RAM cohérents
V2 T-SHIRT SCORING     ✅  Croissance correctement appliquée, pas de dépassement
V3 NETWORK CHECK       ⚠️  Logique correcte ; SLA en plage (pas un point) — faire trancher un SLA unique avant engagement commercial
V5 DR SIZING           ⚠️  Formule Warm correcte ; mode DR non confirmé par CNAM + obligation PRA toujours ouverte
V6 FLAGS               ❌→✅  [COORDINATOR] ajouté ; [HA/DR] remplacé par [ASSUMPTIONS] (DR proposé ≠ DR exclu) — corrigé ci-dessus
VERDICT initial : ❌ Bloquant: 1  ⚠️ Warnings: 5  →  Bloquant corrigé, Warnings restent à lever avec Jean-Luc/Cédric
```

---
*Note : transcript audio de qualité dégradée (mélange EN/FR, nombreuses erreurs de transcription automatique). Certains points ci-dessus ont été reconstitués à partir du contexte de la discussion ; à valider avec Pascal si des détails divergent.*
