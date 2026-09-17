# MEDDPICC — CA Egypt (CAE)
_Généré le 2026-09-08 | AE : Thierry Salmon-Legagneur | SA : Pascal Gasp_
_Sources : notes du dossier `account/Credit Agricole/CAE/` (mars → sept. 2026) + `account/Credit Agricole/2026-05-16 - Account Plan.md` (MEDDPICC groupe)_

---

## Metrics

| Dimension | Valeur | Source |
|---|---|---|
| Sizing initial (juin 2026) | 448 vCPU Y1 → 512 Y2 → 608 Y3 | [[2026-06-22 - Cluster Sizing Recommendation (EN).md]] |
| Sizing révisé (sept. 2026) | 352 vCPU Y1 (steady-state) | [[2026-09-03 - Cluster Sizing Recommendation (Revised).md]] |
| Offre commerciale InfaTech (3 ans) | $815,360 souscription + $63,000 PS = **$878,360** | [[2026-07-02 - CA Egypt OF Comparatif IDC vs InfaTech.md]] |
| Offre commerciale IDC (3 ans) | $878,080 souscription + $63,000 PS = **$941,080** | [[2026-07-02 - CA Egypt OF Comparatif IDC vs InfaTech.md]] |
| Budget CAE estimé | ~$1.4–1.5M (⚠️ non confirmé — projet complet incluant Informatica/Kafka/implémentation, pas seulement Starburst) | [[2026-08-31 - CA Egypt - Revue Sizing Starburst.md]] |
| 1er round négociation InfaTech | ~$2.2M (avant remise en cause du sizing) | [[2026-07-10 - Suivi Négociation InfaTech.md]] |
| Deadline projet | Clôture exigée au **1er janvier 2028** — engagement pris par la banque auprès du CEO groupe Crédit Agricole | [[2026-07-10 - Suivi Négociation InfaTech.md]] |
| Durée projet InfaTech | 18 mois (analyse, modélisation, architecture médaillon, implémentation end-to-end) | [[2026-07-10 - Suivi Négociation InfaTech.md]] |

⚠️ Pas de métrique business quantifiée côté CAE (ROI cible, gain de time-to-market, etc.) — le ROI client est mentionné comme "fragilisé par l'incertitude de sizing" mais aucun chiffre cible n'a été communiqué.

---

## Economic Buyer

⚠️ **Non confirmé.** Aucun nom individuel avec autorité budgétaire n'a été identifié dans les notes.

- **Comité CZ** (banque, niveau CAE) — instance qui doit arbitrer/valider le partenaire d'implémentation ; réunion du 27/07/2026 mentionnée comme deadline de décision, aucune confirmation de tenue ou d'issue depuis → [[2026-07-10 - Suivi Négociation InfaTech.md]]
- **Tamer Hanna** — CTO CA Egypt, interlocuteur technique principal, conteste activement le sizing → probablement influenceur clé côté budget mais son rôle exact dans l'approbation finale n'est pas confirmé
- Le compte-plan groupe listait "Tamer Anna (CTO)" comme EB à confirmer — nom corrigé (Tamer Hanna), statut toujours ⚠️ non confirmé
- **Kajib/Kaza** (niveau groupe CA) ont transmis une recommandation Starburst mais **n'ont plus de levier** sur la décision opérationnelle CAE → [[2026-07-10 - Suivi Négociation InfaTech.md]]

---

## Decision Criteria

**Techniques (actés, non re-compétitifs) :**
- Stack **mandatory** imposée par l'entité groupe Kajib : Starburst, MinIO, Iceberg, Spark ("Flexible Lakehouse") → [[2026-03-11 CA Egypt Call for tender.md]]
- Architecture médaillon, containerisation (OpenShift), streaming (Kafka) — jugée par Gilles Barthe "quasi copie" du standard CAGIP → [[2026-05-19 - CA Egypt RFP Debrief Infatech Boussma.md]]
- Déploiement on-prem, air-gapped, data residency requise (régulation **CBE/PDPL** Égypte) → [[2026-09-03 - Cluster Sizing Recommendation (Revised).md]]
- Horizon plateforme : 8 ans, technologies "modernes et éprouvées" plutôt que compétences Informatica en voie de raréfaction (argument de Gilles) → [[2026-05-19 - CA Egypt RFP Debrief Infatech Boussma.md]]

**Commerciaux :**
- Démarrage **progressif/petit** avec visibilité budgétaire 3 ans — priorité explicite du client (Ahmed Talaat, réunion du 31/08) → [[2026-08-31 - CA Egypt - Revue Sizing Starburst.md]]
- Sizing perçu comme le driver dominant du TCO (licence + infra couplées au vCPU) → sensibilité prix très forte sur ce point précis
- Présence locale du partenaire d'implémentation (support MCO on-site) — favorise InfaTech (Le Caire) vs IDC (Dubaï) → [[2026-07-02 - CA Egypt OF Comparatif IDC vs InfaTech.md]]

---

## Decision Process

| Étape | Date | Statut |
|---|---|---|
| RFP lancé (Kajib mandate) | Mars 2026 | ✅ Complété |
| Présentations partenaires (Infatech, Boussma, Cloudera) | Mai 2026 | ✅ Infatech favori technique, Cloudera éliminé |
| Décision de shortlist partenaire | Juin–Juillet 2026 (comités été) | ✅ InfaTech confirmé favori (moins cher + local) |
| OFs envoyés (IDC + InfaTech, mêmes specs) | 25 juin 2026 | ✅ Expirés 31 juillet 2026 |
| Négociation coûts InfaTech (rounds 1→4) | Juillet 2026 | 🟡 1er round ~$2.2M vs budget ~$1.4-1.5M |
| Comité CZ (validation finale partenaire) | 27 juillet 2026 | ⚠️ Non confirmé depuis — aucune trace de signature |
| Remise en cause sizing par CAE | 31 août 2026 | ✅ Malentendu clarifié (périmètre data lake) |
| Questionnaire de sizing révisé envoyé | 31 août 2026 | ✅ |
| Réponses CAE reçues | 03 septembre 2026 | ✅ (v1.2, Tamer Hanna + équipe technique) |
| Sizing révisé livré (352 vCPU Y1) | 03 septembre 2026 | ✅ |
| Recalcul ROI CAE + nouveau calendrier décision | — | ⚠️ **En attente** — pas de date communiquée, Mohamed Hassan (chef de projet) doit la partager |

Instance de décision : **comité CZ** côté banque CAE — décision **opérationnelle locale**, la recommandation groupe (Kajib/Kaza) n'a pas de pouvoir de décision sur ce point → [[2026-07-10 - Suivi Négociation InfaTech.md]]

---

## Paper Process

- Contrat **indirect** via partenaire intégrateur **InfaTech** (Partner Agreement Starburst signé le 10 mars 2026) — pas de contrat direct Starburst ↔ CAE
- Flux attendu : Décision CAE → PO CAE→InfaTech (2-3 semaines) → PO InfaTech→Starburst (3-5 jours) → [[2026-07-10 - Suivi Négociation InfaTech.md]]
- ⚠️ Structure organisationnelle CA Egypt non clarifiée dans le groupe (rattachement CASA ou BPI ?) — impact potentiel sur le véhicule contractuel
- Contraintes légales : conformité **CBE** (Central Bank of Egypt) + **PDPL** (Personal Data Protection Law égyptienne), data residency on-prem obligatoire → [[2026-09-03 - Cluster Sizing Recommendation (Revised).md]]
- Aucun bon de commande signé à ce jour (dernière trace : négociation coût mi-2026, puis gel sur remise en cause sizing)

---

## Identify Pain

1. **Mandat groupe non négociable** : CAE doit adopter la Flexible Lakehouse (Starburst/MinIO/Iceberg/Spark) imposée par l'entité transversale CGIP — pas de marge de choix technologique, mais le **coût** reste un point de friction actif
2. **Entité récemment acquise, legacy Informatica** : compétences internes actuelles orientées ETL classique, besoin de monter en compétence sur une stack moderne avant que ces compétences deviennent rares sur un horizon 8 ans → [[2026-05-19 - CA Egypt RFP Debrief Infatech Boussma.md]]
3. **Engagement CEO non négociable** : le projet doit être clôturé au 1er janvier 2028 (engagement pris par la banque) — toute dérive de calendrier (sizing, ROI) met cette échéance sous tension → [[2026-07-10 - Suivi Négociation InfaTech.md]]
4. **ROI fragilisé par l'incertitude de sizing** : Tamer Hanna bloque tant que le calcul de ROI n'est pas refait sur un sizing stabilisé — pain explicitement déclaré par le client lui-même → [[2026-08-31 - CA Egypt - Revue Sizing Starburst.md]]
5. **Volonté de démarrage progressif** vs sizing initialement perçu comme surdimensionné — tension entre gouvernance groupe (stack imposée) et contrainte budgétaire locale

---

## Champion

⚠️ **Aucun champion confirmé identifié côté CAE.** Le contact technique principal est actuellement en posture de contestation (sizing), pas de sponsorship actif.

| Nom | Entité | Rôle | Statut |
|---|---|---|---|
| Tamer Hanna | CAE | CTO | Interlocuteur technique clé — actuellement en position de challenge sur le coût/sizing, pas un champion actif |
| Ahmed Talaat | CAE | Contact projet | Facilitateur (transmission questionnaire, coordination), rôle de sponsorship non établi |
| Mohamed Hassan | CAE | Chef de projet | Pilote le calendrier, rôle de sponsorship non établi |
| Gilles Barthe | CAGIP (groupe) | Lead FLH | Soutient Starburst au niveau groupe mais **n'est pas dans le comité de décision CAE** (DBI) → [[2026-05-19 - CA Egypt RFP Debrief Infatech Boussma.md]] |
| Kajib/Kaza | Groupe | Recommandation transversale | A recommandé Starburst mais **sans levier** sur la décision opérationnelle CAE |

**Action à considérer** : identifier un sponsor interne CAE motivé (au-delà du contact technique/projet) — aucun signal actuel dans les notes.

---

## Competition

**Concurrence produit (tranchée à date) :**

| Concurrent | Statut | Contexte |
|---|---|---|
| Denodo + Informatica (via Boussma, SSII locale égyptienne) | ❌ Éliminé au stade RFP (mai 2026) | Jugé "plateforme qu'on aurait pu voir il y a 4-5 ans" (Gilles Barthe) |
| Cloudera | ❌ Éliminé rapidement | Contrat groupe en extinction, non adapté à un choix 8 ans |

**Concurrence partenaire d'implémentation (produit Starburst identique des deux côtés) :**

| Partenaire | Statut | Différenciateur |
|---|---|---|
| InfaTech | ✅ Favori (technique + commercial) | Moins cher ($520 vs $560/vCPU), présence locale Égypte, stack alignée groupe |
| IDC Solutions | 🟡 Toujours en lice sur le papier, aucune actualité récente | Basé Dubaï, plus cher, pas de retour depuis juillet 2026 |

⚠️ Le compte-plan groupe mentionne également **Dremio** comme concurrent CAE ("déjà déployé à Personal Finance via Infatechs") — non retrouvé dans les notes spécifiques CAE consultées ici, à vérifier avant de le réutiliser dans un support client.

---

## Synthèse — Gaps prioritaires

1. **Economic Buyer non nommé** — qui signe réellement le PO côté CAE (comité CZ = quel décideur individuel) ?
2. **Aucun champion actif** — le contact le plus engagé (Tamer Hanna) est en posture de challenge, pas de sponsorship
3. **Calendrier de décision suspendu** — en attente du recalcul ROI CAE, pas de date communiquée
4. **Structure contractuelle CAE** (rattachement CASA/BPI) non clarifiée
