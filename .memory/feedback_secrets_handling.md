---
name: feedback-secrets-handling
description: "Ne jamais committer ni afficher de secret : lectures masquées, scan avant chaque commit/push, secrets uniquement dans secrets/ (gitignoré). Pascal juge la rotation non urgente pour l'instant (2026-10-05) mais exige cette vigilance."
metadata:
  type: feedback
---

Règle : aucun secret dans un commit, un fichier suivi, une issue GitHub ou une sortie affichée. Secrets réels = `secrets/<env>/`
(gitignoré) ou secrets K8s lus via `${ENV:clé}`. Avant tout commit : vérifier l'index (`git diff --cached --name-only | grep '^secrets/'`
ne doit lister que `*.example` + README) et scanner les motifs de clés (`AKIA…`, `sk-…`, `ghp_…`, `github_pat_…`) ainsi que les valeurs de `secrets/`.
Avant tout push : même scan sur `origin/main..HEAD`.

**Why:** Pascal a demandé le 2026-10-05 de « faire attention de ne pas le faire » après l'incident des clés AWS en dur dans des scripts
d'agents (committées localement, jamais poussées, historique réécrit) et l'affichage de valeurs en clair en lisant l'ancien repo. Il ne voit
pas de danger immédiat et diffère la rotation (issue #6 du Project) — ne pas la relancer sans élément nouveau.

**How to apply:** lire les fichiers de config avec masquage (`sed` sur `password|secret|key|token`), jamais `cat` d'un fichier de `secrets/` ni
`helm get values` brut ; supprimer tout dump temporaire contenant des secrets ; ne jamais coller de valeur dans une issue/PR/commentaire ;
scanner le code écrit par les agents (credentials en dur) avant de committer ; si un secret apparaît quand même, le dire et proposer la rotation.
