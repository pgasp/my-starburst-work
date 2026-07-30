**Attendees:**
- Camille Salia — MyMoneyBank, Consultant
- Pascal Gasp — Starburst, SA

**Action Items:**
- *(aucun — problème résolu en séance)*

**Meeting Summary:**
- Configuration OAuth 2.0 pour Power BI Desktop sur le cluster SIT (starburst.app.sit.dp.staging.cloud.mymoneybank.fr)
- Azure AD (Entra ID) déjà configuré côté SEP — `offline_access`, `user_impersonation`, redirect URI PBI et public client flows tous en place
- Erreur bloquante AADSTS650057 résolue en ajoutant Power Query for Excel comme client autorisé dans Expose an API
- Connexion PBI Desktop fonctionnelle en fin de session

*(Pas d'enregistrement Chorus)*

---

# Configuration OAuth Power BI Desktop — SIT

Lundi 07 juillet 2026

## Contexte

Configuration de l'authentification OAuth 2.0 entre Power BI Desktop et le cluster Starburst SIT de MyMoneyBank/CCF.

## Config SEP (`config.properties`)

```properties
http-server.authentication.type=oauth2,password
http-server.authentication.oauth2.issuer=https://login.microsoftonline.com/d8f7d00a-4328-4634-9de1-065d89561de6/v2.0
http-server.authentication.oauth2.public-client-id=${starburst_sso.client_id}
http-server.authentication.oauth2.scopes=https://${app_url}/user_impersonation,openid,offline_access
http-server.authentication.oauth2.principal-field=upn
```

## Azure AD — état à l'entrée du call

| Élément | Statut |
|---|---|
| Redirect URI `https://oauth.powerbi.com/views/oauthredirect.html` | ✅ déjà présent |
| `offline_access` dans les scopes | ✅ |
| `user_impersonation` exposé | ✅ |
| Allow public client flows | ✅ Enabled |
| Power Query for Excel pré-autorisé | ❌ **manquant** |

## Erreur rencontrée

```
AADSTS650057: Invalid resource. The client has requested access to a resource 
which is not listed in the requested permissions in the client's application registration.
Client app ID: a672d62c-fc7b-4e81-a576-e60dc46e951d (Microsoft Power Query for Excel)
Resource: https://starburst.app.sit.dp.staging.cloud.mymoneybank.fr
```

## Fix appliqué

Dans l'app registration **Starburst_SIT** → **Expose an API** → **Authorized client applications** :

- Client ID ajouté : `a672d62c-fc7b-4e81-a576-e60dc46e951d` *(Microsoft Power Query for Excel)*
- Scope autorisé : `user_impersonation`

## Résultat

Connexion PBI Desktop fonctionnelle via connector **"Starburst secured by Entra ID"**, authentification OAuth → Entra ID, cluster SIT.
