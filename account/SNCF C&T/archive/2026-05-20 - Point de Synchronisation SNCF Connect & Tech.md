**Attendees:**
- Alpha DIENG — SNCF Connect & Tech, Delivery Manager
- Emmanuel GUIDEZ — SNCF Connect & Tech, PM Tech Data Platform *(nouveau, arrivé 2 semaines avant la réunion)*
- Bertrand MOUTEL — SNCF Connect & Tech, Ops Data Platform / Infrastructure
- Christophe Xavier — Starburst, Account Executive *(nouveau, remplace Thierry)*
- Ravidhu Dissanayake — Starburst, Professional Services *(ex-OneVision, mission migration tactique jusqu'en jan. 2025)*
- Pascal Gasp — Starburst, SA *(absent — SantExpo)*

**Action Items:**
- Christophe to send FinOps documentation and best practices to SNCF team
- Christophe to coordinate with Pascal to organize a product roadmap / feature update session for SNCF
- Alpha to identify team members who can attend User Group June 9 → send contacts to Christophe
- Ravidhu : toute intervention dédiée nécessite un SOW (contrat PS)

**Meeting Summary:**
- Emmanuel GUIDEZ (nouveau PM Tech Data Platform, remplace Vincent) et Bertrand MOUTEL (Ops infra) présentés ; Christophe Xavier (nouvel AE Starburst) également.
- Ravidhu a rejoint Starburst après sa mission migration tactique chez SNCF C&T (OneVision, jusqu'en jan. 2025).
- Usage actuel : ~350K vCPU consommées sur 5,8M contractuelles (~6%) — risque de sous-consommation majeur à horizon jan. 2027.
- Usage identifié : dashboards Qlik/ClickData sur Starburst, DBT pour transformations (remplace Spark côté équipe Business Data/Kylian), migration IDT (Postgres/RDS → S3/Lakehouse tactique).
- DataIQ : montée de version avec connexion native Iceberg — tests de charge en cours chez Christophe (SNCF). Risque : connexion bypass les droits Starburst via IAM directement.
- Habilitations : passage des vues en mode DEFINER (problèmes droits en INVOKER). Redesign des rôles à maille produit en cours (Florence lead, Susanna, équipe governance : Paolo, Sébastien, Florent). Lake Formation pour pousser droits AWS → Starburst — en attente d'un produit pilote.
- FinOps : besoin de ventilation des coûts par équipe/produit. Resource Groups à décliner par équipe. Feature vCPU par utilisateur en roadmap Starburst (pas encore disponible). Monitoring actuel via Datadog (métriques infra uniquement).
- Contrat : modèle consommation vCPU-heure, fin 19 jan. 2027. AIDA (agent conversationnel) non incluse — à envisager pour le renouvellement 2027.
- Cadence réunion : biweekly (tous les 15 jours) pour l'instant.
- User Group 9 juin : Alpha et Emmanuel non dispo (PI Planning + séminaire Lille) — vont identifier qui de l'équipe peut venir.

*(Pas d'enregistrement Chorus — Pascal absent)*

---------

# Point de Synchronisation SNCF Connect & Tech

Mardi, 20 mai 2026

## Introductions et organisation

- **Emmanuel GUIDEZ** rejoint l'équipe en tant que PM Tech sur la Data Platform — remplace Vincent (ancien PO). Travaille avec Bertrand, Eric, Andrea, Danila.
- **Christophe Xavier** est le nouvel AE Starburst (en poste depuis janvier 2026), remplace Thierry sur le périmètre transport/tech. Thierry reste chez Starburst sur secteur public et grandes banques.
- **Ravidhu** a effectué la mission de migration tactique chez SNCF C&T via OneVision jusqu'en janvier 2025, puis a rejoint Starburst côté Professional Services.
- **Pascal Gasp** absent (SantExpo) — confirmé comme SA dédié pour le suivi technique.

## État de l'usage Starburst

- Usage actuel : environ **350K vCPU-heures** consommées sur **5,8M contractuelles** (~6%).
- Usages identifiés :
  - Dashboards **Qlik/ClickData** branchés sur Starburst (Mathieu Roy/Mathieu Biss)
  - **DBT** pour transformations data (équipe Business Data / Kylian) — remplace Spark
  - Migration tactique **IDT** : données Postgres/RDS migrées vers S3/Lakehouse (bronze/gold), sans data products formels
  - Équipe **DataIQ** en test de migration Athena → Starburst (Annalise partie, transition en cours)
- Athena encore utilisé par certaines équipes pour des données non encore accessibles via Starburst.

## DataIQ — montée de version Iceberg

- Nouvelle version DataIQ inclut une connexion native Iceberg — tests en cours chez Christophe SNCF.
- **Problème identifié** : connexion bypasse les droits Starburst en attaquant directement les buckets via droits IAM — à valider si comportement souhaité.
- Tests de charge sur grosses volumétries prévus.

## Habilitations et gouvernance des droits

- **Vues en mode DEFINER** : migration en cours depuis INVOKER (causait des problèmes de droits, notamment le rôle Expert P2i qui pouvait s'auto-assigner des privilèges).
- **Redesign des rôles** à maille produit en cours — ateliers avec Florence (lead accès), Susanna (Urba), Alexander, Geoffroy, équipe governance (Paolo, Sébastien Fornet, Florent Piqueux).
- **Lake Formation** : infrastructure prête pour pousser les droits AWS → Starburst — en attente d'un produit pilote volontaire pour valider.
- Restructuration de l'équipe gouvernance en cours (départ Angélique, arrivée Marie-Julie comme Head of Data).

## FinOps — suivi de consommation par équipe

- Besoin : ventiler les coûts Starburst par équipe/produit pour refacturation interne.
- **Resource Groups** : actuellement un groupe global — à décliner par équipe.
- **Monitoring** : métriques infra poussées vers Datadog. Métriques utilisateurs disponibles directement dans Starburst (cluster history, query time) mais pas encore à la maille vCPU par user.
- **Feature roadmap** : dashboard FinOps vCPU par équipe annoncé comme à venir chez Starburst.
- Christophe propose d'envoyer la documentation best practices FinOps Starburst.

## Contrat et renouvellement 2027

- Contrat actuel : modèle **consommation vCPU-heure**, fin **19 jan. 2027**, $176,889 ARR.
- Sizing initial fait par OneVision + Lamia + Alex — Ravidhu n'était pas dans la discussion.
- Sous-consommation importante : 350K vs 5,8M. Levier identifié : démocratisation des usages (formations, migration Athena → Starburst, onboarding DataIQ).
- **AIDA (agent conversationnel)** : non incluse dans la licence actuelle. Christophe suggère de l'envisager pour le renouvellement 2027 plutôt que de simplement rajouter de la consommation brute.
- Discussion à prévoir sur le modèle : consommation (vCPU-heure actuel) vs capacité (vCPU fixe).

## Organisation et prochaines étapes

- **Cadence** : biweekly (tous les 15 jours) pour l'instant — à ajuster selon sujets.
- **Ravidhu** : intervient uniquement via SOW (contrat PS) pour des missions dédiées. Pascal = interlocuteur technique récurrent.
- **Session roadmap / feature update** : Christophe à coordonner avec Pascal pour organiser une session dédiée pour Emmanuel.
- **User Group 9 juin** (Maison des Centraliens, Paris) : Alpha et Emmanuel non dispo (PI Planning toute la journée + séminaire Lille les 10-11 juin). Vont essayer d'envoyer quelqu'un de l'équipe — contacts à transmettre à Christophe.
