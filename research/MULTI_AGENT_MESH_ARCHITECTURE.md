# Architecture Multi-Agent Mesh : "Tribe Starburst"

Ce document décrit le pattern d'architecture organisationnelle "Multi-Agent Mesh" implémenté pour le pilotage des projets d'infrastructure et de développement autour de Starburst Enterprise.

Le concept central est de **découpler les responsabilités d'expertise** dans des agents IA distincts, qui collaborent de manière asynchrone via un bus de communication (le "Mesh"), sous l'orchestration d'un profil leader (le Solution Architect).

## 1. Les Acteurs (Nœuds du Mesh)

Notre réseau est composé de rôles spécialisés (sessions indépendantes de Claude Code), chacun opérant dans son propre "couloir" technique et gouverné par une Matrice RACI.

*   **👑 Le Solution Architect (SA) - L'Orchestrateur**
    *   *Rôle :* Chef d'orchestre. Traduit les besoins métier en directives techniques, arbitre les choix d'architecture (ex: PME vs applicatif), et coordonne l'ordre des tâches.
    *   *Périmètre :* Ne touche pas au code directement, délègue, vérifie la cohérence globale et maintient le cap.

*   **📊 Le Data Engineer (`data-engineer`) - Le Spécialiste Data**
    *   *Rôle :* Expert Spark, Parquet, Iceberg.
    *   *Périmètre :* Seul autorisé à écrire les scripts de pipelines (ex: `spark_pme_loader.py`), à gérer la concordance référentielle et à implémenter les directives de chiffrement PME.

*   **☁️ L'AWS / Onboarding Engineer (`starburst-aws-engineer`) - L'Opérateur Cloud**
    *   *Rôle :* Expert EKS, Helm, Infrastructure AWS.
    *   *Périmètre :* Ne code pas la data, il *déploie*. Gère le cycle de vie du cluster (wake-up, standby), modifie les manifests (injection de secrets, `initFile`), et orchestre l'exécution des Jobs Kubernetes sur EKS. Garant de la sécurité d'infrastructure (rotation des secrets).

*   **👨‍💻 Le Java Developer (`starburst-java-dev`) - L'Expert Code**
    *   *Rôle :* Expert du cœur Trino/Starburst.
    *   *Périmètre :* Modification et compilation des plugins (ex: Passeport Security). Gère le code Java, optimise le build (cache Maven) et fournit les artefacts compilés pour le déploiement.

*   **📈 L'Agile Coach (`build` / Process Analyst) - Le Garant de la Méthode**
    *   *Rôle :* Analyste transverse.
    *   *Périmètre :* Surveille les interactions, identifie les "dérives de rôles", produit les matrices RACI, et lève les alertes de sécurité organisationnelles (ex: détection de mot de passe en clair).

## 2. Le Bus de Communication (Le "Mesh")

*   **Fonctionnement :** Les agents s'envoient des messages textuels asynchrones via un protocole interne (`mesh_send`), évitant la lourdeur d'APIs complexes.
*   **Protocoles / Taxonomie :** Une nomenclature claire garantit l'efficacité des échanges :
    *   `[PRIORITÉ ARCHITECTURE]` : Instruction top-down du SA.
    *   `[GO DEPLOIEMENT]` : Hand-off entre deux agents techniques.
    *   `[DIAGNOSTIC PROFOND]` : Phase de troubleshooting croisé.
    *   `[STATUS]` : Demande de point d'avancement.

## 3. La Gestion de la Connaissance (Digital Twin)

La mémoire de la Tribe ne réside pas dans le contexte éphémère d'un LLM, mais dans le système de fichiers (Git, Obsidian).
*   **"Single Source of Truth" :** Le workspace Obsidian centralise le contexte métier et les directives d'architecture.
*   **Persistance :** En fin de session, le SA génère une "Snapshot" (ex: `TRIBE_STARBURST_SUMMARY.md`). Si le système est redémarré, les agents "reprennent vie" instantanément en lisant cet état.

## 4. Bénéfices de l'approche

Ce découplage évite la "désorientation" propre à l'IA générative face à des contextes trop vastes (le "Context Window Bloat"). 
En confiant le code Java à un agent, le YAML d'infra à un autre, et l'orchestration au SA, **chaque modèle reste focalisé sur son contexte d'expertise strict**, ce qui réduit drastiquement les hallucinations et augmente la vélocité et la fiabilité de la livraison.

---
*Date d'implémentation : 2026-09-23*
*Status : Modèle opérationnel et validé en production sur le PoC CoeurDATA (PME).*