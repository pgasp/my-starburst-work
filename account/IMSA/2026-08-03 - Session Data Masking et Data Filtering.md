# 2026-08-03 — Session Data Masking et Data Filtering

**Date** : 2026-08-03 (matin)
**Compte** : IMSA
**Format** : Visio / partage d'écran

## Participants
- Pascal Gasp (Starburst, SE)
- Nicolas Lesueur (IMSA — Chef de projet / sponsor technique POC)
- Lionel (IMSA)

---

## Action Items

- [ ] **Pascal** — Demander une licence Starburst pour le 27–28 août → 1er septembre
- [ ] **Pascal** — Envoyer invitation calendrier pour le 27 août 14h–17h (Nicolas + Lionel) — session Informatica connector
- [ ] **Nicolas** — Confirmer disponibilité 27 août après-midi + inclure Lionel
- [ ] **Nicolas** — Demander à Brahim le contact responsable IA/LLM chez IMSA
- [ ] **Nicolas** — Vérifier si le temps de réponse long sur la requête Oracle est dû à un cache DigDash (côté Yazid) — relancer la requête à froid
- [ ] **Nicolas** — Débloquer pipeline Jenkins pour promouvoir les images vers Artifactory Prod (en remplacement de la demande manuelle à Raja)

---

## Résumé de séance

Session hands-on sur les fonctionnalités de gouvernance BIAC de Starburst. Deux thèmes couverts : **data masking** et **data filtering** sur des tables Informix du POC.

---

## 1. Dynamic Catalogs — Limitations actuelles

- Les dynamic catalogs existent depuis 2 ans dans Trino (via `CREATE CATALOG` en SQL).
- Starburst a retardé leur intégration (~1 an) pour raisons de sécurité : les credentials étaient sauvegardés **en clair** dans le serveur.
- Décision Trino entretemps : suppression des composants "Rados".
- **Limitation actuelle IMSA** : tant que HDFS/Cloudera est utilisé comme source, les dynamic catalogs ne peuvent pas être activés dans Starburst (composants HDFS non inclus).
- Conséquence : les connexions catalog restent gérées via fichiers YAML (modifiables en ligne de commande sur le coordinateur, pas depuis la console SEP).

---

## 2. Performance requête Oracle — Suspicion cache DigDash

- Requête Oracle testée depuis DBeaver → Starburst : temps de réponse ~8–10 min sur la même requête (au lieu de ~3 min).
- Hypothèse : **cache applicatif côté DigDash** — Yazid (Lyazid Djafri) avait configuré DigDash connecté sur Elastic et pourrait avoir un layer de cache qui masque les temps réels de Starburst.
- Action : relancer la requête à froid pour vérifier si le cache Oracle (côté Starburst) fonctionne correctement.

---

## 3. Informatica Connector — Report au 27 août

- Lionel est l'expert Informatica chez IMSA ; **absent cette semaine**.
- Lionel prend sa retraite en septembre → disponible ~1 semaine en septembre.
- Flux réseau Informatica → Starburst : Nicolas pense qu'il n'y a pas de blocage.
- **Décision** : reporter le travail Informatica connector au **27 août (14h–17h)**, à la rentrée de Pascal.
  - Nicolas disponible jeudi 27 + vendredi 28 avant de partir en congé.
  - Lionel sera là 27 et 28 août.
- Pascal demande une licence Starburst pour la semaine 27 août – 1er septembre pour couvrir les tests.

---

## 4. Data Masking — Démonstration et configuration

### Contexte
Table utilisée : **Paramètres** (catalogue Informix, schéma Jérémie). Colonne cible : `LOGIN`.

### Étapes réalisées dans BIAC

1. **Création du rôle** `Informix données sensibles` — rôle dédié au masquage (utilisateurs ne devant pas voir les données en clair).
2. **Attribution des privilèges** : tous les privilèges catalogue Informix assignés au rôle.
3. **Politique de masquage** : colonne `LOGIN` → masque *"4 premiers caractères"* (fonction existante SEP).
4. **Assignation** : politique d'abord assignée à un utilisateur individuel (pour test), puis réassignée à un **groupe AD** (`Informix`) pour plus de flexibilité.
5. **Test validé** : requête retourne le champ `LOGIN` masqué pour l'utilisateur assigné au rôle.

### Architecture IAM Starburst — Explication

Deux mécanismes **distincts** :
- **Authentification** : file/password (par défaut) ou OIDC (ex: Keycloak).
- **Récupération des groupes** : `group.provider` — fichier texte, LDAP, SCIM, ou groupes OIDC.

Mapping : **groupe externe (AD/LDAP) → rôle Starburst**. La politique de masquage est assignée au rôle Starburst, pas directement à l'utilisateur. Commande de vérification : `SELECT current_groups()` dans le Query Editor.

> Note : il faut éviter de dupliquer les groupes AD tels quels comme noms de rôles Starburst — mieux vaut distinguer la plateforme (rôles Starburst) de l'organisation (groupes AD).

### Masques custom (UDF)

- Possibilité de créer des masques Java ou UDF pour des cas avancés (ex : désoffuscation à la volée).
- ⚠️ Performance : le masquage s'applique **ligne par ligne** — une fonction de désoffuscation coûteuse peut fortement dégrader les temps de réponse. À réserver aux cas de faible concurrence.

---

## 5. Data Filtering — Démonstration

- Nouveau rôle `data filtering` créé pour distinguer les politiques (masking vs filtering).
- **Row filter** sur table Paramètres : expression filtre sur champ `code = '0063'` (valeur retournant peu de lignes pour faciliter la démonstration).
- Expression créée dans BIAC → section *Masking/Filter* → `Create Row Filter`.
- Filtre assigné au rôle via les trois points → Assign.

---

## 6. Prochaines étapes POC

- **Couche sémantique** : exposer la couche sémantique Starburst (à planifier après rentrée).
- **IA/LLM** : identifier le responsable IA chez IMSA pour évaluer la possibilité d'intégrer un LLM dans la stack Starburst. Nicolas doit demander à Brahim.
- **Informatica connector** : session dédiée le 27 août avec Lionel.
- **Compétiteurs** : POCs Dremio et Nodo (Denodo) prévus sept–oct 2026 — Starburst reste le premier POC terminé.
