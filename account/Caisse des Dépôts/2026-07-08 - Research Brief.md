# Research Brief — Caisse des Dépôts
_Généré le : 2026-07-08_

## Synthèse rapide
CDC est un prospect réengagé avec un angle clair **Cloudera rationalization / Cloudera takeout**. Le call du 7 juillet a été positif — ils sont prêts à partager leur infrastructure pour identifier ce que Starburst pourrait remplacer. Le suivant est prévu début septembre : l'enjeu court terme est de livrer un TCO/ROI crédible avec des case studies BNP/Arkéa/CA.

---

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Deal** | Caisse des Dépôts — Cloudera takeout |
| **Stage** | M0 — Meeting Set |
| **Close date** | 31 déc. 2026 |
| **ARR** | — (non communiqué) |
| **Produit évalué** | SEP (Trino / Cloudera replacement) |
| **Dernière réunion** | 2026-07-07 — Échange CDC <> Starburst |
| **AE** | Thierry Salmon-Legagneur |
| **SA** | Pascal Gasp |
| **SDR** | Sacha Bertrand |
| **Account status SFDC** | Lost Opportunity (historique ancien) / actif en pratique |
| **6sense** | Consideration · profil Strong · reach High |

---

## Contacts clés

| Nom | Rôle | Contact |
|---|---|---|
| Guillaume Charrasse | Sponsor / interlocuteur principal CDC | guillaume.charrasse@caissedesdepots.fr |
| Cyrus Farokhinia | — | cyrus.farokhinia@caissedesdepots.fr |
| Djaffar Belaid | Big Data Specialist | — |
| Jafar | Ressources infra / coûts techniques | — |
| Thibaud | Ressources infra / coûts techniques | — |
| Thierry Salmon-Legagneur | AE Starburst | thierry.salmonlegagneur@starburstdata.com |
| Sacha Bertrand | SDR Starburst | — |
| Pascal Gasp | SA Starburst | — |

---

## Ce qu'on sait (interne)

### Appel du 2026-07-07 — Chorus
1. CDC opère **2 clusters Cloudera physiques** avec **Impala** pour les requêtes interactives — upgrade vers **7.3.2 LTS** en cours
2. **Dataiku** pour l'AI/ML sur **Outscale** (cloud souverain) — projet de natural language data assistant en cours
3. Zones d'intérêt fortes : **optimisation coûts infra**, **découplage compute/storage**, **décommissionnement Cloudera potentiel**
4. Demande explicite : **analyse TCO complète** (coûts projet + maintenance + formation équipes)
5. Prérequis qu'ils explorent côté CDC : **Trino testing** + **Iceberg adoption**
6. Starburst a présenté : Trino open source enterprise, data federation, data products, conversational AI, migration non-disruptive sur HDFS existant
7. Références citées : BNP, Arkéa, Crédit Agricole

### Activité CRM / Slack
- Pascal → Korbinian (2026-07-07) : _"good call with caisse des depot, CDP migration customer happy to share infrastructure to look what we could replace.. workshop in september"_
- Sacha (2026-06-26) : discussions antérieures (année précédente) portaient déjà sur un potentiel décommissionnement Cloudera
- Angle contexte : Benoît Huyot (CDC) connaît peut-être Starburst via Naval Group / CortAIx Factory (Thales)

### Actions ouvertes issues du call
- [ ] **Sacha** — Envoyer la liste de points d'information pour l'analyse ROI
- [ ] **Sacha** — Coordonner le second meeting début septembre
- [ ] **CDC (Jafar + Thibaud)** — Fournir métriques CPU, RAM, usage services Cloudera
- [ ] **CDC (Jafar + Thibaud)** — Préparer données coûts infra et allocation technique
- [ ] **Starburst** — Préparer case studies + exemples ROI pour septembre

---

## Intel externe

### Signaux marché
- Plan **"Horizon Numérique 2030"** — consortium Computacenter/Sopra Steria pour déploiement IA générative (Sopra Steria = partenaire potentiel à activer, déjà impliqué chez IMSA)
- **18,5 Mds€** mobilisés pour l'infrastructure numérique nationale (CDC est investisseur, pas seulement consommateur)
- Étude de marché data centers confiée à PMP/APL — signal d'infrastructure en réflexion
- Banque des Territoires (entité CDC) : focus data centers souverains 2026

### Recrutement
- 22 postes actifs en **Numérique** sur le portail recrutement CDC
- Data Scientist actif (direction Prêts / BdT) — NLP pour analyse de dossiers : signal de modernisation analytique en cours

---

## Signaux de qualification

| Signal | Statut |
|---|---|
| Budget identifié | ❓ — demande TCO, pas de chiffre donné |
| Champion technique | ❓ — Djaffar Belaid (Big Data Spec) potentiel, Charrasse sponsor |
| Cas d'usage défini | ✅ — Cloudera takeout / Impala replacement |
| Timeline | ✅ — Close date SFDC déc. 2026, workshop sept. |
| Compétition | Dremio (dans le tech stack SFDC), Cloudera elle-même (upgrade 7.3.2) |

---

## Prochaine action recommandée

**Action :** Préparer le dossier ROI/TCO pour septembre — case studies BNP ITG + Arkéa + CA, sizing Impala → Trino, coût cluster Cloudera vs SEP on Outscale
**Avec :** Sacha (coordination), Thierry (AE)
**Accroche :** Migration non-disruptive sur HDFS existant + souveraineté (Outscale) + Dataiku natif sur Trino

---

## Sources
- Chorus : call 2026-07-07 "Échange CDC <> Starburst"
- Glean SFDC : fiche compte `0011U00001c6sH6QAI`
- Slack : thread Thierry/Pascal/Sacha 2026-06-26, DM Pascal/Korbinian 2026-07-07
- Web : caissedesdepots.fr, lejournaldesentreprises.com
