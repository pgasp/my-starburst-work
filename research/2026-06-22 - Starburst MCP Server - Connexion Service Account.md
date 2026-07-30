# Starburst MCP Server — Connexion via Service Account (user/password)

*Date : 2026-06-22*

---

## Architecture d'authentification

```
MCP Client (Claude Desktop / LangGraph / agent custom)
        │
        │  HTTP Basic Auth  (Authorization: Basic base64(user:password))
        ▼
Starburst MCP Server endpoint
        │
        │  impersonate → end user (via rôle dédié avec droits d'impersonation)
        ▼
Starburst SEP (RLS / CLS appliqués au contexte de l'user final)
```

Le service account se connecte avec ses propres credentials, puis **impersonne** l'utilisateur final via un rôle dédié — le contrôle d'accès (RLS, CLS, Data Products) s'applique dans le contexte de l'user impersonné.

---

## Configuration selon le client MCP

### Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "starburst": {
      "command": "uvx",
      "args": ["starburst-mcp-server"],
      "env": {
        "STARBURST_HOST": "https://<starburst-host>",
        "STARBURST_USER": "<service-account>",
        "STARBURST_PASSWORD": "<password>",
        "STARBURST_CATALOG": "<default-catalog>"
      }
    }
  }
}
```

### Python / LangGraph

```python
from mcp.client.sse import sse_client
from mcp import ClientSession

# Variables d'environnement : STARBURST_HOST, STARBURST_USER, STARBURST_PASSWORD

async with sse_client("https://<starburst-host>/mcp/sse") as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()
        # Authentifié en tant que service account
        # Starburst impersonne l'user via le rôle d'impersonation
```

### Variables d'environnement (pattern universel)

```bash
STARBURST_HOST=https://<starburst-host>   # sans trailing slash
STARBURST_USER=<service-account>
STARBURST_PASSWORD=<password>             # à injecter via secret K8s ou .env
STARBURST_CATALOG=<default-catalog>       # catalog par défaut pour AIDA
```

---

## Configuration côté Starburst SEP

Activer le MCP Server dans `config.properties` :

```properties
starburst.mcp.enabled=true
starburst.mcp.catalog=<default-catalog>   # optionnel
```

Créer le rôle de service avec droits d'impersonation :

```sql
-- Rôle service account MCP
CREATE ROLE data_product_service;
GRANT IMPERSONATE USER ON USER * TO ROLE data_product_service;

-- Rôle créateur de Data Products
CREATE ROLE data_product_owner;
GRANT ALL PRIVILEGES ON CATALOG data_product TO ROLE data_product_owner;
-- + grants sur les autres catalogs selon le périmètre souhaité
```

Activer la sécurité système sur les catalogs Iceberg :

```properties
# Dans catalog-values.yaml ou catalog properties
iceberg.security=system
starburst.access-control.ownership-catalogs=data_product
```

---

## Points de vigilance

| Sujet | Attention |
|---|---|
| **HTTPS obligatoire** | Le password transite en clair en HTTP — TLS requis en production |
| **Guardrails LLM** | Certains LLMs en entreprise bloquent les prompts de type "developer persona" — tester dès la configuration |
| **Réseau** | L'endpoint MCP (`/mcp/sse`) doit être ouvert dans la politique réseau (firewall, micro-segmentation) |
| **Secret management** | Ne pas hardcoder le password — injecter via secret K8s, env variable, ou vault |
| **Scope AIDA** | Restreindre le catalog par défaut au catalog Data Products pour limiter la surface exposée aux agents |

---

## Références

- Starburst docs : `docs.starburst.io/latest/ai/mcp-server.html`
- MCP Protocol : `modelcontextprotocol.io`
- LangGraph MCP adapters : `github.com/langchain-ai/langchain-mcp-adapters`
