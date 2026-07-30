**Attendees:**
- BARAKBA Abdou — BNPP PA3i, Tech Lead / coordination déploiement
- HACIANE Sofiane — BNPP PA3i, ingénieur cluster Kubernetes
- Alexis Langlet — BNPP PA3i, technique
- Pascal — Starburst, SE
- + 1-2 participants BNPP non identifiés

**Action Items:**
- **Abdou** — Mettre à jour l'image Starburst avec le nouveau wrapper JAR TigerGraph (tag 0.0.4) et redéployer le coordinateur
- **Abdou** — Modifier le secret catalogue : changer `connection-url.driver-class` pour pointer sur la classe du wrapper (pas la classe `RexDriver` ou `BaseDriver` de TigerGraph)
- **Abdou / Sofiane** — Déposer les deux JARs dans `/usr/lib/starburst/plugin/generic-jdbc/` : driver TigerGraph original + wrapper Pascal
- **Pascal** — Relancer Abdou si pas de réponse sous 2 jours (problème historique de mails bloqués par BNP)
- **Pascal** — Qualifier le blocage DatabaseMetadata TigerGraph comme risque POC et définir la suite (Cedata ? développement custom ? contournement ?)

**Meeting Summary:**
- Workshop hands-on de ~2h30 (11h05–13h50) pour débloquer la connexion Starburst → TigerGraph via Generic JDBC
- Problème principal identifié : le driver TigerGraph JDBC ne parse pas les paramètres passés dans l'URL (après `?`) — il ignore tout sauf `user`/`password`, contrairement aux drivers standards (Oracle, Postgres, MySQL)
- Pascal a développé un **wrapper JAR** (pattern proxy, zéro dépendance compile-time sur TigerGraph) qui parse l'URL complète et reconstruit la properties map → même approche que pour le wrapper Informix (IMSA)
- Wrapper v1.0.1 livré et pushé sur GitHub de Pascal en cours de session ; Abdou a mis à jour le pipeline CI/CD pour builder la nouvelle image
- Deuxième blocage découvert en fin de session : le driver TigerGraph n'implémente pas les méthodes `DatabaseMetadata` (getTables, getSchemas, getCatalogs…) → Starburst ne peut pas faire de découverte automatique des tables — potentiel dead end pour une intégration complète
- Piste CData : Starburst a un partenariat avec CData, licence incluse dans le contrat Starburst, potentiellement applicable aux drivers exotiques comme TigerGraph
- Problème secondaire SSO : authentification à l'UI Starburst intermittent et lente (token refresh OIDC) — non résolu, identifié, à surveiller

*(No Chorus recording — session interne workshop)*

---------

# Workshop POC AIDA — Connecteur TigerGraph PA3i

Mardi, 22 Juillet 2026

## Problème : Driver TigerGraph JDBC ne parse pas les paramètres URL

Le Generic JDBC connector Starburst passe les paramètres URL directement au driver TigerGraph. Ce driver, contrairement aux standards JDBC (Oracle, Postgres, MySQL, MSSQL), n'extrait pas les paramètres de la chaîne URL — il ne lit que `user` et `password` depuis la properties map, et ignore tout le reste.

Conséquence : impossible de passer `sslCert`, `trustStorePath`, `trustStorePassword` etc. dans l'URL. La connexion SSL échoue avec une erreur d'initialisation de contexte SSL.

Tentatives explorées pendant la session :
- Passer les paramètres en query string (`?trustStore=/path/...`) → ignoré par le driver
- Ajouter les paramètres dans la configmap Starburst → ne parvient pas au driver
- Mettre en place coordinateur-as-worker (workers=0, `node.include-in-path.coordinator=true`) pour centraliser la stack trace sur une machine

## Solution : Wrapper JAR (pattern proxy, zero dependency)

Pascal a développé un wrapper JDBC suivant le même pattern que le connecteur Informix (IMSA) :

- **Architecture** : proxy Java sans dépendance compile-time sur TigerGraph → résolution par réflexion au runtime
- **Fonctionnement** : intercepte la connexion, parse l'URL complète, extrait tous les paramètres, construit une properties map complète, puis invoque le driver TigerGraph réel
- **TrustStore** : peut injecter le cacerts JVM par défaut si non spécifié dans les paramètres
- **Déploiement** : deux JARs dans `/usr/lib/starburst/plugin/generic-jdbc/` — driver TigerGraph original + wrapper
- **Catalogue** : changer uniquement `connection-url.driver-class` — l'URL reste identique
- **Repo GitHub** : disponible sur le GitHub de Pascal, v1.0.1 pushée pendant la session

Débat technique entre Pascal (proxy/provided) et Sofiane (extend + compile) : les deux approches sont valides. Pascal a maintenu l'approche proxy pour éviter toute dépendance forte et rester "décorrélé" des évolutions du driver TigerGraph.

## Blocage découvert : DatabaseMetadata non implémenté

En fin de session, découverte critique : le driver TigerGraph n'implémente pas les méthodes JDBC DatabaseMetadata (`getTables`, `getSchemas`, `getCatalogs`, `getColumns`…). Ces méthodes retournent "unsupported".

Conséquences :
- Starburst ne peut pas faire de découverte automatique des tables/graphes TigerGraph
- Impossible d'exposer des "tables" au sens SQL sans une couche de modélisation custom
- Pour requêter TigerGraph via JDBC, il faut passer des requêtes GSQL directement (pas du SQL standard)

Évaluation : cela ressemble à un **cul de sac** pour une intégration générique. Développer l'implémentation complète des méthodes DatabaseMetadata serait équivalent à écrire un connecteur Starburst from scratch.

## Piste CData

Pascal a mentionné le partenariat Starburst ↔ CData : les licences CData pour drivers exotiques sont incluses dans la licence Starburst. Si CData propose un connecteur TigerGraph, c'est la solution à explorer en priorité avant d'investir dans du développement custom.

## Problème SSO (secondaire)

Authentification UI Starburst intermittente et très lente (>60s). Cause suspectée : token refresh OIDC — visible dans les logs coordinateur. Workaround partiel : navigation privée, vider le cache. Non résolu en session. À surveiller — potentiellement côté configuration SSO BNPP.
