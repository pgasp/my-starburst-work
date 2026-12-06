**Attendees:**
- Pascal Gasp — Starburst, Solutions Architect
- Thierry Salmon-Legagneur — Starburst, Account Executive
- Participants CACIB (intervenants identifiés dans le transcript, détail dans [[2026-11-20 - CIB - Présentation Starburst (transcript)]]) : Stéphane Krikorian (organisateur), Frédéric Chassard, Fethi Bounaas, Vincent Colombani, Pascal Stern, Nouha Bargaoui, Nora Vasapolli, Jean-Robert Gruser, Vivien Ouairy (prestataire), Sandra Da Silva. Autres personnes en salle non identifiables

**Action Items:**
- Pascal : envoyer une slide de comparatif Starburst Enterprise vs Trino (engagement pris en séance ; attribution à Pascal à confirmer, phrase captée par le micro de salle)
- Pascal : refaire la démo de fédération multi-clusters avec les clusters distants démarrés
- Starburst : inviter Gilles (inférence : Gilles Barthe, CA-GIP) à la session V2 ; Pascal Stern suggère plutôt Julien (inférence : Julien Legrand). Attribution à confirmer
- Starburst / CACIB : planifier une session V2 de 1h30 à 2h, découpée en ateliers (date non fixée)
- Thierry / Pascal : répondre à Stéphane Krikorian, qui a listé 5 attentes pour la V2 le 24/11 et demande si Starburst en a noté d'autres

**Meeting Summary:**
- Première présentation de découverte et technique de Starburst Enterprise (self-managed) à CACIB CIB au sens large, pas uniquement Capital Markets
- Interlocuteurs différents de ceux de la réunion Securitization du 2026-10-19
- Deck Starburst puis démo live sur le lab avec des données fictives
- 5 sujets soulevés par CACIB, notés par Thierry (liste partielle)
- Note rédigée à partir des notes partielles de Thierry, puis complétée avec le transcript Teams reçu le 24/11 (partiel : environ 52 min sur 1h47)

*(Enregistrement Teams côté CACIB, non transmis. Compte rendu généré par l'IA CACIB et transcript reçus le 24/11 par email de Stéphane Krikorian ; transcript partiel, environ 52 min sur 1h47 : voir [[2026-11-20 - CIB - Présentation Starburst (transcript)]])*

---------

# Découverte et présentation Starburst — CACIB CIB

Vendredi, 20 novembre 2026, 14h00, en présentiel chez CACIB, Eole (Montrouge)

> **Source :** notes partielles prises par Thierry pendant la réunion, complétées par le transcript Teams reçu le 24/11. Le transcript est partiel (environ 52 min sur 1h47, début de la présentation non enregistré). Détail dans [[2026-11-20 - CIB - Présentation Starburst (transcript)]].

## Contexte

- Audience : CACIB CIB au sens large (pas seulement Capital Markets).
- Première présentation de Starburst Enterprise en self-managed à cette audience, à la fois découverte et technique.
- Personnes différentes de celles de la réunion Securitization du 2026-10-19.

## Contenu présenté

### Deck

[Lien du deck (Google Slides)](https://docs.google.com/presentation/d/1a60EDKVY8pjw3oBtwafjGJSjW7XHzOcn0a2yYpgCPXE/edit)

Thèmes couverts :
1. La plateforme Starburst
2. Starburst dans le Flexible Lakehouse de CA-GIP (on-prem, AWS, GCP)
3. Fédération cross-cloud avec Stargate
4. Agents IA : AIDA, MCP
5. Data Products à l'échelle
6. Prochaines étapes

### Démo live (lab, données fictives)

Notes de Thierry :
- Fédération chaud/froid entre PostgreSQL et Iceberg (non visible dans le transcript, 52 min sur 1h47 : à confirmer par Pascal)
- Time travel Iceberg (non visible dans le transcript, 52 min sur 1h47 : à confirmer par Pascal)
- Masquage de colonnes selon le rôle (non visible dans le transcript, 52 min sur 1h47 : à confirmer par Pascal)
- Data Products exposés sous forme de vues (non visible dans le transcript, 52 min sur 1h47 : à confirmer par Pascal)

Visible dans le transcript (environ 39:30 à 45:00) :
- Fédération S3 / SQL Server / Oracle, avec plan d'exécution et push down visible sur SQL Server
- Vue sur jointure en environ 12 s, puis même requête en vue matérialisée sur S3 (rafraîchie toutes les heures) en un peu moins d'une seconde, avec une réserve de Pascal sur le réseau
- Partie multi-cloud via Stargate (clusters GCP et Azure) non aboutie : clusters distants éteints
- Démo IA / Data Products préparée mais non faite, faute de temps

## Sujets soulevés par CACIB

Repris tels que notés par Thierry. Liste partielle : d'autres échanges ont eu lieu sans être notés.

1. Intégration écosystèmes au sens large
2. Fédération des identités
3. Gestion des habilitations et des droits (outil interne de CACIB)
4. Intégration avec l'écosystème Data
5. Comment obtenir des informations dans ma plateforme Starburst
   - Sens **à clarifier** : observabilité / audit de la plateforme, ou découverte des données ?
   - D'après le transcript, la demande porte sur les métadonnées et le partage : Pascal Stern demande des démos d'exposition et de collecte de méta-informations, avec Collibra cité. L'observabilité n'est pas évoquée

## Points ouverts

- Liste des participants CACIB : complétée à partir du transcript (personnes en salle non identifiables)
- Sujet 5 : le transcript oriente vers métadonnées et partage (Collibra), à confirmer avec CACIB
- Prochaines étapes : voir Action Items, issus du transcript
- Démo : PostgreSQL/Iceberg, time travel, masquage et Data Products non visibles dans le transcript, à confirmer par Pascal
