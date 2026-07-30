# Omnigent — Meta-Harness pour agents IA
*2026-06-29 — Source : databricks.com/blog/introducing-omnigent*

---

## C'est quoi

Omnigent est un framework open-source (Apache 2.0) qui se positionne **au-dessus** des systèmes d'agents existants — une couche d'abstraction entre l'utilisateur et les harnesses d'agents (Claude Code, Codex, etc.).

Analogie : ce que le cloud orchestration a fait pour les serveurs, Omnigent veut le faire pour les agents.

---

## Problème adressé

Aujourd'hui les praticiens jonglent avec plusieurs agents en parallèle en **copy-pastant du texte entre eux**. Chaque harness a son interface propriétaire, ses formats incompatibles. Dès qu'on veut composer plusieurs agents (ex : Harvey combine modèles open-source + frontier, Anthropic multi-agent research), il n'y a pas de couche commune.

---

## Architecture

**Interface uniforme** : Omnigent wrappe les agents terminaux (Claude Code, Codex, Pi) et les SDKs via une API commune :
> *"Messages and files in, text streams and tool calls out."*

**Fonctionnalités clés :**
- Partage de session en live via URL
- Accès multi-interface (web, mobile, apps natives, API)
- Exécution en cloud sandbox
- Politiques de sécurité contextuelles (state dynamique de session)
- Monitoring et contrôle des coûts
- Sandboxing OS avec interception des requêtes réseau
- Spécification d'agents custom en YAML

---

## Philosophie design

> *"The models and harnesses will keep changing as the field evolves; the layer you work at shouldn't have to."*

L'ambition : être une infrastructure stable qui survit aux changements de modèles et de harnesses.

---

## Angle compétitif / Starburst

| Dimension | Omnigent | Starburst Enterprise Context Layer |
|---|---|---|
| Couche d'abstraction | Au-dessus des agents (orchestration) | Au-dessus des données (gouvernance + sens) |
| Problème résolu | Incompatibilité des harnesses d'agents | Incompatibilité des définitions métier |
| Philosophie | Normaliser les interfaces agents | Normaliser le sens des données |
| Open-source | Apache 2.0 | Trino (open-source) + SEP (enterprise) |

**Point de convergence :** les deux adressent le même besoin fondamental — stabiliser une couche intermédiaire dans un environnement IA qui change trop vite. Omnigent stabilise l'orchestration ; Starburst stabilise le contexte métier.

**Angle pour customer conversation :** un client qui utilise Omnigent pour orchestrer ses agents a quand même besoin que les données sous-jacentes aient du sens. Omnigent résout le "comment je connecte mes agents" — Starburst résout le "sur quelle donnée ces agents raisonnent".

---

## Liens
- Blog : https://www.databricks.com/blog/introducing-omnigent-meta-harness-combine-control-and-share-your-agents
- Site : omnigent.ai
