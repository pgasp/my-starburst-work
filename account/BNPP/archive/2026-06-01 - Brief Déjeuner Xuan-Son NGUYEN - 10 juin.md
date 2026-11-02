# Brief — Déjeuner Xuan-Son NGUYEN | 10 juin 2026
*Préparé par Pascal Gasp & Thierry Salmon-Legagneur — 1er juin 2026*

---

## Comprendre le rôle de Xuan-Son

**CTO AI & IT Innovation, BNP Paribas Group**

Xuan-Son fournit des infrastructures et des solutions que les entités du groupe mettent en place. Il n'a pas d'influence directe sur l'implémentation — celle-ci est dans la main des métiers (Cardif, BCEF, etc.). Son périmètre de responsabilité couvre :

- **PA3i** : la team technique dans son org directement en charge d'opérer Starburst pour le groupe (QaaS) — c'est son équipe, pas une entité métier
- La migration SAS (programme ITGA, Dominique DO dans son org)
- **Teradata** (dans son domaine de responsabilité)
- Les standards d'infrastructure data pour les entités

Son levier : **valider les choix de plateforme, définir les standards groupe, allouer les ressources infrastructure**. Il ne dit pas aux entités comment coder — il décide ce qui est mis à disposition et dans quelles conditions.

---

## Ce qui se passe dans les entités — vision consolidée

### Cardif et BCEF avancent sur les Data Products

Ces deux entités ont engagé une stratégie Data Products Starburst de leur propre initiative :

- **BCEF** : 6 mois de travail, publie sur l'intranet, onboarde 15+ applications simultanément, construit un catalogue/marketplace interne
- **Cardif** : intègre les Data Products dans son générateur de pipelines — la dernière étape crée un Dataset dans un Data Product (gouvernance par construction)
- Les deux veulent **partager leurs Data Products entre elles** — fédération cross-entités sans ETL ni duplication

Ce mouvement vient des métiers, pas de Xuan-Son. Mais il a besoin de le savoir : ses entités bâtissent sur Starburst ce qu'elles ne peuvent pas faire avec une autre solution.

### La migration SAS + Teradata — situation compétitive active

- **SAS** : ITGA (Dominique DO, org Xuan-Son) porte le programme groupe. Cardif a déjà un LLM de conversion SAS→Python en place. BCEF est potentiellement dans le périmètre.

- **Teradata → BigQuery** : ⚠️ Accenture, financé par Google, a déjà approché Xuan-Son sur la migration Teradata → BigQuery. Ce n'est pas une opportunité greenfield — c'est une situation défensive.

  Le contre-argument Starburst est structurel :
  - BigQuery = migration complète vers GCP, mouvement de données, lock-in cloud, infrastructure à refaire
  - Starburst = fédération sur l'existant (Teradata reste en place), zéro mouvement de données, compatible cloud privé IBM actuel, multi-cloud sans lock-in
  - BNPP tourne sur le **cloud privé IBM** — une migration BigQuery implique de changer d'infrastructure complète, pas juste de base de données

  L'angle à défendre : Starburst peut **coexister avec Teradata** et en fédérer les données immédiatement, pendant qu'une éventuelle migration de fond se fait à son rythme. Accenture/Google proposent un big bang ; Starburst propose une transition progressive sans risque opérationnel.

### Le programme Martec mobilise la plateforme

Martec (programme Adobe, sponsorisé par Thierry Laborde, N1 PDG BNP) utilise Starburst comme gateway data pour Adobe sur les entités retail. C'est un programme groupe — Xuan-Son en a probablement connaissance, et c'est une preuve supplémentaire que la plateforme Starburst est structurellement ancrée dans le groupe.

---

## Le risque Fortis — à adresser à son niveau

Fortis (BNP Paribas Belgium) quitte Starburst pour Denodo sur son projet Data Marketplace. L'argument métier : Denodo est perçu comme plus accessible pour créer des Data Products.

**Pourquoi c'est un sujet pour Xuan-Son :**

Il est le garant de la cohérence de la plateforme groupe. Si Fortis crée un précédent, d'autres entités vont poser la même question. Le risque n'est pas juste commercial — c'est une fragmentation de l'infrastructure data du groupe sur deux stacks incompatibles.

**Le bon cadrage pour le déjeuner :**

Denodo répond à la phase de création de Data Products (interface self-service). Mais une fois les Data Products créés, les métiers voudront les interroger, les croiser, les alimenter par de l'IA conversationnelle — là, Denodo s'arrête. Starburst couvre le cycle complet : fédération → création → gouvernance → consommation AI (AIDA).

Ce que Fortis a choisi, c'est le point de départ. Ce que Cardif et BCEF construisent, c'est la destination.

---

## Ce que nous voulons de ce déjeuner — par ordre de priorité

### 1. AIDA — roadmap et vision (sujet central)

PA3i opère Starburst pour le groupe — le POC agent conversationnel se passe dans son équipe directe. Ce n'est pas un sujet de conviction, c'est un sujet de priorité et de vision.

Questions à adresser :
- Quelle est sa vision du déploiement de l'agent conversationnel vers les entités (Cardif, BCEF, etc.) ?
- Quel est le calendrier cible ?
- Le modèle PA3i actuel (image light, Helm charts custom) est-il un frein à l'adoption des nouvelles versions AIDA ?

Emma apporte la roadmap produit et la direction depuis le CEO office. Référence à mobiliser : **Bank of America** — déploiement agent conversationnel à grande échelle dans un environnement bancaire comparable.

### 2. Migration SAS + Teradata — renforcement

**SAS** : programme ITGA en cours (Dominique DO, org Xuan-Son). Cardif a un LLM de conversion SAS→Python ; Pascal a suggéré de l'adapter pour générer du PyStarburst. Le connecteur SAS Starburst est le levier clé — Emma peut apporter de la visibilité sur son statut et sa roadmap.

**Teradata → BigQuery** : ⚠️ Accenture (financé Google) est déjà en discussion avec Xuan-Son. Starburst répond différemment : fédération sur l'existant, zéro mouvement de données, zéro lock-in GCP, compatible cloud privé IBM. Transition progressive vs big bang.

### 3. Optimisation du TCO de l'offre PA3i

PA3i a réécrit les Helm charts et déploie une image Starburst allégée (raisons sécurité). Conséquences : TCO élevé pour les entités, architecture complexe, agilité réduite sur les nouvelles features.

L'aspiration de Xuan-Son : Starburst sur étagère sur IBM Private Cloud. Emma peut valider ce chemin de manière constructive — sans critiquer PA3i, en montrant que d'autres grandes banques (Bank of America) opèrent Starburst à grande échelle sans ce niveau de customisation. Cela ouvre aussi une piste de partenariat IBM + Starburst que seul le CEO office peut initier.

### En parallèle — Fortis / Data Products

- **Fortis** : Xuan-Son peut peser sur la cohérence de la plateforme groupe face au précédent Denodo
- **Cardif + BCEF** : ce que les entités construisent sur les Data Products valide la direction — il peut accélérer

---

## Ce qu'Emma apporte à ce déjeuner

Emma Tippet (R&D Chief of Staff, CEO office) peut répondre aux questions de Xuan-Son sur :
- La roadmap AIDA — où ça va, dans quel délai, quelles intégrations
- La vision Starburst sur la migration SAS/Teradata — product direction
- Le positionnement Starburst vs Denodo sur les Data Products — depuis le CEO office

C'est aussi un signal fort : Starburst engage au niveau executive sur un compte à $550K avec un potentiel de x2 à x3.

---

## Contacts et contexte rapide

| Nom                    | Rôle                                                                                      | Note                                                                      |
| ---------------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Xuan-Son NGUYEN**    | CTO AI & IT Innovation                                                                    | Interlocuteur du déjeuner                                                 |
| **Dominique DO**       | Data Architect (org Xuan-Son)                                                             | Influenceur SAS migration — pont vers Xuan-Son                            |
| **Cyrille Dupuydauby** | Service Offer Manager QaaS — recueille les besoins des entités et définit la tarification | Service Offer Manager — définit les prix de l'offre QaaS pour les entités |
| **Pierre Bajac**       | Squad Socles Data, BCEF                                                                   | Contact PS BCEF — prudent                                                 |
| **Olivier Besnard**    | IT Data & AI, Cardif                                                                      | Champion Data Products Cardif                                             |
