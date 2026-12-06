**Attendees:**
- Pascal Gasp — Starburst, SA
- Vincent Beaudet — Starburst, Account Manager
- Jan Van Buel — Vlaanderen, platform engineer ; PO par intérim de la plateforme après que Toon a pris d'autres responsabilités (février 2026), jusqu'à l'arrivée de Mounia
- Mounia Yousfi — Vlaanderen, nouvelle Product Owner de la plateforme « Minerva » (embauchée en août ou septembre selon Jan, onboarding officiel démarré en novembre)

**Action Items:**
- Pascal to vérifier par un test la possibilité de déclarer une policy BIAC sur un schéma (ou catalogue) qui n'existe pas encore, appliquée à la création de l'objet (équivalent des « future grants » Snowflake), puis revenir vers Jan. En séance, Pascal s'est dit « pretty sure » que ça fonctionne via l'API / un fichier de policies, sans l'avoir démontré
- Pascal to proposer une session dédiée à la roadmap (Pascal n'a volontairement pas présenté les nouveautés produit pendant ce call)
- Pascal to organiser une session avec la product manager Starburst qui porte le générateur de data products via le serveur MCP (private preview), si Vlaanderen le souhaite
- Vincent to envoyer 2 ou 3 propositions de renouvellement après validation par la finance Starburst, à Mounia (PO de Minerva) et à Ivan Segers (qui connaît le processus d'achat via Atos)
- Vincent to inclure une proposition à 1 an, à la demande de Mounia, en plus de la proposition à 2 ans
- Vincent to envoyer les liens sur les fonctionnalités Elite / Agentic, les prochains événements et des replays (notamment sur le context layer)
- Mounia / Jan to s'aligner en interne sur un cas d'usage « talk to your metadata » (Mounia en a déjà un en tête), puis revenir vers Starburst pour planifier un échange ; le sujet passera devant leur board interne
- _À clarifier : Jan a demandé à recevoir l'enregistrement de la réunion ; la réponse n'est pas claire dans la transcription_

**Meeting Summary:**
- Premier échange de Vincent avec l'équipe plateforme (Ivan avait parlé du renouvellement avec lui quelques semaines plus tôt). Jan avait déjà croisé Pascal il y a environ 2 ans
- Plateforme jugée mature : Starburst est le cœur de la plateforme data, approche data mesh / data products, adoption « relativement bonne ». Usage principal : la fédération, avec une grande diversité de sources (tout l'écosystème de connecteurs est utilisé) et quelques ingestions par API. Stratégie court et long terme : surtout maintenance et adoption
- Historique : Snowflake il y a environ 5 ans, puis on-premise (refus des fournisseurs américains par un organe du gouvernement flamand), puis retour sur AWS parce que la fiabilité de l'infra on-premise était insuffisante pour les tests standardisés de l'enseignement primaire et secondaire. Condition du retour sur AWS : des clés de chiffrement gérées par le client (external key store)
- Principal irritant, hors Starburst : les performances du key store externe (serveurs en France ou en Allemagne) pour le chiffrement au repos des fichiers de données. Les serveurs ne suivent pas le nombre de demandes de clés par seconde envoyées par Starburst, et des requêtes échouent côté utilisateurs
- Réflexion en cours avec Digital Vlaanderen sur un cloud européen à long terme (Jan n'y participe pas). Selon Jan, si la migration vers AWS avait eu lieu un an plus tard, ils auraient peut-être choisi un cloud européen
- IA : fort intérêt côté plateforme, mais frein lié à la vie privée (données de mineurs, RGPD). L'assistance au développement (code, SQL) est acceptée ; le « talk to your data » ne l'est pas, le « talk to your metadata » est jugé plus facile à introduire. Intérêt pour un LLM hébergé dans un cloud européen ou on-premise
- Démo Pascal : AI functions, AIDA, serveur MCP, BYO LLM, data products, contrôle d'accès par profil. Jan juge le serveur MCP « something we could already use today » (avant que Pascal ne précise qu'il relève de l'Agentic) ; AIDA intéressant mais demande une migration vers les data products Starburst, « not for tomorrow ». Le besoin d'un rôle actif unique (pas d'union des permissions) est couvert par la démo selon Jan
- Licences : Standard n'est plus vendu, passage à Elite (nouveau standard) et Agentic (fonctions IA). Pascal a précisé en fin de démo que le serveur MCP nécessite la licence Agentic ; Jan avait compris l'inverse en lisant le slide
- Renouvellement : durée de 2 ans, alignée sur la fin du contrat Atos. Volume : réduction demandée par rapport au contrat actuel, unité et chiffres à confirmer (voir § Renouvellement). Mounia demande aussi une proposition à 1 an pour mesurer le dimensionnement optimal. Ils sont limités par la mémoire, pas par le CPU, alors que la facturation est en heures de vCPU
- Roadmap open source : HMS remplacé par Apache Hive open source lors du passage en 482 ; Ranger toujours utilisé, intérêt pour OPA. Pascal recommande de quitter HMS ; Ranger maintenu sans changement à 6-12 mois, sans garantie au-delà

*(Pas de lien Chorus — transcription Teams fournie par Pascal, transcription automatique bruitée ; noms propres et chiffres corrigés ou signalés ci-dessous)*

---------

# Vlaanderen / Starburst - AI demo

Mercredi, 18 Nov 26

## Contexte et rôles côté client
- Jan a rejoint le projet comme platform engineer et a participé aux migrations on-premise puis AWS. Toon était le product owner / platform owner de la plateforme ; il a pris d'autres responsabilités en février 2026. Jan a assuré l'intérim de PO jusqu'au recrutement de Mounia.
- Mounia est la nouvelle PO de la plateforme, appelée « Minerva » dans l'échange. Elle se dit encore nouvelle et prendra le rôle actif pour les contacts futurs ; pour ce call, Jan avait l'essentiel des réponses.
- Ivan Segers : selon Jan, il connaît le processus d'achat via Atos. Atos paie mais ne décide pas.
- Mounia mentionne un board interne où plusieurs personnes donnent leur avis avant toute décision importante sur la plateforme.
- Entité de Jan : la transcription donne « Andre Sanvorming » et « OV ». _Inférence : probablement le Departement Onderwijs en Vorming (domaine e-mail ond.vlaanderen.be), à confirmer._

## Historique et architecture
- Environ 5 ans avant : plateforme sur Snowflake. Un organe du gouvernement flamand a refusé les fournisseurs américains, d'où le choix d'une plateforme entièrement on-premise. La transcription dit « sorbers was chosen as the partner for the on premise platform » ; _inférence : Atos, d'après la suite de l'échange (« migration from [on-prem] to AWS ») et la fiche compte._
- La fiabilité de l'infrastructure on-premise était insuffisante pour un cas d'usage jugé critique par le gouvernement : les tests standardisés dans l'enseignement primaire et secondaire. Retour sur AWS l'an dernier, à condition de gérer eux-mêmes leurs clés de chiffrement.
- Versions SEP : 482 LTS en dev, 480 en production, passage de la production en 482 LTS prévu la semaine suivante (semaine du 23/11).
- Lors du passage de 480 à 482, ils ont constaté que le Hive Metastore ne fait plus partie des charts Helm Starburst ; ils sont passés à la release open source Apache Hive.
- Contrôle d'accès : Ranger. Plugin PII développé en interne pour Starburst : hachage ou obfuscation à la volée.
- Cas d'usage principal : la fédération, sur une grande diversité de sources. Jan cite aussi l'argument de pouvoir faire tourner Starburst sur sa propre infrastructure.
- À plus long terme, hors Starburst : consolidation des nombreux comptes AWS.
- Selon Jan, quelques cas d'usage critiques tournent déjà sur la plateforme et suffisent à justifier son maintien.

## Irritant principal : chiffrement au repos avec clés externes
- Chiffrement des fichiers de données (et non des champs), avec un external key store situé en France ou en Allemagne, utilisé depuis AWS.
- Les serveurs du key store ne tiennent pas le nombre de demandes de clés par seconde envoyées par Starburst. Les clés arrivent trop lentement et des requêtes échouent, ce que voient les utilisateurs finaux. Jan précise que ce n'est pas un problème Starburst.
- Anciens incidents cités, résolus depuis : résultats de requêtes incohérents sur Iceberg (jamais reproduits, corrigés au final ; _inférence : possiblement le case 16848 de la fiche compte, à confirmer_), et des problèmes avec le connecteur Salesforce.

## Usages et adoption
- Évolution des usages : ces dernières années surtout de la BI (reporting, dashboards, API) ; tendance récente au reverse ETL, avec des données enrichies et transformées sur la plateforme puis renvoyées vers les systèmes opérationnels.
- Une grande partie de l'organisation utilise encore Excel, Access et Cognos ; la conduite du changement avec ces utilisateurs est très difficile. En parallèle, de plus en plus de profils jeunes et techniques construisent des data products (scripting, dbt).

## Outil de gouvernance maison
- Application web interne pour demander des accès aux data products, pensée pour des utilisateurs métier qui n'ouvriront jamais l'UI Starburst.
- Les demandes sont routées dans Microsoft Teams, où le propriétaire approuve ; l'approbation est traduite automatiquement en policies Ranger.
- Raison historique : définir les droits à l'avance sur des schémas attendus selon leurs conventions de nommage mais pas encore créés (« future grants » côté Snowflake), ce que Starburst ne proposait pas il y a quelques années selon Jan.
- Pascal a suggéré de pousser ces policies vers BIAC par API plutôt que vers Ranger, en vue des évolutions vers l'ABAC prévues dans la roadmap, et de se synchroniser plus souvent qu'une fois tous les 2 ans.
- Autre développement maison : un contrôle d'accès où l'utilisateur endosse un seul rôle à la fois (pas d'union des permissions), par exemple « développeur sur ce data product », pour ne voir que ses données et ses entrées. Jan cite Databricks (très récemment) et Snowflake comme le proposant.
- Après la démo des profils, Jan : « role based access is covered. Future grants, that I don't know. »
- Future grants : Pascal a montré un fichier de policies et indiqué qu'on peut déclarer un catalogue, un schéma ou une table inexistants ; la policy serait enregistrée et s'appliquerait à la création de l'objet. Il pense que c'est le fonctionnement prévu, mais doit le tester et revenir vers Jan.

## IA : attentes et contraintes
- Frein principal : la confidentialité. Les données exposées sont très sensibles (données de mineurs) et l'organisation est très attentive au RGPD ; la question est de garantir que les données ne quittent pas la plateforme.
- Accepté : l'assistance au développement (écriture de code et de SQL). Délicat : interroger ses données en langage naturel en envoyant des données à un LLM tiers.
- Jan a parlé avec des collègues de Starburst à la conférence NVIDIA de Berlin cette année de l'hébergement de LLM dans un cloud européen ou on-premise : piste intéressante pour eux.
- Jan : le « talk to your data » dans un terminal avec Claude Code est « kind of possible » aujourd'hui pour un public très technique, mais ils veulent y ajouter des garde-fous. Pour les métiers, l'écart reste important ; l'interface analyste montrée dans l'UI Starburst lui paraît « really interesting ».
- « Talk to your metadata » : Jan estime que ce cas d'usage sera plus facile à introduire dans l'organisation que le « talk to your data ».

## Démo IA (Pascal)
- Positionnement : Starburst comme passerelle unique vers les données, avec le même principe pour les LLM, en apportant son propre modèle (BYO LLM).
- AI functions dans les requêtes SQL ; stockage d'embeddings dans des tables Iceberg utilisées comme base vectorielle (fonction disponible depuis 2 ans, peu de demande selon Pascal).
- Data products : démo bâtie sur une couche brute, une couche de vues sécurisées (« silver ») et des data products (« gold »). Description métier, règles, owner, tags, description des datasets et des champs, générés par un modèle d'IA.
- Question de Jan : la spécification YAML des data products est-elle propriétaire ou standard ? Pascal : pas encore de standard établi, la définition Starburst est proche du standard en cours d'élaboration (nom du standard non identifiable dans la transcription).
- Générateur de data products via le serveur MCP, en private preview : à partir d'un schéma et d'un contexte métier, il aide à construire et déployer le YAML du data product. Pascal propose une rencontre avec la product manager qui porte le sujet.
- Contrôle d'accès : profils différents sur le même data product, avec filtre de lignes (exemple : une seule province) et contrôle des colonnes. L'accès aux LLM est lui aussi contrôlé par rôle (trusted connections vers Bedrock ou un endpoint local).
- AIDA : choix d'une persona et des data products autorisés, génération des requêtes, graphiques et synthèse. Envoi d'un rapport par e-mail via un serveur MCP tenté pendant la démo ; l'e-mail n'est pas arrivé (faute de frappe dans l'adresse).
- Serveur MCP : démo avec un agent externe connecté au serveur MCP, sous l'identité de l'utilisateur. À la question de Jan, Pascal précise que le serveur MCP est exposé par Starburst près du cluster et qu'il nécessite la licence Agentic.
- Context layer : annonce Starburst de la veille (17/11), non présentée ; elle exploitera les informations des data products et des descriptions venant de systèmes externes (dbt, catalogue de données).
- Pascal a souligné le décalage : les data products de Vlaanderen sont gérés hors de Starburst. Piste évoquée : ajouter du contexte aux vues existantes dans des data products Starburst, même sans les exposer comme tels aux utilisateurs finaux.

## Licences : Elite et Agentic (Vincent)
- La licence Standard actuelle n'est plus vendue. Elite devient le nouveau standard : Stargate (requêtes cross-cluster), Warp Speed, AI search, AI SQL, control plane (load balancing, isolation des workloads, haute disponibilité du coordinateur). C'est la base de la proposition de Vincent.
- Agentic : les fonctions IA récentes, dont AIDA, le serveur MCP et la documentation assistée des data products.
- Pascal : la licence Elite permet d'installer Starburst Catalog.
- Vincent propose des ateliers (tests IA, questions) avec l'engineering et la product management Starburst, en dehors du renouvellement. Jan suit déjà certains webinaires Starburst, qu'il trouve bien organisés.
- Mounia : le « talk to your metadata » relève de la licence Agentic (question posée par Mounia ; pas de démenti, mais pas de confirmation explicite de Starburst dans la transcription). Elle veut comparer la valeur de l'Agentic à celle de l'Elite sur un cas d'usage concret avant d'en parler au board interne.

## Renouvellement
- Vincent attend l'accord de la finance pour la proposition. Ses leviers : la durée du contrat et le volume.
- Destinataires : Mounia et Ivan.
- Durée : 2 ans, car l'achat passe par un contrat plus large avec Atos qui se termine dans 2 ans ; ils ne peuvent pas aller jusqu'à 3 ans.
- Volume : Vincent cite « 2.6 million vCPU » sur le contrat de 3 ans actuel et une réduction souhaitée à « 1.8 ». Jan répond qu'ils consomment « 1.6 something » depuis 2 ans, d'où environ 1,8 avec de la marge (la transcription donne « 1.2 1.8 »). Unité non précisée dans la transcription, à confirmer (heures de vCPU par an ?).
- Mounia demande en plus une proposition à 1 an : le niveau optimal reste une inconnue (« around 1.8, but it could be more, could be less ») et ils veulent une période de test pour le mesurer.
- Jan : ils sont limités par la mémoire, pas par le CPU, alors que la facturation se fait en heures de vCPU ; ils pensent pouvoir optimiser encore.
- Jan : si les propositions à 1 an et à 2 ans sont trop proches, l'expérimentation ne leur apporte aucun bénéfice, même en réduisant les vCPU. Il ajoute que garder des CPU inutilisés est aussi du gaspillage, pas seulement un coût.

## Roadmap : HMS, Ranger, OPA
- Jan demande les plans de support pour les outils open source (Ranger, Hive).
- HMS : Pascal recommande d'en sortir. Starburst a retiré Hive de sa stack à cause des nombreuses CVE sans support amont. Options : Starburst Catalog (compatible Glue et Iceberg ; selon Pascal, dérivé d'un projet Glue open source), Polaris, Unity. Jan rappelle l'importance de l'open source pour le gouvernement flamand et note qu'Apache Hive publie encore des releases ; Glue les lierait à AWS, Pascal évoque alors Polaris.
- Ranger : Jan indique que l'équipe n'a jamais aimé Ranger, choisi sur mandat open source. Pascal ne voit pas de dépréciation prévue ; rien ne changera à 6-12 mois, sans garantie à 2 ans. Il cite le partenariat Privacera, qui continuerait à maintenir le plugin. Il signale aussi des CVE sur les images Ranger (passage peu clair dans la transcription).
- OPA : Jan demande si les clients Starburst l'utilisent. Pascal cite plusieurs clients qui l'utilisent sur Trino et un POV OPA réalisé le mois dernier qui a bien fonctionné. OPA fonctionne avec Starburst, mais Starburst ne s'engage pas sur ce code (pas de maîtrise de son cycle de release).
- Pascal annonce aussi la nouvelle convention de numérotation des versions SEP (année, release candidate, patch), avec le même moteur Trino derrière.

## Points ambigus de la transcription
- Volumes : « 2.6 million vCPU » puis « 1.8 », « 1.6 something » et « 1.2 1.8 » ; unité et période non précisées.
- « Alpers » (processus d'achat avec Ivan) et « Apple » (contrat qui se termine, cité par Mounia) : _inférence : Atos dans les deux cas_.
- Standard de data product cité par Pascal (« OCI ») : non identifié.
- Version SEP montrée en démo : numéro inaudible (« 200 »), Jan pensait à la 484.
