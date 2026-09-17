# POC CNAM — Architecture & Performance

## Objectif

Valider la capacité de Starburst à croiser des données entre deux silos Oracle distants (Évreux + Dijon) et observer les performances (temps de réponse, points de contention).

## Statut : En cours — Prérequis infra en cours de finalisation

## Assets reçus de Laurence Auvray (04/08/2026)

| Fichier                                                         | Description                                                               |
| --------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `DIDD-DATA-084-NT-V0.2 - Cahier-Recette-Tech-POC Starbust.xlsx` | Cahier de recette technique (DIDD-DATA-084-NT-V0.2) — plan de test 16 cas |
| `queries/POC 0- Croisement SNIIRAM et SIAM Erasme .sql`         | 4 requêtes SQL de croisement SNIIRAM ↔ Erasme                             |

## Instances Oracle

| Site | Instance | Statut accès |
|---|---|---|
| Évreux (Sniram) | `I4XVR1` | ✅ Compte créé |
| Dijon (validation) | `IDMM42ZP` | ⏳ Connect String à confirmer (Greta Caron) |

## Authentification

- **Approche POC :** 2 comptes de service (user/password), un par site
- Sécurité : périmètre tables défini au niveau Oracle + RLS Starburst si besoin
- Kerberos écarté pour le POC (complexité cross-site)

## Flux réseau

| Flux | Statut |
|---|---|
| Big Data → Évreux | ✅ DDS ouverte (Clément) |
| Big Data → Dijon | ❌ DDS à ouvrir — Emmanuel Chevassu (RSS Dijon, GDI) |

## Contacts

| Nom | Rôle |
|---|---|
| Joyce Lambert | Config habilitations Starburst |
| Stéphane Monlibert | Coordination infra |
| Stéphane Henry | Évreux |
| Cédric Closier | Évreux |
| Laurence Auvray | Périmètre fonctionnel, cas d'usage |
| Clément Grisel | En congé — a transmis les éléments |
| Greta Caron | Dijon — Connect String |
| Emmanuel Chevassu | RSS Dijon — flux réseau |
| Ravidhu (PS) | Starburst PS — coverage dès le 6 août |
| Pascal Gasp | Starburst SE — transfer Ravidhu le 7 août |

## Structure du dossier

```
poc/
├── README.md          # ce fichier — statut + contacts
├── config/            # configurations Starburst (catalog YAML, Helm values)
├── queries/           # requêtes SQL du périmètre POC (matrice tests)
└── scripts/           # scripts de test connectivité Oracle
```

## Périmètre fonctionnel POC — Requêtes SQL

Fichier : `queries/POC 0- Croisement SNIIRAM et SIAM Erasme .sql`

**Croisement : SNIIRAM (Évreux / I4XVR1) ↔ Erasme Régional SIAM (Dijon / IDMM42ZP)**

| # | Tables Évreux (SNIIRAM) | Vues Dijon (Erasme) | Sujet |
|---|---|---|---|
| 1 | `DA_PRA_R` | `VACT` | Actes liquidés par praticien (MG + pédiatrie, janv. 2017) |
| 2 | `RF_PFS_R` | `VPRN_BDO` | Prescriptions de repos — durée moyenne par N° RPPS |
| 3 | `RF_PFS_R` | `VPRA` | Cabinet principal + N° RPPS + classe d'âge PS |
| 4 | `RF_PSC_R` | `VPIJ` | Montant IJ remboursé par N° RPPS titulaire/collaborateur |

**Points d'attention pour Starburst (Trino SQL) :**
- `NVL(x, y)` → `COALESCE(x, y)` (non supporté nativement en Trino)
- Concaténation `||` : OK en Trino
- `AVG(date_fin - date_debut)` : à valider selon type Oracle date → `DATE_DIFF` Trino si nécessaire
- Jointure cross-instance : `DA_PRA_R` (catalog Évreux) JOIN `VACT` (catalog Dijon) — nécessite deux catalogs Oracle configurés

## Plan de test — Cahier de recette (DIDD-DATA-084-NT-V0.2)

**Profils testeurs :** DataScientist (DS) et DataIngénieur (DI) — testeur DIDD

### Phase 1 — Sans vues matérialisées

| ID | Priorité | Module | Cas de test |
|---|---|---|---|
| CTDOC-001 | Facultatif | Documents | Vérifier présence Note Technique et Fonctionnelle |
| CTTECH-001 | Obligatoire | Accès | DS : connexion Starburst + voir DB Erasme + SNIIRAM |
| CTTECH-002 | Obligatoire | Accès | DI : connexion Starburst + voir DB Erasme + SNIIRAM |
| CTTECH-003 | Obligatoire | Accès | DS : SELECT simple sur 3 tables Erasme + 3 tables SNIIRAM |
| CTTECH-004 | Obligatoire | Performance | DS : mesurer temps d'accès aux tables |
| CTTECH-005 | Obligatoire | Accès | DI : SELECT simple sur 3 tables Erasme + 3 tables SNIIRAM |
| CTTECH-006 | Obligatoire | Exploration | DS : lancer 3 requêtes cross-DB, vérifier résultat + temps de traitement |
| CTTECH-007 | Obligatoire | Performance | DS : croisement intra-DB (requête simple + complexe) + temps de traitement |
| CTTECH-008 | Obligatoire | Exploration | DI : lancer 3 requêtes cross-DB, vérifier résultat |

### Phase 2 — Avec vues matérialisées

| ID | Priorité | Module | Cas de test |
|---|---|---|---|
| CTTECH-009 | Obligatoire | Performance | Mesurer temps de création VM sur 2 grandes tables Erasme + 2 SNIIRAM |
| CTTECH-010 | Obligatoire | Accès | DS : SELECT simple sur 2 VM Erasme + 2 VM SNIIRAM |
| CTTECH-007 | Obligatoire | Performance | DS : croisement intra-DB avec VM (simple + complexe) + temps de traitement |
| CTTECH-011 | Obligatoire | Accès | DI : SELECT simple sur 2 VM Erasme + 2 VM SNIIRAM |
| CTTECH-012 | Obligatoire | Exploration | DS : croiser données 2 DB avec VM + temps de traitement |
| CTTECH-013 | Obligatoire | Exploration | DI : croiser données 2 DB avec VM, vérifier résultat |

> **Note :** liste des tables à préciser (les cas de test mentionnent "X tables" — à renseigner avec Joyce une fois les prérequis d'accès disponibles)

## Notes de réunion associées

- [[2026-07-29 - Cadrage POC Architecture et Performance]]
- [[2026-08-04 - Point de suivi POC - Infra et acces]]
