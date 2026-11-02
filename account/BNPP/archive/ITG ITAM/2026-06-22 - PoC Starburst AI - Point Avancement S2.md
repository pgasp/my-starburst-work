# PoC Starburst AI — Point d'avancement S2
**Date :** 2026-06-22 · **Semaine :** 2/5 · **Statut :** 🟢 En cours

---

## Réalisé à ce jour

### Infrastructure & Configuration

| Composant | Statut | Notes |
|---|---|---|
| Cluster Starburst | ✅ Installé | Environnement Dev opérationnel |
| LLMs | ✅ Configurés | Plusieurs modèles disponibles (dont Mistral) |
| Audit log | ✅ Activé | Suivi des query execution failures activé |

### Contrôle d'accès & Rôles

| Rôle | Droits | Statut |
|---|---|---|
| `data_product_service` | Impersonation sur les users | ✅ Créé |
| `data_product_owner` | Créateur de Data Products — droits sur catalog `data_product` + GRANT broad sur les autres catalogs | ✅ Créé |

### Configuration catalogs Iceberg

| Paramètre | Valeur | Portée |
|---|---|---|
| `iceberg.security` | `system` | Tous les catalogs Iceberg |
| `starburst.access-control.ownership-catalogs` | activé | Catalog `data_product` |

### Data Product & AIDA

- ✅ Data Product créé sur TPC-DS
- ✅ Première session AIDA avec LLM Mistral sur le Data Product — NLQ opérationnel

### MCP Server (2026-06-23)

| Composant | Statut | Notes |
|---|---|---|
| MCP Server SEP | ✅ Activé | `starburst.mcp.enabled=true` + `starburst.mcp.catalog=data_product` |
| Authentification | ✅ Validée | HTTP Basic Auth (user/password) via service account |
| Client MCP | ✅ Intégré | OpenCode — connexion SSE directe sur `/mcp/sse` |

---

## Demain (2026-06-23)

- [x] **Configuration MCP Server Starburst** — ✅ validé avec OpenCode (SSE + Basic Auth)

## Points ouverts / Prochaines étapes

- [ ] Finalisation du scope POC — réunion restreinte fin de semaine (pilotes PR3004 + STA)
- [ ] Démo MCP Server avec contexte métier ITAM (30 min, à planifier avec Twin)
- [ ] Coordination LLM Service BNP — Twin → PR3004 pour accès modèles internes
- [ ] Définition des critères de succès formalisés
- [ ] Données réelles ITAM / référentiels Open Data à connecter

---

## Rappel calendrier

| Semaine | Dates | Objectif |
|---|---|---|
| S1 | 10 juin | Kick-off, découverte |
| **S2** | **16–22 juin** | **Finalisation scope — en cours** |
| S3–S5 | 23 juin – 4 juil. | Réalisation |
| Clôture | ~10 juil. | Documentation, POC to Reality |
