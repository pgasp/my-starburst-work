# Memory Index

_Behaviour rules live in `.context-portfolio/08-preferences-and-constraints.md` (imported by `CLAUDE.md`); technical rules in `.claude/commands/`. Only project state, references and one-off corrections here._

## Pipeline demo Starburst
- [Pipeline multi-agent /starburst-demo](project_demo_pipeline.md) — Architecture 4 agents, conventions de nommage, règles SQLAlchemy/YAML, déploiement warpspeed2
- [Sync repo standalone starburst-demo](project_starburst_demo_standalone_sync.md) — Tout changement sur starburst-demo-* skills → répercuter dans pgasp/starburst-agentic-demo-pipeline

## IMSA
- [Connecteur Informix — natif trino-informix](project_imsa_informix_connector.md) — Wrapper v1.8.0 remplacé par connecteur natif (pushdown complet) ; déployé SEP IMSA, v1.4.0
- [sep-poc-values.yaml — incohérence version initFile](project_imsa_initfile_version.md) — initFile déploie v1.2.0 mais cluster tourne en v1.4.0 ; à corriger avant tout helm upgrade

## Disponibilité
- [Congés Pascal — août 2026](project_pascal_conges.md) — En congés jusqu'au 26/08 inclus, retour 27/08

## Projets en cours
- [CNAM CoeurDATA — Démo BIAC deux profils](project_cnam_coeurdata_biac_demo.md) — Déployée sur pga ; étendue 2026-09-07 en 4 schémas erasme1-4 (demande Kader Kassed)
- [CNAM Matis — Sizing atelier 2026-09-02](project_cnam_matis_sizing.md) — Concurrence réelle 50-60 (pas 300-600), sources Oracle+S3 mixte, DR non tranché
- [France Travail — Sizing 2026-07-22](project_france_travail_sizing.md) — T-shirt L, 15 workers prod, 736 vCPUs licensed, Warp Speed BI (11 NVMe) ; hot data TBC ; artifact HTML publié
- [Geodis — Move to Galaxy TCO](project_geodis_galaxy_tco.md) — **CLOS, compte transféré à Philippe Boukaka** — TCO révisé : on-prem $2,387K vs Galaxy $2,034K (+$353K Galaxy) ; PPTX Delio Amato généré
- [Wrapper JDBC SAS — Millennium PI-1668](project_sas_jdbc_wrapper.md) — Tâche pour Victor Coustenoble (pas un compte Pascal) ; repo pgasp/sas-jdbc-wrapper-starburst v0.1.0, tracer only
- [Mesh agents starburst-sa-agents](project_starburst_sa_agents.md) — Pilote le lab EKS fr-ai-workshop/SEP/plugin Passeport depuis ~/git/starburst-sa-agents ; ancien repo 2025-starburts-pov archivé 2026-10-02 ; rotation secrets en attente

## Références assets
- [Logo Starburst officiel](reference_starburst_logo.md) — `template/Starburst_Rev_Enterprise_Logo_White.png` — à intégrer en base64 dans tout artifact HTML

## Références générales
- [Emplacement des projets de dev](reference_dev_projects_location.md) — sous `~/git/`, un dossier par projet, jamais dans le vault Obsidian

## Références cluster
- [Starburst POC Toolkit — repo standalone](reference_poc_toolkit_repo.md) — https://github.com/pgasp/starburst-poc-toolkit — povdocument-* + starburst-poc-yaml-config, symlinks workspace
- [Warpspeed2 — Data Domains](reference_warpspeed2_domains.md) — Liste des domaines disponibles sur warpspeed2 ; `Hôpital Universitaire` pour santé/PMSI (pas `Healthcare`)

## Feedback
- [PPTX account plan — style visuel](feedback_pptx_visual_style.md) — Blank layout + manual shapes ; palette couleurs, helpers, hiérarchie typo, structure 18 slides
- [GitHub workflow — backup only](feedback_github_workflow.md) — Push directly to main on pgasp/my-starburst-work, no PRs ever
- [Convention — Fiche client <Client>.md](project_account_sheets.md) — À chaque nouveau dossier account/, créer <Client>.md avec SFDC (ARR, dates, lien opp) + liens Drive
- [Artifact design — charger le skill en premier](feedback_artifact_design_first.md) — Toujours invoquer Skill("artifact-design") AVANT de coder un artifact HTML (correction Pascal 2026-07-23)
- [trino-informix — versioning strict](feedback_trino_informix_versioning.md) — Bump pom.xml AVANT chaque build+release ; ne jamais clobber un release existant
- [BNPP — David Pedoussaut, pas "Beloso"](feedback_david_pedoussaut_name.md) — Erreur de nom récurrente, ne pas la reproduire même si une note historique la contient
- [Sizing docx — style visuel CACIB](feedback_sizing_docx_visual_style.md) — Template one-pager en tables (palette navy #130B35 / violet #5B35E8), pas le Word par défaut, pour tout doc "Cluster Sizing Recommendation"
- [Skepticisme sur la complexité d'outillage](feedback_opencode_delegate_skepticism.md) — Pascal se méfie d'ajouter des couches d'orchestration (ex: /opencode-delegate) ; peser le coût de vérification réel avant d'étendre un skill
- [Hygiène des fichiers — agents et moi](feedback_agent_file_hygiene.md) — Tout fichier créé pour une tâche : supprimé ou promu en tool documenté ; rien ne traîne à la racine d'un projet
- [Skills génériques + plugin = release GitHub](feedback_skills_generic.md) — Un skill câblé sur un projet client n'est pas un skill ; déploiement plugin Trino = release GitHub (asset) référencée dans Helm, jamais S3/URL présignée
- [Suivi des tâches = Project GitHub](feedback_task_tracking_github.md) — Tâches/blocages en issues (proposées à Pascal), TRACKING.md = décisions et diagnostics seulement
- [Secrets : ne jamais committer ni afficher](feedback_secrets_handling.md) — Lectures masquées, scan avant commit/push, secrets dans secrets/ ; rotation différée par Pascal (2026-10-05)
- [Plateforme partagée vs client](feedback_customer_separation.md) — Passeport/erasme/PME = client CNAM ; le lab sert d'autres sujets ; spécifique client dans customers/<client>/, jamais dans infra/ ni les personas
