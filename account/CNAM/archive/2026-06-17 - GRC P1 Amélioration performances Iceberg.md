# GRC P1 — Amélioration des performances sur données Iceberg

Sujet suivi par Antonio Bellil (CNAM / Paris) — séances du 05/06 et 17/06/2026.

---

## Contexte

Projet P1 GRC : optimisation des performances des requêtes analytiques sur les données GRC, après migration vers le format Iceberg. L'objectif est de permettre à Véronique (CPAM Haute-Garonne) de lancer ses requêtes habituelles (jusqu'ici sur ERASME via Oracle) directement sur les données Iceberg dans Starburst.

---

## Résultats clés

- **Requêtes SQL LIKE sur données Iceberg : < 10 minutes** sur des tables de centaines de millions d'enregistrements — résultat très positif confirmé après migration Iceberg.
- CR des tests du 17/06 disponible — pièce jointe envoyée par Véronique Resseguier (fichier : `CR de tests du 17 06 2026.docx`).

---

## Travaux en cours (état au 05/06)

- **Christian Berger (CTI Saint-Étienne)** — prolonge les travaux de création des données Iceberg débutés en séance avec Ravi (Ravidhu Dissanayake) ; informe l'équipe P1 sur la disponibilité des données pour que Véronique puisse tester.
- **Véronique Resseguier** — teste en autonomie les requêtes fournies lors de la 1ère réunion + son jeu habituel de requêtes ERASME/Oracle sur les données Iceberg avec les bonnes partitions.
- **Mohammed Zahaf** — modifications des scripts pour utiliser les bonnes bibliothèques d'accès au format Iceberg (en remplacement des parquets classiques), afin de préparer la donnée pour traitement PySpark.

---

## Participants identifiés (équipe P1)

- Antonio Bellil — CNAM / Paris (pilote P1)
- Véronique Resseguier — CPAM Haute-Garonne (utilisatrice requêtes)
- Renato Farenga — CNAM / Lyon
- Mohammed Zahaf — CNAM / Paris (scripts PySpark)
- Christian Berger — CTI Saint-Étienne (données Iceberg)
- Kevin Velayoudame — CNAM / Paris
- Joëlle Nouaillac — CNAM / Paris
- Olivier Calis — CNAM / Évreux
- Arnaud Fournier — CNAM / Évreux
- Clément Grisel — CNAM / Évreux (interlocuteur Starburst côté CNAM)
- Ravidhu Dissanayake — Starburst (architecture / accompagnement technique)

---

## À suivre

- Lire le CR de tests du 17/06 (pièce jointe Véronique) pour valider les résultats de la séance.
- Clarifier les prochaines étapes du projet P1 avec Clément et Antonio.
