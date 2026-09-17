# Architecture — Starburst Group Provider Passeport (Matis)

_Rédigé le 7 septembre 2026 — consolide les décisions prises depuis le kickoff Matis (28/08) et l'estimation d'effort initiale (31/08)._

_**Mise à jour 2026-09-07 (revirement)** : option retenue pour la persistance du périmètre = **singleton map en mémoire partagée**, pas la table `memory` catalog envisagée plus tôt dans la journée. Raison (Pascal) : le mécanisme d'écriture d'un plugin GroupProvider vers un catalog SQL Trino est un pattern non prouvé (cf. risque déjà signalé), alors que les données `perimetre` sont **immuables et fournies uniquement par Passeport** (pas d'autre écrivain, pas de besoin de les exposer en SQL) — un singleton Java partagé entre le plugin GroupProvider et un UDF BIAC est donc plus simple et évite cette inconnue d'écriture cross-catalog. L'option table `memory` reste documentée en alternative (section 5)._

_**Mise à jour 2026-09-07 (suite) — un seul plugin, pas deux** : vérifié dans le code source Trino/SEP ([`Plugin.java`](https://github.com/starburstdata/starburst-enterprise-trino/blob/master/core/trino-spi/src/main/java/io/trino/spi/Plugin.java), [`PluginManager.java`](https://github.com/starburstdata/starburst-enterprise-trino/blob/master/core/trino-main/src/main/java/io/trino/server/PluginManager.java)) : l'interface `Plugin` expose à la fois `getGroupProviderFactories()` et `getFunctions()` sur la **même interface**, et `PluginManager` charge chaque plugin dans **un seul `PluginClassLoader`** puis enregistre depuis cette **même instance `Plugin`** à la fois le GroupProvider (`groupProviderManager.addGroupProviderFactory`) et les fonctions (`globalFunctionCatalog.addFunctions`). Conclusion : GroupProvider et UDF peuvent être packagés dans **un seul et même plugin** (une classe `Plugin` unique, un seul jar) — ils partagent alors nécessairement le même classloader, donc un champ Java statique/singleton est partagé sans ambiguïté ni risque d'isolation inter-plugins. Ça élimine le principal risque identifié plus tôt (partage de structure entre deux plugins distincts) : ce n'est plus un partage "inter-plugins", c'est un partage interne à un seul plugin — pattern standard, pas une zone grise du SPI._

## 1. Objectif

Permettre l'accès Starburst aux données Matis (invalidité/EGI) pour 180 à 300+ utilisateurs, en s'appuyant sur le SSO **Passeport** (CNAM) pour résoudre à la fois :
- les **groupes** de l'utilisateur (pour le mapping vers les rôles Starburst), et
- le **périmètre de données** (caisses autorisées), pour l'application d'un row filter BIAC.

Sans ce mécanisme, l'alternative serait de créer ~400 groupes AD (un par profil × organisme) — écarté comme ingérable à l'échelle du projet.

## 2. Vue d'ensemble

```
┌─────────────┐   SSO / UPN    ┌──────────────────┐
│  Utilisateur │ ─────────────▶ │  Starburst SEP    │
│  (agent CNAM)│                │  (coordinator)     │
└─────────────┘                └────────┬──────────┘
                                          │ authentification → résolution groupes
                                          ▼
╔═══════════════════════════════════════════════════════════╗
║  PLUGIN MATIS UNIQUE (un seul jar, un seul classloader)      ║
║                                                                ║
║  ┌────────────────────────────┐                               ║
║  │  Group Provider Matis       │                               ║
║  │  getGroups(upn) : Set<String>│                              ║
║  └────────┬───────────────────┘                               ║
║           │ appel HTTP (libre accès, TLS serveur IGCT)         ║
║           ▼                                                    ║
║  ┌────────────────────────────┐                               ║
║  │  API Passeport (externe)     │                               ║
║  │  /habilitations/{upn}/{code_app}│                            ║
║  │  → liste code_pa + perimetre │                               ║
║  └────────┬───────────────────┘                               ║
║           │ réponse JSON                                        ║
║           ▼                                                    ║
║  1. retourne Set<code_pa> à Trino (rôles)                       ║
║  2. écrit (upn → perimetre) dans le singleton ─┐                ║
║  3. cache TTL configurable                      │                ║
║                                                   ▼                ║
║                              ┌────────────────────────────┐    ║
║                              │ Singleton (champ statique)    │    ║
║                              │ ConcurrentHashMap<upn,perimetre>│  ║
║                              └────────┬───────────────────┘    ║
║                                       │ lu par l'UDF             ║
║                                       ▼                          ║
║                              ┌────────────────────────────┐    ║
║                              │ UDF matis_perimetre(upn)      │    ║
║                              └────────────────────────────┘    ║
╚═══════════════════════════════════════════════════════════╝
                                       │ appelé depuis
                                       ▼
                              ┌────────────────────────────┐
                              │ BIAC — Row filter Matis       │
                              │ caisse IN (matis_perimetre(     │
                              │   current_user))                │
                              └────────────────────────────┘
```

## 3. Composants

**Packaging : un seul plugin.** Le GroupProvider, l'UDF de lecture et l'UDF de flush sont packagés dans **une seule classe `Plugin`** (un seul jar, un seul `group-provider.properties`/fichier de config de plugin), qui surcharge à la fois `getGroupProviderFactories()` et `getFunctions()`. Ils partagent donc le même `PluginClassLoader` — le singleton (3.3) est un simple champ statique de ce plugin, sans coordination inter-plugins à gérer.

### 3.1 Group Provider Matis (composant du plugin)
- Implémente le SPI Trino `GroupProvider` (`Set<String> getGroups(String user)`), enregistré via `getGroupProviderFactories()` du plugin, sur le modèle du `LDAPGroupProvider` natif déjà utilisé par Starburst.
- Appelle l'API Passeport `habilitations/{identifiant_agent}/{code_application}` :
  - `identifiant_agent` = **UPN** retourné par le SSO (confirmé 07/09)
  - `code_application` = **paramètre de configuration** du plugin (propre au cluster/projet Matis, pas une valeur à découvrir dynamiquement)
- Parse la réponse JSON : extrait la liste des `code_pa` (→ groupes retournés à Trino) et, pour chaque `code_pa`, le `perimetre` associé.
- **Écrit** le résultat (`upn` → `perimetre`) dans le **singleton map partagé** (voir 3.3), en plus de retourner les groupes au moteur Trino.
- **Cache** : TTL configurable (paramètre de déploiement, à ajuster selon la charge observée). Une **UDF de flush** permet de vider le cache à la demande, indépendamment du TTL, pour couvrir un besoin de révocation rapide (SLA connu côté CNAM : 15 minutes).
- **Comportement en cas d'indisponibilité de Passeport** : aligné sur le comportement observé dans le code source du `LDAPGroupProvider` natif ([`LdapFilteringGroupProvider.java`](https://github.com/starburstdata/starburst-enterprise-trino/blob/master/plugin/trino-ldap-group-provider/src/main/java/io/trino/plugin/ldapgroup/LdapFilteringGroupProvider.java)) : l'exception est interceptée, un `Set<String>` **vide** est retourné (pas de blocage de session, pas d'exception propagée), avec une erreur journalisée côté serveur. L'utilisateur perd silencieusement tout mapping de rôle tant que Passeport reste indisponible — l'effet pratique (accès bloqué) dépend de la politique BIAC par défaut pour un rôle non mappé (deny-by-default attendu).

### 3.2 API Passeport (externe, existante)
- Base : `https://api.passeport.ramage/s1sem/` (prod)
- Sécurisation : TLS serveur uniquement (certificat IGCT) — **API en libre accès, pas d'authentification cliente** (confirmé 07/09). Le plugin a seulement besoin d'un trust store validant le certificat serveur IGCT.
- Endpoint utilisé : `habilitations/{identifiant_agent}/{code_application}` → retourne, par application, une liste de `code_pa` + `perimetre`.

### 3.3 Singleton map partagé (in-process, interne au plugin)
- Structure Java partagée (type `ConcurrentHashMap<String, String>` ou équivalent thread-safe, `upn → perimetre`), maintenue en mémoire du **process coordinator**, sans catalog SQL intermédiaire — un simple champ statique du plugin unique décrit ci-dessus.
- **Écrite** par le Group Provider Matis (3.1) à chaque résolution `getGroups()` réussie.
- **Lue** par l'UDF BIAC (3.4), au sein du **même plugin** — pas de partage inter-plugins, donc pas d'ambiguïté de classloader (vérifié dans le code source, cf. mise à jour en tête de note).
- Données considérées **immuables du point de vue de Starburst** : la seule source d'écriture est le Group Provider (donc pas de risque de concurrence multi-écrivains), rafraîchies au même rythme que le cache TTL des groupes.
- Pas de persistance disque : perdue au redémarrage du coordinator, repeuplée au fil des résolutions suivantes (acceptable, cf. raisonnement identique à l'option table `memory`).
- **Hypothèse structurante, levée (2026-09-07)** : suppose que la résolution GroupProvider et l'exécution de la requête (donc l'évaluation du row filter) se fassent sur le **même coordinator**. En cas de bascule DR vers l'autre coordinator (Active/Passive Warm déjà retenu pour Matis), **l'utilisateur doit se reconnecter** (nouvelle session SSO) — ce qui redéclenche naturellement un cycle de résolution GroupProvider sur le coordinator devenu actif, donc repeuple son singleton avant toute requête. Pas de scénario où un utilisateur interroge un coordinator dont le singleton n'a jamais été alimenté pour lui : le re-login est le mécanisme naturel de resynchronisation après bascule.

### 3.4 BIAC — UDF + Row filter Matis
- UDF custom (ex. `matis_perimetre(varchar) → array(varchar)` ou équivalent), enregistré via `getFunctions()` du **même plugin**, lisant le singleton map partagé pour l'utilisateur courant.
- Row filter appliqué sur les tables/vues Matis exposant une colonne caisse, de la forme :
  ```sql
  caisse IN (matis_perimetre(current_user))
  ```
- **Grant `EXECUTE` requis** sur l'UDF pour tout rôle soumis à ce row filter — sinon `PERMISSION_DENIED` (confirmé par la doc BIAC : les custom functions sont une entité de privilège à part entière ; cohérent avec le comportement déjà observé sur `to_char` dans la démo CoeurDATA).
- Mapping rôles Starburst ↔ `code_pa` : sujet des ateliers habilitations déjà prévus avec CNAM (hors scope de cette note).

## 4. Décisions actées

| Sujet | Décision | Date |
|---|---|---|
| Authentification cliente Passeport | API en libre accès, pas d'auth cliente | 2026-09-07 |
| Identifiant utilisateur | UPN retourné par le SSO | 2026-09-07 |
| `code_application` | Paramètre de configuration du plugin (pas une inconnue) | 2026-09-07 |
| Comportement si Passeport indisponible | Aligné sur `LDAPGroupProvider` natif — retour d'un set vide, pas de blocage dur (vérifié dans le code source) | 2026-09-07 |
| Cache TTL | Configurable + UDF de flush pour révocation à la demande (SLA 15 min) | 2026-09-07 |
| Persistance du `perimetre` | **Singleton map in-process**, partagé entre GroupProvider et UDF BIAC (revirement du 07/09, remplace l'option table `memory` envisagée plus tôt le même jour) | 2026-09-07 |

## 5. Option alternative considérée, non retenue

Une table `memory.matis.perimetre_mapping` (catalog `memory` natif de SEP), interrogée en SQL depuis un row filter classique (`caisse IN (SELECT perimetre FROM memory.matis.perimetre_mapping WHERE upn = current_user)`), avait été envisagée dans un premier temps — pattern proche de celui déjà validé sur la démo CoeurDATA (`iceberg.coeurdata.user_caisse_mapping`).

Écartée au profit du singleton map car :
- Elle nécessite que le plugin GroupProvider **écrive dans un catalog SQL Trino** depuis l'intérieur du coordinator — mécanisme non documenté publiquement, identifié comme risque à valider par un spike technique.
- Elle nécessite des **grants BIAC explicites par table et par colonne** (piège déjà rencontré sur CoeurDATA : le wildcard `table: ""` ne fonctionne pas).
- Les données `perimetre` étant immuables et fournies uniquement par Passeport, la SQL-interrogeabilité de la table n'apporte pas de valeur qui justifie cette complexité.

Cette option reste documentée comme piste de repli si le singleton map se heurte à une limite technique non anticipée (ex. si le partage de structure entre plugins s'avère infaisable en pratique).

## 6. Points restants

L'architecture elle-même est désormais figée — ce qui reste à faire relève soit de **paramètres de configuration** à renseigner (pas de conception supplémentaire), soit de **validations fonctionnelles/sécurité** externes au périmètre technique du plugin.

### 6.1 Paramètres de configuration du plugin (à renseigner, pas des inconnues)
- `code_application` Passeport correspondant à Matis
- Endpoint Passeport (URL qualif vs prod)
- Valeur du cache TTL (à définir avec la charge réelle attendue, jusqu'à ~1600 utilisateurs évoqués en réunion — un point d'arbitrage plutôt qu'une inconnue technique)

### 6.2 Validations fonctionnelles / sécurité (hors conception du plugin)
- Mapping précis `code_pa` → rôles Starburst (atelier habilitations à venir, piloté par CNAM)
- Validation Sécurité CNAM du comportement "résout à zéro groupe" en cas d'indisponibilité Passeport
- Confirmation empirique que BIAC autorise l'appel d'un UDF custom dans un row filter (rien ne l'interdit d'après la doc, mais pas confirmé explicitement — test simple à faire en Phase 1 du plan)
- Confirmation du niveau de chiffrement au repos côté Oracle (sujet Matis plus large, sans lien direct avec le Group Provider)

## Notes liées
- [[2026-08-28 - Cadrage Projet Matis]]
- [[2026-08-31 - Matis Group Provider - Estimation Effort]]
- [[2026-09-07 - Plan Implementation GroupProvider Passeport]]
