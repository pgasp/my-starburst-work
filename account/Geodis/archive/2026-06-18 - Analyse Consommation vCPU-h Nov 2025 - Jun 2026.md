# Geodis — Analyse Consommation vCPU-h
> Période : novembre 2025 → 16 juin 2026  
> Source : export Starburst telemetry — daily view of granular aggregates  
> Licences : L-3263 (envs sans suffixe) + L-3537 (envs suffixe "de")  
> Cible contractuelle An 2 (mars 2026 → mars 2027) : **3 711 840 h → ~309 320 h/mois**

---

## Consommation mensuelle par groupe d'environnements (vCPU-h)

| Mois              | prd01   | prd02  | dev    | uat    | qua    | sbx    | **TOTAL**   | vs cible An2   |
| ----------------- | ------- | ------ | ------ | ------ | ------ | ------ | ----------- | -------------- |
| Nov 2025          | 163 528 | —      | 8 913  | 54 520 | 4 769  | —      | **231 730** | *(An 1)*       |
| Déc 2025          | 192 861 | —      | 19 557 | 80 278 | 17 948 | 703    | **311 346** | *(An 1)*       |
| Jan 2026          | 172 040 | —      | 21 658 | 79 417 | 16 235 | 1 977  | **291 326** | *(An 1)*       |
| Fév 2026          | 150 551 | —      | 20 361 | 81 117 | 12 455 | 3 242  | **267 727** | *(An 1)*       |
| Mar 2026          | 170 076 | —      | 36 257 | 79 860 | 15 101 | 4 664  | **305 958** | -3 362         |
| Avr 2026          | 162 689 | —      | 20 747 | 84 976 | 14 700 | 9 949  | **293 061** | -16 259        |
| Mai 2026          | 200 520 | 50     | 28 439 | 91 914 | 13 243 | 17 405 | **351 571** | **+42 251** ⚠️ |
| Jun 2026 *(1–16)* | 87 754  | 46 260 | 10 653 | 37 948 | 6 800  | 4 766  | **194 179** | *(partiel)*    |

> Note : "prd01" = prd01 + prd01de (L-3263 + L-3537). Idem pour chaque groupe.

---

## Points clés

### prd01 — scale-up temporaire du 21 au 31 mai ⚠️
- Jours 1–20 mai : **~3 360 h/jour** (régime normal et stable)
- Jour 21 mai : chute à 2 943h (probablement un restart)
- Jours 22–31 mai : **~6 720 h/jour** — exactement le double du régime normal
- Retour à la normale dès le 2 juin : ~3 360 h/jour
- Impact sur la consommation mai : **+~32 000h** versus un mois normal
- Cause inconnue — **à investiguer avec Hicham** : test de charge ? incident ? scaling volontaire ?
- L'overage de mai (+42k vs cible) est largement dû à cet événement, pas à une dérive structurelle

### prd02 — nouveau cluster actif en juin 2026
- Quasi absent jusqu'en mai (50h) → **46 260h sur les 16 premiers jours de juin**
- Rythme actuel : ~2 890 h/jour sur prd02
- Projection juin complète (prd02 seul) : ~86 700h supplémentaires par rapport aux mois précédents
- Cause probable : nouveau déploiement production mis en service début juin — **à confirmer avec Hicham**

### Tendance générale — accélération nette
- Rythme quotidien moyen :

| Mois | h/jour |
|---|---|
| Nov 2025 | 7 724 |
| Déc 2025 | 10 044 |
| Jan 2026 | 9 398 |
| Fév 2026 | 9 562 |
| Mar 2026 | 9 869 |
| Avr 2026 | 9 769 |
| Mai 2026 | **11 341** ← record avant prd02 |
| Jun 2026 (1–16) | **12 136** ← prd02 inclus |

- Projection juin complète (tendance actuelle) : ~**364 000h**

### An 2 — risque d'overage
- Contracté An 2 : ~309 320 h/mois
- Mars–mai 2026 cumulé : 950 590h contracté vs 927 960h → **+22 630h (+2,4%)**
- Avec prd02 actif en juin : dépassement mensuel prévu de **+50 000 à +55 000h**
- → **Vérifier la clause d'overage dans le contrat (rollover ou facturation additionnelle)**

### Environnements non-production significatifs
- **uat** : ~54–92k h/mois — le plus consommateur après prd01
- **sbx** : montée en charge progressive (0 → 17 405h en mai) — usage croissant à surveiller
- **dev** : variable (9k–36k) — pic en mars 2026

---

## Actions suggérées

- **Confirmer avec Hicham** : mise en service de prd02 en juin — quel use case ? quelle durée prévue ?
- **Vérifier clause contrat** : rollover vs overage sur licence ECON — montant à risque si juin ≥ 360k h
- **Benchmarker** : la croissance uat (~+70% depuis nov) et sbx (+∞) méritent une discussion sur le sizing vs budget
