---
name: feedback-artifact-design-first
description: "Toujours charger le skill artifact-design AVANT d'écrire le HTML d'un artifact — pas après"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 13b42c46-0030-424c-acfd-832c6c6294be
  modified: 2026-07-23T10:20:52.918Z
---

Toujours invoquer `Skill("artifact-design")` avant de commencer à coder un artifact HTML — pas en réaction après coup.

**Why:** Pascal l'a explicitement signalé après que j'ai publié un artifact sans avoir chargé le skill design au préalable. La règle existe dans les instructions du tool Artifact : "Before writing the page, you MUST load the artifact-design skill". Ça s'applique aussi pour les redéploiements significatifs (nouvelle section, nouveau layout).

**How to apply:** Dès qu'une tâche implique de créer ou restructurer un artifact HTML, lire le design plan d'abord, puis coder. Pour de petites corrections (texte, chiffres), le rechargement n'est pas nécessaire.
