**Attendees:**
- Pascal Gasp — Starburst, SA
- Thierry Salmon-Legagneur — Starburst, AE
- Clément Boulay — Sopra Steria, intégrateur partenaire
- Nicolas Lesueur — iMSA, infra/ops

**Action Items:**
- Pascal to envoyer invite à Clément pour debug Informix (session juillet 3 matin)
- Pascal to confirmer disponibilité consultant Kerberos Starburst pour atelier CDP jeudi 10 juillet 10h-12h
- Nicolas to créer compte de service dédié + keytab Kerberos pour accès HMS/HDFS (document architecture fourni par Pascal)
- Nicolas to notifier Pascal dès activation de l'endpoint Ozone
- Nicolas to inviter les personnes infra CDP concernées à l'atelier du 10 juillet
- Clément to résoudre erreur connecteur Informix (avec support Pascal session demain matin)

**Meeting Summary:**
- Connexions S3 + catalogue Starburst opérationnels — travaillés la semaine dernière par Clément + Pascal
- Informix : Clément a commencé la connexion, petits soucis techniques en cours — compte service read-only créé par Nicolas sur toute la base
- DNS/TLS : HTTP fonctionnel ; certificat HTTPS auto-signé utilisé pour avancer — certificat réel en attente côté Nicolas
- Flux réseau tous ouverts — aucune nouvelle demande nécessaire
- Atelier HMS/Kerberos/CDP planifié jeudi 10 juillet 10h-12h (2 sessions de 3-4h, consultant Kerberos Starburst anglophone, invite envoyée par Pascal)
- Compétition : Dremio est revenu dans la boucle — 3 solutions désormais "dans un mouchoir de poche" (Starburst, Dremio, Nodo/Denodo) ; POCs Dremio + Nodo prévus sept-oct 2026

*(No Chorus recording — sync Teams interne)*

---------

# iMSA POC — Synchro avancement connexions

Mercredi, 02 Jul 26

## Statut des connexions

| Composant | Statut | Détail |
|---|---|---|
| S3 + catalogue Starburst | ✅ Opérationnel | Configuré la semaine dernière — Clément + Pascal |
| Informix (generic-jdbc) | 🟡 En cours | Petits soucis techniques — compte service read-only créé par Nicolas |
| DNS/TLS | 🟡 Partiel | HTTP OK ; HTTPS auto-signé utilisé ; certificat réel en attente (Nicolas) |
| Réseau | ✅ OK | Tous les flux ouverts — aucune demande supplémentaire |
| HMS / CDP / Kerberos | 🔴 À traiter | Atelier dédié planifié 10 juillet — keytab + compte service nécessaires |
| Ozone/HDFS | 🔴 En attente | Endpoint pas encore activé — Nicolas notifiera Pascal à l'activation |

## Informix — Déblocage

- Clément a commencé la connexion Informix → Starburst. Erreur technique en cours.
- Nicolas a créé un compte de service avec accès lecture sur toute la base Informix.
- Session de debug planifiée le 3 juillet matin entre Pascal et Clément pour résoudre l'erreur.
- Use case cible : application **AIEL** — 7 tables Informix, mises à jour nocturnes (batch). Un compte Starburst dédié pour AIEL sera créé une fois Informix opérationnel.

## Atelier HMS / Kerberos / CDP — 10 juillet

- **Date** : jeudi 10 juillet, 10h-12h (premier atelier — prévoir 2 sessions de 3-4h)
- **Scope** : connexion cluster CDP (zone BDI Pro), HMS (Hive Metastore), HDFS/Ozone
- **Prérequis côté iMSA** : compte de service dédié + keytab Kerberos (conforme document architecture envoyé par Pascal)
- **Consultant Starburst** : spécialiste Kerberos (anglophone) — déjà mobilisé
- Nicolas doit inviter les personnes infra CDP concernées

## Sizing cluster Starburst

- Configuration actuelle : **12 vCPU / 64 GB RAM par nœud** (VMs ESX)
- Recommandation Pascal :
  - Minimum : **16 vCPU**
  - Recommandé : **32 vCPU**
- Noeuds configurables à la carte (VMs ESX) — pas de re-provisioning matériel requis
- Attention : ne pas cibler les nœuds NiFi-dedicated ni les nœuds Kafka

## Compétition

- **Situation** : iMSA a re-introduit Dremio dans la boucle → 3 solutions désormais concurrentes
  - Starburst (POC en cours)
  - Dremio (POC prévu sept-oct 2026)
  - Nodo / Denodo (POC prévu sept-oct 2026)
- Nicolas : "trois solutions dans un mouchoir de poche"
- Starburst est le premier POC — avantage de configuration pour les suivants

## Architecture iMSA — rappel

- 2 clusters Kubernetes (Modern Data Platform) :
  - **Zone BDI** : compute, Starburst, Dataviz (accès utilisateurs)
  - **Zone BD0** : données et traitements (réseau sécurisé)
- Cloudera en décommissionnement progressif (horizon 5 ans)
- Migration NiFi VM → NiFi K8s en cours
- Mise en production Dataviz : **cible fin 2026**
