---
name: new-account
description: >
  Create a new account folder with its client fiche. Triggers on: "new account",
  "create a folder for", "add the account", "onboard a new account",
  "new customer", any request to set up a folder for a company not yet in account/.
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

## SFDC Status

| Field | Value |
|---|---|
| **Status** | <pipeline stage, e.g. "🟡 Open Pipeline — S1 Discovery" or "✅ Active subscription"> |
| **Opportunity** | <opportunity name> |
| **ARR** | ~$X |
| **Active subscription** | Yes / No |
| **Product evaluated** | <SEP / Galaxy / ...> |
| **Renewal** | <date or —> |
| **AE** | <First Last> |
| **SFDC** | [<Opportunity Name>](<sfdc url>) |

## Context

- <Company profile — sector, size, architecture>
- <Main use case / project>
- <Key technical context or blockers>
- <Competition if known>

## Key Contacts

| Name | Role | Notes |
|---|---|---|
| <Name> | <Title / Company> | <email or context> |
| <AE Name> | AE Starburst | <email> |
| Pascal Gasp | SA Starburst | — |
```

## Edge Cases

| Situation | Behavior |
|---|---|
| Folder already exists | Do not overwrite — open the existing fiche and offer an update |
| No SFDC info available | Create the fiche with the known fields, leave the others as `<to be completed>` |
| Account with multiple entities (e.g. BNPP/BCEF) | Create a parent folder + subfolders for the entities |
| Ambiguous account name | Ask for confirmation before creating |
