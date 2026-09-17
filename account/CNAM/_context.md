# CNAM — Context
_Consolidé : 2026-08-06 — màj post-CSP POC_

## Pipeline
- **Statut** : ✅ Abonnement actif + POC en cours (fédération SNIIRAM — projet CoeurDATA) → [[CNAM.md]]
- **ARR** : $100,000 → [[CNAM.md]]
- **Fin contrat** : 31 jan. 2029 → [[CNAM.md]]
- **SFDC** : [CNAM - Matis project](https://starburstdata.lightning.force.com/lightning/r/Opportunity/006VK00000VdXFiYAN/view) — Stage S2-Scope, Close Nov 2026, Best Case, FY2027 Q4 (projet Matis, distinct du POC CoeurDATA ci-dessous → confirmé kickoff 2026-08-28)

## CoeurDATA — cluster Bigdata (socle production)
- **Architecture Assessment (PS, Ravidhu Dissanayake)** : livrable principal, juillet 2026, SEP 477-e.1 — verdict : capacité de calcul suffisante, problème = partitionnement non aligné (`ID_MIAM`) + absence stats + scans complets ; risque structurel n°1 = PostgreSQL partagé sans HA/backup → [[2026-08-31 - CoeurDATA - Architecture Assessment (PS).md]]
- **Revue des usages (annexe)** : 1252 requêtes analysées (800j, 20 users) : SELECT * 50,2%, sans WHERE 69%, amplification scans ~404x → [[2026-08-31 - CoeurDATA - Revue des usages cluster Bigdata (PS).md]]
- **Usages actuels** : exploration GRC4 sur tables VGRC_BCMI + BNTSA (requêtes ciblées) ; roadmap : DataVis (ouverture métier), GRC2/GeoLoc (multi-sources)
- **Warp Speed non inclus dans la licence actuelle** — upsell potentiel si trajectoire DataVis confirmée (nécessite aussi du NVMe local, cluster actuellement en SSD vSAN)
- **Le POC fédération SNIIRAM (ci-dessous) est un cas d'usage parmi d'autres sur ce socle CoeurDATA**, pas l'ensemble du périmètre

## POC CoeurDATA (fédération SNIIRAM) — statut au 2026-08-05
- **Objectif** : fédération cross-silos Oracle (Évreux I4XVR1 + Dijon IDMM42ZP) sans mouvement de données
- **4 requêtes SQL** fournies par Emilie Letullier — réécrites pour Trino (`POC-Trino-Rewritten.sql`)
- **Comptes service** : Évreux ✅ créé / Dijon ✅ créé (expiration 30/09 → à prolonger 30/11 par Olivier Calis)
- **Réseau** : DDS Évreux ✅ ouverte / Dijon ❌ en attente (Stéphane Roussel — congé)
- **MEP** gelée jusqu'au 18 août
- **Habilitations** (Joyce Lambert) : 6 semaines de retard — débutera début sept., finira 11 sept.
  - Step 1 : masking colonnes hors périmètre requêtes Emilie
  - Step 2 : atelier exploratoire élargi avec Emilie + Sécu
- **PS handover** : Pascal → Ravidhu Dissanayake (7 août)

## Projet Matis — kickoff 2026-08-28 (distinct du POC CoeurDATA)
- **Objectif** : accès Starburst aux données Matis (invalidité/EGI, très sensibles), en remplacement du TSE+SQL Developer actuel (~10 users) → cible 180-300+ users → [[2026-08-28 - Cadrage Projet Matis.md]]
- **Infra validée (Scénario 4, 31/07/2026)** : Cluster Starburst dédié + S3 dédié EDSM, sur OpenShift Prod hors SNDS existant (pas d'OpenShift dédié) → [[2026-08-28 - Cadrage Projet Matis.md]]
- **Habilitations** : implémenter un Starburst Group Provider s'appuyant sur le SSO Passeport (CNAM) pour éviter ~400 groupes AD — à creuser avec équipe SSO/AD (Stéphane Monlibert à organiser)
- **Estimation effort Group Provider** : 9-16 j/h (base doc `ServicesPasseport-v1.7.docx`) — inconnue majeure : auth cliente API Passeport non documentée → [[2026-08-31 - Matis Group Provider - Estimation Effort.md]]
- **Déploiement visé** : 2027
- **Prochain point** : mercredi 2 sept. 14h-15h — "CNAM Matis sizing" avec Jean-Luc Cervantes (architecte CNAM)
- **Nouveaux contacts** : Jean-Luc Cervantes (architecte), Fatima El Mountasser, Cecile Favre, Elodie Orsini, Geoffroy Virgili, Guillaume Lenoble, Kader Kassed (Évreux)

## Calendrier POC révisé (CSP 2026-08-05)
| Jalon | Date |
|---|---|
| Atelier Starburst | 10 août 16h |
| DDS Dijon | Fin septembre |
| Env. technique disponible | 28 septembre |
| Exécution tests | 28 sept → 9 oct |
| Ouverture métier DIDD | ~26 octobre |
| Résultats / partage | Mi-novembre |
| Prochain CSP | 12 août |

## Dernière interaction
- 2026-08-05 — [[2026-08-05 - Comite Suivi Pilotage POC.md]]
- "Planning décalé 6 semaines (Joyce). Env. technique 28 sept. Tests jusqu'au 9 oct. Ouverture métier 26 oct."

## Open Action Items (post-CSP 2026-08-05)
- [ ] **Olivier Calis** — Prolonger expiration compte service Dijon : 30/09 → 30/11 → [[2026-08-05 - Comite Suivi Pilotage POC.md]]
- [ ] **Olivier Calis** — Envoyer invitation atelier 10 août 16h (inclure Ravidhu) → [[2026-08-05 - Comite Suivi Pilotage POC.md]]
- [ ] **Laurence Auvray** — Volumétrie Dijon (VACT, VPRN_BDO, VPRA, VPIJ) → [[2026-08-05 - Comite Suivi Pilotage POC.md]]
- [ ] **Yannick Rousset** — Compléter matrice plan de test (technique / perf / fonctionnel) → [[2026-08-05 - Comite Suivi Pilotage POC.md]]
- [ ] **Joyce Lambert** — (début sept.) Step 1 : masking colonnes hors périmètre requêtes Emilie → [[2026-08-05 - Comite Suivi Pilotage POC.md]]
- [ ] **Stéphane Roussel** — (retour congé) Stratégie accès réseau Dijon : IP fixe / firewall / bounce server → [[2026-08-05 - Comite Suivi Pilotage POC.md]]
- [x] **Pascal** — Envoyer audit colonnes/tables à Laurence → FAIT (`CNAM-POC-Colonnes-Requises.md`)

## Contacts clés
- **Olivier Calis** — olivier.calis@assurance-maladie.fr — admin Starburst CNAM
- **Joyce Lambert** — habilitations Starburst (rôles, masking, RLS)
- **Laurence Auvray** — laurence.auvray@assurance-maladie.fr — périmètre fonctionnel, requêtes
- **Emilie Letullier** — emilie.letullier2@assurance-maladie.fr — expert fonctionnel DIDD (rédige les requêtes SQL)
- **Stéphane Roussel** — réseau / accès (en congé)
- **Clément Grisel** — coordination POC (en congé)
- **Stéphane Molibert** — stephane.monlibert@assurance-maladie.fr — infrastructure (Spark, Catalog, S3)

## Contexte technique
- Workshop livré 30 avril 2026 — démo AIDA sur données fraude transport → [[CNAM.md]]
- Décisions clés : architecture décentralisée obligatoire, Data Products prérequis IA → [[CNAM.md]]
- Sujet SSO : automatisation RLS/masking, mapping profils Lemon → Starburst, LDAP → [[2026-06-24 CNAM Matis - Automatisation.md]]
- Architecture cœur data : [[synthese_archi_cnam_starburst.md]]
- Architecture Assessment : 90% finalisé (Ravidhu) — restitution semaine 7 juillet avec Antonio + architectes → [[2026-07-02 CNAM - Point Suivi PS - Assessment et Transfert Competences.md]]
- Usage Partner Review : enveloppe 40h — ~12h consommées (semaine 23 juin) — atelier complémentaire à planifier → [[2026-07-02 CNAM - Point Suivi PS - Assessment et Transfert Competences.md]]
- Transfert de compétences (demande Antonio) : scope à définir avec équipe BDD — imputation Service Credits (80 crédits) → [[2026-07-02 CNAM - Point Suivi PS - Assessment et Transfert Competences.md]]
- Projet Matis/HM Meps : cadrage en cours — intégration Demex envisagée — sécurité données + extension workers à anticiper → [[2026-07-02 CNAM - Point Suivi PS - Assessment et Transfert Competences.md]]

## Fichiers POC (poc/coeurdata/) — projet CoeurDATA
- `CNAM-POC-Homerun.md` — statut POC pour Homerun (EN)
- `CNAM-POC-Starburst-Aug2026.pdf` / `.docx` — document POC client
- `CNAM-POC-Colonnes-Requises.md` — colonnes par table + volumétrie (envoyé à Laurence)
- `queries/POC-Trino-Rewritten.sql` — 4 requêtes réécrites Trino

## Fichiers récents (30j)
[[2026-08-05 - Comite Suivi Pilotage POC.md]], [[2026-07-29 - POC Kickoff Architecture.md]]
