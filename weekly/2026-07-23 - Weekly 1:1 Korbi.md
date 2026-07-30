Date: July 23, 2026
_(Last 1:1: July 16, 2026 — 7 days)_

---

## 🟢 Wins Since Last 1:1

- **IMSA — Business workshops ongoing** ✅ — Workshop #2 (July 21) done, workshop #3 today (July 23). POC en phase de validation business — Dremio + Denodo POCs prévus sept–oct, Starburst est le premier.
- **BNPP PA3i — Value Realization avec Son + Akshat** ✅ (July 20) — Son confirme : base license OK ("I'm totally okay"). Seule résistance = surcoût AI (+40–60%). Akshat a bien cerné le contexte PA3i. Scope pilote retenu : **Cash Management** (déjà en prod depuis 6 mois sur Starburst).
- **France Travail — Nouveau sizing engagement** ✅ (July 22) — Premier call sizing avec Guillaume Brisard. Infrastructure Cloudera : 18–20 workers, 512 GB/64 vCPU par nœud. Starburst envisagé pour 2027 (après MVP open source Trino/Polaris fin 2026). Sizing + SAS connector à livrer fin de semaine.

---

## 🔴 Top of Mind — Urgent

### 1. CA Egypt — CZ Committee July 27 (**4 jours**)

Situation inchangée depuis July 16 :
- Tech confirmé — Starburst est le choix obligatoire pour le data lakehouse CA Egypt
- Négociation en cours (~$2.2M → budget banque ~$1.4–1.5M)
- **Décision July 27** → PO InfaTech → Starburst mid-août
- ⚠️ **OFs Q-17254/Q-17255 expirent July 31** — PO ne peut pas arriver avant mi-août

**Action Thierry** : extension des OFs au-delà du 31 juillet — à confirmer avant le comité CZ.

### 2. BNPP PA3i — AIs critiques post-Son (July 20)

3 livrables attendus par Son, fenêtre 2–3 mois pour la décision stratégie data 2030 :

| Livrable | Owner | Statut |
|---|---|---|
| 1-pager positionnement Starburst vs Denodo / Teradata / Databricks | Pascal + Thierry | 🔴 À produire |
| Template ROI Teradata (inputs, analogue slide Hadoop) | Pascal + Akshat | 🔴 À produire |
| Clarification roadmap AI + structure tarifaire (AI inclus ELA ou premium ?) | Pascal → Product | 🔴 En attente |

⚠️ Signal : Son évoque Trino open source si la valeur ajoutée SEP n'est pas démontrée. Décision 2030 se prend dans les 2–3 prochains mois.

### 3. Harmonie Mutuelle — Renewal October 2026 *(toujours ouvert)*

~$70K ARR à risque. Hors-prod upgrade non encore déclenché — seul levier disponible.

**Action Pascal** : initier l'upgrade hors-prod cette semaine.

---

## 🟡 Active Accounts — Key Updates

### IMSA

- Business workshops : July 21 ✅, July 23 (aujourd'hui)
- CDP/Kerberos : 3 AIs client toujours ouverts (flux K8s→CDP, Artifactory, hdfs-site.xml)
- Stratégie accès CDP (impersonation vs service account) : non décidée

### BNPP Group

| Entity | Status | Update |
|---|---|---|
| **PA3i** | 🟡 AIs post-Son | 3 livrables critiques (voir ci-dessus). Fortis/Denodo : 2 équipes distinctes — data scientists veulent Starburst, data products ont pris Denodo (GUI). Signal non confirmé de retrait Starburst Fortis. |
| **PA3i — Cash Management** | 🟢 Déjà en prod | Starburst en Query Access + Push Down depuis 6 mois. Dominique revient en août pour définir scope Workload Assessment. |
| **BCEF** | 🟢 POC planning | Christophe monitoring PA3i HMS. APIM/mTLS flow design toujours en attente. |
| **Cardif** | 🟡 Bloqué | Olivier Besnard toujours sans réponse — 2+ emails. |

**Différenciateur confirmé vs Denodo** (Dominique, July 21) : délégation d'authentification (SSO credential pass-through) — Denodo ne sait pas faire dans ce contexte. Élément à intégrer dans le 1-pager.

### Crédit Agricole

| Entity | Status | Update |
|---|---|---|
| **CAGIP** | 🟢 PS active | Intervention mid-juillet en cours. Extension H2 + Stargate GCP. |
| **EDFG/CASA** | 🟡 $185K pipeline | Build rush juin→déc 2026. SAS connector à préparer pour CASA/GEA. |
| **CA Egypt** | 🔴 CZ July 27 | Voir section Urgent. |

### France Travail *(Nouveau)*

- Premier sizing call July 22 — Guillaume Brisard seul (Benoît + Agathe absents)
- MVP open source fin 2026 (Trino + Polaris + OPA + Keycloak) → Starburst visé 2027
- Infrastructure : 18–20 workers Cloudera, 512 GB/64 vCPU, Netezza en cours de remplacement
- **AIs Pascal cette semaine** : questionnaire cartographie Cloudera, sizing 2 scénarios, note SAS connector
- Budget : timeline incertaine (plus octobre) — Agathe à confirmer

### Caisse des Dépôts

- Questionnaire Cloudera discovery envoyé July 10 — réponse attendue
- Prochaine étape : meeting septembre avec framing TCO/ROI

---

## 📦 Commercial Pipeline

| Account | Deal | ARR/TCV | Stage | Close |
|---|---|---|---|---|
| CA CAGIP | PS + extension H2 | PS active | En cours | — |
| CA EDFG/CASA | SEP Expansion | $185,000 ARR | S2 | Dec 2026 |
| CA Egypt | New logo | $878K TCV | Nego — CZ Jul 27 🔴 | **mid-août** (PO) |
| iMSA | New logo | ~$185,000 ARR | POC business phase | Dec 2026 |
| MGEN | New logo | ~$185,000 ARR | S1 | Dec 2026 |
| France Travail | New logo | TBD | Qualification / sizing | 2027 |
| Caisse des Dépôts | New logo | TBD | Qualification | Sept 2026 |
| Harmonie Mutuelle | Renewal | ~$70K | Retention 🔴 | Oct 2026 |
| Carrefour Brazil | Renewal FY27 | $22,869 | 🔴 Churn risk | Dec 2026 |

---

## 🚧 Blockers

| Blocker | Account | Ask |
|---|---|---|
| OFs expirent Jul 31, PO mi-août | CA Egypt | Thierry — extension OFs avant July 27 |
| 3 livrables Son (1-pager, ROI template, AI roadmap) | BNPP PA3i | Pascal + Thierry + Akshat — fenêtre 2–3 mois |
| Fortis : signal retrait Starburst non confirmé | BNPP PA3i | Comprendre le "pourquoi Denodo" côté data products |
| APIM/mTLS flow design | BNPP BCEF | APIM team côté BNP — Pascal à relancer |
| Hors-prod upgrade non déclenché | Harmonie Mutuelle | Pascal — initier cette semaine |
| Cardif — 2+ emails sans réponse | BNPP Cardif | Escalader ou changer de canal |

---

## 🎯 Focus for the Next 2 Weeks

1. **CA Egypt (Jul 27 CZ)** : confirmer extension OFs avant échéance. Thierry suit les rounds de négo.
2. **BNPP PA3i** : démarrer le 1-pager Starburst vs Denodo/Teradata/Databricks + template ROI Teradata. Obtenir réponse Product sur tarification AI.
3. **France Travail** : livrer sizing 2 scénarios + note SAS connector fin de semaine.
4. **Harmonie Mutuelle** : déclencher l'upgrade hors-prod — dernier levier avant octobre.
5. **IMSA** : conclure les workshops business + faire avancer les AIs client (Artifactory, flux K8s, hdfs-site.xml).
6. **Vacances Pascal** : disponible jusqu'au 5 août, puis Nice jusqu'au 10, puis vacances 15 jours.

---

*Pascal Gasp — SE South EMEA · Sources: account notes July 16–23, 2026*
