# Note technique — Problème de chiffrement obsolète sur la connexion Oracle EDS Dijon

*Préparée pour Kader Kassed — 25/09/2026*

## Résumé en une phrase

Le serveur Oracle EDS de Dijon impose un algorithme de chiffrement réseau obsolète (3DES168), que les versions récentes du driver JDBC Oracle refusent désormais d'utiliser par défaut — c'est ce conflit, pas une erreur de configuration côté Starburst, qui bloquait la connexion.

## 1. Le contexte

Starburst se connecte à l'Oracle EDS de Dijon (Oracle 19c) via JDBC (le protocole standard de connexion Java aux bases Oracle). Ce serveur EDS impose, côté réseau, le chiffrement **3DES168** — un paramètre non négociable, fixé par la configuration du serveur Oracle lui-même, pas par Starburst.

## 2. Pourquoi 3DES168 pose problème aujourd'hui

3DES168 est un algorithme de chiffrement ancien, aujourd'hui considéré obsolète :

- Il a été **retiré des standards recommandés par le NIST** (l'organisme américain de référence en cryptographie) fin 2023.
- Il est vulnérable à une attaque connue nommée **Sweet32**, qui permet de casser le chiffrement dans certaines conditions.
- Sa force effective (~112 bits) est bien inférieure aux standards actuels (AES256).

Conséquence directe : les éditeurs de logiciels, dont Oracle, ont progressivement **désactivé par défaut** le support de cet algorithme dans leurs outils, pour protéger leurs clients contre son usage involontaire. C'est exactement ce qui s'est produit avec le driver JDBC Oracle utilisé par Starburst.

## 3. Ce qui se passait concrètement (symptômes observés)

Deux erreurs distinctes sont apparues au cours du diagnostic, avec deux causes différentes :

| Erreur | Signification | Origine |
|---|---|---|
| `TNS-12650` | Le serveur Oracle refuse la négociation de chiffrement/contrôle d'intégrité proposée | Un paramètre de configuration côté client était mal renseigné (un paramètre de contrôle d'intégrité utilisait par erreur un nom d'algorithme de chiffrement à la place d'un algorithme de hachage — corrigé) |
| `ORA-18903` | Le driver refuse d'utiliser un algorithme de chiffrement qu'il juge trop faible | Depuis la version 23 du driver JDBC Oracle, les algorithmes obsolètes (dont 3DES) sont désactivés par défaut ; il faut explicitement demander au driver de les réautoriser |

Le deuxième point (`ORA-18903`) s'est révélé être le vrai blocage structurel : même une fois le premier point corrigé, le driver JDBC récent embarqué par défaut dans Starburst **a physiquement retiré le code qui sait parler 3DES** — le réautoriser via un paramètre (`allow_weak_crypto=true`) ne suffit pas si le code correspondant n'existe plus dans cette version du driver.

## 4. La complication technique supplémentaire

Une fois cette cause identifiée, la piste naturelle était de revenir à une **version antérieure** du driver JDBC Oracle, qui supporte encore 3DES nativement. Mais le connecteur Oracle natif de Starburst est construit et testé contre la version récente du driver — il attend une classe interne de diagnostic qui n'existe pas dans les anciennes versions, et refuse de démarrer si elle est absente.

Un correctif technique ciblé a donc été nécessaire côté plateforme Starburst pour permettre au connecteur de démarrer avec une version de driver compatible 3DES, sans casser le fonctionnement du connecteur natif. Ce correctif a permis de valider la connexion et de poursuivre les tests du POC — **il reste un contournement temporaire**, pas une solution pérenne (voir section 6).

## 5. Pourquoi ce n'était pas visible plus tôt

Cette combinaison de facteurs (contrainte réseau côté serveur Oracle + suppression progressive du support 3DES côté driver + dépendance interne du connecteur Starburst à une version de driver récente) n'est pas un scénario habituel — la plupart des connexions Oracle actuelles utilisent déjà AES256 côté serveur, ce qui évite ce conflit. C'est spécifiquement la configuration de l'EDS Dijon (3DES168 imposé) qui expose ce problème.

## 6. Recommandation — la vraie solution est côté serveur Oracle

Le contournement actuel permet de continuer le POC, mais **ne doit pas être considéré comme une solution de production**. La résolution durable consiste à faire évoluer la configuration de chiffrement de l'EDS Dijon elle-même, pour accepter **AES256** au lieu de 3DES168 — Oracle documente cette migration dans son patch **MOS 2118136.2**.

Une fois ce patch appliqué côté EDS Dijon, Starburst pourra utiliser un driver JDBC officiel récent, sans aucun contournement, et sans dette technique liée à un algorithme de chiffrement obsolète — ce qui est également préférable dans un contexte de données de santé (HDS/RGPD).

Trois points à valider ensemble avant de poursuivre au-delà du périmètre actuel du POC :

- **Durée du contournement** : ce contournement reste en place uniquement pour la durée du POC actuel. Toute extension d'usage (nouveau périmètre, données additionnelles, prolongation dans le temps) doit faire l'objet d'une validation explicite avec vos équipes sécurité/architecture avant poursuite — ce n'est pas une mise en risque qu'on souhaite laisser reconduire tacitement.
- **Pilotage du correctif Oracle** : qui, côté CNAM, suit l'application du patch MOS 2118136.2 sur l'EDS Dijon, et sur quel horizon ? Sans porteur ni échéance identifiés, cette dette technique risque de rester ouverte sans date de clôture.
- **Périmètre des données testées** : pendant que ce contournement est actif, le trafic du POC négocie un chiffrement 3DES168 (un algorithme cassé, cf. section 2) vers l'EDS Dijon. Merci de confirmer si les données utilisées pour ce POC sont déjà restreintes/anonymisées, ou s'il faut envisager de limiter le périmètre de test tant que le contournement reste en place.

## 7. Pour aller plus loin

Un client de test Java autonome a été développé pour isoler ce diagnostic de la couche Starburst elle-même (utile pour reproduire/valider indépendamment un problème de connexion similaire sur un autre système Oracle). Disponible sur demande si utile à votre équipe.
