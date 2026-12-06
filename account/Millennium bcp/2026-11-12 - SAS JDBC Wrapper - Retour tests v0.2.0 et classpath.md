**Attendees:**
- Pascal Gasp — Starburst, SA
- Victor Coustenoble — Starburst, Staff SA SEMEA (organisateur)
- Abel Mascarenhas — Millennium bcp, IT Architect
- Invités absents : Ricardo Cardinhos (LinkRedGlue, d'après son adresse e-mail), Gonçalo Cruz (Millennium bcp). Abel attendait Ricardo, qui ne s'est pas connecté.

**Action Items:**
- Pascal to envoyer une note écrite décrivant l'alternative au boot classpath (jars placés dans un répertoire de librairies commun chargé au démarrage plutôt que `-Xbootclasspath`)
- Pascal to corriger le problème côté wrapper (« I will fix that » ; portée exacte non précisée pendant l'appel)
- Victor to envoyer à Abel la documentation du connecteur SAS officiel (lecture de fichiers SAS, en preview)
- Victor to partager un exemple d'utilisation du connecteur OpenAPI (ServiceNow)
- Victor to caler le workshop reprise après sinistre / haute disponibilité (toujours sur sa to-do)
- Victor to transmettre l'adresse e-mail de Pascal à Abel
- Abel to tester la note de Pascal, poursuivre les tests internes intensifs et partager les résultats
- Abel to voir avec son responsable (nom entendu « Nune Reiche », incertain) la possibilité d'ouvrir une sandbox SAS pour Pascal
- Millennium to activer la trace du wrapper et envoyer les logs à Pascal en cas de comportement anormal

**Meeting Summary:**
- Abel a rencontré 2 erreurs, toutes deux liées au chargement des classes : la première sur le coordinateur, la seconde lors du fetch des données. Contournement : ajout des jars au boot classpath de la JVM
- Après ce contournement, un `SELECT` a abouti et renvoyé des valeurs (résultat envoyé à Victor)
- Pascal propose d'éviter le boot classpath : dans Trino/SEP chaque plugin a son propre class loader, mais des jars communs peuvent être chargés depuis un répertoire de librairies scanné au démarrage. Il suffit alors de déposer les jars à cet endroit. Abel demande que ce soit formalisé dans une note
- Packaging : solution sur mesure en best effort, pas un connecteur officiel, sans support. Le connecteur reste le Generic JDBC avec le wrapper. Pascal propose de donner le code source et accueille les contributions. Victor évoque peut-être quelque chose de plus l'an prochain
- Pascal propose d'itérer avec Millennium sur le pushdown et demande les logs de trace en cas d'anomalie. Il n'a pas de serveur SAS pour tester : une sandbox SAS lui permettrait des tests de non-régression. Abel va voir avec son responsable
- Victor rappelle la différence entre le connecteur SAS officiel (lecture de fichiers SAS, en preview, pas encore dans la doc) et le besoin de Millennium (accès au serveur SAS via JDBC)
- Informix : Abel est intéressé, Millennium a aussi de l'Informix
- OpenAPI : recommandation de Pascal = créer des vues au-dessus de la PTF. Abel demande des exemples (Millennium a aussi ServiceNow)
- Prochaine LTS prévue fin novembre ; le nommage des releases passera à une base annuelle au lieu du numéro de version Trino (Abel a reçu l'e-mail d'annonce)

*[Watch on Chorus](https://chorus.ai/meeting/9E43F98D1227493189AD4E1D01DEFC21)* (le résumé automatique Chorus confond le sujet avec un connecteur Informix : ne pas s'y fier)

*(Transcript Pascal, transcription automatique bruitée ; termes techniques reconstitués : « boot class path » = boot classpath JVM, « Saz/Sassfal » = SAS / fichier SAS, « gdbc » = JDBC, « trice/truss » = trace)*

---------

# SAS JDBC Wrapper — retour des tests Millennium et classpath

Jeudi, 12 Nov 26

## Contexte (sources e-mail, hors appel)
- 26/10 : Victor envoie à Ricardo et Carlos Quintas la release v0.2.0 du wrapper ([release GitHub](https://github.com/pgasp/sas-jdbc-wrapper-starburst/releases/tag/v0.2.0)) et la procédure de test sur Starburst (wrapper déposé dans le répertoire du plugin generic-jdbc avec les jars du driver SAS, `generic-jdbc.driver-class=com.starburst.sas.SasJdbcWrapperDriver`, `sas.wrapper.schemaSource=noarg`).
- 03/11 : Abel répond à Victor. Le premier problème de chargement du jar SAS (`getTableHandle`, coordinateur) est contourné : les en-têtes de colonnes apparaissent dans l'UI, mais pas les lignes. Le second se situe dans `JdbcPageSource` : sur le thread worker, `org.omg.CORBA.ORB.create_impl` utilise le context class loader du thread, obtient le `BuiltinClassLoader` de la JVM au lieu du `PluginClassLoader`, et échoue car les jars CORBA ne sont ni dans le `lib/` principal de la JVM ni dans `-Xbootclasspath/a` sur ce nœud.
- La version testée n'a pas été citée pendant l'appel ; v0.2.0 est déduite du fil e-mail (inférence).

## Retour des tests (Abel)
- 2 erreurs, toutes liées à la localisation des classes : d'abord sur le coordinateur, puis lors du fetch des données.
- Correctif appliqué par Millennium : ajout des jars au boot classpath de la JVM (passage de la transcription peu audible sur l'emplacement exact).
- Résultat : la requête `SELECT` passe et renvoie des valeurs ; capture envoyée à Victor.
- Abel veut maintenant stabiliser la solution et la tester intensivement en interne pour la rendre fiable.

## Alternative proposée au boot classpath (Pascal)
- Chaque plugin Trino/SEP a son propre class loader ; les plugins s'appuient aussi sur des jars communs chargés au démarrage.
- Proposition : déposer les jars nécessaires dans ce répertoire commun, scanné au démarrage, plutôt que de modifier le boot classpath.
- Le répertoire exact n'a pas été nommé pendant l'appel (« I can't find the folder of that ») : à préciser dans la note écrite.
- Abel accepte de tester et demande une note écrite.

## Positionnement du wrapper
- Abel demande comment la solution serait packagée : connecteur ou JDBC ?
- Victor : pour l'instant c'est une solution sur mesure en best effort, pas un nouveau connecteur ; on continue à passer par le connecteur JDBC avec le wrapper de Pascal. En cas de problème, on voit avec Pascal, mais cela devrait fonctionner tel quel. Peut-être quelque chose l'an prochain. Victor précise que Pascal a déjà fait des plugins sur mesure pour d'autres clients.
- Pascal : pas un connecteur officiel supporté par Starburst, donc pas de support ; c'est la contrepartie. Il peut fournir le code source si Millennium veut monter son propre projet, et toute contribution est la bienvenue. C'est gratuit aujourd'hui. Si la valeur se confirme, la suite se discute avec Victor.
- Abel juge la connectivité SAS très demandée en Europe : selon lui, les clients passent généralement par Databricks/Python pour lire les fichiers SAS.

## Pushdown, traces et sandbox SAS
- Pascal propose de travailler ensemble sur le pushdown.
- Le wrapper embarque des capacités de log : activer la trace, et en cas de comportement anormal envoyer les logs à Pascal pour analyse.
- Pascal n'a pas de SAS pour tester. Il demande une sandbox SAS pour faire des tests, dont des tests de non-régression.
- Abel va en parler à son responsable (nom entendu « Nune Reiche » ; hypothèse non vérifiée : Nuno Reis, en copie des échanges e-mail).

## Connecteur SAS officiel (fichiers SAS)
- Victor : Starburst dispose désormais d'un connecteur SAS officiel, utilisé chez d'autres clients, qui lit des fichiers SAS. Il ne donne pas accès au serveur SAS.
- Victor avait demandé à l'engineering les deux (fichiers SAS et JDBC) ; le connecteur fichiers SAS a été développé en premier.
- Statut : dans le produit, en preview, pas encore dans la documentation, supporté officiellement.
- Victor enverra la documentation à Abel.

## Informix
- Abel est intéressé : Millennium a aussi de l'Informix.
- Pascal : connecteur avec beaucoup de pushdown, qui gère aussi les alias Informix.

## Connecteur OpenAPI
- Abel ne l'a pas encore testé ; il y voit un moyen d'interroger des API REST en SQL.
- Pascal cite un cas ServiceNow (ITSM) chez un client. Recommandation : le connecteur n'expose pas vraiment de catalogue et s'utilise via une table function polymorphe (PTF) ; créer des vues au-dessus de la PTF pour gérer la lecture du JSON et exposer les données.
- Abel demande des exemples : Millennium a aussi ServiceNow, et l'absence d'exemple freine l'adoption.

## Divers
- Présentations : Victor travaille avec Abel depuis 4 ans ; Pascal, SA, travaille avec Victor depuis 4 ans et construit des plugins pour les clients quand le besoin se présente.
- Victor : le workshop reprise après sinistre / haute disponibilité est toujours sur sa to-do, à planifier.
- Prochaine LTS : fin novembre normalement, avec beaucoup de nouveautés.
- Nommage des releases : basé sur l'année au lieu de la version Trino. Abel a reçu l'e-mail d'annonce.
- Victor transmettra l'adresse e-mail de Pascal à Abel.
