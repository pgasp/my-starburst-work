# Plan d'implémentation — Group Provider Passeport (Matis)

_Rédigé le 7 septembre 2026. S'appuie sur [[2026-09-07 - Architecture GroupProvider Passeport]] (option retenue : **singleton map in-process**, packagé dans **un seul plugin** contenant le GroupProvider ET les UDF BIAC — confirmé faisable par lecture du code source Trino/SEP). Estimations en jours-homme, à affiner en atelier de cadrage (Phase 0)._

## Vue d'ensemble des phases

| Phase | Contenu | Estimation | Dépendances |
|---|---|---|---|
| 0 | Cadrage technique complémentaire | 1-2 j | — |
| 1 | Squelette du plugin unique (GroupProvider + UDF + singleton) | 1 j | Phase 0 |
| 2 | Dev core — Group Provider (résolution groupes + écriture singleton) | 3-5 j | Phase 1 |
| 3 | Dev — UDF BIAC de lecture (`matis_perimetre`) | 1 j | Phase 1 |
| 4 | Dev — UDF de flush cache | 1 j | Phase 2 |
| 5 | TLS / trust store IGCT | 1 j | — (parallélisable) |
| 6 | Intégration BIAC (row filter + grant EXECUTE) | 1 j | Phase 3 |
| 7 | Tests unitaires | 2 j | Phases 2-4 |
| 8 | Tests d'intégration (env. qualif Passeport) | 1-2 j | Phase 0 (accès qualif) |
| 9 | Validation BIAC/RLS de bout en bout | 1 j | Phases 6, 8 |
| 10 | Packaging & déploiement OpenShift/SEP | 1-2 j | Phases 1-9 |
| — | Validation Sécurité CNAM | hors estimation dev | Parallèle, dès que possible |
| **Total dev** | | **12-17 j/h** | |

Comparé à l'estimation initiale du 31/08 (9-16 j/h, qui ne couvrait que la résolution de groupes), ce total intègre en plus le développement des UDF de lecture/flush et la validation RLS de bout en bout — mais **sans surcoût de spike technique bloquant** : le packaging "un seul plugin" étant un pattern standard du SPI Trino (confirmé par lecture du code source, cf. note d'architecture §2 et §6), il ne reste qu'à le mettre en œuvre, pas à en valider la faisabilité au préalable.

**Évolution par rapport à la version précédente de ce plan** : la phase "spike technique / Go-No-Go" a été retirée. Le risque qu'elle visait à couvrir (partage du singleton entre deux plugins distincts, isolés par classloader) ne s'applique plus : GroupProvider et UDF sont désormais **un seul plugin**, chargé par **un seul classloader** — vérifié directement dans `PluginManager.java` (chaque plugin est chargé via un unique `PluginClassLoader`, et `installPluginInternal` enregistre `getGroupProviderFactories()` et `getFunctions()` depuis la même instance `Plugin`). L'hypothèse d'exécution sur un coordinator unique (cf. note d'architecture §3.3) est également levée : en cas de bascule DR, l'utilisateur doit se reconnecter, ce qui redéclenche naturellement la résolution GroupProvider (donc le peuplement du singleton) sur le coordinator devenu actif.

---

## Phase 0 — Cadrage technique complémentaire (1-2 j)

**Objectif** : lever les derniers points de configuration avant de coder.

- [ ] Confirmer la valeur du `code_application` Matis à passer en configuration du plugin
- [ ] Confirmer avec Stéphane Henry le(s) `code_pa` réellement utilisés pour Matis et leur `perimetre` associé (granularité caisse vs autre)
- [ ] Définir la valeur cible du cache TTL (arbitrage fraîcheur des habilitations vs charge sur l'API Passeport, à l'échelle visée — jusqu'à ~1600 utilisateurs évoqués en réunion)
- [ ] Obtenir un accès à l'environnement de qualification Passeport pour les tests d'intégration (Phase 8)
- [ ] Confirmer le nom exact de l'attribut UPN tel qu'exposé par Starburst post-SSO (format exact de la chaîne transmise à `getGroups(String user)`)

**Livrable** : fiche de configuration du plugin (`code_application`, TTL par défaut, endpoint Passeport qualif/prod).

---

## Phase 1 — Squelette du plugin unique (1 j)

**Objectif** : poser la structure du plugin unique (une classe `Plugin`, un seul jar) qui portera GroupProvider + UDF + singleton, sur le modèle vérifié dans le code source Trino/SEP (`Plugin.getGroupProviderFactories()` + `Plugin.getFunctions()` sur la même instance, cf. note d'architecture §2).

- [ ] Créer la classe `Plugin` unique du module Matis, avec un champ statique partagé (`ConcurrentHashMap<String, String>` ou équivalent thread-safe, `upn → perimetre`)
- [ ] Déclarer `getGroupProviderFactories()` (retournant notre `GroupProviderFactory`) et `getFunctions()` (retournant les classes UDF) sur cette même classe `Plugin`
- [ ] Déployer un squelette minimal sur un cluster de test pour confirmer l'enregistrement conjoint (logs `Registering group provider ...` et `Registering functions from ...` au démarrage, cf. `PluginManager.installPluginInternal`)
- [ ] Confirmer empiriquement que BIAC autorise bien l'appel d'un UDF custom dans un row filter (test simple, en plus de la lecture de doc déjà faite en amont)

**Livrable** : squelette de plugin qui démarre et enregistre correctement ses deux extension points — base pour les phases 2-4.

---

## Phase 2 — Dev core : Group Provider (3-5 j)

**Objectif** : implémenter le plugin `GroupProvider` résolvant les groupes depuis Passeport et alimentant le singleton partagé.

- [ ] Squelette de plugin Trino (`GroupProviderFactory` + `group-provider.properties`), sur le modèle du plugin `trino-ldap-group-provider` existant (packaging, injection de config)
- [ ] Client HTTP vers `https://api.passeport.ramage/s1sem/habilitations/{upn}/{code_application}` (pas d'authentification cliente à gérer — API libre accès)
- [ ] Parsing JSON de la réponse : extraction de la liste `code_pa` (→ `Set<String>` retourné par `getGroups`) et du `perimetre` associé à chaque `code_pa`
- [ ] Écriture du `perimetre` dans le champ statique partagé (`upn → perimetre`) créé en Phase 1
- [ ] Gestion d'erreur **alignée sur le comportement `LDAPGroupProvider`** : catch de toute exception réseau/HTTP, retour d'un `Set<String>` vide, log d'erreur serveur — pas de propagation d'exception, pas de blocage de session (cf. `LdapFilteringGroupProvider.java` / `LdapSingleQueryGroupProvider.java` comme référence d'implémentation)
- [ ] Cache TTL configurable (paramètre de propriété du plugin) autour du résultat de résolution par utilisateur

**Livrable** : plugin fonctionnel retournant les groupes Starburst depuis Passeport et alimentant le singleton, testable en isolation (mock HTTP).

---

## Phase 3 — Dev : UDF BIAC de lecture `matis_perimetre` (1 j)

**Objectif** : exposer le contenu du champ statique partagé à BIAC via un UDF, au sein du même plugin (Phase 1).

- [ ] UDF custom (ex. `matis_perimetre(varchar) → array(varchar)`) lisant le champ statique partagé pour l'utilisateur passé en argument
- [ ] Gérer le cas où l'utilisateur n'a pas encore d'entrée dans le singleton (pas encore résolu, ou Passeport indisponible) — retourner un tableau vide plutôt qu'une erreur, pour rester cohérent avec le comportement fail-closed du GroupProvider
- [ ] Vérifier le grant BIAC `EXECUTE` nécessaire sur cet UDF pour les rôles concernés

**Livrable** : UDF testé, exploitable dans un row filter BIAC.

---

## Phase 4 — UDF de flush cache (1 j)

**Objectif** : permettre une révocation immédiate (SLA CNAM : 15 min), indépendamment du TTL.

- [ ] UDF/procédure callable par un admin (ex. `CALL matis.flush_group_cache(upn)` ou équivalent) qui invalide l'entrée de cache d'un utilisateur donné dans le singleton (ou l'ensemble du cache)
- [ ] Vérifier le grant BIAC nécessaire (`EXECUTE`) pour que les admins habilités puissent l'appeler
- [ ] Documenter la procédure opérationnelle (qui peut l'appeler, dans quel cas — ex. départ d'agent, changement de périmètre)

**Livrable** : mécanisme de flush testé, documenté pour les équipes CNAM.

---

## Phase 5 — TLS / trust store IGCT (1 j, parallélisable)

- [ ] Configurer le trust store du plugin pour valider le certificat serveur IGCT de l'API Passeport
- [ ] Documenter la procédure de mise à jour du trust store en cas de renouvellement de certificat côté CNAM

**Livrable** : connexion TLS validée vers l'environnement de qualif Passeport.

---

## Phase 6 — Intégration BIAC (1 j)

**Objectif** : appliquer le row filter caisse sur les tables/vues Matis exposant une colonne caisse.

- [ ] Créer le row filter :
  ```sql
  caisse IN (matis_perimetre(current_user))
  ```
- [ ] Grant `EXECUTE` sur l'UDF `matis_perimetre` pour tous les rôles soumis à ce row filter — sinon `PERMISSION_DENIED` à l'exécution de toute requête (comportement fail-closed, cohérent avec la sensibilité des données, mais à anticiper dans le plan de rôles)
- [ ] Définir les rôles Starburst correspondant aux `code_pa` retournés (dépend des ateliers habilitations CNAM déjà prévus, hors scope strict de ce plan)
- [ ] Attacher le row filter aux rôles concernés

**Livrable** : row filter fonctionnel, grants validés — pas de gestion de grants sur une table de mapping (contrairement à l'option de repli).

---

## Phase 7 — Tests unitaires (2 j)

- [ ] Client HTTP Passeport (succès, timeout, erreur HTTP, réponse malformée)
- [ ] Parsing JSON (cas nominal, `code_pa` sans `perimetre`, plusieurs `code_pa`)
- [ ] Comportement fail-closed : simuler une exception réseau → vérifier `Set<String>` vide retourné, pas d'exception propagée
- [ ] Cache TTL : expiration, rafraîchissement
- [ ] Singleton partagé : accès concurrent (plusieurs sessions résolues en parallèle), thread-safety
- [ ] UDF `matis_perimetre` : cas nominal, utilisateur absent du singleton
- [ ] UDF de flush : invalidation effective d'une entrée

---

## Phase 8 — Tests d'intégration (1-2 j)

- [ ] Contre l'environnement de qualification Passeport (accès à obtenir en Phase 0)
- [ ] Vérifier la résolution de groupes pour plusieurs profils réels (`SY_QUID`, `SY_GISLOC` comme exemples déjà connus)
- [ ] Vérifier l'alimentation correcte du singleton partagé et sa lecture par l'UDF, de bout en bout

---

## Phase 9 — Validation BIAC/RLS de bout en bout (1 j)

- [ ] Requêtes de test sous différents profils, vérifier le filtrage par caisse effectif (sur le modèle de la validation faite sur la démo CoeurDATA : mêmes requêtes réelles, résultats attendus par caisse)
- [ ] Vérifier qu'un utilisateur sans `perimetre` connu (absent du singleton) n'accède à aucune caisse (deny-by-default, pas de fuite par défaut)
- [ ] Vérifier le comportement après un redémarrage du coordinator ou une bascule DR (singleton vidé) : le re-login de l'utilisateur redéclenche bien la résolution GroupProvider et repeuple le singleton avant toute requête soumise au row filter

---

## Phase 10 — Packaging & déploiement (1-2 j)

- [ ] Build du plugin unique (GroupProvider + UDF), packaging standard
- [ ] Documentation de déploiement OpenShift/SEP (montage des plugins, configuration `group-provider.properties`, trust store)
- [ ] Aucun secret à gérer côté client Passeport (API libre accès) — seulement le trust store serveur

---

## Hors plan (parallèle, non estimé ici)

- **Validation Sécurité CNAM** : comportement fail-closed en pratique (résolution à zéro groupe), valeur du cache TTL retenue, chiffrement au repos Oracle — à mener en parallèle, conditionne la mise en production mais pas le développement.
- **Ateliers habilitations CNAM** : mapping précis `code_pa` → rôles Starburst — nécessaire avant la Phase 6 mais piloté par CNAM, pas par ce plan de dev.

## Notes liées
- [[2026-09-07 - Architecture GroupProvider Passeport]]
- [[2026-08-31 - Matis Group Provider - Estimation Effort]]
- [[2026-08-28 - Cadrage Projet Matis]]
