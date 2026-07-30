**Attendees:**
- Xuan-Son NGUYEN — BNP PA3i, CTO (Group AI, DATA & Automation enabler)
- Dominique — BNP PA3i, interne (scope Cash Management + entités financières)
- Autres participants BNP PA3i (Speaker 4, 5, 10)
- Akshat Nair — Starburst, Field CTO EMEA (présentateur)
- Thierry — Starburst, AE
- Pascal Gasp — Starburst, SE

**Action Items:**
- Pascal + Thierry to produire un 1-pager de positionnement clair Starburst vs Denodo / Teradata / Databricks (demandé explicitement par Son)
- Pascal + Akshat to créer template d'inputs ROI pour Teradata (analogue au slide Hadoop présenté) + partager avec Son
- Pascal to clarifier avec Product la roadmap AI Starburst + structure tarifaire (AI inclus dans ELA ou premium ?) — réponse attendue par Son
- Thierry to organiser reference call avec CEO Geodis (positionnement Starburst + Databricks) — inclure David Beloso côté BNP
- Pascal + Dominique to identifier scope et contacts Cash Management pour lancer le Workload Assessment (pilote retenu)

**Meeting Summary:**
- Akshat a présenté le deck Value Realization (3 pilliers : Connect / Organize / Activate) — bonne compréhension du contexte PA3i par Akshat (Databricks, HDP exit, SAS exit, Data Marketplace)
- Son a challengé fortement sur le pricing AI : +50/60% sur la licence pour des features "ask your data" et MCP server qu'il considère comme des différenciateurs standards — des concurrents (Tableau, Power BI) les proposent gratuitement
- **Signal positif** : Son est OK sur la licence de base ("For license, I'm totally okay") — la résistance porte uniquement sur le surcoût AI
- Son veut qu'AI soit intégré dans la proposition de valeur globale, pas vendu en supplément : si Starburst n'est qu'un outil de fédération de données sans couche AI, il veut le savoir clairement pour construire sa propre couche AI
- Pression budget forte : mandat de -30% de coûts data d'ici 2030
- Son a validé le concept d'interface pattern pour la migration (migration invisible pour les utilisateurs finaux) — Dominique invité à noter ce point
- Teradata : Son reconnaît que Starburst ne peut pas remplacer Teradata sur les cas ultra-basse latence (1M queries à 10ms), mais veut un positionnement clair par segment
- Geodis (Starburst + Databricks) : référence pertinente pour Son — veut inclure David dans ce retour d'expérience
- Scope pilote retenu pour le Workload Assessment : **Cash Management** (proposé par Speaker 4, validé par Son)

*(Pas d'enregistrement Chorus disponible — transcript partiel)*

---------

# Meeting Son — Value Realization with SEP

Lundi, 20 Jul 26

## Présentation deck Akshat — 3 pilliers

Akshat a présenté le deck Value Realization structuré autour de Connect / Organize / Activate :
- **Connect** : fédération + HDP exit 2026, SAS exit 2027 alignés sur le plan Cost Optimization PA3i
- **Organize** : couche sémantique, Data Marketplace, DORA/BCBS 239/AI Act compliance by design
- **Activate** : fondation AI/Agentic, AIDA POC, MCP server

Son a reconnu que le framing était correct mais pas différenciant : *"Until now, I think there's nothing exotic. Every customer is asking you."* La différenciation doit venir de l'exécution et des références concrètes.

## Challenge pricing AI — objection centrale

Son a remis en cause le modèle tarifaire Starburst pour les features AI :
- Il a entendu un surcoût de **+50 à 60% sur la licence** pour les features AI (MCP server, "ask your data")
- Il considère que ces deux features sont désormais des **différenciateurs standards** — des concurrents les intègrent gratuitement
- Des stagiaires ont réalisé un prototype "ask your data" en open source pour "presque rien" — démontré à la direction
- *"For the additional AI features for me, it should be just integrated. That's it."*

**Signal positif** : Son est prêt à faire "un grand pari sur Starburst" si l'AI est incluse et que la plateforme permet une croissance d'adoption. Il n'est pas contre payer la licence de base.

**Réponse Thierry** : proposition de construire le ROI ensemble d'abord, parler des chiffres ensuite. Son a accepté ce principe mais maintient sa position sur le pricing AI.

## Besoin de clarté stratégique — 2030

Son a posé une question structurante : *"Si vous êtes positionnés uniquement sur la fédération de données sans couche AI, je dois le savoir maintenant. Je construirai ma propre couche AI."*

Il veut une **déclaration claire** sur le positionnement Starburst à horizon 2 à 3 ans. Demande explicite : un 1-pager de positionnement vs Denodo, Teradata, Databricks.

## Positionnement Teradata

Son a reconnu les limites de Starburst vs Teradata sur les cas haute performance :
- 1 million de queries à 10ms de latence → impossible avec SEP
- Positionnement différent : Teradata pour OLTP/ultra-latence, Starburst pour fédération/gouvernance/migration
- *"The positioning is different. To get some clear positioning and segmentation."*

Besoin : matrice de positionnement par type de workload (latence, volume, type de traitement).

## Positionnement Databricks — référence Geodis

Son veut une comparaison tarifaire Starburst vs Databricks. Thierry a mentionné Geodis (client français) comme référence concrète :
- Geodis utilise Databricks pour le processing + Starburst pour l'exposition et la gouvernance
- Modèle similaire à ce qu'Akshat a fait chez DoorDash
- Son intéressé : *"That would be interesting to just share this part — and if possible, with David also, because I need to convince him."*

## Scope et next steps

**Scope pilote retenu : Cash Management**
- Dominique a mentionné deux entités prioritaires : **Fresh** (risque/financier, fédération Teradata + Cloudera + S3) + **Cash Management**
- Son a choisi Cash Management comme point de départ

**Next steps validés :**
1. Starburst produit template inputs ROI Teradata (analogue slide Hadoop présenté)
2. 1-pager positionnement Starburst vs Denodo / Teradata / Databricks
3. Réunion avec équipes Cash Management pour recueillir les inputs (taille cluster, volumes, workloads)
4. Reference call Geodis CEO — inclure David Beloso côté BNP
5. Clarification roadmap + tarification AI Starburst → réponse formelle à Son

## Signaux à monitorer

- Son évoque la possibilité d'utiliser **Trino open source** si la valeur ajoutée de SEP n'est pas démontrée
- Il mentionne des concurrents qui proposent AI gratuitement comme "différenciateurs" — risque de décrochage si la tarification AI n'est pas révisée ou justifiée
- La décision de 2030 sur la stratégie data PA3i (AI inclus ou couche externe) se prend dans les **2 à 3 prochains mois** selon Son
