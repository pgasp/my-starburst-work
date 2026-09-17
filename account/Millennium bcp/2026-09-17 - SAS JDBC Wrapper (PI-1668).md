# SAS JDBC Wrapper — PI-1668 (Millennium SAS IOM schema discovery)

## Contexte

Millennium veut connecter Starburst à son SAS IOM Server via le driver JDBC officiel SAS (`com.sas.rio.MVADriver`). Ça fonctionne dans DBeaver (les librefs apparaissent comme schémas), mais pas via le connecteur Generic JDBC de Starburst (aucun schéma remonté). Jira : [PI-1668](https://starburstdata.atlassian.net/browse/PI-1668) — reporter Victor Coustenoble, assignee Ahmed Niyaz, statut PM Triage / P4, non priorisé Q3.

Détail technique du problème : [Millennium - SAS JDBC driver tests](https://docs.google.com/document/d/1irgrjNJn2T5zXWIX3ySiEYAn49ch_elqnCnKBm55DFk)

## Décision

Construire un **wrapper JDBC** (pas un connecteur natif) — même logique que le wrapper Informix chez IMSA avant le connecteur natif `trino-informix`. Justification : le problème ici est une discordance de découverte de schéma (`getSchemas()` vs `getCatalogs()`), pas un manque de pushdown — un wrapper léger suffit probablement, pas besoin d'un connecteur complet (que Produit a déjà écarté pour Q3).

## Repo

**GitHub (public)** : https://github.com/pgasp/sas-jdbc-wrapper-starburst

Générique (pas de mention Millennium dans le code committé — réutilisable si HSBC/Liberty Mutual ont le même besoin, comme évoqué par Ahmed).

**Statut** : v0.1.0 — Phase 1 uniquement (tracer transparent, aucun changement de comportement). Point d'extension scaffoldé (`MetadataFixInvocationHandler`, propriété `sas.wrapper.schemaSource=catalogs`) pour le futur fix, **non implémenté** tant que l'hypothèse getSchemas→getCatalogs n'est pas confirmée sur un vrai environnement SAS IOM.

## Statut (2026-09-17, mise à jour)

Transmis à Victor Coustenoble (ajouté comme contributeur sur le repo GitHub). En attente du retour du fichier de log (trace `sas-jdbc-wrapper.log`) après test côté Millennium.

## Prochaines étapes

1. Demander à Victor un accès de test temporaire au SAS IOM Server de Millennium (le même que celui déjà validé dans DBeaver)
2. Lancer `tools/MetadataProbe.java` (check rapide getCatalogs/getSchemas)
3. Configurer le wrapper comme driver custom dans DBeaver pour capturer la séquence d'appels qui fonctionne
4. Si besoin, déployer le même jar dans le catalogue Generic JDBC SEP (remplacer `generic-jdbc.driver-class`) pour comparer avec la séquence qui échoue
5. Si l'hypothèse est confirmée → implémenter le fix dans `MetadataFixInvocationHandler`, bump version, release GitHub (suivre la règle de versioning trino-informix : jamais clobber un release)

## Écarté

- **tcpdump/Wireshark** : protocole IOM binaire propriétaire, pas de dissector — la distinction se joue côté API Java, pas sur le fil
- **p6spy / log4jdbc** : vérifié dans le source de log4jdbc (`ConnectionSpy.getMetaData()`) — logue l'appel `getMetaData()` mais renvoie l'objet `DatabaseMetaData` brut, non-wrappé ; `getSchemas()`/`getCatalogs()` invisibles pour ces outils
