---
name: project-sas-jdbc-wrapper
description: "Wrapper JDBC SAS (PI-1668, Millennium) — repo pgasp/sas-jdbc-wrapper-starburst, pattern wrapper-avant-connecteur comme IMSA/Informix"
metadata: 
  node_type: memory
  type: project
  modified: 2026-09-17T06:35:17.665Z
  originSessionId: e1187493-4b5e-4ee0-a09a-faebb665e35d
---

Wrapper JDBC générique pour le driver SAS IOM (`com.sas.rio.MVADriver`), construit pour diagnostiquer/corriger un problème de découverte de schéma (Millennium — Jira [PI-1668](https://starburstdata.atlassian.net/browse/PI-1668) : le connecteur Generic JDBC de Starburst ne remonte aucun schéma alors que DBeaver y arrive avec le même driver/config).

**Repo GitHub (public)** : https://github.com/pgasp/sas-jdbc-wrapper-starburst
**Détail complet** : `account/Millennium bcp/2026-09-17 - SAS JDBC Wrapper (PI-1668).md`

**Statut (2026-09-17)** : v0.1.0 releasé sur GitHub (tag + jar attaché). Victor Coustenoble ajouté comme contributeur sur le repo — transmis pour test côté Millennium. En attente du retour du fichier de log (`sas-jdbc-wrapper.log`) pour confirmer/infirmer l'hypothèse getSchemas()→getCatalogs() avant d'implémenter le fix.

**Why:** Même logique que [[project_imsa_informix_connector]] — commencer par un wrapper léger avant d'envisager un connecteur natif complet, réservé au cas où le pushdown/perf deviendrait le vrai bloquant une fois la connectivité de base rétablie. Le repo est délibérément générique (aucune mention Millennium dans le code committé) pour être réutilisable si HSBC/Liberty Mutual ont le même besoin (mentionné par Ahmed Niyaz, Product).

**How to apply:** Toute question sur ce sujet (Millennium, PI-1668, connecteur/wrapper SAS JDBC) → pointer vers ce repo et cette note. Ne pas confondre avec le connecteur `.sas7bdat` (fichiers SAS, sujet différent — cf. BNPP/RM-995) : PI-1668 concerne l'accès **live** à un SAS IOM Server, pas la lecture de fichiers.

**Note en marge (2026-09-17)** : lors de cette session, Pascal a d'abord créé un dossier de compte `Millennium bcp` puis clarifié que ce n'était pas une reprise de compte (AE réel : Christophe Xavier, SA réel : Victor Coustenoble) — juste une tâche ponctuelle pour Victor sur PI-1668. Le dossier compte reste créé (avec le research brief) mais ne pas le traiter comme un compte actif de Pascal.
