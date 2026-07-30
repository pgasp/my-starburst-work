---
name: new-account
description: >
  Create a new account folder with its client fiche. Triggers on: "new account",
  "nouveau compte", "crée un dossier pour", "ajoute le compte", "onboard a new account",
  "nouveau client", any request to set up a folder for a company not yet in account/.
---

# New Account

Create the account folder and its `<Client>.md` fiche.

## Steps

1. **Confirm the account name** — use the exact legal/commercial name as it appears in Salesforce (e.g. "BNP Paribas", "Crédit Agricole", "France Travail").
2. **Check for duplicates** — run `ls account/` to verify the folder doesn't already exist. If it does, open the existing fiche instead.
3. **Create the folder** — `account/<Account Name>/`.
4. **Create `account/<Account Name>/<Account Name>.md`** using the template below.
5. Confirm the file path to the user.
6. Suggest running `/account-research` to enrich the fiche with Glean and Chorus data.

## Output Template

```markdown
# <Account Name>

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Statut** | <pipeline stage, e.g. "🟡 Open Pipeline — S1 Discovery" ou "✅ Abonnement actif"> |
| **Opportunité** | <opportunity name> |
| **ARR** | ~$X |
| **Abonnement actif** | Oui / Non |
| **Produit évalué** | <SEP / Galaxy / ...> |
| **Renouvellement** | <date ou —> |
| **AE** | <Prénom Nom> |
| **SFDC** | [<Opportunity Name>](<sfdc url>) |

## Contexte

- <Company profile — sector, size, architecture>
- <Main use case / project>
- <Key technical context or blockers>
- <Competition if known>

## Contacts clés

| Nom | Rôle | Notes |
|---|---|---|
| <Name> | <Title / Company> | <email ou context> |
| <AE Name> | AE Starburst | <email> |
| Pascal Gasp | SA Starburst | — |
```

## Edge Cases

| Situation | Comportement |
|---|---|
| Dossier déjà existant | Ne pas écraser — ouvrir la fiche existante et proposer une mise à jour |
| Pas d'info SFDC disponible | Créer la fiche avec les champs connus, laisser les autres en `<à compléter>` |
| Compte avec entités multiples (ex. BNPP/BCEF) | Créer un dossier parent + sous-dossiers pour les entités |
| Nom du compte ambigu | Demander confirmation avant de créer |
