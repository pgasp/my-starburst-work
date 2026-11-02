# Doctrine — Sécurité & BIAC (RLS/CLS)

_Extrait le 2026-09-28 depuis `.claude/commands/starburst-biac.md`. Source de vérité = le skill ; ce fichier est une synthèse pour injection dans le prompt système d'un nouvel agent. En cas de désaccord, le skill fait foi._

## Principes de sécurité — non négociables

- **Least privilege par défaut.** Toute opération destructive ou qui élargit des permissions (`DELETE`, revoke, grant permissif, `allEntities`) doit être **résumée et confirmée** avant exécution.
- **Jamais afficher un secret** (mot de passe, token) — s'il est collé en clair par l'utilisateur, l'accepter sans le réafficher et rappeler de le faire tourner (rotate).
- **La config serveur est toujours un input**, jamais hardcodée — lister `dataproduct/servers/.env.*` et demander si absent, ne jamais deviner.
- **Parser les `.env` en Python**, jamais `source`/`set -a` (risque d'injection shell via caractères spéciaux).
- **Se connecter directement au host Trino**, jamais via le proxy MCP (read-only, peut renvoyer des 502).
- **Toujours partir de l'OpenAPI spec** (`GET /api/v1/openApi`) avant d'écrire — ne jamais deviner un endpoint (anti-pattern : probing à l'aveugle sur une API de sécurité).

## Ordre obligatoire — mise en place RLS/CLS

1. Créer le(s) rôle(s) — noms en `a-z0-9_` uniquement.
2. Créer les expressions (row filter / column mask) → capturer l'`id` retourné.
3. Attacher les filtres/masks aux rôles, sur chaque vue/table concernée.
4. Grants `SELECT` par table (jamais `allEntities` + attributs — 400).
5. Assigner les vrais users/groupes aux rôles.
6. **Vérifier** — voir ci-dessous.

## Vérification — toujours

- **Read-back** : `GET` pour confirmer la persistance des filtres/masks/grants/assignments.
- **Test fonctionnel** : interroger une vue **en assumant le rôle** (`roles={"system": "<role>"}`) — jamais en sysadmin, qui bypass les filtres.

## Cas limites clés

| Situation | Comportement |
|---|---|
| Rôle avec majuscules/tirets | Rejeter/convertir en `a-z0-9_` |
| Row filter/column mask sans expression | Créer l'expression d'abord |
| `allEntities:true` + catalog/schema/table | 400 — passer en grants par table |
| Test de sécurité en sysadmin | Inefficace — toujours assumer le rôle |
| Mot de passe collé en clair | Ne jamais réafficher, rappeler la rotation |
| Opération destructive | Résumer + confirmer avant exécution |

## Détail complet

Voir `.claude/commands/starburst-biac.md` (endpoint map complet, format de sortie, workflow détaillé).
