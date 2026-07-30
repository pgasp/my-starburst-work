**Attendees:**
- Pascal Gasp — Starburst, Solution Architect
- Clément Boulay — Sopra Steria, Architecte POC IMSA

**Action Items:**
- Pascal — ✅ Post Slack envoyé sur le bug regex URL Informix — en attente de réponse engineering
- Pascal — Revenir vers Clément Boulay après réponse du support
- Architecte Sopra Steria (CNAM) — Contacter Pascal directement pour cadrer l'use case SDC / Polaris / synchronisation droits S3

**Meeting Summary:**
- Déploiement POC bloqué sur une regex non permissive dans SEP sur l'URL de connexion Informix : le tiret dans le sous-protocole (`informix-sqli`) n'est pas accepté
- Test sans tiret confirme que l'erreur disparaît — bug côté pattern regex SEP, pas côté configuration client
- Escalade support nécessaire mais bloquée par le week-end du 4 juillet (fête nationale US) — pas de répondant engineering avant lundi
- Discussion complémentaire sur SDC vs Polaris pour la synchronisation des droits S3 : Pascal n'a pas de "religion" entre les deux — la question est de comprendre l'use case réel avant de se positionner

*(No Chorus recording — appel court de debug)*

---------

# POC Starburst — Debug Connecteur Informix

Jeudi, 03 Juil 26

## Bug regex URL Informix

Clément partage l'erreur reçue (mail envoyé hier soir 14h38, sujet : *Error Catalog Informix*) :

- SEP rejette la chaîne de connexion Informix avec l'erreur `invalid configuration property` sur l'URL
- La regex interne de SEP n'accepte pas le tiret (`-`) dans le sous-protocole — or IBM préconise le format `informix-sqli://...`
- Test de Clément sans tiret → l'erreur disparaît, ce qui confirme le problème côté pattern
- Pascal confirme : c'est un bug ancré dans le pattern regex de SEP, non lié à la version actuelle — probablement une contrainte héritée

**Blocage 4 juillet**
L'escalade engineering est impossible ce week-end — fête nationale américaine, personne de disponible côté Starburst US. Pascal ouvre un ticket support et attend le retour en début de semaine prochaine.

## Discussion SDC vs Polaris — Synchronisation droits S3

Clément rapporte qu'un architecte lui a dit que Starburst Catalog ne ferait pas le lien pour synchroniser les rôles S3, et que Polaris serait la solution envisagée.

**Position Pascal :**
- Il ne comprend pas l'use case exact derrière "synchronisation des droits S3" — sans use case précis, impossible de se positionner
- Pas de religion entre SDC et Polaris : SDC n'est pas facturable, donc aucun incentive commercial à pousser l'un ou l'autre
- Différence fondamentale à garder en tête :
  - **Via Starburst** : toutes les données passent par le moteur → RBAC, row filters, masking appliqués au niveau ligne/colonne
  - **Via S3 directement** : accès possible via IAM/permissions S3 à la granularité du fichier, mais le fichier entier est lisible — pas de filtrage ligne/colonne possible
- Dans tous les documents IMSA lus par Pascal (architecture, expression de besoin), aucun besoin de "traitements Spark sur file systems avec habilitation ligne/colonne" n'a été exprimé
- Sur Polaris : solution open source, le client devra assumer lui-même le support (CVE, patchs, etc.) — à intégrer dans le calcul
- **Demande explicite** : l'architecte Sopra Steria concerné doit contacter Pascal directement pour décrire son use case — passer par des intermédiaires ralentit inutilement la qualification
