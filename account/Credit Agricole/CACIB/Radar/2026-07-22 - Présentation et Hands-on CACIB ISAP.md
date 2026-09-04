**Attendees:**
- Christophe Jourdan — CACIB, Enterprise Data Architect (Corporate & Support Functions)
- Pascal Gasp — Starburst, Sr Solution Architect
- Thierry Salmon-Legagneur — Starburst, Account Executive
- Sacha Bertrand — Starburst, Business Development Representative

**Action Items:**
- Christophe Jourdan — Vérifier disponibilités de l'équipe ISAP (architectes Singapour) pour session Starburst — créneau cible matin, semaine du 28 juillet ou du 4 août — confirmer directement à Pascal
- Pascal — Bloquer un créneau matin dans son agenda pour la session ISAP (10h–11h30 environ) — semaine du 28 juillet ou du 4 août
- Pascal — Préparer présentation Starburst pour architectes CACIB ISAP : contexte migration SQL Server → découpage par domaine → object storage (chaud/froid) + fédération Starburst
- Pascal (option) — Préparer session hands-on pour les développeurs ISAP dans un second temps, après la présentation

**Meeting Summary:**
- Christophe Jourdan est l'Enterprise Data Architect CACIB, principal interlocuteur technique pour le projet de démantèlement du monolithe SQL Server
- CACIB est en phase de planification : découper un monolithe SQL Server par domaine métier, puis migrer progressivement les données froides/tièdes vers S3/object storage (hot data reste sur SQL Server)
- Starburst est déjà inscrit dans la roadmap CACIB comme couche d'accès unifiée fédérant les différentes sources post-migration
- L'équipe ISAP (IT de Singapour pour CACIB) porte les développements ; les architectes connaissent Trino, pas encore Starburst
- Format retenu : 1) présentation + démo Starburst (tous) → 2) session hands-on développeurs (dans un second temps)
- CACIB a déjà Trino en prod + un cluster Starburst en phase dev/compliance — pas un POC vierge
- Gilles Barthe (CAGIP) peut rejoindre la session en observateur
- Créneau visé : matin (10h–11h30), pratique pour Singapour — semaine du 28 juillet (Thierry présent) ou semaine du 4 août (Pascal seul)

*(No Chorus recording — call court de cadrage)*

---------

# Présentation et Hands-on CACIB ISAP — Cadrage

Mardi, 22 juillet 2026

## Contexte CACIB — Projet de démantèlement du monolithe

- CACIB opère sur un **monolithe SQL Server** couvrant l'activité risk/compliance.
- Plan de migration en 3 temps :
  1. **Court terme** : découper le SQL Server par **domaine métier** (plusieurs SQL Servers distincts)
  2. **Moyen terme** : migrer données **froides et tièdes** vers **S3 / object storage**
  3. **Hot data** : reste sur SQL Server pour la durée prévisible
- **Rôle de Starburst** : couche d'accès unifiée ("réseau d'accès unifié") fédérant SQL Server + S3 après migration — déjà inscrit dans la roadmap CACIB.

## Architecture chaud / froid — Apport Starburst en amont

- Pascal propose d'intervenir **avant la migration** pour préparer le pattern chaud/froid directement dans Starburst :
  - Critère de partition (ex. date) → vues Starburst qui aiguillent automatiquement vers SQL Server (chaud) ou S3 (froid)
  - Transparence totale pour les requêtes décisionnelles : le consommateur ne sait pas d'où vient la donnée
  - Avantage : la vue Starburst existera **après** la migration, réduisant le travail de replatforming
- Christophe a bien compris le pattern — à approfondir lors de la présentation.

## Équipe ISAP — Contexte

- **ISAP** = structure IT de Singapour pour CACIB (CACIB IT Singapore Platform ou similaire) — porte la majorité des développements CACIB, y compris compliance.
- Les architectes ISAP **connaissent Trino**, pas encore Starburst spécifiquement.
- Contacts à confirmer par Christophe — l'architecte principal avec qui il échange connaît bien Trino.
- Équipe également présente à Maurice (compliance) — non impliquée dans ce premier call.

## Historique CACIB avec Starburst

- Présentation aux architectes CACIB déjà réalisée en **mai 2026** (grande communauté d'architectes à Montrouge).
- CACIB a **Trino en production** + cluster Starburst en phase dev/compliance — pas un démarrage à zéro.
- Prochaine étape naturelle : faire sauter les développeurs ISAP vers Starburst pour accélérer la mise en prod.

## Format de la session — Décision

- **Étape 1 : Présentation + démo** — architectes ISAP + Christophe Jourdan (Gilles Barthe CAGIP peut rejoindre en observateur)
  - Durée : 10h–11h30
  - Contexte métier : migration SQL Server → object storage, fédération, pattern chaud/froid
  - Option : data products sur le domaine risk (Thierry l'a proposé, Christophe juge que c'est prématuré)
- **Étape 2 : Hands-on développeurs** — dans un second temps, après la présentation, si l'intérêt est confirmé
  - Pascal prend en charge

## Prochaines étapes — Planning

- Semaine du 28 juillet : Thierry + Pascal disponibles (créneau matin)
- Semaine du 4 août : Pascal disponible, Thierry en vacances
- Christophe vérifie les disponibilités ISAP et confirme directement à Pascal
- Pascal bloque un plage-solde matin dans son agenda
