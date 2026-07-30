---
name: feedback-pptx-visual-style
description: "Style visuel PPTX account plan — Blank layout + manual shapes (Vanessa approach). Couleurs, helpers, structure des slides."
metadata: 
  node_type: memory
  type: feedback
  last_updated: 2026-05-21
  originSessionId: 182cc85a-a8c4-4999-bfb7-b462d71c6fa6
---

Ne jamais utiliser les placeholders du template Starburst pour les account plans. Utiliser exclusivement le layout Blank + shapes manuelles.

**Why:** L'approche placeholder donne un rendu peu esthétique (texte unique sans hiérarchie, mise en page rigide). L'approche Vanessa (Orange plan) donne un rendu professionnel avec contrôle total de la typographie et de la mise en page.

**How to apply:** Pour tout nouveau PPTX account plan, partir du script `/tmp/ca_account_plan.py` comme template de base et adapter le contenu.

## Palette couleurs (immuable)
```python
DARK   = RGBColor(0x1A, 0x1A, 0x2E)   # navy foncé — backgrounds sombres
PURPLE = RGBColor(0x97, 0x47, 0xFF)   # Starburst purple — accents, titres sections
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
LBLUE  = RGBColor(0xCF, 0xE2, 0xF3)   # light blue-gray — sous-titres, labels KPI
GRAY   = RGBColor(0x55, 0x55, 0x55)   # corps de texte standard
DGRAY  = RGBColor(0x2E, 0x2E, 0x4A)   # panels sombres (KPI boxes, colonnes Before)
ORANGE = RGBColor(0xCC, 0x88, 0x00)   # warning / en cours
RED    = RGBColor(0xCC, 0x22, 0x22)   # risque / bloquant
GREEN  = RGBColor(0x22, 0x88, 0x44)   # confirmé / OK
```

## Taille des slides
`W = 9144000 EMU (25.4cm)`, `H = 5143500 EMU (~14.3cm)`. Utiliser `Cm()` partout.

## Types de slides

### Cover slide
- Background DARK full + barre PURPLE 0.5cm en haut
- Titre 44pt bold WHITE, sous-titre 28pt PURPLE, auteur 13pt LBLUE
- 4 KPI panels DGRAY en bas : value 26pt bold WHITE + label 9pt LBLUE
- Footer 7pt GRAY centré

### Section slide (`sslide()`)
- Background DARK full
- Label section 12pt PURPLE (ex: "01")
- Titre 36pt bold WHITE
- Sous-titre 11pt LBLUE

### Content slide (`cslide()`)
- Header band DARK, hauteur `HDR = Cm(1.5)`
- Titre dans header 15pt bold WHITE
- Corps blanc — `by = HDR + Cm(0.3)`, `bh = H - by - Cm(0.3)`

### Two-column layout
```python
W2f = (25.4 - 1.0 - 0.4) / 2   # ~12.0cm par colonne
L2  = Cm(0.5)
R2  = Cm(0.5 + W2f + 0.4)
CW  = Cm(W2f)
```

### Three-column layout (action plan)
```python
cw3f = (25.4 - 1.0 - 0.6) / 3   # ~7.93cm par colonne
cx   = [Cm(0.5 + i * (cw3f + 0.3)) for i in range(3)]
```

## Helpers clés
- `rect(s, x, y, w, h, fill)` — rectangle plein sans bordure
- `tb(s, text, x, y, w, h, sz, bold, rgb, align, italic)` — textbox simple
- `mtb(s, lines, x, y, w, h)` — textbox multi-paragraphes ; chaque ligne = dict `{t, s, b, c, a, sb, i}`

## Hiérarchie typographique
| Niveau | Taille | Style |
|---|---|---|
| Cover title | 44pt | bold WHITE |
| Cover subtitle | 28pt | PURPLE |
| Section title | 36pt | bold WHITE |
| Slide header | 15pt | bold WHITE |
| Section label (dans body) | 11pt | bold PURPLE |
| Sous-section label | 10pt | bold DARK |
| Corps standard | 9pt | GRAY |
| Corps secondaire | 8pt | GRAY |
| Footer | 7-9pt | GRAY |

## Structure d'un account plan type (18 slides)
1. Cover (KPIs)
2. Agenda (section)
3. Company Context
4. Book of Business & Pipeline (2-col)
5. Section — Qualification
6. Business Value & Pain Points (2-col)
7. Stakeholders & Decision Process (2-col)
8. Competition (body)
9. Section — Project Vision
10. Customer Journey & Active Projects (2-col)
11. Milestones & Risks (2-col)
12. SA Track (2-col)
13. Section — Command of the Message
14. Before / After (2-col avec headers colorés)
15. Required Capabilities & PBOs (2-col)
16. Section — Action Plan
17. Action Plan 30/60/90 (3-col)
18. Thank You (dark)
