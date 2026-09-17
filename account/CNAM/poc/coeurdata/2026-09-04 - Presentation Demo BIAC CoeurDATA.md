# Démo BIAC — Modèle d'habilitations CoeurDATA
_Restitution — vendredi 5 septembre 2026_

---

## 1. Pourquoi cette démo ?

Le POC CoeurDATA vise à fédérer, sans déplacer les données, les sources SNIIRAM (Évreux) et Erasme (Dijon) au travers de Starburst. Avant de toucher aux vraies données de production, l'atelier du 2 septembre a exprimé un besoin précis : **s'assurer que le futur modèle d'habilitations fonctionne correctement**, avec deux profils d'accès différents sur les mêmes tables.

Cette démo a été construite sur un **cluster interne, avec un jeu de données synthétique** (fictif, reproduisant la structure des vraies tables) — ce n'est pas encore le POC final sur les vraies sources Oracle. L'objectif : lever les risques d'implémentation avant de reproduire le modèle sur le cluster CoeurDATA réel.

## 2. Le besoin fonctionnel

Deux profils doivent pouvoir accéder aux mêmes 7 tables, avec un comportement différent :

| Profil | Ce qu'il voit |
|---|---|
| **Profil libre** | Toutes les données, sans restriction |
| **Profil limité** | Les mêmes tables, mais certaines colonnes sensibles sont masquées, et les lignes visibles sont restreintes à sa/ses caisse(s) |

**L'exigence centrale** de l'atelier : que ce masquage ne casse rien et ne fausse rien. Concrètement — si une requête filtre ou calcule une moyenne sur une colonne masquée, le résultat (nombre de lignes, valeur du calcul) doit rester correct pour l'utilisateur au profil limité. Seule la donnée affichée doit changer, jamais la logique de la requête.

## 3. Ce qui a été testé

La démo reprend les **4 vraies requêtes du POC**, fournies par Emilie Letullier, et le modèle de sensibilité des données transmis par CNAM (fichier `POC_DATA_données sensibles_V0.6.xlsx`, classification par couleur).

**Architecture de la démo :**
- Données synthétiques reproduisant les 7 tables SNIIRAM/Erasme (Évreux + Dijon)
- Des vues appliquant le masquage selon la sensibilité de chaque colonne
- Deux rôles Starburst (BIAC) : `profil_libre` et `profil_limite`, avec un filtrage automatique par caisse pour le profil limité

## 4. Résultats

### Isolation des profils

| | Profil libre | Profil limité |
|---|---|---|
| Lignes visibles (table testée) | Toutes | Uniquement celles de la caisse de l'utilisateur |
| Caisses visibles | Toutes | Une seule |
| Colonnes très sensibles | Visibles | Non accessibles |
| Colonnes sensibles (clés de comptage) | Visibles en clair | Masquées (valeur transformée, mais cohérente d'une ligne à l'autre) |

### Les 4 vraies requêtes du POC — exécutées sous le profil limité

Les 4 requêtes fonctionnent **sans erreur**, filtrées correctement sur la seule caisse de l'utilisateur, avec les colonnes sensibles masquées de façon transparente.

**Conclusion validée** : le masquage n'altère pas la logique des requêtes (jointures, filtres, calculs) — c'était l'exigence centrale demandée le 2 septembre. Les deux profils obtiennent des résultats cohérents entre eux ; seule la donnée affichée diffère.

## 5. Points encore ouverts

Ces points ont été traités de façon pragmatique pour permettre à la démo d'avancer, mais nécessitent une décision côté CNAM avant la mise en œuvre réelle :

- **Classification de sensibilité manquante côté SNIIRAM (Évreux)** — les données restent affichées en clair par défaut en attendant cette classification
- **Quatre colonnes en attente d'arbitrage MOA** (nécessaires au calcul de certaines requêtes) — actuellement affichées en clair par pragmatisme, à trancher avant la mise en œuvre réelle
- **Une colonne sensible utilisée comme filtre de requête** ne peut pas être masquée sans casser la requête — elle reste donc en clair, une exception assumée et documentée

## 6. Prochaines étapes

1. Restitution du modèle à l'atelier de vendredi, y compris le sujet des **rôles unitaires "partageables"** évoqué par Christophe (piste complémentaire, non traitée dans cette démo)
2. Obtenir la classification de sensibilité manquante côté Évreux
3. Faire trancher par la MOA les colonnes en attente d'arbitrage
4. Si le modèle est validé par CNAM, le reproduire à l'identique sur le vrai cluster CoeurDATA, avec les véritables sources Oracle (Évreux + Dijon)

---

*Document de présentation — détails techniques complets disponibles dans `2026-09-04 - Resultats Demo BIAC.md` et `2026-09-03 - Plan Implementation Demo BIAC.md`.*
