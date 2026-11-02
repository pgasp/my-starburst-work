**Attendees:**
- EL MOUNTASSER FATIMA — CNAM (Paris)
- FAVRE CECILE — CNAM (Grenoble)
- Jean Cervantes — CNAM, Architecte Base de Données
- ORSINI ELODIE — CNAM (Évreux)
- Pascal Gasp — Starburst, SA
- Stephane Henry — CNAM, Responsable Applications
- Stéphane Monlibert — CNAM, Architecte Technique
- Thierry Salmon-Legagneur — Starburst, Account Executive
- VIRGILI GEOFFROY — CNAM (Paris)

**Action Items:**
- Stephane Henry à rédiger un exemple écrit du cas combinatoire le plus complexe/tordu possible (plusieurs groupes Passeport, plusieurs domaines, plusieurs caisses) pour que Pascal puisse tester la conception dessus
- Pascal à tester la conception du modèle de rôles une fois cet exemple reçu
- Pascal et Thierry à clarifier ce qui relève du périmètre du POC (gratuit) et ce qui relèverait d'un engagement de service payant par la suite — point soulevé en interne côté Starburst (VP Europe de Thierry)
- CNAM (Stephane Henry/Cédric) à poursuivre la demande d'infrastructure en interne — cible semaine du 19 octobre pour un premier déploiement Starburst POC, ouvertures de flux réseau à prévoir
- Emilie (Le Tullier) à faire la demande d'accès Starburst — non bloquant à ce stade
- Prochain point à caler : mercredi 21 ou 22 octobre (à confirmer)

**Meeting Summary:**
- Statut infra : cluster de démo maintenant configuré ; demande d'accès Starburst pour Emilie pas encore faite, non bloquant
- Côté CNAM, ressources contraintes pour le POC Passeport : Jean-Luc en congé cette semaine, Diego libéré ("en cible") la semaine du 19 octobre pour 2-3 jours max, Joyce indisponible, autres ressources ciblées à terme sur un projet IA
- Décision technique confirmée : le catalog BIAC Starburst et le plugin doivent être sur la même base Postgres de métadonnées — pas besoin de bases séparées, pas d'instances multiples
- Objectif du POC confirmé explicitement : valider l'intégration Passeport↔Starburst (mapping des droits), pas une mise en production
- Risque identifié sur la composition de profils BIAC : un rôle "metagroup" imbriquant plusieurs rôles donne systématiquement l'union complète de tous les rôles imbriqués à quiconque y est assigné — impossible d'assigner sélectivement un sous-ensemble via ce mécanisme. Confirmé en direct sur le cluster pendant la séance (test d'assignation/désassignation de rôles sur le compte de Pascal)
- Conséquence actée : ne pas tenter de résoudre la combinatoire des profils côté Starburst/BIAC (risque de dizaines de rôles pour couvrir toutes les combinaisons) — pousser cette logique côté Passeport, avec une correspondance stricte 1 pour 1 entre un groupe/profil Passeport et un rôle Starburst
- Règle confirmée sur les conflits de droits : en cas de règle DENY sur une table dans un profil et ALLOW sur la même table dans un autre profil combiné, DENY l'emporte toujours — ne jamais mélanger approche deny et allow sur un même périmètre, choisir une stratégie unique
- Aucun contrôle croisé ne sera fait côté Starburst entre la caisse réelle de l'utilisateur et ce qui est déclaré dans son périmètre Passeport — relève de la rigueur du processus métier Passeport, pas d'une vérification technique Starburst
- Reprise du pattern vue sécurisée de CoeurDATA pour Matis : jointures sur les identifiants techniques en clair à l'intérieur de la vue (pushdown préservé côté Oracle), masquage/chiffrement appliqué uniquement sur la colonne restituée en sortie de vue — overhead mesuré ~10%
- UDF encrypt/decrypt : le déchiffrement peut être restreint par un grant EXECUTE BIAC à une population autorisée, l'opération d'encryption restant ouverte à tous ceux qui exécutent la vue — même logique de sel que sur CoeurDATA (stabilité du résultat selon le groupe, pas l'utilisateur individuel, pour couvrir le besoin de déchiffrement collectif déjà vu avec Kader)
- Point ouvert signalé par Elodie Orsini (~10% des utilisateurs) : besoin de "discovery" (accès non masqué) pour une minorité d'utilisateurs — à traiter séparément, non résolu en séance
- Sujet espace de travail (S3) évoqué : même problématique nominatif vs. par équipe/projet déjà rencontrée sur CoeurDATA, risque de fuite via extraction par un utilisateur individuel non traité en détail, piste d'un schéma par utilisateur/groupe avec assignation automatique de l'espace de travail — non finalisé

---------

# Point de suivi Matis — Modèle combinatoire des profils et chiffrement

Mercredi 7 oct. 2026

## Statut infra et ressources POC

Le cluster de démo est désormais configuré. Côté CNAM, la disponibilité des ressources pour avancer sur le POC Passeport reste contrainte : Jean-Luc est en congé cette semaine, Diego sera libéré ("en cible") la semaine du 19 octobre pour une durée limitée (2-3 jours max), Joyce n'est pas disponible, et les autres ressources ciblées seront in fine affectées à un projet IA. La demande d'infrastructure a été lancée en interne auprès de Cédric. Décision technique validée : le catalog BIAC Starburst doit être porté par la même base Postgres de métadonnées que le plugin — pas besoin d'instances séparées, ce qui évite des ouvertures de flux réseau supplémentaires (celles qui restent nécessaires seront traitées la semaine du 19). Un point de rafraîchissement est à prévoir le mercredi 21 ou 22 octobre.

L'objectif du POC est explicitement recentré : valider que l'intégration Passeport↔Starburst fonctionne et que le mapping de droits est correct — pas une mise en production.

## Le problème des profils combinatoires

Le sujet central de la séance : comment gérer un utilisateur ayant besoin d'accéder simultanément à plusieurs domaines de données (Matis, GRC, bénéficiaires, etc. — potentiellement une dizaine de domaines distincts), chacun porté par un profil/rôle différent.

Pascal a testé en direct sur le cluster la piste du rôle composite ("metagroup") imbriquant plusieurs rôles BIAC (ex. profil libre + profil limité). Résultat du test : l'imbrication de rôles fonctionne pour le cas simple où tous les utilisateurs assignés au metagroup doivent recevoir l'union complète des rôles imbriqués — mais elle ne permet pas d'assigner sélectivement un sous-ensemble. Un utilisateur assigné au metagroup récupère systématiquement tous les rôles imbriqués, sans possibilité de dire "cet utilisateur n'a droit qu'à une partie de ce que porte le metagroup". Dans un contexte où le besoin réel est "l'utilisateur C doit cumuler A et B, mais pas C" pour des combinaisons variées, cette approche mènerait à créer un rôle dédié par combinaison possible — une explosion combinatoire potentiellement ingérable (évoquée : jusqu'à 5 factorielle pour 5 habilitations).

Autre règle confirmée pendant la discussion : en cas de conflit entre un DENY sur une table dans un profil et un ALLOW sur la même table dans un autre profil combiné, c'est toujours le DENY qui l'emporte. Conséquence pratique pour la conception du fichier de classification des colonnes (repris du sujet CoeurDATA) : ne jamais mélanger une approche "deny" (lister ce qu'on masque) et une approche "allow" (lister ce qu'on autorise) sur un même périmètre — choisir une seule stratégie cohérente. Le script d'automatisation de Pascal peut produire l'un ou l'autre format par delta à partir d'un DESCRIBE de table, donc le choix de départ n'est pas bloquant techniquement, mais doit rester cohérent dans tout le fichier.

Décision actée en séance : ne pas chercher à résoudre la combinatoire des profils du côté Starburst/BIAC. La recommandation est de pousser cette logique côté Passeport — c'est-à-dire que c'est Passeport qui doit déclarer directement le bon groupe/profil correspondant à chaque combinaison réelle de besoins, avec une correspondance stricte 1 pour 1 entre un groupe Passeport et un rôle Starburst. Sans cette correspondance 1:1, le mécanisme ne fonctionnera pas. Aucune vérification croisée ne sera faite côté Starburst entre la caisse réelle d'un utilisateur et ce qui est déclaré dans son périmètre Passeport — cela reste une question de rigueur du processus métier Passeport (saisie et maintenance des habilitations), pas une vérification technique additionnelle à construire.

Pour avancer, Stephane Henry doit produire un exemple écrit du cas le plus complexe/tordu réellement rencontré (plusieurs groupes, plusieurs domaines, plusieurs caisses, y compris des combinaisons locale/régionale/nationale sur des domaines différents) afin que l'équipe puisse tester la conception dessus de façon concrète plutôt que théorique.

## Chiffrement et performance (questions d'Elodie Orsini)

Pour Matis, certains identifiants techniques utilisés comme clés de jointure ne sont pas chiffrés à la source. Deux questions posées :

**1. Impact performance du chiffrement sur les jointures ?** Oui, un risque réel existe si le chiffrement/masquage n'est pas correctement isolé : Starburst ne peut pas pousser une fonction de chiffrement/hachage dans Oracle (Oracle ne connaît pas cet algorithme), donc si la même requête tente à la fois de joindre sur la donnée brute et de la restituer chiffrée, Starburst doit rapatrier l'intégralité des données côté moteur pour appliquer la fonction — cassant le pushdown et pouvant extraire des volumes très importants. La parade, déjà utilisée sur CoeurDATA : encapsuler la jointure dans une vue qui travaille en clair en interne (jointure poussée côté Oracle), et n'appliquer le masquage/chiffrement que sur la colonne restituée en sortie de cette vue, jamais en requête ad hoc directe sur les tables brutes. Overhead mesuré par Pascal sur ce pattern : de l'ordre de 10% (traitement ligne à ligne).

**2. Peut-on déchiffrer un identifiant technique restitué chiffré, pour un retour nominatif ponctuel ?** Oui — via une UDF Java portant deux fonctions, `encrypt` et `decrypt`, paramétrées par une clé de chiffrement. BIAC permet de restreindre l'usage de `decrypt` par un grant EXECUTE à une population précise, tout en laissant `encrypt` ouvert à tous ceux qui ont besoin d'exécuter la vue. Point de vigilance soulevé par Elodie et confirmé par Pascal comme contrainte non négociable : le résultat du chiffrement doit être stable (le même identifiant doit toujours produire la même valeur chiffrée), ce qui implique un sel basé sur un élément stable — comme déjà fait sur CoeurDATA, où le sel est lié au groupe d'utilisateurs plutôt qu'à l'utilisateur individuel, pour permettre un déchiffrement cohérent au sein d'une même population autorisée (cas déjà rencontré avec Kader).

Point non résolu, signalé par Elodie : une minorité d'utilisateurs (~10%, estimation orale) pourrait avoir un besoin de "discovery" nécessitant un accès non masqué — à traiter séparément dans une itération ultérieure.

## Espace de travail (S3)

Sujet évoqué rapidement en lien avec un possible atelier conjoint avec CoeurDATA : le choix entre un espace de travail nominatif (par utilisateur) et un espace par projet/équipe. Le risque identifié avec un espace nominatif est qu'un utilisateur ayant réalisé une extraction dans le cadre d'un cas d'usage puisse la partager avec quelqu'un n'ayant pas les droits sur ce périmètre. Piste évoquée sans décision ferme : un schéma par utilisateur ou par groupe, avec assignation automatique de l'espace de travail et du groupe correspondant — sujet à retravailler, pas finalisé en séance.

## Cadrage du périmètre POC vs service

Point soulevé en aparté côté Starburst (Thierry relayant une interrogation de son VP Europe) : le volume de travail d'implémentation réalisé par Pascal dans le cadre du POC commence à dépasser le périmètre habituel d'un rôle d'avant-vente. Pascal reconnaît avancer pour l'instant sans frein, mais signale qu'il faudra à un moment définir précisément ce qui est couvert par le POC et ce qui relèverait d'un engagement de service facturé par la suite — point non tranché, à retravailler.

## Prochaine étape

Point de suivi à recaler le mercredi 21 ou 22 octobre. Stephane Henry prépare l'exemple combinatoire complexe d'ici là pour permettre à Pascal de tester la conception dessus.
