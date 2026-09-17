---
name: feedback-sizing-docx-visual-style
description: "Convention visuelle pour les documents Word \"Cluster Sizing Recommendation\" — template one-pager en tables, palette violet/navy"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 482d63f0-b7e3-46da-aa7b-047c509bf5c4
  modified: 2026-09-03T13:27:55.100Z
---

Tout document Word de type "Cluster Sizing Recommendation" doit répliquer le template visuel constaté dans `account/Credit Agricole/CACIB/ICA/CACIB-ICA-Sizing-Recommendation.docx` — pas la mise en page Word par défaut (Heading 1/2 + style de tableau intégré).

**Structure** : bandeau titre (2 colonnes, fond blanc + bandeau foncé à droite avec titre/sous-titre) → section "ARCHITECTURE & CONTEXTE" (3 blocs : Data Pipeline / Sources / Workload) → section "INPUTS RETENUS" (tableau paramètre/valeur/statut) → section "SIZING RECOMMENDATION" (Coordinator/Workers/Autoscaling/Total vCPU) → tableau détaillé par environnement avec ligne TOTAL → section "COMMENTS & ADDITIONAL INFORMATION" → section tarifaire "À COMPLÉTER PAR L'AE" (si le document part vers un AE/client — sinon remplacer par "PROCHAINES ÉTAPES" pour un doc interne SE).

**Palette (hex)** :
- Bandeau de section : `#130B35` (navy foncé), texte blanc gras
- Accent / en-têtes de tableau / lignes TOTAL : `#5B35E8` (violet vif), texte blanc
- Cellule d'accent secondaire : `#EEEAFF` (lilas clair) / `#CCC0FF` (lilas moyen)
- Lignes zébrées : `#F4F4F8` (gris clair) / `#FFFFFF` (blanc)
- Aucune bordure de cellule visible (`w:tcBorders` à `nil` partout) — tout le layout est porté par les tables, pas par les bordures Word

**Format page** : A4 (21 × 29,7 cm), marges 2 cm (gauche/droite) × 1,5 cm (haut/bas). Police Calibri, tailles 8-14pt selon le rôle (titre 14pt, en-têtes 9pt, corps 8-9pt, footer 7pt).

**Why:** Pascal a un template maison pour les documents de sizing envoyés en aval du sizing (utilisé au moins pour CACIB/ICA) — un document Word par défaut (Heading + Light Grid Accent 1) diverge visiblement et n'est pas le standard attendu. Aucun script générateur n'a survécu dans le repo pour ce template (seul le `.docx` final existe) — reconstruit par rétro-ingénierie du XML (couleurs de fond des cellules) le 2026-09-03.

**How to apply:** Charger ce patron (couleurs + structure ci-dessus) pour **tout** futur document `.docx` de type "Cluster Sizing Recommendation", quel que soit le compte — pas seulement CACIB. Voir [[project_cnam_matis_sizing]] pour un exemple de génération (`account/CNAM/MATIS/2026-09-03 - Cluster Sizing Matis.docx`). Adapter le contenu des sections au contexte du compte, mais garder la palette et la structure identiques.

**Autre exemple (2026-09-03)** : `account/Credit Agricole/CAE/2026-09-03 - Cluster Sizing Recommendation (Revised).docx` — variante avec une section supplémentaire "Comparaison avec la proposition précédente" (tableau avant/après + justification par ligne) quand le document répond à un chiffrage antérieur déjà transmis au client, et une section "Peer Review — Vérification" reprenant les checks V1-V6 du skill `/starburst-sizing`. Script générateur non committé dans le repo (écrit dans le scratchpad de session) — à committer si l'usage se répète sur un 4e compte.

**Distinction interne vs client-deliverable (2026-09-03, CNAM Matis)** : deux versions coexistent pour un même chiffrage —
- **Version interne** (ex. `account/CNAM/MATIS/2026-09-03 - Cluster Sizing Matis.docx`) : peut exposer plusieurs scénarios bruts côte à côte (baseline / marge X / marge Y), les flags internes tels quels (`[COORDINATOR]`, `[DÉCISION-PENDANTE]`, `[BENCHMARK]`), et le détail complet du raisonnement (ex. recoupement DEMEX avec formules).
- **Version client-deliverable** (ex. `account/CNAM/MATIS/2026-09-03 - Cluster Sizing Recommendation.docx`, alignée sur le précédent CAE) : **une seule recommandation chiffrée** (pas 3 scénarios), avec un bloc "SEUIL DE MONTÉE EN CHARGE" documentant la contingence (ex. "si SLA confirmé à 5s → jusqu'à N workers") plutôt que d'exposer les scénarios bruts ; peer review reformulée en langage professionnel neutre (OK / À CONFIRMER / À AFFINER — jamais de ❌/blocking counts ou de jargon type "V1/V2/V3") ; section tarifaire "À COMPLÉTER PAR L'AE" en pied de document. Toujours produire les deux versions séparément — ne jamais envoyer la version interne telle quelle à un client.
