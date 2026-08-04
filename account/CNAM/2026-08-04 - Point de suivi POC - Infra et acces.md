**Attendees:**
- Cédric Closier — CNAM / Évreux
- Joyce Lambert — CNAM / Évreux
- Laurence Auvray — CNAM / Paris
- Stéphane Henry — CNAM / Évreux
- Stéphane Monlibert — CNAM / Évreux
- Pascal Gasp — Starburst, SE

**Action Items:**
- Stéphane (CNAM) à confirmer instance Dijon (IDMM42ZP) avec Greta Caron avant ouverture DDS
- CNAM à ouvrir DDS flux Big Data → Dijon (Emmanuel Chevassu, RSS Dijon, via GDI)
- Laurence Auvray à partager le périmètre POC post-réunion (matrice tests Christophe + requêtes expert fonctionnel)
- Joyce Lambert à préparer la configuration des habilitations Starburst (workspace, rôles, RLS, masquage) — dès prérequis disponibles
- Pascal à faire le transfer avec Ravidhu (PS) le 7 août (déjà planifié)

**Meeting Summary:**
- Décision acte : **pas de Kerberos pour le POC** → 2 comptes de service (user/password), un par site (Évreux + Dijon), sécurité au niveau Oracle + RLS Starburst si besoin
- Compte Sniram Évreux créé ✅ — Connect String Dijon (IDMM42ZP) : demande faite par Christophe à Greta Caron, statut inconnu
- DDS flux Big Data → Évreux ouverte par Clément ✅ — DDS flux Big Data → Dijon : à créer via GDI (Emmanuel Chevassu)
- Dijon : pas d'OpenShift confirmé → bare metal Starburst si déploiement local nécessaire ; flux réseau historiquement ouverts mais à reconfirmer (restrictions firewall possibles)
- Joyce bloquée sur config habilitations Starburst : prérequis (droits périmètre POC) non encore disponibles — à débloquer en lien avec le cahier des charges
- Périmètre POC : matrice de tests (Christophe) + requêtes expert fonctionnel → Laurence envoie à l'issue de la réunion
- Pascal rappelle que l'architecture cible reste Starburst local sur chaque site (Évreux + Dijon) pour éviter le transit de données, même si le POC se fera en centralisé

*(Transcript partiel — nombreuses interventions [You] non transcrites, remplacées par "Sous-titrage Société Radio-Canada")*

---------

# Point de suivi POC CNAM — Infrastructure et accès

Mardi, 04 Aug 26

## Authentification — Décision : comptes de service

Kerberos écarté pour le POC : historique de complexité sur DEMEX et projets précédents, et cohérence cross-site (token valable Évreux + Dijon) trop risquée à cadrer rapidement.

**Décision retenue :** 2 comptes de service, un par site (Évreux / Dijon), auth user/password. Sécurité appliquée au niveau Oracle (périmètre tables autorisées), complétée par RLS Starburst si besoin. Starburst termine l'authentification côté plateforme.

## État des actions infrastructure

| Action | Statut | Responsable |
|---|---|---|
| Compte Sniram Évreux | ✅ Créé | CNAM Évreux |
| Connect String Dijon (IDMM42ZP) | ⏳ Demande faite à Greta Caron par Christophe | CNAM Dijon |
| DDS flux Big Data → Évreux | ✅ Ouverte (Clément) | CNAM |
| DDS flux Big Data → Dijon | ❌ À ouvrir | Emmanuel Chevassu (RSS Dijon, GDI) |
| Config habilitations Starburst (Joyce) | ⏳ Bloqué sur prérequis | Joyce Lambert |

## Instances Oracle identifiées

- **Évreux (Sniram) :** `I4XVR1`
- **Dijon (validation) :** `IDMM42ZP` — à confirmer avec Greta Caron avant ouverture DDS

## Infrastructure Dijon

Dijon ne dispose pas d'OpenShift → si un déploiement Starburst local côté Dijon est nécessaire, ce sera du bare metal. Les flux réseau entrant/sortant Dijon sont historiquement ouverts, mais une période de restriction firewall a existé ("log 6 mois, on ferme ce qui n'apparaît pas"). À reconfirmer avec Emmanuel Chevassu (RSS Dijon).

## Périmètre POC et habilitations Joyce

Christophe a produit une matrice de tests ; une experte fonctionnelle a écrit les requêtes cibles. Laurence Auvray partage le document de périmètre à l'issue de la réunion. Joyce en a besoin pour définir les schémas cibles (I4XVR1 + IDMM42ZP) et configurer les droits Starburst.

## Architecture cible (rappel Pascal)

L'architecture idéale reste : un Starburst par site (Évreux + Dijon), authentifications locales, pushdown sur chaque source, join des résultats réduits. Le POC ne teste pas cette architecture — il valide la fédération cross-silos dans une configuration centralisée.
