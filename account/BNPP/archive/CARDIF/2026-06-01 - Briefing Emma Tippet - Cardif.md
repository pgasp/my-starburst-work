# BNPP — Briefing Emma Tippet | Visite Paris 10 juin 2026
*Préparé par Pascal Gasp & Thierry Salmon-Legagneur — 1er juin 2026*

---

## Compte en un coup d'œil

| | |
|---|---|
| **ARR** | $550K |
| **Contrat** | Nov 2024 → Nov 2027 (36 mois, cloud privé IBM / Kubernetes) |
| **Trajectory** | $77K (2021) → $550K (2024) — x7 en 3 ans |
| **Potentiel d'expansion** | +$500K ARR identifié (migration SAS, portée par ITGA) |

---


---

## Réunion 17h–18h — Cardif (Jean-Paul Félix + Christophe Guélin)

### Qui sont-ils

- **Jean-Paul Félix** — Global CDO, Cardif
- **Christophe Guélin** — IT Data & AI lead, direct Codir

Cardif utilise Starburst via le modèle QaaS BNPP ITG. C'est une entité stratégique avec une dynamique data très active.

### Ce qui se passe chez Cardif en ce moment

**Stratégie Data Products en construction active**

Olivier Besnard (contact IT Data & AI transversal chez Cardif) pousse l'intégration des Data Products Starburst dans le cœur de la plateforme : quand un utilisateur fait du self-service, il crée un Dataset dans un Data Product documenté (owner, domaine, tags). L'objectif est d'intégrer ça comme dernière étape de leur générateur de pipelines — gouvernance par construction, pas par audit.

C'est la preuve concrète que le pitch "Starburst couvre le cycle complet" n'est pas théorique — un client le construit en ce moment.

**Migration SAS vers Python / Starburst**

Cardif migre ses utilisateurs SAS vers Python (DataQuant/Domino) + Starburst. Le pattern recommandé par Pascal : les SAS files deviennent des tables dans des espaces de travail Starburst — même méthode de travail, même logique, mais tout reste côté serveur. Zéro transfert massif, zéro saturation mémoire.

Cardif a aussi un LLM de conversion SAS→Python. Pascal a suggéré d'adapter ce LLM pour générer du PyStarburst directement — simplifierait radicalement la migration.

**BCEF-Cardif — fédération inter-entités via Data Products**

BCEF (autre entité BNPP) a une stratégie Data Products active depuis 6 mois. Cardif et BCEF veulent partager leurs données via Data Products cross-cluster — pas via exports ou flux ETL. C'est exactement le use case de fédération cross-entités qui différencie Starburst de Denodo.

### Message pour Jean-Paul Félix et Christophe Guélin

Cardif est en train de construire exactement ce que Starburst permet de faire : une plateforme où les données sont gouvernées dès la création, accessibles en self-service, et interrogeables en langage naturel. Ce que fait Cardif aujourd'hui peut devenir un modèle pour les autres entités du groupe.



---

## Contacts clés à retenir

| Nom | Rôle | Rendez-vous |
|---|---|---|
| **Xuan-Son NGUYEN** | CTO AI & IT Innovation, BNPP Group | ⭐ Déjeuner 10 juin |
| **Jean-Paul Félix** | Global CDO, Cardif | ⭐ 17h–18h 10 juin |
| **Christophe Guélin** | IT Data & AI lead, Codir Cardif | ⭐ 17h–18h 10 juin |
| **Cyrille Dupuydauby** | Service Offer Manager QaaS — recueille les besoins des entités et définit la tarification | Service Offer Manager QaaS |
| **Dominique DO** | Data Architect (org Xuan-Son) | Influenceur migration SAS |
| **Hamza CHTIOUI** | PA3i — PO AIDA POC | Champion AIDA |
| **Olivier Besnard** | IT Data & AI, Cardif | Champion Data Products |
