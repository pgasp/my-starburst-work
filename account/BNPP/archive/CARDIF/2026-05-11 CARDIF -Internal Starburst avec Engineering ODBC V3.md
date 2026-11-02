
## Participant : 
Pascal Gasp
Laurent Poulain
## Résultats clés

Laurent Poulain a reproduit en interne les trois principaux bugs du connecteur ODBC SAS et travaille activement sur les correctifs. Un correctif pour le problème des décimales a été soumis vendredi et est en cours de révision. Pascal a confirmé que la priorité reste sur la partie SAS (pas l'ETL) car BNP pousse fortement sur cette technologie pour attirer d'autres entités intéressées. 123

## Décisions prises

- Focus exclusif sur SAS : Pascal a décidé de ne pas polluer Laurent  avec les problèmes ETL/Informatica pour l'instant, ces sujets seront traités a posteriori 24
- Priorisation des bugs : Laurent décide de l'ordre d'attaque des bugs, tandis que David (PM) décide des priorités fonctionnelles 5
- Implication du PM : David sera impliqué pour les discussions avec Olivier Besnard concernant l'accès aux PM, pas Laurent 5

## État d'avancement des bugs

### Bug 1 : Problème général de connexion

- Statut : Reproduit en interne, en cours de débogage 16
- Détails : Laurent a créé un exemple très simple et est en contact avec TSAS sur ce sujet 6
- Avantage : La reproduction interne facilite grandement la compréhension et le débogage 6

### Bug 2 : Exception sur les décimales

- Statut : Correctif développé et soumis 67
- Plateforme affectée : Uniquement Linux (pas de problème sur les autres systèmes) 8
- Version : Potentiellement v3 uniquement (v2 a une implémentation complètement différente) 8
- Localisation : Bug côté connecteur ODBC, pas dans les tâches ménagères 8
- Validation : Le correctif fonctionne sur la branche de Laurent et récupère les bonnes données 7
- Pull Request : Envoyée vendredi, en discussion 6

### Bug 3 : Absence de spooling

- Statut : Reproduit en interne, prochain bug à traiter 7
- Plateforme affectée : Toutes les plateformes SAS 7
- Détails : Pas de spooling sur SAS, ce qui constitue un bug confirmé 7

### Bug 4 : Filtres avec timestamp

- Statut : En attente de retour de ALAOUI Jaouad 79
- Détails : Erreurs lors de l'utilisation de filtres avec des timestamps 7
- Action : ALAOUI Jaouad devait simplifier le problème, Laurent va demander un point sur l'avancement 9

## En attente de confirmation

- Retour de ALAOUI Jaouad : État d'avancement sur le problème des filtres timestamp - Laurent doit lui demander si c'est toujours un problème ou si une solution a été trouvée 9
- Problèmes ETL : Pascal avait scindé les problèmes mais ne sait pas s'ils ont été remontés à Laurent - mis de côté pour l'instant 2
- Accès Teams : Laurent n'a pas accès à Microsoft Teams, seulement Zoom - limite la collaboration avec le client BNP qui utilise exclusivement Microsoft 410

## Actions à venir

- Laurent : Continuer le débogage du bug 1 de connexion générale 6
- Laurent : Attaquer le correctif pour le bug 3 de spooling après validation du correctif décimales 7
- Laurent : Demander à   ALAOUI Jaouad l'état d'avancement sur le problème des filtres timestamp 9
- Pascal : Faire un point demain avec Olivier Besnard pour connaître ses besoins 5
- Pascal : Faire un topo à David (PM) sur la situation BNP et l'informer qu'il travaille sur ce client 11
- Pascal : Transcrire et partager les informations de ce meeting 11

## Contexte stratégique

### Importance de SAS pour BNP

- Urgence relative : La partie SAS est une priorité élevée pour Pascal et son équipe sans vouloir mettre de pression excessive sur Laurent 2
- Appétence forte : BNP pousse très fortement sur la partie SAS pour aller chercher des opportunités dans cette technologie 2
- Visibilité étendue : D'autres entités écoutent ce que fait Cardiff sur SAS et font des "appels du pied" pour utiliser la solution 3

### Stratégie de migration SAS

- Connecteur en cours d'achat : Acquisition d'un connecteur SAS pour la partie fichier côté Starburst 3
- Architecture N-to-N : Permettra de prendre des fichiers SAS, les requêter et passer à travers le connecteur ODBC 3
- Opportunité majeure : Créera une vraie avenue sur la migration SAS qui est un vrai "pain point" du marché 3

## Contexte client

### Environnement technique BNP

- Mono-fournisseur Microsoft : Le client a une confiance totale en Microsoft et utilise exclusivement leurs technologies 10
- "Softies à mort" : Tous certifiés Microsoft, équivalent des "comptes bleus IBM des années 80" 10
- Stack complète : Du sol au plafond en Microsoft 10
- Impact : Limite les outils de collaboration disponibles (Teams vs Zoom) 410

## Organisation de l'équipe

### Rôles et responsabilités

- Laurent : Développeur technique, décide de l'ordre d'attaque des bugs 5
- David : Product Manager, décide des priorités fonctionnelles et features 511
-   ALAOUI Jaouad : Travaille sur des bugs spécifiques (timestamp), organise les meetings 47
- Olivier Besnard : A besoin d'accès aux PM côté équipe 5

### Communication

- Langue : David parle un peu français mais pas énormément 11
- Synchronisation : Laurent fait des points réguliers avec David qui a de la visibilité sur le projet 11
- Meetings : Organisés par   

ALAOUI Jaouad, tous les échanges avec Laurent ont été sous SAS jusqu'à présent 4

## Satisfaction et reconnaissance

Pascal a exprimé sa grande satisfaction concernant le travail de Laurent, soulignant que l'équipe apprécie vraiment le travail effectué. Il a noté que même s'ils ne sont pas directement sur le sujet, ils rayonnent et que le travail de Laurent aide beaucoup à faire fonctionner la partie SAS.