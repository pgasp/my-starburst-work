---
name: project-cnam-matis-sizing
description: CNAM Matis — paramètres de sizing confirmés en atelier du 2026-09-02, corrigeant les hypothèses précédentes
metadata:
  type: project
  last_updated: 2026-09-11
---

Atelier de sizing Matis du 2026-09-02 (Jean-Luc Cervantes, Stéphane Henry, Thierry, Pascal) a confirmé des paramètres qui **corrigent** les hypothèses de la note de cadrage du 28/08 :
- Concurrence réelle retenue : **50-60 utilisateurs simultanés** (pas 300-600, ce chiffre concernait la cible très long terme) ; cible à 3 ans ~100 concurrents max
- Sources : **Oracle Exadata + S3** (mixte, pas JDBC seul) — les croisements lourds (enrichissement Erasme) seront pré-matérialisés dans le lake plutôt que calculés à la volée
- Environnements : 2 clusters seulement (Production + Recette combinée RFonc/RFab), pas de Dev dédié
- DR/PRA : **décidé côté Starburst (2026-09-02, post-atelier) → Active/Passive Warm** (cluster minimal en veille + scale-up automatique OpenShift), écartant Active/Active et l'absence de PRA. Raison : volume d'utilisateurs (50-60 concurrents, jusqu'à ~100 à 3 ans) rend un incident réellement pénalisant, et le mode Warm est économiquement plus optimisé que l'Active/Active (pas de capacité doublée en permanence). Reste à confirmer avec Jean-Luc et à recouper avec : l'OpenShift cible a-t-il lui-même un PRA, et Matis doit-il légalement le suivre (à voir avec Cédric)

**Correction 2026-09-03** : le premier recalcul du sizing (18 workers, DR Warm 8/18) utilisait par erreur volume=5 Go et SLA=5s — hypothèses de la digression transcript sur l'enrichissement Erasme futur, pas la case réellement cochée sur le questionnaire rempli en séance. **Le questionnaire coche sans ambiguïté < 2 Go (3a) et "5-30s, voir 5 à 10 secondes" (2a)**. Chiffrage corrigé sur la baseline actuelle : T-shirt M (score 6, pas L/7), **11-16 workers** selon le SLA exact retenu dans la plage 5-10s (11 si SLA=10s, 16 si SLA=5s conservateur), DR Warm veille 5-7 workers. Le scénario 5 Go/18-20 workers reste valable mais **comme scénario futur post-Erasme**, pas comme baseline — voir [[2026-09-02 - CNAM Matis Sizing.md]] section "Scénario B".

**Why:** toujours vérifier les valeurs réellement cochées sur un questionnaire rempli plutôt que de se fier à la reconstitution narrative d'un transcript de réunion — les deux peuvent diverger, et le questionnaire fait foi pour le sizing.

**Ajout 2026-09-03** : Matis n'a que 60-70% des données en Oracle (vs 90% pour la référence DEMEX, 176 vCPU/20 users). Le ratio DEMEX (8,8 vCPU/user) est un plancher optimiste, pas une référence sûre, car Matis a moins de pushdown disponible. Recalage → 16 workers retenu comme référence (pas 11, le bas de fourchette). Risque structurant identifié : le SLA 5-10s dépend entièrement de l'efficacité du pushdown Oracle (JDBC mono-thread ~5 Mo/s si pushdown inefficace = 400s pour 2 Go, hors SLA) — à valider par POC (`EXPLAIN ANALYZE`) avant tout engagement ferme, indépendamment du nombre de workers.

**Why:** un premier chiffrage indicatif (`2026-09-02 - Cluster Sizing Matis (indicatif).docx`) avait été produit le matin même sur hypothèses non confirmées (60 concurrents mais SLA 10s, source JDBC seule, scénario cible 300-600) — l'atelier de l'après-midi a validé/corrigé ces paramètres.

**Correction DEMEX (2026-09-03, suite)** : les 176 vCPU DEMEX se répartissent en 128 prod + 48 hors-prod (pas 176 de prod). Ratio prod-only = 6,4 vCPU/user (pas 8,8) → recalé à 60 users = **11 workers, pas 16**. La baseline de 11 est donc bien étayée par DEMEX, pas juste optimiste ; 16 devient la marge de sécurité pour le déficit de pushdown (60-70% vs 90% Oracle), pas la valeur par défaut.

**Repassage complet dans le skill de sizing (2026-09-03)** : T-shirt formel (score 6/M, 11 workers avec croissance) et network check (8 à SLA=10s / 16 à SLA=5s) confirment ces chiffres par le calcul agent-vérifié. Peer review complète (DR actif → agents obligatoires) : verdict initial 1 bloquant (flag [COORDINATOR] manquant, [HA/DR] mal utilisé pour un DR proposé-non-confirmé plutôt qu'exclu) + 5 warnings (SLA à resserrer avec Jean-Luc, mode DR + obligation PRA non confirmés par CNAM). Bloquant corrigé. **Scénario 80% Oracle testé** : le %Oracle n'est pas un paramètre du modèle T-shirt/network — les chiffres formels (11/16) ne changent pas, seul le jugement qualitatif sur la marge de sécurité évolue (12-13 au lieu de 16) — extrapolation qualitative assumée comme telle (un seul point de référence empirique existe : DEMEX à 90%).

**Why (repassage skill):** toujours repasser un chiffrage dans le skill formel après un ajustement manuel — la peer review a détecté deux problèmes de flags que le raisonnement manuel n'avait pas soulevés (COORDINATOR manquant, HA/DR mal utilisé).

**Décision DR 2026-09-11 (Pascal)** : le DR Warm steady-state part sur une base fixe minimale — **1 coordinateur + 1 worker (64 vCPU)** — quel que soit le scénario prod (11/13/16 workers), et non plus un pourcentage dérivé du prod (40% → 5-7 workers, valeur abandonnée). Le reste des workers bascule automatiquement en fonction du trafic réel (scale-up OpenShift à la demande), plutôt que d'être pré-provisionné en veille. Remplace la ligne "DR Warm — veille" de la note du 2026-09-02/03 (5/6/7 workers selon scénario).

**Why:** simplifie le provisioning de veille à l'essentiel (juste de quoi absorber une reconnexion SSO/résolution GroupProvider, cf. [[2026-09-07 - Architecture GroupProvider Passeport]] §3.3) et laisse OpenShift gérer la montée en charge réelle plutôt que de sur-provisionner une capacité de veille proportionnelle au prod qui resterait largement inutilisée entre deux bascules.

**Décision de sizing 2026-09-11 (Pascal/Thierry) — remplace la recommandation "11-13 workers"** : le sizing retenu pour Matis est **9 workers (320 vCPU = 1 coordinateur + 9×32)**, pris directement au **haut de la fourchette de base du gabarit T-shirt M** (5-9 workers, score 6), sans appliquer le modificateur ad-hoc (+1) ni le buffer de croissance (+10%) qui donnaient 11. Ces ajustements sont **reportés sur des paliers de montée en charge documentés** (11 / 12-13 / 16), lus comme des seuils de déclenchement conditionnels et non plus comme des scénarios concurrents ou une "vraie" baseline supérieure. Ratio résultant : 5,3 vCPU/utilisateur (320/60), plus tendu que le ratio DEMEX (6,4).

**Hypothèses retenues (H1-H4)** : H1 — mix de charge majoritairement reporting/vues matérialisées, ad-hoc réel minoritaire vs le pic théorique de 60 ; H2 — pushdown Oracle suffisant pour tenir 5,3 vCPU/user malgré 80% Oracle (vs 90% DEMEX), à confirmer par POC `EXPLAIN ANALYZE` ; H3 — 60 concurrents = plafond observé dans la durée, pas un pic jour-1 ; H4 — capacité additionnelle ajoutée en marche via scale-up OpenShift (même mécanisme que la bascule DR).

**Why:** demande explicite de Pascal (2026-09-11) de présenter 9 comme le sizing retenu (un fait, construit sur des hypothèses explicites) plutôt que comme une offre commerciale distincte et inférieure au sizing technique — le risque de pushdown JDBC reste entier et indépendant du nombre de workers, y compris au palier 16.

**How to apply:** se référer à [[2026-09-02 - CNAM Matis Sizing.md]] pour tout nouveau chiffrage Matis — ne pas réutiliser les hypothèses du chiffrage indicatif du matin sans les recouper avec cette note. Le DR veille est fixe (1 coord + 1 worker), pas un pourcentage du prod. Le sizing de référence à citer est **9 workers / 320 vCPU**, avec les paliers 11/12-13/16 comme seuils de montée en charge — ne pas présenter 11 comme "la" baseline technique face à un 9 "commercial" : c'est désormais l'inverse (9 est le sizing, 11+ sont les paliers). Voir aussi [[2026-08-28 - Cadrage Projet Matis.md]] pour le contexte projet global.
