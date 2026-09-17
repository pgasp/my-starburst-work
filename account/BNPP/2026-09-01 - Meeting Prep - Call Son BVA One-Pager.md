# Meeting Prep — Call Son (30 min) — Suivi BVA One-Pager

| | |
|---|---|
| **Client** | Xuan-Son NGUYEN — BNP Paribas, CTO PA3i |
| **Starburst** | Pascal Gasp (SE) + Thierry Salmon-Legagneur (AE) |
| **Contexte** | Suivi du package BVA envoyé le 09/08/2026 (8 docs : 1-pager positionnement, synthèse BVA, 3 annexes simulées Teradata/Cloudera/SAS, 3 questionnaires) |
| **Durée** | 30 min |

---

## Objectif du call

Faire passer Son de la lecture du package BVA (simulation sur benchmarks publics) à un engagement concret : lancer le vrai Workload Assessment sur données réelles PA3i. On est dans sa fenêtre de décision annoncée le 20/07 (2-3 mois → mi-septembre/mi-octobre 2026) : ce call est dans la fenêtre critique.

**Point clé assumé dans l'email du 09/08** : les chiffres du package sont des simulations (benchmarks publics + connaissance BCEF/Fresh), pas des données réelles PA3i. C'est exactement le nœud à débloquer dans ce call.

---

## Découpage (30 min)

### 1. Cadrage (2 min)
Objectif direct : "on a fait la partie simulation, aujourd'hui je veux qu'on décide ensemble comment on bascule sur du réel." Ne pas re-présenter les 8 docs — il les a reçus il y a 3 semaines.

### 2. Prise de température (3 min)
Question ouverte : qu'est-ce qui l'a marqué / interpellé dans le package ? Le laisser réagir en premier — révèle s'il a lu le 1-pager en profondeur et où est sa vraie objection aujourd'hui (pricing AI ? positionnement Databricks ? autre chose ?).

### 3. Répondre à sa question structurante 2030 (5 min)
Synthèse en 3 messages du 1-pager, pas une relecture :
- **Vs Databricks** : Starburst = trusted intelligence layer, pas concurrent. Databricks C1→C3 à partir de 2028 (roadmap PA3i) ; Starburst = fédération/gouvernance cross-sources, y compris non-Databricks (BCEF, SAS, Oracle, Informix…).
- **Vs Teradata** : segmentation claire — OLTP ultra-latence (1M req/10ms) reste Teradata ; fédération/migration/gouvernance = Starburst.
- **Vs Denodo — angle retenu** : Denodo est de la virtualisation pure — single point of access, mais **ne touche pas à l'économie du stockage**. Starburst fait les deux : single point of access **et** moteur qui permet de basculer la donnée vers un stockage objet bas coût (Iceberg/S3) sans rupture pour les consommateurs. Denodo laisse la donnée où elle est (souvent des systèmes chers) ; Starburst sert directement le levier stockage du mandat **-30% coûts data 2030**. Message : "single point of access" ne suffit pas — il faut "single point of access qui permet aussi la stratégie lake-as-cost-optimization."

### 4. Adresser le pricing AI de front (5 min)
⚠️ **À vérifier avant le call** : la clarification tarification AI demandée à Product (action ouverte depuis le 20/07, statut non confirmé) — revenue ou pas ? Si oui, l'apporter comme réponse ferme. Si non, le dire honnêtement plutôt que d'éviter : "on n'a pas encore de réponse ferme, voici où on en est." Son respecte la transparence (il l'a démontré en étant direct sur son propre pricing challenge).

### 5. Cœur du call — pivot simulation → réel (10 min)
- Rappeler la limite assumée des chiffres actuels (benchmarks, pas PA3i)
- Proposition concrète : démarrer le Workload Assessment réel sur **Cash Management** (scope déjà validé par Son le 20/07) via les 3 questionnaires comme point d'entrée
- **Demande directe en séance** : qui sont les 2-3 stakeholders Cash Management ? (action "Pascal+Dominique identifier contacts" restée ouverte — demander à Son directement accélère)
- Proposer un calendrier serré (2-3 semaines d'ateliers) compte tenu de sa fenêtre de décision

### 6. Preuve sociale — Geodis (3 min)
⚠️ **À vérifier** : le reference call CEO Geodis (avec David Pedoussaut) a-t-il eu lieu ? Si non, le caler maintenant avec une date — Son l'a explicitement demandé pour convaincre David.

### 7. Clôture — next steps (2 min)
Récap qui fait quoi + date du prochain point. Sortir avec un engagement calendaire, pas un "on verra".

---

## Rappel contexte Son (issus des meetings précédents)

- CTO PA3i = Group AI, DATA & Automation enabler. A inscrit "Starburst as single entry point" dans la roadmap officielle 2026.
- OK sur la licence de base ; résistance uniquement sur le surcoût AI (+50-60%).
- Mandat groupe : -30% coûts data d'ici 2030.
- A validé le concept d'interface pattern (migration invisible pour les utilisateurs finaux).
- Signal de risque : évoque la possibilité d'utiliser Trino open source si la valeur ajoutée de SEP n'est pas démontrée.

---

*Sources : [[2026-07-20 - Meeting Son - Value Realization SEP.md]], [[2026-07-20 - Meeting Prep - Value Realization Akshat x Son.md]], email "(Email pour Son) — PA3i Business Value Assessment" du 09/08/2026*
