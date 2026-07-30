Date: July 30, 2026
_(Last 1:1: July 23, 2026 — 7 days)_

---

## 🟢 Wins Since Last 1:1

- **IMSA — Connecteur Informix natif v1.0.0** ✅ (July 28) — Milestone majeure : connecteur natif Starburst/Trino pour Informix déployé en live sur SEP IMSA en une session. Join pushdown actif → requêtes Informix en **quelques secondes** (vs minutes avec generic JDBC). Benchmark : Starburst 3 workers (24 vCPU) ≡ Cloudera 27 nœuds sur 14M lignes — argument TCO fort pour la phase business. Différenciateur technique vs Dremio confirmé.
- **CA CACIB ISAP — Démo RADAR Singapore** ✅ (July 29) — Démo hot/cold très bien reçue par les architectes ISAP Singapore (Siva + 4 architects). Q&A technique dense 40 min : vues matérialisées, fault tolerance, concurrence, small files, latence inter-DC. Conclusion Christophe Jourdan : "très claire et intéressante" → propose **hands-on → sandbox → POV**. POC intégré au PI planning CAGIP fin sept / début oct 2026.
- **CNAM — POC cadré et lancé** ✅ (July 29) — Architecture fédérée validée (Évreux / Dijon), objectif palier 1 confirmé. Synchros hebdo semaine du 3 août (30 min, Stéphane + Joyce). Transfer Pascal → Ravidhu (PS) prévu le 7 août.
- **France Travail — Assessment ROI Cloudera → Starburst** ✅ (July 27) — Document ROI livré à Guillaume Brisard : −69% vCPUs (1 536 → 480), −84% RAM (12 288 → 1 920 Go), 10 services → 1 plateforme, ×3 à ×10 perf vs Hive/Tez. Section financière laissée pour que Thierry complète les coûts Cloudera CDP.
- **La Banque Postale + LFDE — Présentation positive** ✅ (July 24) — Sébastien Ubeda (Responsable IT LFDE) très intéressé dans le contexte fusion SI Q4. Patrick : "stratégie de migration OU stratégie d'accès à la donnée." Pas de next step formel acté — Thierry relance Patrick.

---

## 🔴 Top of Mind — Urgent

### 1. CA Egypt — Comité CZ du 27 juillet (**sans retour**)

Statut au 23 juillet : décision prévue July 27, PO InfaTech mid-août, OFs expirés le 31 juillet.
- ⚠️ **Thierry n'a pas de retour** de Mohamed Gad Elnaggar depuis le comité (confirmé le 29 juillet) — deal en attente côté client.
- OFs expirés le 31 juillet — si décision positive arrive, vérifier l'état d'OF + délai PO.

### 2. BNPP PA3i — Livrables Son (fenêtre 2–3 mois)

| Livrable | Owner | Statut |
|---|---|---|
| 1-pager positionnement Starburst vs Denodo / Teradata / Databricks | Pascal + Thierry | 🔴 À produire |
| Template ROI Teradata (inputs, analogue slide Hadoop) | Pascal + Akshat | 🔴 À produire |
| Clarification roadmap AI + tarification (inclus ELA ou premium ?) | Pascal → Product | 🔴 En attente |

Fenêtre de décision : **2–3 mois** (stratégie data 2030). Risque : Son évoque Trino open source si valeur SEP non démontrée.

### 3. Harmonie Mutuelle — Renewal October 2026 *(toujours ouvert)*

~$70K ARR à risque. Upgrade hors-prod non encore déclenché — dernier levier disponible avant octobre.

---

## 🟡 Active Accounts — Key Updates

### IMSA

- Connecteur Informix natif v1.0.0 opérationnel ✅ — pushdown complet (JOIN, predicate, aggregation, LIMIT, PTF `system.query`)
- Prochaine étape : Jérémy valide ses AIELs sur `sep_informix` (sans encapsulation) + Lionel teste Dig Dash
- Risque à remonter formellement : nœuds en-dessous du plancher SEP (12 vCPU / 64 GB) → résultats benchmark potentiellement sous-estimés
- Oracle connector : join pushdown probablement inactif (`AUTOMATIC` sans stats) → à investiguer avec Lyazid Djafri

### BNPP Group

| Entity | Status | Update |
|---|---|---|
| **PA3i** | 🔴 Livrables Son | 3 livrables critiques (voir ci-dessus). Fortis : signal retrait Denodo non résolu. |
| **PA3i — TigerGraph** | 🟡 À relancer | Abdou attend credentials de Vinh-Thuy (retour 20 juillet) — relancer |
| **Cardif** | 🔴 ODBC bloquant | PowerCenter incompatible ODBC 3.80 → test `ODBCVersion=3.52` en cours côté Cardif. Risque : projet E0920 envisage d'abandonner CTDF avant rentrée. |
| **BCEF** | 🟡 En attente | mTLS/APIM flow design toujours ouvert |

### Crédit Agricole

| Entity | Status | Update |
|---|---|---|
| **CACIB ISAP** | 🟢 Démo faite | POC à intégrer PI planning oct 2026. Contact : Jean-Philippe Dallaire (Data Factory CAGIP). |
| **CAGIP** | 🟢 PS active | Amendement contrat H2 + Stargate GCP en cours. |
| **CA Egypt** | ⏸️ Sans retour | Thierry sans nouvelles depuis comité du 27/07. OFs expirés le 31/07. |

### France Travail

- Sizing 2 scénarios + note SAS connector — livraison fin de semaine du 25 juillet *(à confirmer livrés)*
- Timeline incertaine — Agathe à confirmer, budget 2027

### CNAM

- POC démarré — synchros courtes semaine du 3 août (30 min, Stéphane + Joyce)
- Transfer Pascal → Ravidhu (PS) le 7 août avant congés

### La Banque Postale + LFDE *(Nouveau)*

- Fusion SI LBPAM + LFDE planifiée Q4 — Sébastien Ubeda (LFDE) très réceptif à Starburst comme couche de fédération pre-fusion
- No next step acté — Thierry relance Patrick

---

## 📦 Commercial Pipeline

| Account | Deal | ARR/TCV | Stage | Close |
|---|---|---|---|---|
| CA CAGIP | PS + extension H2 | PS active | En cours | — |
| CA EDFG/CASA | SEP Expansion | $185,000 ARR | S2 | Dec 2026 |
| CA Egypt | New logo | $878K TCV | Sans retour post-CZ ⏸️ | mid-août (PO) |
| IMSA | New logo | ~$185,000 ARR | POC validation technique | Dec 2026 |
| MGEN | New logo | ~$185,000 ARR | S1 | Dec 2026 |
| France Travail | New logo | TBD | Qualification / sizing | 2027 |
| Caisse des Dépôts | New logo | TBD | Qualification | Sept 2026 |
| Harmonie Mutuelle | Renewal | ~$70K | Retention 🔴 | Oct 2026 |
| Carrefour Brazil | Renewal FY27 | $22,869 | Churn risk 🔴 | Dec 2026 |
| La Banque Postale | New logo | TBD | Exploration (post-réunion LFDE) | Q4 2026 |

---

## 🚧 Blockers

| Blocker | Account | Ask |
|---|---|---|
| Sans retour post-CZ July 27, OFs expirés le 31/07 | CA Egypt | Escalader côté Thierry / manager pour relance Mohamed Gad |
| 3 livrables Son | BNPP PA3i | Pascal + Thierry + Akshat — fenêtre 2–3 mois |
| ODBC PowerCenter bloquant (risque CTDF E0920) | BNPP Cardif | Laurent Poulain + atelier ETL Informatica à organiser |
| Fortis — signal retrait Starburst | BNPP PA3i | Comprendre "pourquoi Denodo" côté data products |
| Hors-prod upgrade non déclenché | Harmonie Mutuelle | Pascal — initier avant vacances |
| Nœuds IMSA en-dessous plancher SEP | IMSA | Signaler formellement avant phase benchmark |

---

## 🗓️ Agenda vacances & couverture

- **Pascal disponible** : jusqu'au **5 août**
- **Nice** : 6–10 août (disponibilité réduite)
- **Vacances** : 10–25 août
- **CNAM** : transfer Pascal → Ravidhu (PS) le **7 août** — Ravidhu de retour le 6 août
- **CACIB/CAGIP** : reprise de contact par Thierry début septembre

---

## 🎯 Focus for the Next 2 Weeks

1. **CA Egypt** : Vérifier résultat CZ July 27 avec Thierry — statut OF + PO.
2. **BNPP PA3i** : Démarrer le 1-pager Starburst vs Denodo/Teradata/Databricks. Obtenir réponse Product sur tarification AI.
3. **BNPP Cardif** : Organiser atelier ETL Informatica PowerCenter + Laurent Poulain — avant rentrée.
4. **Harmonie Mutuelle** : Déclencher l'upgrade hors-prod — dernier levier avant le renouvellement d'octobre.
5. **IMSA** : Valider AIELs Jérémy sur `sep_informix` + investiguer Oracle join pushdown. Signaler la question sizing nœuds.
6. **Passation congés** : Transfer CNAM → Ravidhu 7 août. Mettre à jour les AIs critiques avant départ.

---

*Pascal Gasp — SE South EMEA · Sources: account notes July 23–30, 2026*
