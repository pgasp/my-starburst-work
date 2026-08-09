---
name: reference_starburst_logo
description: Emplacement du logo Starburst officiel dans le workspace — à utiliser pour tout artifact HTML
metadata:
  type: reference
---

Logo officiel Starburst (blanc, fond transparent) :
`/Users/pascal.gasp/Documents/Obsidian/Work/template/Starburst_Rev_Enterprise_Logo_White.png`

**How to apply:** Pour tout artifact HTML avec un header sombre (navy), intégrer ce logo via data URI base64 :
```bash
base64 -i "/Users/pascal.gasp/Documents/Obsidian/Work/template/Starburst_Rev_Enterprise_Logo_White.png" | tr -d '\n'
```
Puis : `<img src="data:image/png;base64,<b64>" alt="Starburst" style="height:28px;display:block;">`

Autres fichiers template disponibles dans `template/` :
- `2025_Starburst_Brand_Template.pptx` — template PPTX branding 2025
