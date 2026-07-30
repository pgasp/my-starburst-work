---
name: feedback-data-product-yaml
description: "Règles de génération des Data Product YAML Starburst — champs critiques qui causent des erreurs 404 à l'import"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: cbcf4ea3-85d2-49a5-92ac-31b42b9c3771
---

Ne jamais inventer les valeurs de `catalogName` et `dataDomainName` dans les YAML Data Product Starburst.

**Why:** Ces deux champs doivent correspondre à des ressources existantes sur le cluster cible. Un `dataDomainName` inexistant provoque une erreur 404 à l'import — c'est la cause confirmée sur le cluster CA CAGIP (mai 2026). Idem pour `catalogName` : le catalog `data_product` (singulier) existe, pas `data_products` (pluriel).

**How to apply:**
- `catalogName` : utiliser `data_product` (singulier) sauf indication contraire — ne pas pluraliser
- `dataDomainName` : toujours demander à l'utilisateur le nom exact du domaine existant sur son cluster, ou lui indiquer de le créer avant l'import si besoin. Ne pas inventer un nom descriptif.
- `schemaName` : utiliser lowercase avec underscores, cohérent avec la convention Starburst
- Référence fichier fonctionnel : `account/Credit Agricole/Downloads/B4 DEMO.yaml` — s'en servir comme exemple de structure valide
