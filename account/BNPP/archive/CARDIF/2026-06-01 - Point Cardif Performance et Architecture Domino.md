**Attendees:**
- Olivier Besnard — BNP Paribas Cardif, IT Data & AI (transversal)
- Pascal Gasp — Starburst, Sr Solution Architect
- Thierry Salmon-Legagneur — Starburst, Account Executive

**Action Items:**
- Pascal to share UNLOAD function documentation with Olivier
- Pascal and Thierry to organize a community/education half-day session for Cardif users (patterns Starburst, best practices Python/PyStarburst)
- Thierry to send invite to Jean-Paul Félix (CDO) + Christophe Guélin (IT Data & AI lead) for Emma Tippet visit — slot cible 17h–18h le 10 juin
- Thierry to invite Jawad Alaoui for next week's event
- Olivier to contact Dominique DO (ITGA) for coordination sur la migration SAS côté Cardif

**Meeting Summary:**
- Driver ODBC v3 Linux livré, corrections partielles validées, spooling pas encore retesté.
- Performance Domino (Python/PyStarburst) : problème principal = utilisateurs chargent de gros volumes dans des DataFrames → mémoire saturée. Diagnostic Pascal : 40 min de transfert = 2 min Starburst + 38 min transfert spool → Domino. Solution proposée : UNLOAD Starburst écrit directement dans un bucket partagé, élimine le round-trip réseau.
- Conclusion plus profonde : les gros volumes ne doivent pas remonter côté client — il faut des tables intermédiaires dans des espaces de travail Starburst (CREATE TABLE AS SELECT dans CTDF), équivalent des SAS files mais côté serveur.
- Migration SAS : les utilisateurs font des chaînes SQL → Python, mais ramènent les données dans DataQuant comme ils le faisaient dans les SAS files. Pascal propose d'adapter le LLM SAS→Python de Cardif pour générer du PyStarburst directement, les données restent dans Starburst.
- Nouvelle organisation Cardif IT Data & AI : 4 tribes créées — Data Platform (Pierre, lead), Data Usage (Patrice Campan, lead), AI Platform, AI Usage (Hugo Gromangin). Arnaud Vigreux acting PO Squad Data Foundation (CTDF + Starburst + Data Hub) — un nouveau PO est recherché.
- Olivier pousse une stratégie Data Products dans Starburst : quand les utilisateurs font du self-service, ils doivent créer des datasets dans des Data Products documentés. Objectif : intégrer ça comme dernière étape du générateur de pipelines.
- BCEF a une stratégie Data Products active depuis 6 mois — Cardif veut partager les données entre les deux Data Hubs. Pascal : partager les data products, pas les catalogues.
- Droits sur les data products pas encore disponibles (actuellement sur les schémas) — BIAC devrait régler ça.
- Emma Tippet (R&D Chief of Staff, rattachée CEO) passe à Paris semaine du 9 juin. Thierry propose une réunion avec Jean-Paul Félix (CDO global) et Christophe Guélin (IT Data & AI lead, Codir) — slot 17h–18h le 10 juin identifié dans les agendas.
- MarTech (Adobe) : Cardif n'est pas officiellement impliqué, mais un contact côté marketing s'y intéresse. Pascal fera le lien avec Dominique DO.
- Session éducation/community day proposée par Pascal : demi-journée avec les utilisateurs pour former aux patterns Starburst (workspaces, tables intermédiaires, PyStarburst). Olivier favorable.

*[Watch on Chorus](https://chorus.ai/meeting/100882653ECF44058EACE0B3AE9A7A41)*

---------

# Point Cardif — Performance et Architecture Domino

Lundi, 1 juin 2026

## Driver ODBC v3 Linux

- Driver livré à Cardif côté Linux ODBC.
- Corrections partielles validées — Laurent avait identifié des cas très spécifiques à corriger, connus.
- Spooling côté driver ODBC : pas encore retesté par Cardif depuis la fin de semaine précédente.
- Usages concernés : SAS sur Linux (univers SAS qui requête Starburst), et Informatica PowerCenter (consommateurs qui passent par PowerCenter pour intégrer les données dans leurs bases).

## Performance Domino (Python / PyStarburst)

### Problème identifié

- Plateforme Domino (DataQuant) utilisée par des profils Python pour requêter Starburst.
- Problème initial (été/septembre 2025) : utilisateurs chargeaient tout en DataFrame Pandas → saturation mémoire.
- Correction partielle : requêtes SQL mieux composées, push du traitement vers Starburst, récupération du résultat uniquement. Performance améliorée, utilisateurs satisfaits.
- **Nouveau problème** : quand les volumes sont importants, les transferts deviennent très longs.

### Diagnostic de performance

- Test Olivier : 42 secondes pour un volume faible avec Arrow/spooling. Pour 8 millions de lignes → 40 minutes.
- Décomposition : ~2 minutes pour que Starburst écrive dans le spooler, ~38 minutes de transfert bucket → DataQuant (désérialisation JSON → Parquet/ORC → DataFrame).
- Conclusion : le goulot est dans le transfert réseau et la désérialisation, pas dans Starburst.

### Solution proposée par Pascal — UNLOAD

- Fonction `UNLOAD` Starburst : exécute la requête, écrit le résultat directement dans un bucket (ORC, Parquet, etc.) sans passer par le spooling standard.
- Starburst doit avoir les droits d'écriture sur une zone partagée ; DataQuant lit depuis cette zone.
- Avantage : élimine le round-trip réseau spooling → DataQuant. Starburst écrit le fichier, DataQuant va le chercher directement.

### Conclusion architecturale

- Si le besoin est de ramener de gros volumes côté DataQuant, UNLOAD peut aider — mais le vrai problème reste la même : une fois le fichier dans DataQuant, l'utilisateur va devoir charger en DataFrame et rencontrer les mêmes problèmes de mémoire.
- **Pattern recommandé par Pascal** : ne pas sortir les volumes de Starburst. Créer des tables intermédiaires dans des espaces de travail CTDF (`CREATE TABLE AS SELECT` dans le schéma personnel) → l'utilisateur travaille sur ses tables Starburst comme il travaillait sur ses SAS files. Zéro transfert massif, zéro saturation mémoire DataQuant.

## Migration SAS — Stratégie cible

### Contexte actuel Cardif

- Utilisateurs ont du SAS → bases Oracle → SAS files → traitements SAS.
- Migration : SAS → Python (DataQuant/Domino) + virtualisation Oracle via CTDF.
- Problème rencontré : les utilisateurs font des chaînes SQL, ramènent les données dans DataQuant comme dans leurs SAS files → mêmes problèmes de volume.

### Pattern recommandé

- Ce que faisait le SAS file doit devenir une table dans l'espace de travail Starburst.
- Pattern identique à l'habitude existante, mais la table est distante et le moteur de processing est Starburst, pas le poste local.
- Résultat : utilisateurs travaillent sur leurs tables Starburst comme avant sur leurs SAS files, sans changement de méthode, mais tout reste côté serveur.

### Opportunité LLM

- Cardif a un outil LLM qui convertit du code SAS en Python.
- Constat : la majorité des utilisateurs font du SQL dans SAS → le code converti sera du SQL Python.
- **Idée Pascal** : adapter le LLM pour générer du PyStarburst directement (les SQL s'exécutent côté Starburst, résultats restent dans Starburst). Simplifierait radicalement la migration.

### Coordination ITGA

- ITGA (Dominique DO) porte la migration SAS côté groupe — Olivier n'était pas au courant du travail en parallèle.
- Olivier va prendre contact avec Dominique DO pour se coordonner.

## Nouvelle organisation IT Data & AI — Cardif

- Passage d'une tribe unique à **4 tribes** sous la direction IT Data & AI (Christophe Guélin, lead, Codir) :
  - **Data Platform** — Pierre (lead). Construction des plateformes de données.
  - **Data Usage** — Patrice Campan (lead). Accompagnement des usages en France et international. Cindy Ravennet (BA/PO Squad Usages France — a les problèmes de performance).
  - **AI Platform** — construction de la plateforme agentique, Python, etc.
  - **AI Usage** — Hugo Gromangin (lead). Accompagnement des usages IA.
- **Squad Data Foundation (CTDF)** : Arnaud Vigreux, acting PO (il se recentre sur les opérations, budget, sourcing, relations Inde). Un nouveau PO est recherché pour Starburst + Data Hub.

## Stratégie Data Products à Cardif

- Olivier pousse l'adoption de la couche Data Products Starburst pour le self-service.
- Objectif : quand un utilisateur expose des données, il crée un Dataset dans un Data Product (avec owner, domaine, tags, description). Si le dataset n'est pas documenté, les droits peuvent être révoqués.
- Intégration dans le générateur de pipelines de Cardif : la dernière étape (optimize) deviendra la création d'un Dataset dans un Data Product.
- **Blocage actuel** : les droits ne se gèrent pas encore à la maille Data Product (uniquement schémas). BIAC devrait régler ça.

## BCEF — Partage inter-entités via Data Products

- BCEF a une stratégie Data Products active depuis 6 mois — contacts : Laura Lentévenet, Nelly Zimmer, Nicolas Notari.
- Cardif et BCEF veulent partager leurs données — actuellement via flux et exports entre Data Hubs.
- **Pascal** : partager les Data Products (pas les catalogues) — chaque entité expose une vue compute-locale, l'autre entité requête sans tirer toute la table.
- Droits cross-cluster via Data Products : PA3i doit valider si c'est gérable. BIAC facilitera.

## Visite Emma Tippet — 10 juin

- Emma Tippet (R&D Chief of Staff, rattachée CEO Justin Borgman) passe à Paris pour AI & Datanova (semaine du 9 juin).
- Thierry propose une réunion avec :
  - **Jean-Paul Félix** — Global CDO, Cardif
  - **Christophe Guélin** — IT Data & AI lead, direct Codir
- Slot identifié dans leurs agendas : **17h–18h le 10 juin** (mercredi à distance — à confirmer présence physique).
- Thierry envoie les invitations.

## Session Education / Community Day

- Pascal propose une demi-journée de formation utilisateurs sur les patterns Starburst (workspaces, tables intermédiaires, PyStarburst, UNLOAD).
- Olivier favorable — permet de montrer la présence Starburst, de crédibiliser les recommandations techniques, et d'accompagner les utilisateurs dans les bons patterns.
- Format : demi-journée, utilisateurs amènent leurs questions et cas d'usage, Starburst montre les patterns live.
