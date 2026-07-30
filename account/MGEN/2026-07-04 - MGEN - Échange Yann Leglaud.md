**Attendees:**
- Yann Leglaud — MGEN, Architecture
- Pascal Gasp — Starburst, SA
- Sacha Bertrand — Starburst, SDR

**Action Items:**
- Sacha to contact Cédric Romero and Mathieu Goulin (CCOE MGEN)
- Sacha to keep Yann informed after the July 10 call with Adrien Blind, then organize a combined meeting (Adrien + Architecture + CCOE)
- Pascal to prepare July 10 call focused on : référence Harmonie Mutuelle, argument réversibilité/Trino/Iceberg, approche hybride BigQuery, coûts, AI/conversationnel

**Meeting Summary:**
- MGEN en réflexion pour refonte de la plateforme data, motivée par la fin du contrat Greenplum (Broadcom) en 2028
- Stratégie cloud cible : SecNumCloud (Google/Sense), obligation contractuelle liée aux appels d'offres Éducation nationale
- BigQuery envisagé comme moteur SQL sur data lake, mais pas encore en prod et pas encore arbitré — DSI demande un vrai argumentaire avant de valider
- Cadrage de la refonte piloté par Adrien Blind — son lead technique est orienté open source (Nifi, dbt)
- Yann identifie deux angles d'attaque Starburst : coût vs BigQuery + réversibilité via Trino/Iceberg
- Référence Harmonie Mutuelle (même Groupe VYV) à mettre en avant
- Nouveaux contacts CCOE à inclure dans la boucle : Cédric Romero, Mathieu Goulin
- Next step : call Adrien Blind le 10/07, puis réunion groupée avec architecture + CCOE

*(Pas d'enregistrement Chorus)*

---

# MGEN — Échange Yann Leglaud

Vendredi 4 juillet 2026

## Contexte MGEN et drivers du projet

MGEN est en réflexion pour revoir son socle data. Deux drivers principaux :

1. **Fin du contrat Greenplum (Broadcom) en 2028** — Broadcom mauvaise réputation, MGEN veut anticiper la sortie
2. **Transition cloud SecNumCloud** — obligation contractuelle liée aux marchés avec l'Éducation nationale → stack Google Sense, donc contrainte de souveraineté forte (pas le même périmètre qu'Harmonie Mutuelle qui reste on-prem)

### Stack actuelle en production (côté Sense/GCS)

| Composant | Technologie |
|---|---|
| Stockage fichiers (ex-Hadoop) | GCS |
| Base de données | Cloud SQL (PostgreSQL) |
| GED | Migrée sur GCS |
| Données opérationnelles | Couchbase (SaaS) |
| Hadoop | Dégommé |

### Ce qui est en évaluation

- **BigQuery** comme moteur SQL sur data lake (approche bronze/silver/gold + Iceberg) — envisagé mais pas en production, pas encore arbitré
- **Adrien Blind** a lancé un cadrage de la refonte de la plateforme data — son lead technique est orienté open source (Nifi, dbt, découplage DPT)

## Situation politique interne

Philippe Caron (Directeur Architecture et Labs, boss de Yann) a été repris par le DSI pour avoir écrit "BigQuery retenu" sans argumentaire solide. Le DSI exige un argumentaire complet sur la réversibilité et le coût avant de valider quoi que ce soit.

→ Il y a une fenêtre pour challenger BigQuery, mais il faut un argumentaire béton.

## Positionnement Starburst discuté

### Deux angles d'attaque identifiés par Yann

1. **Argument coût** — comparer le coût Starburst vs BigQuery. Attention : MGEN n'a pas de contrat BigQuery en place, donc la comparaison doit être faite sur des bases sérieuses. Yann ne sait pas si MGEN a déjà modélisé les coûts BigQuery.

2. **Argument réversibilité** — Starburst = moteur Trino (open source). Si un jour MGEN veut partir, le moteur de base reste disponible. Avec Iceberg comme format de stockage, le "best buy" reste valable indépendamment du moteur de compute.

### Approche hybride BigQuery / Starburst

Pascal a présenté l'approche utilisée chez Crédit Agricole : coexistence BigQuery + Starburst via **external tables Iceberg**. Si BigQuery consomme des tables Iceberg externes, Starburst devient un concurrent naturel pour ce type d'usage — sans imposer une migration full.

### Références à mettre en avant

- **Harmonie Mutuelle** (même Groupe VYV) — déploiement Starburst actif, retour d'expérience direct
- **Secteur public / santé** : CNAM, INCA, Pôle emploi — Starburst sait travailler avec des organismes de ce type

### Axe AI / conversationnel

MGEN a des projets IA (développeur augmenté, interrogation en langage naturel pour le métier). L'angle AIDA / NL→SQL est un argument complémentaire pertinent.

## Nouveaux contacts identifiés — CCOE

| Nom | Rôle | Notes |
|---|---|---|
| Cédric Romero | CCOE (Cloud Center of Excellence) | Ont démarré des formations BigQuery — à inclure |
| Mathieu Goulin | CCOE | Idem — incontournables sur les choix cloud |

> Yann : "Si on les met de côté, ça ne passera pas."

## Prochaines étapes

1. **10 juillet 2026 à 16h30** — Call 30 min avec Adrien Blind (premier contact, pas d'architecture ce jour-là)
   - Focus : contexte data MGEN, présenter Starburst via référence Harmonie Mutuelle, réversibilité, hybridation BigQuery
2. **Après le 10/07** — Réunion groupée : Adrien Blind + équipe Architecture (Yann, Philippe Caron) + CCOE (Cédric Romero, Mathieu Goulin)
3. Sacha tient Yann informé du déroulement du call du 10/07
