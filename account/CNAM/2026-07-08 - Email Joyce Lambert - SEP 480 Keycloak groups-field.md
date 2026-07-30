# CNAM — Email Joyce Lambert — SEP 480 Keycloak `groups-field`
_2026-07-08_

## Contexte

**De :** Joyce Lambert (JOYCE.LAMBERT@assurance-maladie.fr)
**Date :** 2026-07-08 14:12
**Sujet :** Mise à jour SEP 477 → 480 — rupture authentification OIDC Keycloak

Lors de l'upgrade SEP 477 → 480, la propriété `http-server.authentication.oauth2.groups-field=roles` a cessé de fonctionner, cassant l'authentification OIDC Keycloak basée sur les groupes. Joyce a trouvé un contournement via le Keycloak Group Provider avec un client Keycloak dédié.

## Ce qui a été confirmé (via Glean / sources internes)

- `groups-field` est une **suppression définitive dans SEP 480** (breaking change non documenté dans les release notes SEP 480-e — confirmé par Xu Dong, 2026-05-29)
- **Raison fondamentale** : la propriété ne peut fournir les groupes qu'à l'authentification initiale — incapable de les résoudre pour les utilisateurs impersonnifiés (DEFINER views, column masking, row filtering)
- La propriété était marquée `deprecated.` depuis SEP 413-e
- **SCIM** est la recommandation long terme officielle Starburst (Lukasz Walkiewicz)

## Options de remplacement identifiées

| Option | Prérequis | Complexité |
|---|---|---|
| **Keycloak Group Provider** | API admin Keycloak accessible depuis SEP | Faible |
| **LDAP Group Provider** | Keycloak fédéré LDAP + accès LDAP depuis SEP | Moyenne |
| **SCIM** | IdP compatible RFC 7644 | Élevée (long terme) |

## Réponse envoyée (2026-07-09) ✅

- Confirmé : breaking change, non documenté dans 480-e release notes
- Validé leur workaround Keycloak Group Provider + client dédié
- Proposé les 3 options (Keycloak Group Provider / LDAP Group Provider / SCIM) avec critères de choix
- **Question posée à Joyce** : Keycloak est-il fédéré sur un LDAP/AD ? L'API admin Keycloak est-elle accessible depuis le réseau SEP ?
- CC : Clément Grisel, Clément Boulay (Sopra Steria), Benoît Cochet, Levine Decure

## Open Action Items

- [ ] **Joyce** — Répondre sur l'infra Keycloak (fédéré LDAP ? accès API admin depuis SEP ?)
- [ ] **Pascal** — Selon réponse : guider sur config Keycloak Group Provider ou LDAP Group Provider
- [ ] **Pascal** — Remonter l'absence de documentation à l'équipe PM/Docs Starburst (via Xu Dong thread)
