

**SYNTHÈSE DE L'ARCHITECTURE DATA CNAM**

& Positionnement Starburst

Basé sur le Comité d'Architecture DDSI — 8 avril 2026 · Document préparatoire Workshop 30 avril 2025

| Sommaire |
| :---- |

**1**  Contexte et enjeux — L'Assurance Maladie face à ses défis data

**2**  Systèmes d'information existants — SNIIRAM / SNDS et ERASME

**3**  Familles de besoins — Ce que l'écosystème data doit couvrir

**4**  Architecture Data Cible — Le Cœur Data SI AM

**5**  Les 11 chantiers prioritaires identifiés par la DDSI

**6**  Gouvernance — Domaines de données et Data Products

**7**  Sécurité — Domaines de confiance et cadre réglementaire

**8**  Trajectoire de transition — De l'existant à la cible

**9**  Positionnement de Starburst dans l'architecture CNAM

**10**  Chantiers CNAM × Starburst — Mapping et bénéfices

**11**  Cas d'usage prioritaires

**12**  Vision cible avec Starburst — Roadmap en 3 horizons

# **1\. Contexte et enjeux — L'Assurance Maladie face à ses défis data**

Le Comité d'Architecture DDSI du 8 avril 2026 marque un tournant dans la stratégie data de l'Assurance Maladie. Pour la première fois, une vision d'architecture data cible unifiée est soumise à validation, avec l'ambition de transformer radicalement la façon dont la CNAM collecte, gouverne et valorise ses données.

## **Contexte stratégique**

L'Assurance Maladie gère des données parmi les plus sensibles et les plus volumineuses du secteur public français : des milliards de lignes de données de remboursement, des données médicales, des informations nominatives sur l'ensemble de la population française. Ces données sont aujourd'hui fragmentées dans des systèmes hétérogènes construits sur 30 ans, avec des architectures en entrepôt cloisonnés qui limitent la réutilisation et freinent l'innovation.

### **Les tensions identifiées**

* Données siloées entre ERASME (régional, nominatif) et SNIIRAM (national, pseudonymisé) — impossible à croiser simplement

* Alimentation complexe et non normalisée — chaque source a son propre format et sa propre fréquence

* Offre analytique insuffisante pour certains profils : le machine learning et l'IA Générative sont difficilement accessibles aux équipes

* Absence de réutilisation structurée : chaque équipe repart de zéro plutôt que de consommer des données déjà qualifiées

* Gouvernance data immature : pas de propriétaire clairement identifié par donnée, qualité non mesurée, lignage non documenté

* Contraintes réglementaires lourdes : SNDS, CNIL 1988 (ERASME), arrêté Sniiram en cours de validation — toute évolution doit rester conforme

## **La décision du Comité d'Architecture**

Le CA DDSI du 8 avril 2026 valide deux orientations fondamentales : (1) la mise en place d'un Cœur Data transverse à l'Assurance Maladie, et (2) le lancement immédiat du chantier de décomposition d'ERASME et SNIIRAM — désigné comme priorité n°1. Un plan projet est demandé pour valider les concepts du Cœur Data SI AM et mettre en œuvre les premiers cas d'usage prioritaires.

# **2\. Systèmes d'information existants**

## **2.1 SNIIRAM / SNDS**

| Origine | Créé en 1998 par la loi de financement de la Sécurité Sociale. SNDS créé en 2016\. |
| :---- | :---- |
| **Finalités** | Toutes les missions de l'Assurance Maladie. Appariement avec données complémentaires. Retour à l'opérationnel. Cadre SNDS spécifique. |
| **Utilisateurs** | Agents AM (datamarts agrégés uniquement). SNDS : utilisateurs permanents ou responsables de projets d'intérêt public autorisés par la CNIL. |
| **Données** | Données inter-régimes ville \+ hôpital \+ référentiels. Bases satellites Sniiram (accès restreint). Autres bases SNDS principales. |
| **Historique** | 19 ans \+ année en cours avec le nouvel arrêté Sniiram (3 ans \+ année en cours actuellement pour le SNDS). |
| **Architecture** | Entrepôt/datamart. Accès aux datamarts via un espace de restitution. Outils : SAS, SQL, R. |
| **Freins majeurs** | Alimentation complexe. Manque de capacités ML/IA pour certains utilisateurs. Pas de 'publication large' possible. |

## **2.2 ERASME**

| Origine | Autorisation CNIL le 22/03/1988. |
| :---- | :---- |
| **Finalités** | Pilotage local et national des activités sur l'ensemble des processus. Analyses et actions individualisées/nominatives en gestion du risque et fraude (recours au NIR). Support aux activités de service. |
| **Utilisateurs** | Agents caisses uniquement. |
| **Données** | Paiements, Référentiels, IJ, Données médicales (cloisonnées), Relation client, Ressources humaines, Cartes vitales. |
| **Historique** | 27 mois sur les prestations. Pas de limite pour AT/MP. |
| **Architecture** | Entrepôt \+ datamarts organisés en domaines métiers. SID Régional organisé en MIAM (X9). Données en clair cloisonnées par caisse. |
| **Spécificité critique** | Données nominatives en clair — contient le NIR. Visibilité des données par caisse uniquement. Périmètre : Régime Général (94% des assurés). |

## **2.3 Autres composants du SI existant**

Le SI data existant comprend également de nombreux autres composants qui alimentent ou consomment ERASME et SNIIRAM : SIAM (Système d'Information de l'Assurance Maladie), AMOS (outil de consultation SNIIRAM), DAMIR (Datamart agrégé), DCIR (Datamart consommations inter-régimes), PMSI restitué, Portail SNDS (SAS), DEMEX (espace de travail analytique), CICLAD (espace analytique pour les analystes externes), Accès Caisse, ainsi que les nouvelles sources de données non structurées (SCOR) et géolocalisation (VSL/ABA).

# **3\. Familles de besoins — Ce que l'écosystème data doit couvrir**

La DDSI a identifié 6 familles de besoins transverses, documentées dans le CA du 8 avril 2026\. Ces besoins définissent les exigences auxquelles l'architecture data cible devra répondre.

| Famille de besoin | Description | Exemples CNAM |
| :---- | :---- | :---- |
| Mise à l'échelle | Gestion de volumes pouvant aller jusqu'à l'échelle de la population française, avec scalabilité sur 1 à N attributs | Requêtes SNIIRAM sur 70M+ assurés, historique 19 ans |
| Croisement & désilotage | Croiser des données issues de différentes sources (applicatifs de gestion, SIAM, SNIIRAM, référentiels, sources externes, produits de données) | Croiser ERASME \+ SNIIRAM \+ géolocalisation VSL |
| Nouveaux types de données | Manipulation de données non structurées (SCOR), traces applicatives, données de géolocalisation | OCR SCOR via réseaux neuronaux, géoloc VSL/ABA |
| Offre outils adaptée | Couvrir Data Science (R/Python), Analytique (SAS/SQL), moteurs de ciblage (MGSE, MEPS), IA Générative | Profils : Data Scientist, Statisticien, Métier/MOA |
| Exposition multi-maille | Exposer les données au national, réseau, externe (personnes ou applicatifs) | Portail SNDS externe, accès caisses locales, API |
| Gouvernance & sécurité | Gérer les profils d'autorisation à la maille applicative ET à la maille data. Observabilité, qualité, catalogage, lignage | RBAC/ABAC, DataGalaxy, métriques qualité |

## **Capacités attendues d'un écosystème data CNAM**

Le CA DDSI formalise 5 grandes capacités que l'écosystème data cible doit couvrir :

* Collecte et intégration : collecter et ingérer les données issues de différents types de sources et de formats (événements, fichiers, virtualisation).

* Traitement et transformation : opérations techniques automatiques pour transformer, mettre en qualité et enrichir les données (mise en qualité, anonymisation, orchestration, IA Générative).

* Stockage : stocker la donnée dans des formats variés — structurés, non structurés, documentaires, graph, séries temporelles. Inclut le stockage froid et l'archivage.

* Valorisation : capabilities simples (Open Data, DataViz, recherche/découverte) et avancées (Data Science, BI & analytique, IA Générative) pour permettre aux analystes d'industrialiser des modèles.

* Gouvernance & sécurité : documenter, décrire, gérer l'accès et protéger les données — gestion des données de référence, catalogage, cycle de vie, sécurité et accès, observabilité, qualité.

# **4\. Architecture Data Cible — Le Cœur Data SI AM**

## **4.1 Définition du Cœur Data**

| Le Cœur Data : l'espace qui permet la maximisation de la réutilisation de la donnée pour des finalités de l'AM. |
| :---- |

Pourquoi : libérer l'usage de la donnée (désiloté) pour une consommation encadrée et facilitée pour tout type d'acteur (Market Place et Produits de données) avec application des politiques de gouvernance et de sécurité.

**Cible :** Un cœur data gouverné avec des produits de données fiables qui pourront alimenter de nouveaux besoins nécessitant une fiabilisation des produits pour des usages métiers transverses.

### **Usages couverts par le Cœur Data**

* Exploratoire : analyse, recherche, signal faible

* Reporting : exposition, DataViz, pilotage

* IA : analytiques avancés, ML, IA Générative

* Publication Externe : portail SNDS, partenaires

* Retour à l'opérationnel : alimentation des applicatifs de gestion

## **4.2 Architecture en couches**

L'architecture cible validée par le CA DDSI repose sur 4 couches distinctes, représentées dans le schéma de gouvernance (slide 36 du CA) :

| Couche | Rôle | Composants clés |
| :---- | :---- | :---- |
| Sources de données | Alimentation normalisée depuis les applicatifs existants | ERASME, SNIIRAM/SNDS, SIAM, Référentiels, Sources externes, Données non structurées |
| Fédération et calcul | Virtualisation, fédération des requêtes, création de Data Products | Fédération des requêtes, moteur de calcul, création DP — C'EST ICI QUE STARBURST OPÈRE |
| Gouvernance et sécurité | Catalogue, sémantique commune, politiques d'accès | Catalogue de connaissances (DataGalaxy), Couche sémantique commune, Politiques RBAC/masquage |
| Consommation | Exposition aux utilisateurs finaux selon leurs profils | Outils BI, Data Scientists (R/Python), Utilisateurs Métier, Publication externe, IA |

## **4.3 Domaines de données**

Le Cœur Data SI AM est organisé en domaines de données, chacun correspondant à un périmètre métier de l'Assurance Maladie. Les échanges inter-domaines ne sont autorisés que via des Data Products exposés via des interfaces standardisées et des data contracts.

| Domaine | Données principales | Exemples de Data Products |
| :---- | :---- | :---- |
| Individu (Domaine 1\) | Identifiants, données démographiques, état de santé, pathologies | DP Individu & Bénéficiaires, Données identifiantes |
| PS / Acteurs de santé (Domaine 2\) | Référentiels professionnels de santé, conventionnement | DP 'Offreurs de Soins', RestiPS / Gestion de parcours |
| Pathologies / PN (Domaine 3\) | États de santé, ALD, maladies chroniques | Datamart Médical, données ATMP |
| ATMP (Domaine 4\) | Accidents du travail, maladies professionnelles | DP ATMP |
| Médical (Domaine 5\) | Actes, prescriptions, remboursements | Datamart domaine 3, Data Reporting |
| Relation Client | Contacts, réclamations, dossiers, GRC | DPC Contacts, DPC Dossier |
| Fraude, Contrôles & Litiges | Signalements, scores de risque, campagnes de relance | DP Consumer 'Campagne de relance Fraude' |

# **5\. Les 11 chantiers prioritaires identifiés par la DDSI**

Le CA DDSI du 8 avril 2026 a identifié 11 chantiers structurants pour construire l'architecture data cible. Le chantier 3 (Décomposer ERASME et SNIIRAM) a été désigné comme priorité absolue car il conditionne tous les autres.

| 1 | Industrialisation alimentation | Flux unique normalisé vers le Cœur Data (CDC, GoldenGate \+ KXSE). Standard : fréquence, format, full/différentiel, sécurisation. | Connecteurs natifs Starburst pour CDC/KXSE. Ingestion unifiée sans déplacement des données sources. |
| :---: | :---- | :---- | :---- |
| **3** | **Décomposer ERASME & SNIIRAM** | Priorité CA n°1. Basculer progressivement les usages vers le Cœur Data. Étudier la capacité à consommer des Data Products en lieu et place des entrepôts historiques. | Starburst fédère ERASME \+ SNIIRAM simultanément pendant la transition sans migration. Pont naturel vers la cible. |
| **4** | **Construire le Cœur Data 1/2** | Architecture Data RAW → Data Refined → Data Products par domaine. Modèle Ingestion → Consolidation → Exposition. | Starburst est le moteur de la couche 'Fédération et calcul' — fédère, transforme, expose les Data Products. |
| **4** | **Construire le Cœur Data 2/2** | Alimentation depuis Medialog+ (CDC → GoldenGate). Data Contract, Mire d'accès, Modèle. Scalabilité et historisation. | Starburst assure l'exposition unifiée avec contrôle d'accès. Warp Speed pour les performances sur les volumes CNAM. |
| **5** | **Efficacité ciblage / RAN** | Optimiser les moteurs de ciblage et de restitution analytique nationale (RAN). Performances sur les grands volumes. | Warp Speed \+ Smart Indexing. Prédicate Pushdown vers les sources. Sub-seconde pour les requêtes BI courantes. |
| **7** | **Positionner les Data Products** | Définir quels Data Products créer en priorité (multi-domaines \= ROI maximal). Caler sur le calendrier des projets. | Starburst crée et expose les DP sans déplacer les données. Catalogue intégré avec DataGalaxy via connecteur. |
| **8** | **Gouvernance pilotage data** | Mise en place d'indicateurs de pilotage. Pratiques de gouvernance. Rôle du Data Domain Owner. | Starburst Built-in Access Control \+ intégration Ranger. Tableaux de bord de consommation via Starburst Insights. |
| **9** | **Modélisation de la donnée** | Propriétaire de donnée garant de la modélisation. Sémantique claire, interopérable, limitant les transformations. | Couche sémantique Starburst. Modèle logique partagé au-dessus des sources hétérogènes. Data Contract natif. |
| **10** | **Qualité de la donnée** | Métriques de qualité, mécanismes de signalement, standardisation des pratiques de mise en qualité. | Observabilité Starburst Insights. Intégration avec outils de qualité (Great Expectations, etc.). |
| **11** | **Gouvernance qualité** | Indicateurs de complétude et qualité partagés. Processus de remédiation. Traçabilité des corrections. | Journal d'audit Starburst. Lignage vers DataGalaxy. SLA de fraîcheur des données exposées. |
| **PAP** | **Cas PAP — Géolocalisation VSL/ABA** | Analyse des données de géolocalisation des VSL/ABA. Croisement avec remboursements pour détecter les atypies de transport. | Fédération Starburst : géoloc \+ ERASME \+ SNIIRAM en une requête. Data Product 'Fraude Transport' exposé aux équipes contrôle. |

# **6\. Gouvernance — Domaines de données et Data Products**

## **6.1 Modèle de gouvernance fédérée**

L'architecture CNAM adopte un modèle de gouvernance fédéré et axé sur les domaines (Data Mesh). Le principe central est que le domaine métier doit être garant du Cœur Data : les données ne sont plus siloées mais vues comme des Produits liés à un domaine Métier sous leur responsabilité (Data Domain Owner).

### **Principes de gouvernance validés par le CA**

* Propriété à la maille domaine : les produits de données sont détenus et gérés au niveau du domaine, avec une identification claire du propriétaire de chaque produit

* Attribution d'un DP Source à un domaine de référence : la responsabilité est détenue par le Responsable D'Application

* Échanges inter-domaines via les Data Products uniquement : les échanges ne sont autorisés que via des interfaces standardisées et des data contracts

* Modélisation interopérable : le propriétaire de la donnée est maître pour faire émerger les concepts — sémantique claire, interopérable, limitant les transformations

* Standard d'alimentation : CDC via GoldenGate \+ KXSE — flux unique de collecte normalisé

## **6.2 Les 7 caractéristiques d'un Data Product CNAM**

Le CA DDSI formalise 7 caractéristiques que tout Data Product doit respecter :

| Caractéristique | Définition CNAM | Couverture Starburst |
| :---- | :---- | :---- |
| Gouverné | Gouvernance claire avec rôles, responsabilités et standards définis | BIAC / Ranger : RBAC/ABAC à la maille DP |
| Découvrable | Facilement découvrable pour faciliter la consommation | Catalogue Starburst \+ intégration DataGalaxy |
| Documenté | Comprendre la signification des données et les transformations appliquées | Lignage automatique \+ métadonnées enrichies |
| Sécurisé | Conforme aux exigences réglementaires et politiques de sécurité | Column Masking, Row-Level Security, chiffrement |
| Accessible | Facilité d'accès manuellement ou par code | API SQL/REST/JDBC, connecteurs BI, Python |
| Fiable | Indicateurs de qualité, fréquence de MAJ, provenance documentée | Starburst Insights : métriques temps réel |
| Interopérable | Utilisable avec des données provenant d'autres domaines | Fédération native, Data Contracts, couche sémantique |

# **7\. Sécurité — Domaines de confiance et cadre réglementaire**

## **7.1 Modèle des domaines de confiance**

La CNAM utilise une métaphore aéroportuaire pour conceptualiser son modèle de sécurité : la plateforme est l'infrastructure commune (le hub aérien), les cas d'usage sont des parcours de passagers opérés par des compagnies. Plus un cas d'usage est sensible ou réglementé, plus il doit opérer dans des zones sécurisées avec des contrôles renforcés.

| Les 3 principes du modèle de sécurité CNAM |
| :---- |
| →  La gouvernance décide dans quelle zone un cas d'usage est autorisé à opérer |
| →  La plateforme applique les règles (contrôle technique automatique) |
| →  La sécurité vérifie que les règles sont respectées (contrôles aléatoires possibles) |
|  |

## **7.2 Niveaux de sensibilité des données**

| Niveau | Type de données | Contraintes |
| :---- | :---- | :---- |
| Nominatif — ERASME | NIR, données de prestations en clair, données médicales cloisonnées | CNIL 1988, accès limité aux agents caisses, visibilité par caisse uniquement |
| Pseudonymisé — SNIIRAM | Clé SNDS 3e niveau, données inter-régimes | Cadre SNDS strict, arrêté Sniiram, accès CNIL requis pour les externes |
| Agrégé — Datamarts | AMOS, DAMIR, DCIR — données statistiques | Accès agents AM habilités, pas de retour au nominatif direct |
| Public / Externe | Open Data, CICLAD pour projets d'intérêt public | Autorisation CNIL projet par projet |

## **7.3 Besoin critique : retour au nominatif encadré**

La CNAM a un besoin documenté de 'retour au nominatif encadré après analyses pseudonymisées' (slide 17 du CA). Ce besoin est particulièrement critique pour les activités de fraude et de gestion du risque qui nécessitent le recours au NIR. Cette capacité doit être strictement encadrée par des politiques d'accès à la maille data et des journaux d'audit complets.

# **8\. Trajectoire de transition — De l'existant à la cible**

## **8.1 Principes de la transition validés par le CA**

Le CA DDSI valide une approche de transition progressive en 3 principes :

* Convergence progressive : faire converger les entrepôts historiques (ERASME, SNIIRAM) vers un Cœur Data unifié par domaines métiers — sans rupture brutale.

* Cohabitation sécurisée : maintenir un fonctionnement en parallèle pour garantir la cohabitation des flux existants avec les nouveaux Data Products pendant toute la durée de la transition.

* Construction itérative pilotée par les Projets : la plateforme cible s'élabore pas à pas, à la maille du domaine, en s'appuyant directement sur les besoins métiers concrets.

## **8.2 Industrialisation de l'alimentation — Chantier 1**

La transition commence par la mise en place d'une stratégie de collecte industrialisée et normalisée :

* Mode Z (cible) : flux unique de collecte en suivant un standard de publication (fréquence, format, mode full et différentiel, sécurisation)

* Mode Y (transition) : masquer la complexité des SI destinataires et amortir la bascule des SI existants vers le Cœur SI

* Mode A (existant ERASME) : flux export des données vers SIAM ERASME sur un format non normalisé

* Mode B (existant SNIIRAM) : flux normalisé sur la base d'une NTX pour passage dans la chaîne de pseudonymisation

## **8.3 Décomposer ERASME et SNIIRAM — Chantier 3, priorité CA**

| Ce chantier est un pré-requis à la capacité à construire la cible par lots. À instruire en priorité. |
| :---- |

L'objectif est d'étudier la capacité à basculer sur le Cœur de données en plus des entrepôts historiques et à consommer des Data Products où qu'ils soient. Ce chantier conditionne directement la capacité à construire la cible par domaines successifs.

# **9\. Positionnement de Starburst dans l'architecture CNAM**

## **9.1 Starburst dans la couche de fédération et de calcul**

L'architecture data cible validée par le CA DDSI (slide 36\) définit explicitement une couche de 'Fédération des requêtes et Création de Data Products', positionnée entre les sources de données et les outils de consommation. C'est précisément l'espace que Starburst occupe nativement.

| Starburst répond directement aux besoins de la couche fédération CNAM |
| :---- |
| →  Fédération des requêtes sur ERASME (nominatif) \+ SNIIRAM/SNDS (pseudonymisé) \+ sources externes simultanément |
| →  Création de Data Products exposés via une API SQL/REST unifiée sans déplacement des données |
| →  Couche sémantique commune au-dessus des sources hétérogènes — vocabulaire métier CNAM unifié |
| →  Politiques RBAC/ABAC appliquées à la maille Data Product et à la maille utilisateur |
|  |

## **9.2 Complémentarité avec l'écosystème existant**

Starburst ne remplace pas les composants existants — il les fédère et les enrichit. La CNAM a déjà DataGalaxy pour le catalogue et le lignage : Starburst s'intègre en complémentarité.

| Composant CNAM existant | Rôle actuel | Relation avec Starburst |
| :---- | :---- | :---- |
| ERASME | Entrepôt nominatif régional — données en clair | Source connectée via JDBC/ODBC. Starburst applique les politiques de masquage sans déplacer les données nominatives. |
| SNIIRAM / SNDS | Entrepôt national pseudonymisé — analyses statistiques | Source connectée. Starburst permet de croiser SNIIRAM et ERASME en respectant les niveaux de pseudonymisation par politique ABAC. |
| SAS / SQL analytique | Outils analytiques des équipes Data | Starburst expose une interface SQL standard. Les scripts SAS existants sont réutilisables via passthrough ou réécriture progressive. |
| DataGalaxy | Catalogue de connaissances et lignage | Intégration Starburst → DataGalaxy : les métadonnées des Data Products Starburst alimentent automatiquement le catalogue. Lignage end-to-end. |
| MGSE / MEPS | Moteurs de ciblage et extraction | Starburst remplace ou complète les moteurs de ciblage avec des performances supérieures sur les grands volumes. API compatible. |
| GoldenGate \+ KXSE | CDC pour l'alimentation du Cœur Data | Starburst consomme les streams en temps réel ou quasi-réel. Compatible avec l'alimentation différentielle normalisée du chantier 1\. |

# **10\. Chantiers CNAM × Starburst — Mapping et bénéfices**

## **10.1 Bénéfices attendus par chantier**

Le tableau suivant détaille pour chaque chantier CNAM le bénéfice concret apporté par Starburst et l'indicateur de succès associé.

| 3 | Décomposer ERASME & SNIIRAM | Requêtes fédérées instantanées sur ERASME \+ SNIIRAM sans migration. Les entrepôts continuent d'exister, Starburst crée une vue unifiée au-dessus. | 1ère requête cross-source ERASME+SNIIRAM en moins de 30 jours. Pas de mouvement de données. |
| :---: | :---- | :---- | :---- |
| **1** | **Industrialisation alimentation** | Connecteurs natifs pour GoldenGate \+ Kafka. Ingestion temps réel vers le Cœur Data. Schéma evolution gérée automatiquement. | Latence alimentation \< 1 heure pour les flux prioritaires. |
| **4** | **Construire le Cœur Data** | Starburst produit les Data Products (RAW → Refined → Consumer) sans ETL lourd. Warp Speed pour les performances. | DP 'Individu & Bénéficiaires' et DP 'Fraude' opérationnels en POC dans les 90 premiers jours. |
| **7** | **Data Products multi-domaines** | Publication et versioning des DP via l'API Starburst. Intégration catalogue DataGalaxy automatique. Data Contracts natifs. | 100% des DP exposés avec contrat de données et SLA documenté dans DataGalaxy. |
| **9** | **Couche sémantique** | Views et materialized views Starburst comme couche sémantique commune. Vocabulaire métier CNAM unifié indépendant des schémas sources. | Une couche sémantique CNAM unique couvrant les 5 domaines principaux. |
| **8** | **Gouvernance & accès** | BIAC ou intégration Ranger : RBAC/ABAC à la maille DP et à la maille colonne. Column Masking natif pour le retour au nominatif encadré. | 0 accès non autorisé. Journal d'audit complet exporté vers SIEM. Conformité SNDS auditée. |
| **10/11** | **Qualité & observabilité** | Starburst Insights : métriques de fraîcheur, volumes, latence par requête et par utilisateur. Coût-par-requête pour arbitrer les investissements. | Dashboard qualité temps réel disponible pour chaque DP. SLA fraîcheur respecté à 99%. |
| **5** | **Efficacité ciblage** | Warp Speed \+ Smart Indexing remplace les moteurs de ciblage legacy sur les requêtes analytiques courantes. Sub-seconde pour les requêtes BI. | Temps moyen des requêtes BI \< 3 secondes sur 12 mois glissants SNIIRAM. |
| **PAP** | **Fraude transport VSL/ABA** | Fédération géoloc \+ ERASME \+ SNIIRAM pour détecter les atypies de transport. AIDA pour l'exploration en langage naturel. | DP 'Fraude Transport' avec scoring en temps quasi-réel exposé aux équipes contrôle. |

# **11\. Cas d'usage prioritaires**

## **11.1 Fraude transport VSL / ABA — Cas PAP (priorité immédiate)**

| Sujet présenté au CA DDSI du 8 avril 2026 — chantier PAP en cours |
| :---- |

| Contexte | Analyse des données de géolocalisation des VSL/ABA pour détecter les atypies de facturation de transport médical. |
| :---- | :---- |
| **Sources de données** | Données géolocalisation VSL/ABA (nouvelles sources), flux remboursement ERASME, référentiel prestataires transport. |
| **Problème actuel** | Les données sont exploitées à des fins multiples (LCF, amélioration qualité, évolution des règles de facturation) sans gisement réutilisable structuré. |
| **Chaîne Starburst** | Connexion géoloc \+ ERASME en fédération → calcul des indicateurs d'atypie → DP 'Fraude Transport' exposé aux équipes Resti-PS. |
| **AIDA** | Question NL : 'Quels transporteurs ont facturé des trajets sans actes médicaux associés sur le dernier trimestre ?' → rapport d'anomalies structuré. |
| **Bénéfice attendu** | Gisements réutilisables pour l'ensemble de l'activité Prévention. Alimentation automatique de Resti-PS. |

## **11.2 Détection de fraude prestataire de santé**

| Sources | ERASME (données nominatives : actes, montants, prestataires), SNIIRAM (croisement inter-régimes). |
| :---- | :---- |
| **Problème** | Surfacturation, actes fictifs, patterns multi-régimes impossibles à détecter sans croiser ERASME et SNIIRAM. |
| **Chaîne Starburst** | Fédération ERASME \+ SNIIRAM → scoring par fréquence anormale d'actes \+ montants atypiques → DP Consumer 'Campagne de relance Fraude'. |
| **Contrainte réglementaire** | Les données ERASME sont nominatives. Starburst applique le Column Masking côté moteur — les analystes voient les indicateurs sans les données brutes nominatives. |
| **AIDA** | Question NL : 'Identifier les PS avec une fréquence d'actes supérieure de 3 écarts-types à la moyenne de leur spécialité sur 6 mois.' |
| **Bénéfice** | Réduction du temps d'investigation de plusieurs semaines à quelques heures. Scores exploitables par les équipes LCF sans compétences SQL avancées. |

## **11.3 Prise en charge du Risque Chronique — Sujet PAP**

| Sources | ERASME (données de gestion), SNIIRAM (remboursements), données SCOR (non structurées, OCR via réseaux neuronaux). |
| :---- | :---- |
| **Objectif** | Stocker et mettre à disposition l'information 'Prise en charge du risque chronique' de manière réutilisable pour plusieurs applications. |
| **Apport Starburst** | Fédération ERASME \+ SNIIRAM \+ données SCOR structurées → DP 'Risque Chronique' réutilisable par Prévention, Gestion du Risque, IA. |
| **Gouvernance** | DP Source rattaché au domaine médical. Data Contract documenté. Lignage automatique vers DataGalaxy. |

## **11.4 Exploration analytique & ciblage avancé**

| Profils cibles | Data Scientists, Statisticiens, équipes analytique nationale (RAN) |
| :---- | :---- |
| **Problème actuel** | Accès aux données complexe, siloé. Pas de capacité ML/IA Générative native sur les entrepôts existants. |
| **Starburst** | Interface SQL unifiée sur l'ensemble du SI data. Connecteur Python/R natif. Accès aux données depuis Jupyter, RStudio directement. |
| **AIDA** | Interface NL pour les utilisateurs métier : exploration du Cœur Data sans SQL, gouvernée et auditée. Compatible avec la couche sémantique CNAM. |
| **Cas concret** | Identification de signaux faibles sur les pathologies chroniques : corrélation ALD \+ remboursements \+ actes sur 5 ans glissants en une requête fédérée. |

## **11.5 Publication externe et accès SNDS**

| Contexte | Le SNDS est accessible à une population d'utilisateurs très ouverte (tiers extérieurs, projets d'intérêt public CNIL). |
| :---- | :---- |
| **Problème** | Gestion des périmètres ouverts par profil : chaque accès CNIL a ses propres données et périmètres autorisés. |
| **Starburst** | Row-Level Security et Column Masking dynamiques par profil utilisateur. Un seul cluster Starburst sert l'ensemble des projets CNIL avec isolation logique. |
| **Bénéfice** | Réduction du temps de mise en œuvre d'un nouveau projet CNIL de plusieurs mois à quelques semaines. Gouvernance centralisée. |

# **12\. Vision cible avec Starburst — Roadmap en 3 horizons**

La vision cible propose une trajectoire en 3 horizons, alignée sur la trajectoire de transition validée par le CA DDSI du 8 avril 2026\. Chaque horizon produit des résultats concrets et alimente le suivant.

## **Horizon 1 — Fédération & premiers Data Products (0 à 6 mois)**

| Objectif : prouver que Starburst peut être le moteur de fédération pendant la cohabitation ERASME/SNIIRAM → Cœur Data |
| :---- |

* Connexion Starburst à ERASME \+ SNIIRAM \+ 1 source externe (géolocalisation VSL/ABA)

* Première requête fédérée cross-source sans mouvement de données — démonstration Chantier 3

* Production du Data Product 'Fraude Transport' (DP Consumer) à partir des 3 sources

* Mise en place des politiques RBAC de base : accès agents contrôle fraude vs. data scientists

* Intégration DataGalaxy : lignage automatique du DP 'Fraude Transport' dans le catalogue

* Premier tableau de bord Starburst Insights : consommation, latence, coût-par-requête

## **Horizon 2 — Cœur Data & gouvernance avancée (6 à 18 mois)**

| Objectif : industrialiser la production de Data Products sur les domaines prioritaires du Cœur Data |
| :---- |

* Production des Data Products socle : DP Individu & Bénéficiaires, DP Acteurs de Santé, DP Médical

* Mise en place de la couche sémantique CNAM : vocabulaire métier unifié au-dessus des sources

* Déploiement des politiques ABAC avancées : maille data, retour au nominatif encadré automatisé

* Alimentation temps réel via GoldenGate \+ KXSE : flux CDC vers le Cœur Data

* Déploiement de Warp Speed \+ Smart Indexing sur les requêtes analytiques courantes (RAN, ciblage)

* Ouverture AIDA aux équipes métier : interface NL gouvernée sur le Cœur Data

* Basculement progressif des usages ERASME/SNIIRAM les moins contraignants vers les Data Products Starburst

## **Horizon 3 — Convergence cible & IA Générative (18 à 36 mois)**

| Objectif : le Cœur Data SI AM est opérationnel — Starburst est la couche de fédération unifiée de l'Assurance Maladie |
| :---- |

* Convergence complète des entrepôts ERASME et SNIIRAM vers le Cœur Data par domaines

* Ensemble des 7 domaines métiers couverts par des Data Products versionnés et documentés

* IA Générative : AIDA comme interface conversationnelle standard pour l'exploration de données

* Publication externe SNDS entièrement gérée via Starburst : isolation par projet CNIL, audit automatique

* Data Marketplace : accès self-service aux Data Products pour l'ensemble des partenaires AM

* Intégration complète Data Quality : métriques, SLA, remédiation automatique documentée dans DataGalaxy

## **Synthèse des bénéfices attendus sur l'ensemble de la trajectoire**

| Dimension | Situation actuelle | Vision cible avec Starburst |
| :---- | :---- | :---- |
| Accès aux données | Siloé : ERASME et SNIIRAM ne se croisent pas facilement. Accès complexe, non standardisé. | Fédéré : une requête SQL unifiée accède à tous les domaines avec gouvernance centralisée. |
| Temps de mise en oeuvre | Nouveau projet analytique : 6-18 mois pour construire l'alimentation et la transformation. | Nouveau Data Product : 2-6 semaines en réutilisant les DP existants comme briques. |
| Gouvernance | Décentralisée et informelle. Pas de propriétaire clairement identifié. Qualité non mesurée. | Fédérée et formelle. Data Domain Owner identifié. Qualité mesurée et publiée dans DataGalaxy. |
| Sécurité | Contrôle d'accès à la maille applicative uniquement. Retour au nominatif manuel et risqué. | RBAC/ABAC à la maille colonne et ligne. Retour au nominatif encadré automatisé et audité. |
| Performance | Requêtes analytiques longues (SAS sur SNIIRAM). Pas de cache. Chaque analyse repart de zéro. | Sub-seconde pour les requêtes BI courantes (Warp Speed). Matérialized views pour les analyses répétitives. |
| IA & exploration | Accessible uniquement aux Data Scientists maîtrisant SAS/R/Python. Barrière technique élevée. | AIDA accessible à tous les profils. Gouvernée, auditée, conforme SNDS. Signaux faibles détectables. |
| Réutilisation | Quasi nulle : chaque équipe reconstruit ses propres pipelines de données. | Maximale : les Data Products sont la brique de base réutilisée par tous les projets. |

Document confidentiel — Atelier Starburst × CNAM — Évreux, 30 avril 2025 · Basé sur le CA DDSI du 8 avril 2026