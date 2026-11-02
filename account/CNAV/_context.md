# CNAV — Context
_Consolidé : 2026-09-28 — 4 fichiers traités_

## Résumé Exécutif
CNAV est un prospect sans abonnement actif — la fiche client `CNAV.md` reste largement à compléter (statut, ARR, opportunité SFDC non renseignés). Une démo AIDA personnalisée (vue 360° assuré + détection fraude sur pièces justificatives) a eu lieu le 3 juillet 2026 ; aucune interaction plus récente n'a été trouvée. _(synthèse générée — à vérifier)_

## Pipeline
- **Abonnement actif** : Non → [[CNAV.md]]
- **Statut / ARR / Opportunité SFDC** : _fiche client incomplète — champs non renseignés_ → [[CNAV.md]]

## Dernière interaction
- 2026-07-03 — [[2026-07-03 - Script Demo CNAV.md]]
- _aucune donnée trouvée_ (pas de section Action Items/Meeting Summary — fichier de script de démo)

## Open Action Items
- [ ] Cluster warpspeed2 accessible — data chargée (`cnav-assure-360-data.py` + `cnav-fraude-justificatifs-data.py` exécutés) → [[2026-07-03 - Script Demo CNAV.md]]
- [ ] Data Products déployés et visibles dans le portail Starburst → [[2026-07-03 - Script Demo CNAV.md]]
- [ ] AIDA activé et configuré sur le cluster → [[2026-07-03 - Script Demo CNAV.md]]
- [ ] Tester les 5 questions AIDA en amont — vérifier les résultats → [[2026-07-03 - Script Demo CNAV.md]]
- [ ] Prendre 5 min avec le contact CNAV avant 14h pour affiner le scénario → [[2026-07-03 - Script Demo CNAV.md]]

## Points de blocage
- _aucune donnée trouvée_

## Milestones
- _aucune donnée trouvée_ (démo du 3 juillet 2026 déjà passée, pas de prochaine échéance identifiée)

## Stack Technique
- Stack : Oracle (SI opérationnels — RGCU, Circa/RCA), Teradata (plateforme décisionnelle), SAS, S3/Parquet → [[archive/2026-06-26 - Cadrage Cas d'Usage - Preparation Demo.md]]
- RGCU (Référentiel Général des Carrières Uniques) — ~14–15M individus, ~100 trimestres chacun → [[archive/2026-06-26 - Cadrage Cas d'Usage - Preparation Demo.md]]
- Cas d'usage 1 : reconstitution vue 360° assuré — fédération RGCU + revenus multi-branches → [[archive/2026-06-26 - Cadrage Cas d'Usage - Preparation Demo.md]]
- Cas d'usage 2 : détection fraude sur pièces justificatives — patterns bulletins de salaire → [[archive/2026-06-26 - Cadrage Cas d'Usage - Preparation Demo.md]]
- Tu es un expert métier en protection sociale et en données de retraite de la CNAV — reconstitution de carrière, trimestres validés, détection de fraude sur pièces justificatives → [[aida-system-prompt-cnav.md]]
- Ce flag `risque_mauvais_calcul` agrège trois signaux : trou non résolu, source incomplète, incohérence SAM → [[2026-07-03 - Script Demo CNAV.md]]

## Matrice RACI locale
- AE Starburst : Stéphane Chabault → [[2026-07-03 - Script Demo CNAV.md]]
- SA Starburst : Pascal Gasp → [[2026-07-03 - Script Demo CNAV.md]]
_(synthèse générée — à vérifier, si non vide)_

## Fichiers récents (30j)
_aucune donnée trouvée_ (fichiers > 30j)
