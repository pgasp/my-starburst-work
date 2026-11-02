**Sujet :** Demande d'évolution — gestion déléguée des catalogues dynamiques (sans `sysadmin`) avec secrets cloisonnés par rôle
**Statut :** 🟡 Case support 24169 ouverte le 07/10 ; support → redirigé vers Pascal ; Tarek demande un point (mail du 20/10) — à planifier
**Sources :** case Salesforce 24169 (07/10/2026) ; post Chatter de Kartik Agarwal (07/10, demande de revue avec le PM) ; mail de Tarek « Demande d'évolution, Case 24169 » (20/10/2026)

**Contacts :**
- Tarek Damak — CA-GIP (prestataire), renfort FLH depuis mai 2026 — demandeur
- En copie : Gilles Barthe (champion FLH), Mohamed Biane, Sabri Jelaiel, Frédéric Ardisson (CA-GIP, prestataires)
- Starburst : Pascal Gasp (SA), Thierry Salmon-Legagneur (AE), Kartik Agarwal (support)

**Action Items :**
- Pascal — Proposer des créneaux à Tarek pour le point (inviter Gilles, Mohamed, Sabri, Frédéric, Thierry)
- Pascal — Relier la case 24169 à la PRD « Dynamic Catalogs GA » et demander au PM statut / date / version cible ; remonter les manques (secrets par rôle, garde-fous)
- _À vérifier : couverture actuelle de l'audit (`CREATE CATALOG` dans l'historique des requêtes / event listener avec utilisateur et rôle)_

---

## Contexte CAGIP
- SEP 480 sur Kubernetes, BIAC, `catalog.management=dynamic`, HashiCorp Vault comme gestionnaire de secrets.
- Plateforme mutualisée : chaque projet a un rôle d'administration délégué `admin_<projet>`.

## Problème
- Seul `sysadmin` peut exécuter `CREATE` / `ALTER` / `DROP CATALOG`. CAGIP ne veut pas diffuser `sysadmin` (tous les droits sur tout le cluster).
- Toute opération sur un catalogue passe par l'équipe plateforme → goulot d'étranglement, pas de self-service.

## Demande (5 points)
| # | Demande | En pratique |
|---|---|---|
| 1 | Privilège BIAC « CREATE CATALOG » attribuable | `admin_x` crée un catalogue sans être `sysadmin` |
| 2 | Le rôle créateur devient propriétaire | `admin_x` modifie / supprime `x_postgres` et donne des droits dessus ; aucun droit sur `y_*` |
| 3 | Secrets cloisonnés par rôle | `admin_x` ne peut référencer que le chemin Vault de son projet (`${vault_x:…}`) ; toute référence hors périmètre est refusée à la création |
| 4 | Garde-fous (optionnel) | Connecteurs autorisés par rôle, préfixe de nom imposé |
| 5 | Audit | Création / modification / suppression tracées avec utilisateur et rôle |

**Point clé :** le point 3 conditionne tout le reste. Sans lui, un rôle délégué pourrait créer un catalogue utilisant les secrets d'un autre projet et récupérer ses accès.

## État Starburst (sources Glean, 22/10/2026)
- **Aujourd'hui (SEP 480)** : gestion des catalogues dynamiques réservée à `sysadmin`, confirmée par le support sur la case 24169 et sur une case d'un autre client en novembre 2025 (« pas encore supporté, pas de date »). Le fournisseur de secrets se configure pour tout le cluster : pas de cloisonnement d'un chemin Vault par rôle.
- **Roadmap** : la PRD interne « FY27 H1 SEP PRD: Dynamic Catalogs GA » (Daniel Codeluppi, maj 26/06/2026) prévoit :
  - un objet BIAC « Catalogs » avec les privilèges `CREATE` / `ALTER` / `DROP CATALOG` (et peut-être `SHOW CREATE CATALOG`) ;
  - un rôle propriétaire.
  - Cela couvre en bonne partie les points 1 et 2.
  - Rien n'y figure sur les points 3 (secrets par rôle) et 4 (garde-fous) : ce sont les vrais manques.
  - Statut et date à confirmer avec le PM : **ne rien promettre au client**.
- **Point 5** : probablement couvert en partie aujourd'hui par l'historique des requêtes et les event listeners (à vérifier).

## Contournement possible en attendant
Un self-service outillé par l'équipe plateforme :
1. Le projet soumet la définition de son catalogue (merge request ou formulaire).
2. Un pipeline valide la demande : préfixe, connecteur autorisé, référence au seul chemin Vault du projet.
3. Le pipeline exécute `CREATE CATALOG` avec un compte de service `sysadmin`.
4. Il donne les droits BIAC sur ce catalogue à `admin_<projet>`.

Cela couvre les points 1 à 5 sans diffuser `sysadmin` (audit via git et logs). La limite : l'outillage reste à maintenir par l'équipe plateforme.

## Questions pour le point
1. Volume : nombre de projets / entités, fréquence de création de catalogues ; goulot réel ou anticipé avec la montée à 800 vCPU ?
2. Organisation de Vault : mount, chemin ou namespace Vault Enterprise par projet ? Qui gère les policies Vault ?
3. Connecteurs concernés : JDBC (PostgreSQL, Oracle…) et/ou Iceberg/Hive (qui posent aussi la question des emplacements de stockage) ?
4. Délégation actuelle : que peut déjà faire `admin_<projet>` (GRANT sur les schémas et tables d'un catalogue existant) ?
5. Urgence : projets bloqués, échéance ? Un contournement par pipeline est-il acceptable en attendant ?
6. Exigences d'audit / conformité imposées par la sécurité du groupe ?

## Argument pour la priorisation PM
Plateforme mutualisée du groupe Crédit Agricole (multi-entités), montée prévue à 800 → 1000 → 1200 vCPU : le self-service des entités est un levier d'adoption.

## Références
- Case Salesforce 24169 : https://starburstdata.lightning.force.com/lightning/r/Case/500VK00000zg6ymYAA/view
- PRD « FY27 H1 SEP PRD: Dynamic Catalogs GA » : https://docs.google.com/document/d/1gsfmO6RTyW_x2AJReZJTxOQKEBYgAYaLmze4wtXRLfo
- Case d'un autre client (nov. 2025, même réponse) : https://starburstdata.lightning.force.com/lightning/r/Case/500VK00000iKATJYA4/view
- Doc SEP : https://docs.starburst.io/latest/admin/properties-catalog.html · https://docs.starburst.io/latest/sql/create-catalog.html

*(Analyse préparée avec Claude à partir du mail de Tarek, de la case 24169 et de Glean)*
