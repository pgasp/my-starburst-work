**Attendees:**
- Pascal Gasp — Starburst, Solutions Engineer
- Nicolas Lesueur — IMSA, Chef de projet / sponsor technique POC
- Lionel Naessens — IMSA, équipe BI / Dig Dash

**Action Items:**
- Pascal to envoyer le questionnaire sizing à Lionel pour exercice ROI/abac
- Pascal to rechercher connecteur Informatica : versions supportées, compatibilité Starburst — revenir vers Nicolas/Lionel
- Pascal to relancer session avec Clément (16h aujourd'hui ou demain 09h30-12h) pour déploiement v1.4.0 + commit config Git ; inviter Nicolas si disponible
- Nicolas to inviter Pascal sur la session habilitations lundi 2026-08-03 10h-12h
- Nicolas to checker avec Adrian/collègue : LLM Elastic disponible en interne — compatibilité avec intégration Starburst (AIDA ou custom)
- Clément to déployer connecteur Informix v1.4.0 sur SEP IMSA
- Clément to committer config catalog Informix + Oracle sur Git
- Clément to lancer UPDATE STATISTICS HIGH sur tables Oracle utilisées pour activer le CBO pushdown

**Meeting Summary:**
- Connecteur Informix natif v1.4.0 buildé et validé — TIMESTAMP et DATE en FULL_PUSHDOWN, INTERVAL corrigé en DISABLE_PUSHDOWN ; gain mesuré ~30× sur les lignes rapatriées depuis s_stats_int
- Nicolas confirme que le connecteur reste en mode maintenance interne — pas de prise en charge Starburst nécessaire compte tenu de la fenêtre de décommissionnement Informix (5 ans)
- Oracle non encore optimisé : statistiques tables absentes → aucun join pushdown CBO ; session avec Clément prévue pour activer UPDATE STATISTICS + EXPLAIN
- Tests CDP jugés suffisants par l'équipe IMSA
- Session habilitations planifiée semaine 2026-08-03 (Nicolas + Lionel, Clément non requis) : RLS, CLS, data masking
- Périmètre POC confirmé : comparaison avec Dremio, deadline 10 août ; couche sémantique, data catalogue, jointures cross-sources (demo TPCH possible) ; data masking en scope si le temps le permet
- Licence étendue au 15 août
- Sizing questionnaire : Lionel pas encore en mesure de remplir (données workload insuffisantes) ; Pascal propose d'envoyer le questionnaire pour un premier pass — exercice ROI/abac à produire à l'issue
- ROI : argument central pour justifier les dépenses chez IMSA (seuils psychologiques sur coûts de licence)
- Informatica : Lionel connaît le sujet ; Pascal recherche la compatibilité côté Starburst
- LLM : Nicolas à vérifier en interne (Elastic) — potentielle intégration Starburst AIDA

*(No Chorus recording — call Teams IMSA interne)*

---------

# Point POC IMSA — Connecteur Informix v1.4.0 + Planning semaine 2026-08-03

Mercredi, 30 Jul 26

## Connecteur Informix — Validation v1.4.0

Le connecteur natif Trino pour Informix est maintenant en v1.4.0, avec les fixes de pushdown suivants :

- **v1.3.0** : TIMESTAMP FULL_PUSHDOWN — les prédicats `deve >= '...' AND deve < '...'` sont maintenant pushés à Informix. Gain mesuré sur `s_stats_int` : de 23 569 lignes rapatriées vers Trino → 778 lignes (×30 de réduction). Le CBO Trino est également capable d'extraire un TupleDomain range depuis `year(deve) IN (2021..2026)` automatiquement avec FULL_PUSHDOWN actif.
- **v1.4.0** : DATE FULL_PUSHDOWN (même pattern que TIMESTAMP) ; INTERVAL → DISABLE_PUSHDOWN (comparaison string sur intervalles sémantiquement incorrecte)

**Position IMSA sur la maintenance** : Nicolas considère que le connecteur peut rester en maintenance interne. Pas besoin d'une prise en charge officielle Starburst compte tenu de la courte fenêtre avant décommissionnement Informix. Si un bug bloque, ils escaladent via Pascal.

## Oracle — Optimisation à faire

Le connecteur Oracle (`oracle-qualif`, `oracle-prod`) n'est pas encore optimisé. Sans statistiques de tables (`nrows` absents), le CBO Trino ne peut pas décider de pousser les joins → requêtes potentiellement 2× plus lentes qu'Oracle direct (cas signalé par Lyazid Djafri en semaine précédente).

**Plan** : session avec Clément aujourd'hui (16h) ou demain (09h30-12h) :
1. Lancer `UPDATE STATISTICS HIGH` sur les tables Oracle utilisées
2. Valider avec EXPLAIN ANALYZE que le join pushdown s'active
3. Basculer strategy sur `EAGER` si le CBO reste hésitant

## Tests CDP — Suffisants

L'équipe IMSA considère les tests CDP/Hive Kerberos suffisants pour le périmètre POC. Pas de nouvelles validations nécessaires sur ce front.

## Périmètre POC — Deadline 10 août

| Sujet | Statut |
|---|---|
| Jointures cross-sources (Informix + Oracle + CDP + S3) | En cours |
| Couche sémantique | À démontrer |
| Data catalogue | À démontrer |
| Demo TPCH cross-sources | Possible si temps |
| Data masking (CLS/RLS) | En scope si temps |
| Comparaison Dremio | Deadline 10 août |

Licence Starburst étendue au **15 août** pour laisser de la marge post-deadline.

## Habilitations — Session semaine du 2026-08-03

Session dédiée habilitations planifiée avec Nicolas et Lionel (Clément non requis) :
- RLS (Row-Level Security)
- CLS (Column-Level Security)
- Data masking

**Planning sessions semaine prochaine :**
| Date | Créneau | Sujet |
|---|---|---|
| Lundi 2026-08-04 | 10h–12h | Habilitations RLS/CLS/masking (Nicolas invite Pascal) |
| Mardi 2026-08-05 | 14h–15h | Suite POC |
| Jeudi 2026-08-07 | 14h–15h30 | Suite POC |

## Sizing et ROI

Pascal propose de partager le questionnaire sizing à Lionel pour un premier pass — même si les données workload sont partielles, l'objectif est de produire un abac ROI à l'issue du POC.

Nicolas confirme que les arguments ROI sont les seuls acceptables chez IMSA pour justifier des dépenses importantes (seuils psychologiques sur coûts de licence annuelle). L'exercice est donc stratégiquement important pour la phase de décision.

## LLM et Informatica

- **LLM** : Nicolas va vérifier en interne si l'instance Elastic disponible (projet Adrian/collègue) peut être intégrée côté Starburst. Contexte : AIDA ou intégration custom.
- **Informatica** : Lionel connaît bien le sujet (connexion Informatica IMSA). Pascal va chercher du côté Starburst les versions et modes de compatibilité, puis revenira avec des questions.
