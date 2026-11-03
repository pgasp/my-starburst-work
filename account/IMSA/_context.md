# IMSA — Context
_Consolidé : 2026-11-03 — 3 fichiers traités_

## Résumé Exécutif
POC Starburst terminé chez IMSA (via Sopra Steria), probabilité de sélection ~67 % ; la décision éditeur et la contractualisation sont attendues d'ici fin 2026, face à Denodo seul (Dremio sorti). La souveraineté (éditeur américain) est le risque principal de l'opportunité, jugée potentiellement bloquante côté IMSA ; côté technique, l'activation AIDA reste ouverte depuis la fin du POC. _(synthèse générée — à vérifier)_

## Pipeline
- **Statut** : 🟡 POC Starburst terminé — décision attendue fin 2026 (vs Denodo) → [[IMSA.md]]
- **Abonnement actif** : Non → [[IMSA.md]]
- **Probabilité** : ~67% de sélection → [[IMSA.md]]
- **Stage / ARR / Close date / Opportunité SFDC** : _aucune donnée trouvée_ → [[IMSA.md]]

## Dernière interaction
- 2026-10-19 — [[2026-10-19 - Homerun Update POC Data Virtualisation.md]]
- "**Technical:** all POC scope validated — native Informix connector (full pushdown, ~7× faster joins), Oracle pushdown, CDP/Kerberos, Iceberg/S3 (federated query 22s vs 7min all-Oracle), BIAC masking/row filter/REST API, first Data Products layer; AIDA activation left open."
- _Précédente :_ 2026-10-15 — [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]] — "Thierry to envoyer le contrat standard Starburst (en anglais) pour relecture anticipée"

## Open Action Items
- [ ] Thierry to envoyer le contrat standard Starburst (en anglais) pour relecture anticipée → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- [ ] Stéphane to vérifier en interne si un contrat en anglais est acceptable (préférence juridique pour un contrat en français) → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- [ ] Stéphane to débriefer avec Nicolas (et « Marine » — nom à confirmer) l'analyse du risque de souveraineté → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- [ ] IMSA to revenir vers Starburst après le tour d'horizon des solutions — débrief promis dans tous les cas (y compris en cas de non-sélection) → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- [ ] Thierry / Pascal to préparer une proposition intégrant les demandes contractuelles de Stéphane (voir § Exigences contractuelles) — _non formalisé pendant le call, à confirmer_ → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- [ ] "Next: Thierry sends standard contract for legal review; Pascal/Thierry to deliver written sovereignty position (license continuity, Trino reversibility, open formats, public-sector refs) and validate requested clauses with Deal Desk/Legal." → [[2026-10-19 - Homerun Update POC Data Virtualisation.md]]

## Points de blocage
- "**Souveraineté = critère potentiellement bloquant** (Stéphane : « s'il n'y a pas de souveraineté… on s'arrête là ») — le caractère américain de Starburst est identifié comme le point faible de l'offre" → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "La souveraineté est **le** risque de l'opportunité : préparer un argumentaire écrit (clause de continuité de licence, réversibilité Trino, formats ouverts, références secteur public) pour l'analyse interne de Stéphane/Nicolas." → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "un composant stratégique du SI d'origine américaine est devenu « presque bloquant ». Risque cité : une décision du gouvernement américain interdisant la vente/l'usage hors des États-Unis." (Stéphane Lopez) → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "AIDA non visible dans l'interface au moment de la clôture — point de config restant à investiguer" → [[2026-08-07 - Dernier Atelier POC - Couche Semantique Data Products AIDA.md]]
- "Connexion Qwen 2.5 / Llama ❌ KO — format model ID à investiguer" → [[2026-08-07 - Recap Complet POC Starburst IMSA.md]]

## Milestones
- "Calendrier : 2e POC (2e outil) démarré ; **choix de l'éditeur et contractualisation d'ici fin 2026**" → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "IMSA finit son tour d'horizon, puis soit un 2e tour avec Starburst (sujets financiers ou compléments techniques), soit un débrief expliquant la non-sélection." → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "**Status: 🟡 POC completed — vendor decision & contract expected by end of 2026; Starburst vs Denodo only (Dremio out after SAP acquisition).**" → [[2026-10-19 - Homerun Update POC Data Virtualisation.md]]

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
- "Facturation **au nombre total de vCPU** (coordinateurs + workers), **tous environnements confondus** — aucune limite sur le nombre d'environnements, répartition libre." → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "**Dimensionnement estimé : 192 vCPU** (enveloppe volontairement prudente, ajustable ; validée par Pascal/Nicolas d'après le POC — démarrer petit puis grossir)" → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "**Formats ouverts** : les données restent dans les sources existantes ou dans le data lake en formats ouverts (Iceberg) — pas de lock-in comme avec un Oracle." → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "**Réversibilité vers Trino — ce qui est perdu** : la couche sécurité (BIAC, à réimplémenter), l'intégration/déploiement (…), le support éditeur (retour à la communauté). Architecture hybride Starburst + Trino possible." → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "**Seul point de verrou identifié (soulevé par Nicolas)** : la **couche sémantique / Data Products**, propriétaire Starburst." → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- "**Connecteur Informix** : mis à disposition après contractualisation. Deux options : IMSA le maintient, ou Starburst le maintient via une **enveloppe de services de 5 à 10 jours** (mises à jour du connecteur)." → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]

## Matrice RACI locale
- SA Starburst : Pascal Gasp → [[IMSA.md]]
- AE Starburst (responsable secteur public) : Thierry Salmon-Legagneur → [[IMSA.md]], [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- Directeur des Opérations du SI des Services Partagés — IMSA : Stéphane Lopez → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- Direction des Services Partagés, sujets Data (décisionnel + technique) — IMSA : Brahim Bennour → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]]
- Architecte data, ligne produit Data / chef de projet POC — IMSA : Nicolas Lesueur → [[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]], [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- Équipe BI / Dig Dash — IMSA : Lionel Naessens → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
- Infrastructure K8s — IMSA : Clément → [[2026-07-28 - Session Installation et Tests Connecteur Informix Natif.md]]
- Ingénieure Infrastructure / Cloudera Admin — IMSA : Khadija Boumahdi → [[2026-07-09 - Workshop CDP Kerberos POC iMSA.md]]
_(synthèse générée — à vérifier)_

## Fichiers récents (30j)
[[2026-10-15 - Point Licence Starburst - Souveraineté et Conditions Tarifaires.md]], [[2026-10-19 - Homerun Update POC Data Virtualisation.md]], [[IMSA.md]]
