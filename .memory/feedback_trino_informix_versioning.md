---
name: feedback-trino-informix-versioning
description: "Règle de versioning trino-informix : chaque livraison = bump pom.xml avant le build"
metadata:
  type: feedback
---

Toujours incrémenter la version dans `pom.xml` avant chaque build + release sur `pgasp/trino-informix`.

**Why:** Plusieurs releases v0.1.8 et v0.1.9 ont été clobberées avec des binaires différents — Pascal ne peut pas distinguer ce qui est déployé sur SEP IMSA. Correction explicite demandée 2026-07-28.

**How to apply:** Ordre obligatoire à chaque livraison :
1. `Edit pom.xml` — bump `<version>`
2. `mvn package -DskipTests`
3. `git add pom.xml && git commit -m "release: vX.Y.Z — ..."`
4. `git push`
5. `gh release create vX.Y.Z <zip> --title ... --notes ...`

Ne jamais utiliser `gh release upload ... --clobber` pour écraser un release existant.
