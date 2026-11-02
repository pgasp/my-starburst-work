---
name: project-starburst-sa-agents
description: "~/git/starburst-sa-agents = projet mesh multi-agents (sa-lead + 4 subagents) qui pilote désormais le lab EKS fr-ai-workshop, le déploiement SEP et le cycle plugin CNAM Passeport ; ~/git/2025-starburts-pov est archivé (tag archived-2026-10-02) ; rotation de secrets en attente."
metadata:
  node_type: memory
  type: project
  originSessionId: 502aece3-7106-4a7e-a776-be977e248418
  modified: 2026-10-02T14:02:50.423Z
---

Depuis le 2026-10-02, toutes les actions que Pascal faisait dans `~/git/2025-starburts-pov`
(wake-up/standby du cluster EKS `pascal-gasp-lab01-july2025`, `helm upgrade` SEP, déploiement du
plugin Passeport, catalogues SQL, job Spark PME) se font depuis `~/git/starburst-sa-agents`.
L'ancien repo est archivé en lecture seule (commit + tag `archived-2026-10-02`, `ARCHIVED.md`).

**Why:** Pascal voulait un seul point d'entrée, tool-agnostic (pas "OpenCode only") : règles dans `AGENTS.md`, rôles dans `agents/*.md` (markdown simple), playbooks dans
`skills/*/SKILL.md` (standard Agent Skills) exposés par le seul symlink `.claude/skills -> ../skills`.
Aucun adaptateur ni générateur (retirés le 2026-10-05). L'ancien repo contenait des credentials en clair dans git (clés API
OpenAI/Mistral/Gemini, mot de passe RDS, sharedSecret SEP, mots de passe userDatabase) — working tree
scrubbé, historique non réécrit, rotation différée par Pascal le 2026-10-05 (issue #6 du Project, liste dans `secrets/README.md`) — ne pas la relancer sans élément nouveau.

**How to apply:**
- Toute demande "pilote le cluster / déploie SEP / teste le plugin" → agents repo, skills
  `cluster-power`, `sep-deploy`, `plugin-deploy` ; ne pas rouvrir l'ancien repo pour écrire.
- Secrets : jamais dans `infra/`, toujours `secrets/<env>/` (gitignoré) + `.example`, ou `${ENV:clé}`
  via le secret K8s `sep-user-pass`. Les tools lisent `secrets/<env>/trino.env`.
- Plateforme partagée : `infra/<env>/` = commun ; `customers/<client>/<env>/` = overlay SEP, `plugins.yaml`
  (release GitHub), manifests ; activé via `WORKLOADS` dans `cluster.env`. CNAM est le seul client
  déclaré aujourd'hui (plugin Passeport, erasme/PME, simulateur). Issues du Project taguées `Customer`.
- Plugins Trino : flux release GitHub → `plugins.yaml` → `plugin-deploy.sh render` → `sep-plugins.yaml`
  → `sep-deploy.sh`. Pas de S3/URL présignée (ancien hack supprimé).
- Suivi des tâches : Project GitHub privé « Starburst SA Mesh » (#3 de pgasp) lié à `pgasp/starburst-sa-agents-poc` ;
  les agents lisent, toute écriture GitHub est validée par Pascal. Points ouverts (issues #6-#11, #3) : rotation secrets, `SPOOLING_SHARED_SECRET` à appliquer sur
  le secret K8s avant le prochain `sep-deploy`, 3 workers Pending (ASG max 2), clés PME via `envFrom`,
  drift version EKS (1.32 déclaré vs 1.35 live). `upgrade-eks.sh` n'a pas été recréé (bloqué par la
  politique d'exécution auto-mode "IaC apply") — Pascal doit l'écrire lui-même s'il en a besoin.
- Commit du repo agents : seulement sur demande explicite de Pascal (il l'a demandé le 2026-10-02 et le 2026-10-05) ; jamais de push sans accord (le repo a un remote privé `origin`).
