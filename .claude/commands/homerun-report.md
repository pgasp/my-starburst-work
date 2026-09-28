---
name: homerun-report
description: >
  Produit un statut Homerun prêt à coller dans l'outil presales global — quelques
  lignes en anglais, structurées en Report date / Current state / Risks / Next steps.
  Triggers: "homerun", "homerun report", "homerun status", "fais-moi un homerun",
  "statut homerun sur le POC X", "je dois remplir homerun".
---

# Homerun Report

Génère un statut Homerun court pour un compte ou un projet donné.

## Règles absolues

- **Toujours en anglais.** Le texte est copié tel quel dans l'outil presales global, qui est anglophone. Jamais de français, même si la demande et les notes sources sont en français.
- **Ne jamais inventer.** Uniquement ce qui est présent dans les notes, documents ou messages fournis par Pascal. Si un chiffre, une date ou un nom est incertain, l'omettre — pas de valeur plausible inventée. Si une information structurante manque, la demander avant de produire le statut.
- **Sortie dans le chat, pas dans un fichier** — sauf demande explicite de Pascal. C'est du copier-coller.
- **Prose courte, pas de bullets.** Un paragraphe dense par section. Les bullets ne survivent pas au champ texte de l'outil.

## Étapes

1. **Identifier le périmètre** — quel compte, quelle entité, quel projet/POC. Si ambigu, demander avant d'écrire.
2. **Charger les sources** dans cet ordre :
   - `account/<Client>/_context.md` si présent et < 7 jours
   - sinon `account/<Client>/<Client>.md` + les notes de réunion des 30 derniers jours du périmètre concerné
   - tout document ou mail fourni directement par Pascal dans la conversation (prioritaire sur les notes)
   - un éventuel Homerun précédent sur le même sujet (`grep -ril homerun account/<Client>/`) — pour garder la continuité de narration et ne pas se contredire
3. **Rédiger les quatre blocs** selon le template ci-dessous.
4. **Afficher le résultat dans le chat**, prêt à coller.
5. **Signaler séparément** (hors du bloc à coller) toute incertitude, contradiction entre sources, ou information manquante que Pascal devrait trancher.

## Format de sortie

```
**Report date: <Month DD, YYYY>**

**Current state**
<3-6 sentences. Where the deal/POC actually stands today: what has been validated,
what is signed or approved, what licence or contract dates are in force, what is
still open. Include hard numbers when they exist — vCPU counts, ARR, pricing deltas,
expiry dates. Name the people who own the decision.>

**Risks**
<2-4 sentences. What could derail this, stated concretely. Deadlines that are tight,
competitors in play, stakeholders who have not signed off, technical blockers,
channel/political constraints. No hedging language — say what the risk is and why
it bites.>

**Next steps**
<2-4 sentences. Concrete actions with owners. What has to happen before the next
milestone, in order of what matters most.>
```

## Style

Appliquer la checklist anti-AI-tells (`.memory/feedback_ai_writing_tells.md`) :

- Pas de buzzwords : *leverage, seamless, delve, robust, comprehensive, key stakeholders, moving forward*
- Pas de triades symétriques artificielles
- Pas de phrases creuses ("this positions us well for future growth")
- Préférer le concret : dates réelles, chiffres réels, noms réels
- Le ton est celui d'un SA qui rapporte à son management, pas d'un communiqué

## Edge Cases

| Situation | Comportement |
|---|---|
| Périmètre ambigu (plusieurs POC / entités sur le compte) | Demander lequel avant d'écrire |
| Aucune note récente sur le sujet | Le dire à Pascal et demander les éléments, ne pas produire un statut vide ou extrapolé |
| Sources contradictoires (ex. deux orthographes d'un nom, deux chiffres) | Utiliser l'information la mieux sourcée, et signaler la contradiction à Pascal hors du bloc à coller |
| Un Homerun précédent existe | S'appuyer dessus pour le fil narratif ; mentionner ce qui a changé depuis |
| Pascal fournit son propre texte à intégrer | L'utiliser verbatim, ne pas reformuler |
| Pascal demande explicitement de sauvegarder | `account/<Client>/YYYY-MM-DD - Homerun Update <Sujet>.md` |
| Le statut couvre un risque de churn ou une mauvaise nouvelle | Ne pas l'adoucir — le management a besoin du signal brut |
