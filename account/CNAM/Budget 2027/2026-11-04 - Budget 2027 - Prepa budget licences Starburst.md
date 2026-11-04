**Réunion :** CNAM - Starburst — préparation du budget 2027 (licences Starburst) — mercredi 4 novembre 2026, 09h25 (Zoom)

_Source : transcription automatique FR/EN de qualité moyenne (noms propres déformés : « De Mex / Dumex » = DEMEX, « Mathis / Matisse » = Matis, « Siam / Sciam » = SIAM, « Starget » = Stargate, « Lia » = l'IA, « élite argentique / Atlantic layer » = Elite AI Agentic Layer) + capture du tableau blanc Zoom dessiné par Stéphane Monlibert. Réunion tenue par Thierry ; Pascal absent. Note déposée par l'agent sr-solution-architect à la demande de Pascal. Les inférences sont marquées _(inférence)_._

**Attendees:**
- Stéphane Monlibert — CNAM (Évreux), Architecte Technique
- Thierry Salmon-Legagneur — Starburst, Account Executive

**Action Items:**
- [ ] Stéphane Monlibert : envoyer à Thierry par mail, avant le déjeuner du 04/11, un tableau Excel : à gauche l'existant (prod / hors prod), à droite la projection 2027 — nouveaux projets (SIAM, Matis…), nombre de vCPU et niveau de licence visé pour chacun, avec si possible une date de démarrage
- [ ] Stéphane Monlibert : rappeler Cédric Closier immédiatement pour caler les chiffres ; lui passer le message de Thierry (Starburst aide beaucoup la CNAM sans facturer, en contrepartie faire passer a minima Matis en décembre)
- [ ] Stéphane Monlibert : prévenir l'équipe Matis que la ligne budgétaire de 250 k€ est trop basse — prévoir plutôt 300 k€ TTC
- [ ] Thierry : répondre dans la journée avec une estimation « grosse maille » haute, sans remise, sur un contrat de 3 ans, avec prorata selon les dates de démarrage
- [ ] Thierry : obtenir en interne l'approbation d'avoir des niveaux de licence différents selon les clusters
- [ ] Thierry : contacter Cédric Closier pour viser une commande en décembre (a minima Matis, si possible l'ensemble)

**Meeting Summary:**
- Stéphane Monlibert doit fournir ses budgets 2027 le 05/11 ; ils seront ensuite arbitrés (décision côté Cédric Closier, pas Christophe Bechemil).
- Existant rappelé : DEMEX 128 vCPU prod + 48 hors prod (176, fin le 30/10/2027) ; plateforme Big Data 96 prod + 48 hors prod (144, fin le 31/01/2029), toutes deux en SEP.
- Matis : ligne budgétaire existante de 420 CPU / 250 k€ ; Thierry recalcule ~250 k€ HT, soit ~300 k€ TTC à budgéter.
- Cible discutée : Stargate entre trois clusters (DEMEX et Big Data à Évreux, nouveau cluster SIAM à Strasbourg), Matis isolé ; montée de niveau de licence (Elite, Elite Agentic) et forte croissance de la plateforme Big Data (au moins ×2).
- Nouveau cas d'usage : industrialisation nationale d'une expérimentation IA de détection de fraude sur factures, à héberger sur la plateforme Big Data d'Évreux.
- Objectif de Thierry : signer une commande en décembre ; Stéphane estime que le reste relèvera du budget 2027.

### 1. Contexte budgétaire
- Les budgets CNAM sont en TTC ; une fois acceptés, ils ne peuvent pas être dépassés. Stéphane préfère budgéter un peu trop que pas assez (« il faut pas qu'il y ait trop non plus, mais s'il y a un petit peu trop, c'est pas grave »). Il y aura des vases communicants entre besoins.
- C'est un budget « grosses mailles », suivi d'arbitrages.
- Message reçu par Stéphane : avec la hausse des prix du hardware, il sera plus facile de faire passer des licences que du matériel — mais sans hardware supplémentaire, des licences n'ont aucun intérêt pour lui. Il doit aussi chiffrer le matériel de la nouvelle infra.
- Atelier « trajectoire data » la veille (03/11) avec le Data Office : volonté de croiser des données entre SIAM (Strasbourg), DEMEX et Big Data. Les cas d'usage précis ne sont pas encore exprimés.

### 2. Matis
- Ligne budgétaire existante côté Matis : 420 CPU, 250 000 € (TTC selon Stéphane).
- Calcul de Thierry (prix SEP via le circuit de distribution, avec ~12 % de marge intermédiaire) : ~694 $ par vCPU × 400 vCPU = 277 760 $ HT ≈ 248 k€ HT (1 000 $ = 893 €) → arrondi 250 k€ HT → ×1,2 = **300 k€ TTC** à budgéter. Le montant final devrait être inférieur.
- Matis n'a besoin d'aucune interconnexion avec les autres clusters : SEP suffit.
- Stéphane pense que la commande Matis arrivera plus vite que le reste.

### 3. Existant et échéances (selon Thierry)
- DEMEX : 176 vCPU (128 prod + 48 hors prod), contrat jusqu'au **30/10/2027** → Stéphane doit a minima budgéter la fin d'année 2027.
- Big Data : 144 vCPU (96 prod + 48 hors prod), contrat jusqu'au **31/01/2029**.
- Thierry rappelle que les vCPU couvrent tous les environnements, pas seulement la prod.

### 4. Cible : Stargate entre trois clusters et niveaux de licence
- Tableau blanc (capture, « SB » = Starburst) :
  - **MATIS** : base reliée à **SB SEP**, séparée du reste par un trait (pas d'interconnexion).
  - **DEMEX** (Évreux) : base DEMEX reliée à **SB E** (Starburst Elite).
  - **Plateforme Big Data** (Évreux) : S3 / BD relié à **SB EA** (Starburst Elite Agentic, souligné), avec plusieurs bases empilées.
  - **CT Strasbourg** : **SB** relié à **SIAM E** (nouveau Starburst Elite devant SIAM) et plateforme **MISTRAL** ; flèche de SB EA vers MISTRAL (consommation du LLM Mistral par le Starburst Elite Agentic).
  - Traits entre SB E, SB EA et SB SIAM : Stargate entre les trois clusters.
  - **TOULOUSE** (en bas) : plusieurs flux vers Évreux (données des CPAM centralisées par le CTI de Toulouse).
  - _Inférence : le « E » de « SIAM E » est lu comme le niveau Elite du Starburst, cohérent avec la discussion._

Schéma de la cible (tableau blanc + tableau de besoins 2027 de Stéphane Monlibert, voir § 7 — besoins avant arbitrage CNAM) :

```mermaid
flowchart LR
    TOULOUSE["CTI Toulouse<br/>données de toutes les CPAM"]

    subgraph EVREUX["Évreux"]
        direction TB
        BD_S3[("Plateforme Big Data<br/>S3")]
        BD_SB["Starburst Elite Agentic (prod)<br/>96 → 200 vCPU prod au 01/06/2027<br/>hors prod : 48 vCPU, reste SEP"]
        D_SB["Starburst Elite (prod)<br/>128 → 200 vCPU prod au 01/04/2027<br/>hors prod : 48 vCPU, reste SEP"]
        D_DB[("DEMEX")]
        BD_S3 --- BD_SB
        D_DB --- D_SB
    end

    subgraph STRAS["CT Strasbourg"]
        direction TB
        S_SB["Starburst Elite (nouveau)<br/>200 vCPU prod au 01/06/2027<br/>pas de hors prod"]
        S_DB[("SIAM")]
        MISTRAL["Plateforme Mistral<br/>16 GPU H200"]
        S_DB --- S_SB
    end

    subgraph MATIS["Matis — isolé, sans Stargate"]
        direction TB
        M_DB[("Sources Matis")]
        M_SB["Starburst SEP<br/>400 vCPU prod + 40 hors prod<br/>au 01/04/2027"]
        M_DB --- M_SB
    end

    TOULOUSE -- "une base consolidée" --> BD_S3
    D_SB <-. "Stargate" .-> BD_SB
    BD_SB <-. "Stargate" .-> S_SB
    BD_SB -- "appel LLM (IA fraude)" --> MISTRAL
```

_Le schéma reprend la demande de Stéphane Monlibert (trois niveaux de licence différents) ; l'autorisation commerciale de niveaux différents par cluster reste à obtenir par Thierry._
- Stargate envisagé entre DEMEX, Big Data et SIAM pour croiser des données. SEP ne contient pas Stargate → passage en Elite nécessaire.
- Grille de prix rappelée par Thierry : Elite = SEP × 1,3 ; Elite Agentic (AI Agentic Layer, avec l'IA) = Elite × 1,3, soit SEP × 1,69. Thierry pourrait tenter de ramener le coefficient global vers 1,5.
- Demande de Stéphane : Elite pour DEMEX et SIAM, **Elite Agentic uniquement sur la plateforme Big Data d'Évreux** (cas d'usage IA sans données venant des autres sources), SEP pour Matis.
- Réponse de Thierry : commercialement, c'est en théorie « tout ou rien » (même niveau partout) ; il va chercher l'autorisation d'avoir des niveaux différents. Alternative : tout en Elite Agentic à un tarif global réduit.
- Stéphane doute d'aller jusqu'à l'Elite Agentic en 2027 à Évreux, mais veut le mettre au budget.
- Thierry rappelle que Pascal garde la démo IA « au chaud ».
- SIAM : nouveau cluster à installer à Strasbourg, à passer directement en Elite. Chiffre « grosse maille » envisagé : **200 vCPU**, probablement pas tous consommés en 2027. Cédric Closier juge 200 vCPU pour SIAM incohérent avec une plateforme Big Data, point central du mesh, qui en aurait deux fois moins.
- DEMEX : a priori déjà servi ; Cédric suggère « de charger un petit peu en vCPU ». Pas d'augmentation chiffrée.
- Plateforme Big Data : à grossir, **au minimum ×2**, peut-être ×2,5 à ×3 (Stargate avec DEMEX et SIAM, données de toutes les CPAM, nouveaux projets). Changement d'offre nécessaire (SEP → Elite), alors qu'elle est payée jusqu'au 31/01/2029 → upgrade de l'existant + vCPU supplémentaires.

### 5. Nouveau cas d'usage : IA de détection de fraude sur factures
- Une CPAM de Strasbourg (hors CT de Strasbourg) a expérimenté seule, sur une carte RTX 5090, de petits modèles entraînés sur le format de factures de son département, puis un autre LLM pour détecter les fraudes, avec un front développé en interne pour remonter les cas à contrôler. Tout est en open source.
- Présenté au DG, qui veut l'industrialiser au niveau national. Selon Stéphane, il s'agit de passer à grande échelle sans réelle industrialisation ; le code maison n'est pas au niveau en sécurité pour la prod, et la CNAM ne peut pas maintenir une dizaine de produits open source.
- Les données (factures de toutes les CPAM) sont centralisées par le CTI de Toulouse, qui enverra une grosse base unique vers le S3 de la plateforme Big Data d'Évreux. Les traitements tourneraient sur la plateforme Big Data ; les résultats sont aujourd'hui stockés dans PostgreSQL, interrogé par l'application maison (reprise un pour un de l'expérimentation).
- Le modèle actuel ne suffira pas à traiter les formats de factures de tous les départements.
- Position de Stéphane : se rapprocher de Starburst pour faire « plus pro », avec moins d'outils et du support. Le CT de Strasbourg dispose d'une plateforme Mistral (16 GPU H200) : l'idéal serait que Starburst consomme l'API Mistral plutôt que d'empiler des briques.
- Thierry : raison supplémentaire de grossir la plateforme Big Data, chaque usage de ce type étant une charge à prendre en compte.

### 6. Calendrier commercial et relation
- Objectif de Thierry : faire passer a minima Matis en décembre, si possible l'ensemble, avec des dates de démarrage échelonnées (ex. 1er mars, 1er juin, 1er septembre) et un prorata.
- Stéphane : le reste relèvera du budget 2027. Thierry affirme que le budget 2027 peut être consommé à partir de décembre ; Stéphane n'en est pas sûr.
- Christophe Bechemil ne peut pas décider des dates d'achat ; la décision revient à Cédric Closier une fois les arbitrages faits.
- Thierry indique être sous pression en interne sur le temps investi par Starburst (Pascal très sollicité, en avant-vente, sans proposition de services facturable — confirmé par Christophe Bechemil). Il demande à Stéphane de relayer ce point auprès de Cédric.

### 7. Tableau des besoins 2027 (envoyé par Stéphane Monlibert le 04/11)
_Liste de besoins avant arbitrage : elle doit encore passer le filtre des arbitrages budgétaires côté CNAM._

| Projet | Phase | vCPU actuels | Niveau actuel | Fin actuelle | vCPU 2027 | Niveau 2027 | Date du changement | Différentiel | Commentaire |
|---|---|---|---|---|---|---|---|---|---|
| DEMEX | PROD | 128 | SEP | 30/10/2027 | 200 | Elite | 01/04/2027 | 72 | passage de 128 à 200 et de SEP vers Elite |
| DEMEX | Hors PROD | 48 | SEP | 30/10/2027 | 48 | SEP | — | 0 | Pas de hors prod à croiser (pas besoin de Stargate) |
| BigData | PROD | 96 | SEP | 31/01/2029 | 200 | Elite IA | 01/06/2027 | 104 | passage de 96 à 200 et de SEP vers Elite IA |
| BigData | Hors PROD | 48 | SEP | 31/01/2029 | 48 | SEP | — | 0 | Pas de hors prod à croiser (pas besoin de Stargate) |
| Matis | PROD | — | — | — | 400 | SEP | 01/04/2027 | 400 | |
| Matis | Hors PROD | — | — | — | 40 | SEP | 01/04/2027 | 40 | |
| SIAM | PROD | — | — | — | 200 | Elite | 01/06/2027 | 200 | |
| SIAM | Hors PROD | — | — | — | 0 | — | 01/06/2027 | 0 | Pas de hors prod |

- Total : 320 vCPU aujourd'hui → 1 136 vCPU en 2027, soit +816 vCPU (dont 440 pour Matis).
- Équivalent SEP indicatif avec la grille citée en séance (Elite ×1,3 ; Elite IA ×1,69), hors remise : 536 vCPU SEP + 400 vCPU Elite (= 520) + 200 vCPU Elite IA (= 338) ≈ 1 394 vCPU équivalent SEP _(calcul indicatif, à valider par Thierry)_.

Points d'attention _(inférence)_ :
- Hors prod laissé en SEP sur DEMEX et Big Data, et pas de hors prod pour SIAM : Stargate et les fonctions Elite / IA ne pourraient être testés qu'en prod. Mélange de niveaux au sein d'un même cluster, en plus de niveaux différents entre clusters — à faire valider commercialement par Thierry.
- Big Data : 96 → 200 vCPU en prod (×2,1), au bas de la fourchette évoquée en séance (×2 à ×3), alors que les données de toutes les CPAM et le cas d'usage fraude vont y arriver.
- Dates de changement en avril et juin 2027, alors que Thierry vise une commande Matis en décembre 2026.

### Points à suivre pour Pascal _(inférence)_
- Le sizing SIAM (200 vCPU) et Big Data (×2 à ×3) a été posé sans chiffrage technique (« on va pas avoir le temps de chiffrer, de voir avec Pascal ») : un dimensionnement par cas d'usage reste à faire, cohérent avec la demande d'atelier déjà notée le 13/10.
- Stargate entre trois clusters : comportement de la propagation d'identité et de BIAC entre clusters à sourcer avant de s'engager (déjà en action ouverte).
- Cas d'usage fraude : piste d'architecture Starburst (Elite Agentic) + LLM Mistral on-prem du CT de Strasbourg, à préparer pour la démo IA.
