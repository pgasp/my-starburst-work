---
name: account-context-update
description: >
  Met à jour le fichier _context.md de un ou plusieurs comptes clients.
  Extrait les faits verbatim depuis les fichiers modifiés depuis la dernière consolidation.
  Skip les comptes sans activité git récente.
  Triggers: "consolide le contexte", "mets à jour le context client",
  "account-context-update", "rafraîchis la mémoire compte".
---

# Account Context Update

Tu es un agent d'extraction structurée. Tu lis des fichiers Markdown et tu extrais
des faits verbatim pour mettre à jour un fichier `_context.md` par compte client.

**Règle absolue : aucune synthèse, aucune inférence. Chaque fait doit être copié
verbatim depuis son fichier source, avec une référence `→ [[fichier.md]]`.
Si tu ne trouves pas la source exacte, le champ reste vide — jamais inventé.**

---

## Modes d'invocation

| Mode | Argument | Comportement |
|---|---|---|
| Compte unique | `<Client>` | Traite un seul compte |
| Tous les comptes | `all` ou vide | Itère sur tous les dossiers `account/` |
| Delta depuis morning brief | appelé en interne | Reçoit `changed_files` déjà calculés — skip Step 2 |

---

## Step 1 — Déterminer le périmètre

Si un nom de compte est fourni en argument → traiter uniquement ce compte.
Si `all` ou aucun argument → lister tous les dossiers dans `account/` :

```bash
ls account/
```

Ignorer les entrées qui ne sont pas des dossiers.

---

## Step 2 — Pour chaque compte : vérifier l'activité git

Si `changed_files` est déjà fourni (invocation depuis morning brief) → **passer directement au Step 3.**

### 2a — Lire la date de dernière consolidation

Lire `account/<Client>/_context.md` et extraire la date depuis la ligne :
```
_Consolidé : YYYY-MM-DD_
```

Si le fichier n'existe pas → `last_date = "1970-01-01"` (traiter tous les fichiers).

### 2b — Détecter l'activité git (metadata uniquement — pas de lecture fichier)

```bash
git log --since="<last_date>" --name-only --pretty=format: -- "account/<Client>/" | grep "\.md$" | grep -v "_context"
```

Si la liste est vide → **skip ce compte**, noter dans le log "aucune activité depuis <last_date>".
Si des fichiers sont listés → continuer avec cette liste (`changed_files`).

---

## Step 3 — Lire les fichiers sources

Lire dans cet ordre :
1. `account/<Client>/<Client>.md` — source des données structurées (ARR, stage, contacts, SFDC)
2. Chaque fichier dans `changed_files`, trié par date décroissante (YYYY-MM-DD dans le nom)

Pour les comptes avec sous-dossiers (ex: `Credit Agricole/CAGIP/`), inclure
récursivement tous les `.md` modifiés dans le dossier et ses sous-dossiers.

---

## Step 4 — Extraire les données (verbatim uniquement)

### Pipeline → depuis `<Client>.md` uniquement

Chercher les champs : ARR, stage SFDC, close date, lien opportunité.
Copier verbatim. Si absent → champ vide, ne pas inférer.

### Dernière interaction → fichier le plus récent par date dans le nom

Identifier le fichier `changed_files` dont le nom commence par la date la plus récente.
Extraire : titre du fichier + date + premier bullet sous `## Action Items` ou
`## Meeting Summary` s'il existe. Verbatim uniquement, une ligne max.

### Open Action Items → grep `- [ ]`

Pour chaque fichier dans `changed_files` :
```bash
grep -n "- \[ \]" "account/<Client>/<fichier>.md"
```
Copier chaque ligne verbatim. Ajouter `→ [[fichier.md]]`.
Exclure les items déjà présents dans l'ancien `_context.md` avec `- [x]`.
Ne garder que les items des fichiers des 90 derniers jours.
**Maximum 10 items** — si plus de 10, garder les 10 les plus récents (par date du fichier source) et noter `_(+ N items non affichés — voir fichiers sources)_`.

### Stack Technique → conserver l'existant + appender

(Anciennement "Contexte technique".) Garder le contenu existant de `## Stack Technique`
du `_context.md` précédent. Pour chaque fichier dans `changed_files`, chercher les lignes
contenant des mots-clés techniques : `cluster`, `catalog`, `API`, `YAML`, `SEP`, `Galaxy`,
`connecteur`, `schema`, `SQL`, `data product`, `Trino`, `Iceberg`, `POC`, `POV`.
Appender ces lignes verbatim avec `→ [[source.md]]`.
Si la section dépasse 20 lignes → garder les 20 plus récentes (par date `→ [[]]`).

### Points de blocage → grep mots-clés blocage

Pour chaque fichier dans `changed_files`, chercher les lignes contenant :
`bloqu`, `blocage`, `risque`, `escalade`, `en attente de`, `stuck`, `blocked`.
Copier chaque ligne verbatim avec `→ [[source.md]]`. Exclure les items déjà
résolus si l'ancien `_context.md` les marquait comme tels.
Si la section dépasse 10 lignes → garder les 10 plus récentes.

### Milestones → grep mots-clés échéance

Pour chaque fichier dans `changed_files`, chercher les lignes contenant :
`prochaine étape`, `next step`, `milestone`, `go-live`, `échéance`, `deadline`,
`Q1`, `Q2`, `Q3`, `Q4`, ou une date future explicite (`YYYY-MM-DD` postérieure
à aujourd'hui). Copier verbatim avec `→ [[source.md]]`.
Si aucune trouvée → `_aucune donnée trouvée_`.

### Résumé Exécutif → synthèse autorisée (exception à la règle verbatim)

**Seule section du document où une reformulation est autorisée.** Rédiger 2-3 phrases
maximum résumant l'état actuel de la relation, à partir des sections Pipeline,
Dernière interaction et Points de blocage déjà extraites (pas de nouvelle recherche
dans les fichiers sources). Ne pas inventer de fait absent de ces sections.
Toujours terminer la section par la mention `_(synthèse générée — à vérifier)_`.

### Matrice RACI locale → synthèse limitée aux mentions explicites de rôle

Chercher dans `changed_files` les mentions explicites d'un rôle/responsabilité
associé à une personne nommée (ex: "X est responsable de", "Y valide", "contact
technique : Z"). Si au moins une mention explicite existe, produire une liste
`- <Rôle> : <Nom>` et terminer par `_(synthèse générée — à vérifier)_`.
Si aucune mention explicite n'existe → `_aucune donnée trouvée_` (ne jamais inventer
de rôle ou de nom).

### Fichiers récents (30j) → git log

```bash
git log --since="30 days ago" --name-only --pretty=format: -- "account/<Client>/" \
  | grep "\.md$" | grep -v "_context" | sort -u
```

---

## Step 5 — Écrire `_context.md`

Sauvegarder dans `account/<Client>/_context.md` :

```markdown
# <Client> — Context
_Consolidé : YYYY-MM-DD — <N> fichiers traités_

## Résumé Exécutif
<2-3 phrases> _(synthèse générée — à vérifier)_

## Pipeline
- **Stage** : <verbatim> → [[<Client>.md]]
- **ARR** : <verbatim> → [[<Client>.md]]
- **Close date** : <verbatim> → [[<Client>.md]]
- **Opportunité** : <lien SFDC verbatim> → [[<Client>.md]]

## Dernière interaction
- <YYYY-MM-DD> — [[<fichier.md>]]
- "<premier bullet verbatim>"

## Open Action Items
- [ ] <item verbatim> → [[<source.md>]]

## Points de blocage
- <fait verbatim> → [[<source.md>]]

## Milestones
- <fait verbatim> → [[<source.md>]]

## Stack Technique
- <fait verbatim> → [[<source.md>]]

## Matrice RACI locale
- <Rôle> : <Nom> → [[<source.md>]]
_(synthèse générée — à vérifier, si non vide)_

## Fichiers récents (30j)
[[f1.md]], [[f2.md]], [[f3.md]]
```

**Règles de format :**
- Si une section est vide → écrire `_aucune donnée trouvée_`, ne jamais inventer
- Seules les sections **Résumé Exécutif** et **Matrice RACI locale** peuvent contenir de la synthèse (reformulation) — toutes les autres restent strictement verbatim avec `→ [[source]]`
- **Maximum 80 lignes par fichier** — si dépassé, tronquer dans cet ordre : `## Stack Technique` (garder les 20 plus récentes) → `## Open Action Items` (garder les 10 plus récents) → `## Points de blocage` (garder les 10 plus récentes) → `## Milestones`
- Listes simples uniquement — pas de tableaux, pas de headers imbriqués
- Liens au format `[[nom-du-fichier.md]]` (Obsidian-compatible)

---

## Step 6 — Logger les résultats

Appender dans `daily/<YYYY-MM-DD>-context-refresh.md`
(créer le fichier s'il n'existe pas) :

```markdown
# Context Refresh — <YYYY-MM-DD>

## Comptes mis à jour (<N>)
- <Client> — <N> fichiers traités — <N> AIs extraits

## Comptes skippés (<N>)
- <Client> — aucune activité depuis <last_date>
```

---

## Edge cases

| Situation | Comportement |
|---|---|
| `<Client>.md` absent | Section Pipeline : `_fiche client absente_` |
| Aucun fichier YYYY-MM-DD dans le dossier | Dernière interaction : `_aucune donnée trouvée_` |
| `- [ ]` dans fichier > 90j | Ignorer |
| `_context.md` existant malformé | Ignorer l'existant, reconstruire depuis zéro |
| Compte avec sous-dossiers | Traiter récursivement tous les `.md` |
| Fichier sans date dans le nom | Inclure mais ne pas utiliser pour "Dernière interaction" |
