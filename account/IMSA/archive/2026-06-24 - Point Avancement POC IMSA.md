# POC Starburst — Point d'avancement
**Date :** 2026-06-24

---

## Statut global

| Composant | Statut | Détail |
|---|---|---|
| Cluster SEP | ✅ Installé | — |
| Authentification | ✅ Configurée | Mode file-based (basefile) |
| Groupes | ✅ Configurés | Mode file-based |
| Starburst Catalog (SDC) | ✅ Installé | — |
| Catalog PostgreSQL | ✅ Intégré | — |
| Catalog S3 | ✅ Intégré | — |
| Connecteur Informix (generic-jdbc) | 🟡 Partiel | **En attente** : port, user/password Informix |
| Ingress SSL | 🔴 En attente | Actuellement : certificat self-signed — endpoint définitif non livré |
| Authentification Keycloak | 🔴 En attente | Config client IDs non reçue |
| Kerberos / CDP | 🔴 En attente | Keytab non livré |
| Use cases métiers | 🔴 En attente | IMSA n'a pas encore fourni les scénarios de test |

---

## Bloquants actifs

| Bloquant | Responsable | Impact |
|---|---|---|
| Port + credentials Informix | IMSA (équipe BDD) | Connecteur non opérationnel — source prioritaire |
| Endpoint Ingress SSL | IMSA (infra) | Connexions clientes non sécurisées en prod |
| Config Keycloak | IMSA | Authentification LDAP/SSO non activée |
| Keytab Kerberos CDP | IMSA (Lionel) | Catalog Cloudera/HDFS inaccessible |
| Scénarios de test | IMSA (Nicolas) | Validation fonctionnelle bloquée |

---

## Calendrier

| Événement | Date |
|---|---|
| Point suivi projet | Mardi 2026-06-30 |
| Session POV (après-midi) | Mardi 2026-06-30 (après-midi) |

> ⚠️ Juillet = période de congés — confirmer la disponibilité des interlocuteurs IMSA avant la date.

---

## Prochaines étapes

- [ ] Relancer IMSA sur les credentials Informix (port + user/pwd)
- [ ] Relancer IMSA sur la livraison de l'endpoint Ingress SSL
- [ ] Relancer Nicolas sur les scénarios de test et use cases métiers
- [ ] Attendre config Keycloak avant d'activer l'authentification LDAP/OIDC
- [ ] Impliquer Nicolas Radija (Starburst) dès réception du Keytab Kerberos
