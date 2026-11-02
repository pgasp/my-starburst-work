# Research Brief — CNAM
_Généré le : 2026-05-12_

## Synthèse rapide
CNAM est un client actif en phase d'adoption intensive ($89K ARR, contrat fév. 2026–jan. 2029) avec 5 projets en parallèle. Le déploiement DMEX est bloqué par un certificat Kerberos — c'est le chemin critique pour débloquer Cyclades et la production juin. La pression court terme est l'atelier Iceberg prod avec Clément (aujourd'hui 12 mai à 14h30) et la finalisation du deal services (~$44,6K) dont l'OF est encore en attente.

---

## Statut SFDC

| Champ | Valeur |
|---|---|
| **Statut** | ✅ Abonnement actif |
| **ARR** | $89,280 |
| **TCV** | $267,840 |
| **Renouvellement** | Jan. 2029 |
| **Produit évalué** | SEP on-prem (OpenShift) |
| **Dernière réunion** | 2026-05-11 |
| **AE** | Thierry Salmon-Legagneur |

> Opportunité services ouverte : [CNAM - Services](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000QpE5BYAV/view) — ~$44,6K TCV, S4 Negotiate & Close. SOW signé reçu 5 mai — OF partenaire encore en attente.
> Opportunité expansion : [CNAM - Chaine de traitement Data by Inetum](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000GCuI9YAL/view) — S2 Scope, data federation / Data Products.

---

## Contacts clés

| Nom | Rôle | Notes |
|---|---|---|
| **Clément Grisel** | Chef de Projet MOE | Contact opérationnel principal — atelier Iceberg prod 12 mai 14h30 |
| **Stéphane Henry** | Responsable Applications | Owner DMEX / Kerberos — chemin critique prod |
| **Alexandre Douillet** | Architecte SI | Core Data / Catalog / Polaris — doit fournir les docs architecture |
| **Mickael Lechapelier** | Manager Opérationnel | Présent aux points bi-mensuels |
| **Stéphane Monlibert** | Architecte Technique | — |
| **Cédric Closier** | — | Circuit services / SOW |
| **Olivier Lafrosse** | — | Validation Core Data strategy |
| **Cécile Favre** | — | Matisse project |
| **Antonio** | VDD Team Lead | Iceberg prototype juin |
| Christian Berger | Équipe technique | Ateliers Iceberg/spilling |
| Lucie Canuet | Project Manager Starburst | Mission services / onboarding |
| Thierry Salmon-Legagneur | AE Starburst | Account Owner |
| Pascal Gasp | SA Starburst | — |

---

## Ce qu'on sait (interne)

### Appels récents (Chorus)

- **2026-05-11** — Point bi-mensuel (Thierry, Pascal, Stéphane Henry, Alexandre, Mickael, Cédric + équipe CNAM/Evreux) :
  - DMEX bloqué par certificat Kerberos — Stéphane Henry suit la régénération, cible résolution semaine prochaine
  - VDD team : session Pascal + Antonio réussie — use case file ingestion Spark/Python/SQL, prototype Iceberg planifié début juin (après signature contrat services)
  - Core Data : 2 scénarios présentés (Reverse depuis data marts vs Traditional depuis sources) — validation par Laurence Ouvray, Claire Lecourtier, Christophe Béchmy requise avant comité architecture du 7 juillet
  - Cyclades : remplacement MEPS par Starburst — dépend du go DMEX
  - Matisse : Philippe Blanc (manager Erasme) veut accéder aux données Matisse dans Erasme sans déplacement — use case virtualisation Starburst
  - SNDS/SNIRAM : projet de séparation validé, démarrage septembre 2026
  - Contrat services : signature encore en attente (OF partenaire)

- **2026-04-30** — Workshop Day (2 sessions) : démo AIDA sur données fraude transport — 20 min pour déployer les Data Products. Décisions actées : architecture décentralisée obligatoire, Data Products prérequis à l'IA.

### Activité CRM (SFDC via Glean)

- 5 mai 2026 : SOW services signé reçu — OF partenaire encore en attente (incohérences SKU PS-Architecture, taux horaire 255$ vs 300$, conditions facturation à résoudre)
- Onboarding ralenti : disponibilités limitées côté CNAM + blocage Kerberos DMEX

### Actions ouvertes

- [ ] **Pascal** — Atelier Iceberg prod avec Clément Grisel + Christian (aujourd'hui 12 mai, 14h30) 🔴
- [ ] **Pascal** — Follow up Antonio : CR VDD + documentation scripts + coordination prototype Iceberg juin 🔴
- [ ] **Thierry** — Envoyer lien inscription User Club 9 juin à l'équipe CNAM 🔴
- [ ] **Thierry** — Contacter Olivier Lafrosse : validation stratégie Core Data 🟡
- [ ] **Thierry** — Email Cécile Favre : statut projet Matisse + intégration Starburst 🟡
- [ ] **Alexandre** — Fournir docs Starburst Catalog et Polaris à Starburst 🟡
- [ ] **Stéphane Henry** — Update certificat DMEX + informer équipe quand déploiement terminé (Cyclades) 🟡
- [ ] **Pascal + Thierry** — Finaliser OF services (lever les incohérences contractuelles) 🟡

---

## Projets actifs

| Projet | Statut | Contact | Échéance |
|---|---|---|---|
| **DMEX déploiement** | 🔴 Bloqué Kerberos | Stéphane Henry | Semaine du 18 mai |
| **Atelier Iceberg prod** | 🔴 Aujourd'hui | Clément Grisel | 12 mai 14h30 |
| **Services deal** | 🔴 OF en attente | Cédric Closier | ASAP |
| **VDD / prototype Iceberg** | 🟡 Après contrat services | Antonio | Début juin |
| **Core Data strategy** | 🟡 Validation management | Olivier Lafrosse | Avant 7 juillet |
| **Cyclades** | 🟡 Dépend DMEX | Alexandre | Après DMEX |
| **Matisse** | 🟡 À qualifier | Cécile Favre | — |
| **SNDS/SNIRAM séparation** | 📋 Validé | — | Sept. 2026 |
| **Chaine Data by Inetum** | 🟡 S2 Scope | Inetum | — |

---

## Intel externe (Web)

*Web search non effectuée — compte public sector (CNAM).*

---

## Signaux de qualification

| Signal | Statut |
|---|---|
| Budget identifié | ✅ Contrat actif $89K + services $44,6K en négociation |
| Champion technique | ✅ Clément Grisel, Stéphane Henry, Alexandre Douillet |
| Cas d'usage défini | ✅ DMEX, VDD/Iceberg, Core Data, Cyclades, Matisse, SNDS |
| Timeline | ✅ Prod juin 2026, comité archi juillet, SNDS sept. |
| Compétition | Inetum (partenaire), Devoteam/Sopra (Core Data), SAS (legacy DEMEX) |

---

## Prochaine action recommandée

**Action :** Livrer l'atelier Iceberg prod avec Clément + Christian — configuration Iceberg en production sur OpenShift
**Avec :** Clément Grisel, Christian Berger
**Accroche :** Débloqueur direct pour le prototype VDD juin et la confiance de l'équipe technique sur la prod.

> Parallèle urgent : débloquer l'OF services avec Cédric — sans signature, le prototype VDD juin ne peut pas démarrer officiellement.

---

## Sources

- Fiche locale : `CNAM.md` + `synthese_archi_cnam_starburst.md`
- Notes de réunion : 2026-05-11, 2026-04-30 (Workshop)
- Glean Chorus : Point bi-mensuel 11 mai 2026, onboarding status
- Glean SFDC : opportunités Services, Inetum, Renewal
- Glean Gmail : Configuration Iceberg prod (12 mai), SOW services
