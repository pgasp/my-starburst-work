	# Recommandations pour la restructuration du "Nouveau Cerveau" (Knowledge Base)
	
	Suite à l'analyse de l'infrastructure Obsidian existante, voici les recommandations pour transformer votre base en une infrastructure de connaissances optimisée pour l'IA et l'approche multi-agents.
	
	## 1. Standardisation du `_context.md`
	Chaque dossier client (`account/`) doit posséder un `_context.md` universel servant de "Single Source of Truth". 
	*Template suggéré :*
	- **Résumé Exécutif :** État actuel de la relation.
	- **Stack Technique :** Technologies utilisées.
	- **Points de blocage :** Liste dynamique.
	- **Milestones :** Prochaines étapes clés.
	- **Matrice RACI locale :** Responsabilités spécifiques au compte.
	
	## 2. Création d'une racine `/Doctrine/`
	Séparez vos principes architecturaux de la recherche pure. Ce dossier doit contenir vos standards :
	- *Principes d'architecture Starburst* (dimensionnement, sécurité, connecteurs).
	- *Bonnes pratiques de sécurité* (PME, BIAC, RLS).
	- *Doctrine multi-agents* (ex: règles de collaboration, usage du Mesh).
	*Pourquoi ?* Pour injecter facilement ces principes dans le prompt système de tout nouvel agent.
	
	## 3. Gestion du cycle de vie des notes (`/daily/` et `/weekly/`)
	Pour éviter le bruit et garder une base "vivante" :
	- Déplacez les notes de suivi temporel anciennes dans un sous-dossier `/archive/` à l'intérieur de chaque dossier client après un mois.
	- La racine du dossier client doit rester focalisée sur les informations stratégiques actuelles.
	
	## 4. Stratégie de migration
	- **Approche par couches :** Migrez d'abord la `Doctrine/` et la structure des `_context.md`, puis archivez le reste.
	- **Indexation :** Une structure propre permettra à Claude Code de construire un graphe de connaissances (via les liens Obsidian `[[...]]`) beaucoup plus fiable, évitant les hallucinations lors de la génération de rapports.
	
	---
	*Date : 2026-09-23*
	*Status : Recommandations validées suite à l'analyse de la structure existante.*
