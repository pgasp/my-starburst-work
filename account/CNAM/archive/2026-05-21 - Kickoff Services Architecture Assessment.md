**Attendees:**
- Clément Grisel — CNAM / Évreux, Chef de projet (interlocuteur principal Architecture Assessment)
- Stéphane Henry — CNAM / Évreux, Chef de projet, porteur de l'offre Starburst CNAM
- Lucie Canuet — Starburst, Chef de projet PS
- Ravidhu Dissanayake — Starburst, Resident Solution Architect (arrivé le 4 mai)
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SE (en présentiel avec Thierry depuis le salon SantExpo)

**Action Items:**
- Clément to share architecture dossier (dossier d'architecture) with Ravidhu before June 2 workshop
- Clément to prepare org chart DI2D / VDD / métiers for May 27 session with Ravidhu
- Clément to identify stakeholders (tech + business) for both audits
- Ravidhu to set up pre-workshop call with Joyce Lambert — **Tuesday May 27, 16h** (pipeline config walkthrough)
- Lucie to send weekly standup invite — **Thursdays 15h, 30 min**
- First Discovery Workshop confirmed — **Tuesday June 2, 16h** (Clément + architectes + Ravidhu / Lucie)

**Meeting Summary:**
- Kickoff du SOW PS ($44,625) : Architecture Assessment + Usage Pattern Review + Service Credits
- Plateforme Big Data déployée par Soprasteria — CNAM en a récupéré la gestion. Problèmes de performance identifiés, liés à l'implémentation, pas au logiciel.
- Les deux audits se dérouleront en parallèle (publics différents, seul Benoît est transversal aux deux).
- Session pré-workshop avec Joyce Lambert (Mardi 27/05) pour comprendre le pipeline Soprasteria avant le premier workshop.
- Premier Discovery Workshop planifié au 2 juin (Clément + architectes + Ravidhu/Lucie).
- Weekly standup 30 min : Jeudis 15h. Communication par email (pas de Slack CNAM ; Zoom limité à 24h).
- Nouveau projet **Matisse** évoqué : nouveau cluster Starburst séparé, Starburst retenu ✅. Encore avant-projet. Looper Pascal + Thierry en amont.

*(Pas d'enregistrement Chorus — kickoff internal)*

---------

# Kickoff Services — Architecture Assessment & Usage Pattern Review

Mercredi 21 Mai 2026

## Périmètre du SOW

Trois composantes confirmées :
1. **Architecture Assessment** — audit de la plateforme Big Data existante (cluster déployé par Soprasteria), identification des problèmes de performance, recommandations configuration.
2. **Usage Pattern Review** — analyse des workloads et use cases actifs, SQL query review, cluster health, recommandations d'usage.
3. **Service Credits** — à utiliser au fil des besoins.

## Contexte plateforme

- Cluster Big Data mis en place par Soprasteria. CNAM en a récupéré la gestion.
- Pipeline spécifique buildé par Soprasteria **par-dessus les M-charts** Starburst — config non standard.
- Problèmes de performance constatés, jugés liés à l'implémentation (pas au logiciel).
- Interlocuteur technique plateforme : **Joyce Lambert** (implémentation + pipeline).
- Organisation CNAM à clarifier pour Ravidhu : **DI2D** (infra/data), **VDD** (Valorisation de la Donnée — analytics/métier), équipes métiers. Clément prépare un schéma pour le 27 mai.

## Deux audits en parallèle

| Audit | Public | Pilote Starburst |
|---|---|---|
| Architecture Assessment | Clément + équipe tech + architectes | Ravidhu |
| Usage Pattern Review | VDD (Antonio, équipe géologue…) | Ravidhu |

Benoît (Iceberg) est le seul profil transversal aux deux audits.

## Planning établi

| Date | Évènement | Participants |
|---|---|---|
| **Mardi 27 mai, 16h** | Pre-workshop Joyce Lambert (pipeline config walkthrough) | Ravidhu + Joyce Lambert (Lucie optionnelle) |
| **Mardi 27 mai** | Point org chart + use cases actifs | Clément + Ravidhu |
| **Mardi 3 juin, 16h** | First Discovery Workshop | Clément + architectes + Ravidhu (Lucie / Thierry optionnels) |
| **Jeudis, 15h (30 min)** | Weekly standup d'avancement | Toute l'équipe |

## Communication

- **Email** : canal principal. Pas de Slack CNAM.
- Zoom : limité (historique 24h) — abandonné pour le suivi projet.
- Lucie envoie les invites calendar pour le weekly standup.

## Projet Matisse — Signal opportunité

- Nouveau cluster Starburst **indépendant** du Big Data existant.
- **Starburst retenu ✅** — encore en phase avant-projet (discussions métier + architecture).
- Spécificité : beaucoup d'utilisateurs → RBAC, rôles, autorisations à cadrer dès le départ.
- Stéphane Henry : "une fois que ce sera parti, on rentrera dans le jeu d'architecture".
- **Action :** Thierry + Pascal à impliquer en amont, avant contractualisation.

## Personnes clés CNAM identifiées

| Personne | Rôle | Contexte |
|---|---|---|
| Clément Grisel | Chef de projet CNAM/Évreux | Interlocuteur principal Architecture Assessment |
| Stéphane Henry | Chef de projet, porteur Starburst | Suivi global offre Starburst CNAM, incluant Matisse |
| Joyce Lambert | Implémentation + pipeline Big Data | À contacter Mardi 27 mai (Ravidhu) |
| Benoît Cochet | Iceberg — transversal | Déjà en session avec Thierry + Ravidhu |
| Antonio | VDD — use cases géologue | Suivi Usage Pattern Review |
| Alexandre Douillet | Architecture globale | À impliquer pour les discussions multi-clusters |
