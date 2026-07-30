**Attendees:**
- Thierry Salmon-Legagneur — Starburst, AE
- Lucie Canuet — Starburst, Project Manager
- Pascal Gasp — Starburst, SA
- Ravidhu Dissanayake — Starburst, SA
- Christophe GROSMAIRE — BCEF / BNP Paribas, Lead technique
- Salem MOHEISSEN — BCEF / BNP Paribas
- Anis — BCEF / BNP Paribas (mentionné, participation partielle)

**Action Items:**
- Christophe GROSMAIRE to consolider les questions manquantes dans le fichier Excel et envoyer à Lucie
- Christophe GROSMAIRE to revoir le document d'architecture assessment en interne — identifier les tâches ITG vs BCEF-seul vs avec Starburst
- Christophe GROSMAIRE to organiser les actions dans des tickets Jira numérotés pour le suivi
- Ravidhu Dissanayake to synchroniser avec Christophe sur le fichier pour s'assurer de l'absence de raté
- Lucie Canuet to envoyer le deck de restitution (PDF + présentation) à BCEF
- Pascal + Ravidhu + Christophe + Anis to organiser une réunion avec ITG (target : mi-juillet 2026)
- Thierry Salmon-Legagneur to travailler avec Pierre sur la prolongation de mission + laptop BNP pour Ravidhu
- Lucie Canuet to déplacer le point hebdomadaire du vendredi au lundi (Lucie indisponible vendredi 11h)

**Meeting Summary:**
- Présentation du deck de restitution de l'architecture assessment (Ravidhu) — document envoyé au préalable, BCEF a commencé à le lire
- Architecture assessment terminée — document de recommandations présenté avec planning d'implémentation
- Christophe a soulevé un problème urgent : migration de buckets vers un nouveau data center (problème de tension électrique) — les endpoints S3 seront modifiés, impact potentiel sur les catalogues Starburst (endpoint = propriété du catalogue)
- BCEF sur Ranger — trajectoire BIAC en cours d'étude par ITG, délai estimé à 6 mois minimum
- Accès à l'IHM de maintenance Iceberg refusé par ITG : feature jugée non-GA à l'époque + paramètres en dur (transverses toutes entités)
- Planning Ravidhu jugé trop agressif par Pascal — FTE avant septembre irréaliste, catalogues dynamiques très peu probables dans les délais
- Priorité identifiée : pousser ITG sur le WLM + FTE comme blocants critiques (traitements lourds qui échouent aujourd'hui)
- Logique de parallélisation des tâches proposée par Christophe : tâches ITG-indépendantes (HMS, Postgres redimensioning) en avance
- BCEF premier test de la formule "Ravidhu avec laptop BNP" — si succès, possible extension à d'autres entités (Cardif mentionné)

*(No Chorus recording — call interne Starburst + BCEF)*

---------

# BCEF — Point de suivi Architecture Assessment

Jeudi, 29 Mai 26

## Restitution Architecture Assessment (Ravidhu)

Document de recommandations présenté sous forme de deck. Quatre grandes recommandations de performance dans l'ordre d'implémentation suggéré :

1. **WorkloadManager (WLM)** — 4 groupes à créer, itérés selon l'usage réel du cluster. Prérequis pour tout le reste. Config injectée via fichier JSON → nécessite coordination ITG (non trivial, pas un paramètre SQL standard)
2. **Cache des métadonnées Iceberg (TTL)** — 15 minutes proposé. BCEF n'a pas accès à l'IHM de configuration (ITG a fixé les paramètres en dur, transverses toutes entités). Ticket Jira demandé. Paramètre dans le vault → pas de sujet côté catalogue
3. **Fault Tolerant Execution (FTE)** — Activé globalement, désactivable par groupe WLM. FTE ne requiert pas de SSD (contrairement au work-sort/spilling). S'active via Session Property Manager une fois le WLM en place. Christophe estime que le FTE ne sera pas activé avant septembre
4. **HMS redimensioning + Postgres** — Peut être demandé à ITG indépendamment de Ravidhu. Salem a signalé des problèmes de lenteur ce matin

## Blocage BIAC / IHM Iceberg

- BCEF est sur Ranger — ITG en cours d'étude de trajectoire vers BIAC
- L'IHM de maintenance Iceberg n'est pas accessible car : (1) feature considérée non-GA par ITG à l'époque, (2) lié à la migration Ranger → BIAC encore en cours
- Pascal : une fois sur BIAC, il faudra revoir toute la stratégie des droits. Délai estimé : 6 mois minimum pour BIAC + migration droits
- Christophe : demande à ITG de créer un ticket Jira pour rendre le cache des métadonnées configurable par entité

## Problème Bucket Migration (urgent)

- ITG migre tous les buckets applicatifs vers un nouveau data center (problème de tension électrique)
- Les endpoints S3 vont changer selon les environnements
- L'endpoint est une propriété du catalogue Starburst (pas du bucket) → impact fort sur les configurations de catalogue
- Ravidhu et Pascal à consulter pour vérifier la compatibilité — point dédié à planifier avec Christophe (scope limité, sans mobiliser tout le monde)

## Discussion Planning

- Pascal : planning de Ravidhu trop agressif sur les deux axes (délais + charge heures)
  - FTE avant septembre = irréaliste
  - Catalogues dynamiques = Christophe n'y croit pas (BCEF ne sait pas ce que PA3I fera avec Polaris / Starburst Catalog)
  - Stand-alone : BCEF n'a pas d'environnement séparé → tout se fait en lien avec ITG → inertie structurelle
- Logique retenue : paralléliser les tâches ITG-indépendantes (HMS, Postgres redimensioning) pour libérer du temps Ravidhu sur les sujets bloquants (WLM, FTE, catalogues dynamiques)
- Planning à retravailler avec Lucie + Christophe après revue interne BCEF

## Réunion ITG — Target mi-juillet

- Christophe propose d'organiser une réunion dédiée avec ITG (Hamza + PA3I) + Ravidhu + Pascal
- Objectif : présenter les recommandations, prioriser les sujets bloquants, éviter les pushbacks par manque de contexte
- Timing : semaine du 6 juillet ou semaine suivante → mi-juillet
- Cette semaine (fin mai) = QAP + planning → pas disponible

## Prolongation Mission + Laptop BNP

- Thierry travaille avec Pierre (ITG) sur la prolongation de mission de Ravidhu
- Ravidhu récupèrera un laptop BNP lors du prochain passage en juillet → facilitera l'accès direct au VPN + environnements
- BCEF est le compte pilote pour ce dispositif — si succès, extension possible à Cardif et autres entités
