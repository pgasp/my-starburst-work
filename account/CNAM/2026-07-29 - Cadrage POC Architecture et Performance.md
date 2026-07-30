**Attendees:**
- Alexandre DOUILLET — CNAM / Évreux
- Arnauld DANIEL — CNAM / Évreux
- Cédric CLOSIER — CNAM / Évreux
- Christophe BÉCHEMIL — CNAM
- Clément GRISEL — CNAM / Évreux
- Laurence AUVRAY — CNAM
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SE

**Action Items:**
- Clément GRISEL à envoyer le planning POC à l'équipe
- Laurence AUVRAY à envoyer les 6 scénarios POC + invites pour les synchros semaine du 3-7 août
- Pascal à faire le transfer avec Ravidhu (PS) le 7 août avant vacances
- Pascal à mettre placeholder 4 août 15h30 pour premier point de synchro POC

**Meeting Summary:**
- Objectif du 1er palier POC confirmé : valider la capacité de Starburst à croiser des données entre deux silos et observer les performances — le résultat fonctionnel est secondaire
- Pascal a cadré les limites de l'architecture actuelle : les deux datasources étant sur des sites distants (Évreux / Dijon), le POC révélera surtout des problèmes de connectivité réseau, pas les performances réelles de Starburst
- Architecture recommandée : déployer Starburst proche de chaque datasource (Stargate / instances distribuées) et fédérer en local, ce qui élimine le goulot bande passante
- Starburst fait de la réduction locale : pour un JOIN entre deux systèmes, il exécute d'abord les JOINs du côté où plusieurs tables sont co-localisées, puis joint le résultat réduit avec l'autre système
- Même des requêtes longues (ex. 2h) restent préférables au nombre de requêtes actuellement nécessaires
- Point de synchro hebdomadaire convenu semaine du 3-7 août (30 min, tous les 2-3 jours) avec Stéphane et Joyce comme principaux interlocuteurs CNAM
- Ravidhu (PS) de retour le 6 août — transfer Pascal → Ravidhu prévu le 7 août
- Un document de suivi partagé (Ravi + Pascal + CNAM) sera créé pour le suivi POC

*(Transcript partiel — nombreuses interventions [Remote] non transcrites, remplacées par "Sous-titrage ST' 501")*

---------

# Cadrage POC — Architecture et Performance

Mardi, 29 Jul 26

## Objectif du POC — Premier palier

L'objectif confirmé du premier palier est de valider la **capacité de Starburst à croiser des données** issues de deux silos distincts, et d'observer les performances (temps de réponse, points de contention, ergonomie). Le résultat fonctionnel de la requête n'a pas d'importance — "on peut croiser des choux et des carottes".

## Architecture et contraintes réseau

Pascal a rappelé un point déjà soulevé lors d'un précédent cadrage : les datasources étant réparties entre **Évreux et Dijon** (sites distants), l'architecture actuelle va **révéler des problèmes de connectivité** et non les performances réelles de Starburst. Stéphane Molibert avait déjà confirmé que la bande passante est insuffisante pour ramener les volumes voulus.

Architecture recommandée : déployer Starburst **en local sur chaque infrastructure** (Stargate / instances distribuées) et fédérer à partir de là — ce qui élimine le transit réseau massif.

Fonctionnement du moteur de fédération : pour un JOIN entre deux systèmes (ex. 3 tables à droite, 2 à gauche), Starburst joint d'abord les tables co-localisées d'un côté, réduit le résultat, puis joint avec l'autre côté. Pas de transfert massif de données brutes.

## Proposition de valeur retenue pour le POC

L'angle retenu : démontrer l'**agilité à construire des Data Products** qui font de la régulation entre deux silos de données — indépendamment des temps de réponse absolus. Pascal : "même si ça prend deux heures, ça sera toujours mieux que le nombre de requêtes fait aujourd'hui."

## Prochaines étapes

- **4 août 15h30** — Premier point de synchro POC (confirmé pendant la réunion) — Stéphane et Joyce seront les principaux interlocuteurs CNAM
- **Semaine du 3-7 août** — Synchros courtes (30 min, tous les 2-3 jours) pour accompagner la mise en place sans bloqueurs
- **7 août** — Transfer Pascal → Ravidhu (PS revient le 6 août) pour assurer la couverture pendant les congés
- **Clément Grisel** envoie le planning POC
- **Laurence Auvray** envoie les 6 scénarios + invites Teams pour les synchros
- Un document de suivi partagé (Ravi / Pascal / CNAM) sera mis en place
