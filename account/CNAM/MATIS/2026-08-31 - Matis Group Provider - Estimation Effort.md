# Matis — Estimation effort Group Provider Starburst / Passeport

Lundi 31 août 2026 — analyse Pascal, base documentaire : `ServicesPasseport-v1.7.docx` (manuel API Passeport, MOE Passeport, version datée 18/03/2020)

## Contexte

Suite au kickoff Matis du 28/08 ([[2026-08-28 - Cadrage Projet Matis.md]]), la piste retenue pour les habilitations est un **Starburst Group Provider** custom s'appuyant sur le SSO **Passeport** (CNAM), afin d'éviter la création d'environ 400 groupes AD (un par profil × organisme).

## Ce que la doc Passeport confirme

API exposées sous `https://api.passeport.ramage/s1sem/` (prod), sécurisées en TLS serveur (certificat IGCT) :

| Service            | Signature                                               | Usage pour nous                                                                                                                                                                                                         |
| ------------------ | ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `attributs`        | `/attributs/{identifiant_agent}`                        | Nom, prénom, code_caisse, code_ucanss — pas directement des groupes                                                                                                                                                     |
| `habilitations`    | `/habilitations/{identifiant_agent}/{code_application}` | Retourne, par application, une liste de **profils applicatifs** (`code_pa`) + `perimetre` — **candidat naturel pour peupler les groupes Starburst** (1 `code_pa` = 1 groupe), sans énumérer les groupes AD              |
| `habilitationsADN` | `/habilitationsADN/{identifiant_agent}/{groupes_adn}`   | Vérifie l'appartenance à une liste *fixe* de groupes ADN passés en paramètre — suppose de connaître à l'avance tous les DN de groupes, donc moins adapté à l'objectif (on veut justement éviter d'énumérer les groupes) |

**Inconnue majeure** : le manuel ne décrit que la sécurisation TLS serveur (certificat IGCT) — **aucune authentification cliente n'est documentée** (pas d'API key, pas de mTLS client explicite). À lever avec le support MOE Passeport : `moe.passeport.cnam@assurance-maladie.fr`.

## SPI Starburst/Trino GroupProvider

Interface à une seule méthode : `Set<String> getGroups(String user)`. Packaging en plugin standard (`GroupProviderFactory` + `group-provider.properties`). La complexité n'est pas dans le SPI Starburst lui-même, mais dans l'intégration côté Passeport et la robustesse en prod.

## Estimation par phase (jours-homme, à affiner)

| Phase | Contenu | Estimation |
|---|---|---|
| Cadrage technique | Confirmer l'auth cliente Passeport, le mapping identifiant Starburst (post-SSO/OIDC) ↔ `identifiant_adn`/`identifiant_national`, le(s) `code_application` Matis, la granularité des `code_pa` | 2-3 j |
| Dev core | GroupProvider + client HTTP + parsing JSON + gestion d'erreurs (fail-closed) + cache TTL | 3-5 j |
| TLS/certs | Trust store IGCT + auth cliente — variable selon la réponse à l'inconnue majeure (mTLS = plus de travail : gestion de secret, rotation) | 1-3 j |
| Tests | Unitaires + intégration contre l'environnement de qualif Passeport | 2-3 j |
| Packaging/déploiement | Build plugin, doc déploiement OpenShift/SEP, secrets | 1-2 j |
| **Total** | | **9-16 j/h** (hors validation Sécurité CNAM) |

## Mise à jour 2026-09-07 — Inconnue #1 levée

**Confirmé par Pascal** : l'API Passeport est en **libre accès** (pas d'authentification cliente requise) — l'inconnue majeure ci-dessous (auth cliente) est donc levée. Impact sur l'estimation : la phase "TLS/certs" se limite au trust store IGCT (validation du certificat serveur), sans gestion de secret/rotation côté client (pas de mTLS) — cette phase se rapproche donc du bas de fourchette (1 j plutôt que 1-3 j).

## Inconnues qui font varier la fourchette

1. ~~**Authentification cliente vers Passeport**~~ — **Levée (2026-09-07)** : API en libre accès, pas d'auth cliente
2. ~~**Identité présentée par Starburst après SSO**~~ — **Levée (2026-09-07)** : l'identifiant Passeport est l'**UPN** retourné par le SSO
3. ~~**Nombre/stabilité des `code_pa`** retournés pour l'application Matis~~ — **Levée (2026-09-07)** : le `code_application` est propre au projet/cluster → traité comme **paramètre de configuration** du GroupProvider (pas une inconnue technique, un choix de déploiement). Le mapping `code_pa` → rôles Starburst reste sujet des ateliers habilitations déjà prévus.
4. ~~**Comportement si Passeport est indisponible**~~ — **Décision Pascal (2026-09-07)** : aligner sur le comportement du LDAPGroupProvider natif. **Vérifié dans le code source** ([`LdapFilteringGroupProvider.java`](https://github.com/starburstdata/starburst-enterprise-trino/blob/master/plugin/trino-ldap-group-provider/src/main/java/io/trino/plugin/ldapgroup/LdapFilteringGroupProvider.java) et [`LdapSingleQueryGroupProvider.java`](https://github.com/starburstdata/starburst-enterprise-trino/blob/master/plugin/trino-ldap-group-provider/src/main/java/io/trino/plugin/ldapgroup/LdapSingleQueryGroupProvider.java)) : les deux implémentations **catchent `NamingException`** et **retournent un `Set<String>` vide** (avec `log.error`), sans propager d'exception ni bloquer la session — Javadoc explicite : *"Swallows LDAP exceptions."* Donc ni blocage dur ni fail-open classique : l'utilisateur perd silencieusement tous ses rôles mappés via ce provider (erreur seulement dans les logs serveur). L'effet réel (accès bloqué ou non) dépend ensuite de la politique BIAC par défaut pour un rôle non mappé (deny-by-default habituel → fail-closed en pratique, mais ce n'est pas le mécanisme qui l'impose). **À valider avec la sécurité CNAM** que ce comportement ("résout à zéro groupe" plutôt qu'un rejet de connexion explicite) est acceptable pour des données de cette sensibilité.
5. ~~**Cache TTL** acceptable entre fraîcheur des habilitations et charge sur l'API~~ — **Décision Pascal (2026-09-07)** : cache TTL **configurable** (paramètre de déploiement, à ajuster selon la charge observée à l'échelle cible — jusqu'à 1600 utilisateurs évoqués en réunion) + **UDF de flush** permettant de vider le cache à tout moment sur demande, pour couvrir le besoin de révocation en 15 min sans dépendre uniquement du TTL. Ce flush UDF concernerait à la fois le cache de groupes du GroupProvider et, si l'option "table `memory`/shared memory" est retenue pour le `perimetre` (cf. ci-dessus), potentiellement la même structure.

## Usage du `code_pa` / `perimetre` — précision Stéphane Henry (2026-09-07)

- **`code_pa`** = le groupe de l'utilisateur (confirmé) — c'est l'élément qui nous intéresse dans le retour Passeport pour peupler le GroupProvider.
- **`perimetre`** (associé à chaque `code_pa`) : les profils applicatifs correspondent à des groupes et peuvent inclure un **périmètre de données spécifique**, permettant de gérer les autorisations d'accès aux caisses.
- Ce `perimetre` sera **utilisé dans BIAC** (row-level security par caisse) — il faudra donc le **persister dans une table in-memory** pour que BIAC puisse s'appuyer dessus (le GroupProvider ne fait que résoudre les groupes ; le périmètre doit être disponible séparément pour les règles RLS).

### Investigation — pattern de persistance (2026-09-07)

Précédent trouvé : la démo BIAC CoeurDATA utilise déjà ce pattern (table de mapping `username → caisse` + row filter `caisse IN (SELECT ... WHERE username = current_user)`), mais sur une table **Iceberg** (`iceberg.coeurdata.user_caisse_mapping`), peuplée manuellement pour les besoins de la démo.

**Décision Pascal pour Matis** : contrairement à CoeurDATA, la table de mapping `code_pa`/`perimetre` s'appuiera sur le **catalog `memory` natif de SEP** (pas Iceberg). Implications à garder en tête :
- Données **non persistées sur disque** — perdues au redémarrage du coordinator, à repeupler ensuite. Acceptable si l'alimentation se fait à chaque résolution GroupProvider (les données sont de toute façon rafraîchies au même rythme que les groupes/cache TTL — pas besoin d'historique).
- Reste à trancher : **quel composant écrit dans cette table `memory`** — le plugin GroupProvider lui-même (au moment de l'appel `habilitations`, en plus de résoudre les groupes) ou un process séparé. L'écriture par le GroupProvider semble la plus cohérente (Passeport n'expose l'API que par agent, pas par lot).
- Même piège BIAC que sur CoeurDATA à anticiper : grants explicites par table/colonne nécessaires sur la table `memory` référencée dans le row filter (le wildcard `table: ""` ne fonctionne pas).
- Tension avec l'inconnue #5 (cache TTL vs révocation 15 min) : la fraîcheur du `perimetre` dépendra du même cache TTL que les groupes.

### Option alternative proposée par Pascal (2026-09-07) : UDF BIAC + shared memory du GroupProvider

Au lieu de passer par une table `memory` interrogée en SQL depuis le row filter, une autre option consiste à développer un **UDF pour BIAC RLS** qui lit directement une **shared memory** maintenue par le plugin GroupProvider Matis (structure Java partagée en mémoire du process coordinator, pas un catalog SQL).

**Avantages potentiels** :
- Pas de catalog séparé à créer/griser en BIAC (évite le piège de grants explicites déjà rencontré sur CoeurDATA)
- Pas d'écriture cross-catalog depuis le plugin GroupProvider — lecture/écriture directes sur une structure en mémoire partagée entre les deux plugins (GroupProvider + UDF), dans le même process
- Potentiellement plus rapide (lookup en mémoire vs sous-requête SQL)

**Points à valider avant de trancher entre les deux options** :
- Faisabilité SPI : un UDF Starburst/Trino peut-il référencer une structure partagée (singleton/statique) alimentée par un autre plugin (GroupProvider) dans le même JVM ? À confirmer (thread-safety, cycle de vie des plugins).
- Le moteur BIAC row filter peut-il appeler un UDF custom dans son expression (ex. `caisse IN (matis_perimetre(current_user))`) ? À vérifier.
- Implication HA/coordinator : cette approche suppose que la résolution GroupProvider et l'exécution de la requête (donc l'évaluation du row filter) se fassent sur le **même coordinator**. Cohérent avec la décision DR Active/Passive Warm déjà retenue pour Matis (un seul coordinator actif à la fois) — à reconfirmer si l'architecture évolue vers du multi-coordinator actif.

**Deux options donc en présence, à trancher** : table `memory` catalog (SQL, interrogeable, mais nécessite grants BIAC explicites) vs UDF + shared memory in-process (pas de catalog, mais dépend de la faisabilité SPI et de la topologie coordinator).

### Vérification (2026-09-07) : BIAC peut-il appeler un UDF custom dans un row filter ?

Sources : [Built-in access control masks and filters](https://docs.starburst.io/latest/security/biac-masks-filters.html), [Built-in access control privileges](https://docs.starburst.io/latest/security/biac-privileges.html).

**Confirmé** :
- Un row filter est défini comme "a SQL expression that returns a boolean value" — **aucune restriction documentée** sur les fonctions utilisables dans l'expression.
- BIAC gère les **custom functions** comme une entité de privilège à part entière (`Function entities` → privilège `EXECUTE`). Cohérent avec le vécu de la démo CoeurDATA : `to_char` a été bloqué en `PERMISSION_DENIED` tant que le rôle n'avait pas le grant `EXECUTE` explicite.
- → Rien n'interdit structurellement d'appeler un UDF custom dans un row filter ; la syntaxe SQL ne distingue pas built-in vs custom.

**Reste à valider (hors doc publique, engineering plugin)** :
1. **Grant `EXECUTE` obligatoire** sur l'UDF pour tout rôle soumis au row filter — sinon `PERMISSION_DENIED` (fail-closed, à intégrer dans le plan de rôles BIAC Matis).
2. **Faisabilité SPI réelle** : la doc ne couvre pas le fait qu'un UDF puisse lire une structure Java partagée (statique/singleton) alimentée par un **autre plugin** (le GroupProvider) dans la même JVM — question d'architecture plugin Trino/SEP à valider avec Engineering Starburst ou par un spike technique.

## Prochaines étapes

- [ ] Lever l'inconnue #1 (auth cliente) avec le support MOE Passeport
- [x] ~~Confirmer avec Stéphane Monlibert / équipe SSO le format d'identifiant exposé par Starburst post-SSO~~ — **Confirmé 2026-09-07 : UPN**
- [x] ~~Identifier le/les `code_application` Passeport correspondant à Matis~~ — **Résolu 2026-09-07 : géré comme paramètre de configuration du GroupProvider** (propre au projet/cluster)

json : 
[{"app":{"code_app":"SY_QUID","compl1":"%"},"listepa":[{"code_pa":"QD_PASSEPORT_APPLICATIONS","perimetre":"TOUS"},{"code_pa":"QD_PASSEPORT_AUDITEUR","perimetre":"TOUS"},{"code_pa":"QD_PASSEPORT_GESTIONNAIRE_CARTES","perimetre":"TOUS"},{"code_pa":"QD_VIS"},{"code_pa":"QD_PASSEPORT_AUDITEUR_NATIONAL","perimetre":"TOUS"}]}]

	[{"app":{"code_app":"SY_GISLOC"},"listepa":[{"code_pa":"GISLOC_UTIL","perimetre":"107501"}]}]



