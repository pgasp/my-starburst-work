---
name: Convention — Fiche client <Client>.md
description: À la création ou initialisation d'un dossier account/<Client>/, toujours créer un fichier <Client>.md racine avec SFDC + Drive
type: feedback
originSessionId: b5fed2d1-fdae-4427-a145-aad82384ecca
---
Quand un nouveau dossier client est créé dans `account/`, ou quand Pascal demande d'initialiser un compte, créer systématiquement un fichier `<ClientName>.md` à la racine du dossier.

**Why:** Pascal veut une fiche synthétique par compte accessible directement depuis Obsidian, sans avoir à ouvrir les notes de meeting.

**How to apply:** Aller chercher les données sur Glean (app: salescloud) pour le SFDC, et sur Google Drive pour les decks. Structurer ainsi :

```
# <Client>

## Contrat Starburst
| Statut | Type licence | ARR | TCV | Durée | Début | Fin | SFDC link |

## Documents Google Drive
- [Nom du doc](url)

## Contexte
...

## Contacts clés
| Nom | Rôle |
```

Si pas d'abonnement actif, indiquer le statut pipeline (Open / Lost / POC) et l'opportunité SFDC correspondante.
