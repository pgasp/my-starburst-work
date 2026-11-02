# IMSA — Context
_Consolidé : 2026-09-28 — 15 fichiers traités_

## Résumé Exécutif
> **Mise à jour 2026-10-15** — Point licence (Stéphane Lopez, Brahim Bennour, Nicolas Lesueur) : POC Starburst terminé ; 2e POC (Denodo) en cours ; **choix de l'éditeur + contractualisation d'ici fin 2026**. Dremio sorti (acquisition SAP — info Pascal). **Souveraineté = critère potentiellement bloquant** (Starburst US). Estimation présentée : 192 vCPU, ~238 k$/an max sur 3 ans + Guided Deployment ~47 k$. IMSA demande un contrat 5 ans avec grille de croissance, cap de renouvellement et clause de changement de contrôle. → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]

POC Starburst en cours chez IMSA (via Sopra Steria), ~67% de probabilité de sélection, face à Denodo seul depuis octobre 2026 (Dremio sorti — acquisition SAP ; Trino n'apparaît plus dans les échanges ; Starburst est le premier POC terminé). Le connecteur Informix natif (pushdown complet) a remplacé les workarounds initiaux et est validé, tout comme Oracle, CDP/Hive Kerberos, Iceberg/S3, BIAC (masking/filtering/API) et une première couche Data Products. AIDA reste bloqué en fin de session du 07/08 (non visible en UI). Dernier atelier avant coupure d'été le 07/08/2026, prochaine session prévue le 27 août 2026. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : 🟡 POC en cours (installation 4-22 mai 2026) → [[IMSA.md]]
- **Abonnement actif** : Non → [[IMSA.md]]
- **Probabilité** : ~67% de sélection → [[IMSA.md]]

## Dernière interaction
- 2026-10-15 — [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "Choix de l'éditeur et contractualisation d'ici fin 2026 ; souveraineté potentiellement bloquante ; Thierry envoie le contrat standard pour relecture"

_Précédente :_
- 2026-08-07 — [[2026-08-07 - Dernier Atelier POC - Couche Semantique Data Products AIDA.md]]
- "Pascal to formaliser par mail l'extension d'accès au cluster IMSA pendant les vacances (Nicolas veut continuer à explorer) → avant le 27 août"

## Open Action Items
- [ ] **Thierry** — Envoyer le contrat standard Starburst pour relecture (question langue : IMSA préfère le français) → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- [ ] **Stéphane** — Analyse interne du risque de souveraineté avec Nicolas → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- [ ] **Pascal / Thierry** — Argumentaire souveraineté écrit + validation Deal Desk/Legal des clauses (5 ans, grille vCPU, cap renouvellement, changement de contrôle) → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- [ ] **Nicolas** — Débloquer pipeline Jenkins pour promouvoir les images vers Artifactory Prod (en remplacement de la demande manuelle à Raja) → [[2026-08-03 - Session Data Masking et Data Filtering.md]]
- [ ] **Nicolas** — Demander à Brahim le contact responsable IA/LLM chez IMSA → [[2026-08-03 - Session Data Masking et Data Filtering.md]]
- [ ] **Nicolas** — Vérifier si le temps de réponse long sur la requête Oracle est dû à un cache DigDash (côté Yazid) — relancer la requête à froid → [[2026-08-03 - Session Data Masking et Data Filtering.md]]
- [ ] **Nicolas** — Confirmer disponibilité 27 août après-midi + inclure Lionel → [[2026-08-03 - Session Data Masking et Data Filtering.md]]
- [ ] **Pascal** — Demander une licence Starburst pour le 27–28 août → 1er septembre → [[2026-08-03 - Session Data Masking et Data Filtering.md]]
- [ ] **Pascal** — Envoyer invitation calendrier pour le 27 août 14h–17h (Nicolas + Lionel) — session Informatica connector → [[2026-08-03 - Session Data Masking et Data Filtering.md]]
- [ ] **Pascal** — Envoyer `sep-poc-values.yaml` et `catalog-values.yaml` à Nicolas (pour la config de demain) → [[2026-08-03 - Session Data Filtering + BIAC API (PM).md]]
- [ ] **Pascal** — Envoyer à Nicolas le lien vers le Swagger BIAC (`<cluster_url>/open-api`) → [[2026-08-03 - Session Data Filtering + BIAC API (PM).md]]

## Points de blocage
- "Souveraineté : composant stratégique US jugé presque bloquant — s'il n'y a pas de souveraineté, on s'arrête là" (Stéphane Lopez) → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "AIDA non visible dans l'interface au moment de la clôture — point de config restant à investiguer" → [[2026-08-07 - Dernier Atelier POC - Couche Semantique Data Products AIDA.md]]
- "Connexion Qwen 2.5 / Llama ❌ KO — format model ID à investiguer" → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]

## Milestones
- "Choix de l'éditeur et contractualisation d'ici fin 2026 — short-list Starburst vs Denodo (Dremio sorti, acquisition SAP)" → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "Prochaine session — 27 août 2026 : Connecteur Informatica (Lionel Naessens + Nicolas Lesueur), Activation AIDA (config restante), Extension licence pour couvrir les tests AIDA" → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- "Compétition : POCs Dremio + Denodo (Nodo) prévus sept–oct 2026. Starburst est le premier POC terminé." _(dépassé au 2026-10-15 : Denodo seul concurrent)_ → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]

## Stack Technique
- Déploiement On-prem Kubernetes (cluster K8s de prod) — 1 coordinateur + 2 workers, 8 vCPU/12 vCPU allouable → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- Connecteur natif custom (`trino-informix`) retenu — plugin Trino dédié avec pushdown natif, v1.4.0 (DATE FULL_PUSHDOWN) → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- Requête JOIN 3 tables : 22s → 3s avec pushdown (×7) → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- Oracle : pushdown intégral validé, overhead Starburst ~100ms vs accès direct DigDash → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- CDP/Hive Kerberos : HMS accessible, premier SELECT sur données CDP exécuté avec succès (`dev_ref_par_regle_norme`) → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- Iceberg/S3 : CTAS Oracle → Iceberg < 1s ; requête fédérée All Iceberg = 22s vs 7min All Oracle (×20) → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- Migration Informix → Iceberg (table_valeurs) : -42% CPU, résultat identique → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- BIAC : masking colonne LOGIN validé, row filter validé, démo REST API (création rôle, assignation) → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- Data Products : 4 vues publiées (`customer_profile`, `order_summary`, `sales_lineitem`, `supplier_inventory`) sur `data_product.retail` → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- AIDA : LLM local configuré (Claude 3.5 Sonnet externe), licence confirmée 2026-08-04, UI non visible en fin de session → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]
- "Réaction Nicolas : très intéressé — IMSA gère aujourd'hui les habilitations Cloudera via fichiers Excel manuels → automatisation API identifiée comme levier clé" → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]

## Matrice RACI locale
- Chef de projet / sponsor technique POC — IMSA : Nicolas Lesueur → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- Équipe BI / Dig Dash — IMSA : Lionel Naessens → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- Infrastructure K8s — IMSA : Clément → [[2026-07-28 - Session Installation et Tests Connecteur Informix Natif.md]]
- Ingénieure Infrastructure / Cloudera Admin — IMSA : Khadija Boumahdi → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- SA Starburst : Pascal Gasp → [[IMSA.md]]
- AE Starburst : Thierry Salmon-Legagneur → [[IMSA.md]]
- Directeur des Opérations du SI des Services Partagés — IMSA : Stéphane Lopez → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- Direction des Services Partagés, sujets Data (décisionnel + technique) — IMSA : Brahim Bennour → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
_(synthèse générée — à vérifier, si non vide)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (dernier fichier daté : 2026-08-07, hors fenêtre 30j depuis le 2026-09-28)
