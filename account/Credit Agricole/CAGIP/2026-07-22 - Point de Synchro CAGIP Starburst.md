**Attendees:**
- Gilles Barthe — CA-GIP, responsable plateforme data (FLH / Starburst)
- Thierry Salmon-Legagneur — Starburst, Account Executive
- Pascal Gasp — Starburst, Sr Solution Architect

**Action Items:**
- Pascal + Thierry — Préparer et animer une présentation Starburst pour Christophe Jourdan et les architectes/développeurs ISAP (Singapour) : migration SQL Server → object storage + fédération — semaine du 28 juillet (Thierry) ou semaine du 4 août (Pascal seul)
- Pascal + Ravidu — Avancer sur le sujet intégration OpenMetadata ↔ Starburst : préparer une démo/PoC
- Pascal + Thierry — Préparer l'événement Starburst d'octobre : cibler les DSI cluster + entités (LCL, CATS, AVM, Assurance...) — Antoine Rousseau (CPO CAGIP) est sponsor interne
- Thierry — Construire en interne un package licence "developer" pour couvrir le use case dev local sur Mac (Docker Compose / minikube) — estimation : 300–1000 développeurs CA Groupe, ~2–4 vCPUs chacun
- Thierry — Préparer proposition expansion licence 1000–1500 vCPUs pour commande septembre/octobre 2026 (~750K–1M$)

**Meeting Summary:**
- Présentation prévue pour ISAP (Singapour) — architectes + développeurs de l'entité risk — Christophe Jourdan à Paris, Jean-Philippe Dallaire à Singapour (transverse) — focus migration SQL Server → object storage + fédération
- Sujet licence developer : les équipes CA Groupe migrent vers Mac + Docker Compose/minikube ; elles veulent un mini cluster Starburst local pour simuler leurs pipelines (DBT, Airflow, etc.) avant CI/CD. Problème : licence server-based non contrôlable sur poste dev. Thierry propose un package developer estimé par tête (2–4 vCPUs/dev) sans tracking individuel
- Gilles confirme que Kajip prépare une offre Starburst pure indépendante (déjà validée avec le CIPO) ; annonce prévue septembre avec commande entre 1000–1500 vCPUs
- Événement Starburst en octobre porté par Antoine Rousseau (CPO CAGIP) : objectif mettre les DSI cluster (côté Kajip) dans le viseur Starburst avant de demander un budget >1M$ — fédération, data marketplace, IA
- OpenMetadata : Gilles souligne qu'EDFG prépare un data catalogue "statique" pour fin d'année qui risque d'être décevant → opportunité pour Starburst d'arriver avec une démo convaincante. Sujet à travailler avec Pascal + Ravidu
- Urbanisation Data Products : Gilles demande du matériel sur la modélisation correcte (data products core vs dérivés, ownership, domaines). LCL et l'Assurance ont des besoins similaires
- Hybridisation / Assurance CA : Gilles confirme que le vent tourne (BigQuery moins préféré), CAGIP pousse vers une offre Starburst pure
- LCL revient dans le scope — travaille sur segmentation des usages et data products

*(No Chorus recording — call de sync rapide)*

---------

# Point de Synchro CAGIP Starburst

Mardi, 22 juillet 2026

## Présentation ISAP Singapour — Christophe Jourdan

- L'entité risk de Singapour (ISAP — IT de CA Singapore pour Kajip) a demandé une présentation Starburst pour ses architectes et développeurs.
- Contact principal à Paris : **Christophe Jourdan** — rattaché Kajip, pas spécifiquement à la practice risk.
- Contact à Singapour : **Jean-Philippe Dallaire** — profil transverse, développement pour tous les métiers.
- La demande initiale vient de Christophe Jourdan : présentation en contexte migration SQL Server → object storage, puis fédération.
- Format : Zoom, 10h–11h30. Gilles s'ajoute en observateur, Thierry organise l'invite.
- **Timing** : semaine du 28 juillet si Thierry disponible, semaine du 4 août sinon (Pascal seul).
- Gilles voit une opportunité : plusieurs projets ISAP pourront s'appuyer sur cette présentation pour avancer également sur Data Products et EDFG.

## Licence developer — Modèle dev local Mac / Docker Compose

### Contexte

- Kajip et le Groupe CA migrent massivement les postes développeurs vers Mac (M5). Le Mac devient le poste de développement, le PC restant le poste bureautique.
- Les développeurs travaillent avec Docker Compose / minikube : mini environnement local avec MinIO, Trino/Starburst, Spark pour simuler leurs pipelines avant de les pousser en CI/CD.
- Le sujet Starburst est de plus en plus présent dans ce modèle car les équipes migrent de Trino vers Starburst pour accéder au data catalog (migration Nessie → Starburst Data Catalog en cours chez CAGIP).

### Problème licence

- Starburst est sous licence server-based. CAGIP ne peut pas contrôler les installations sur les postes des développeurs (autonomie forte, pas de contrôle centralisé).
- Risque : prolifération incontrôlée de clusters, contournement du FLH centralisé.
- Gilles envisage de gérer la licence comme un secret (image Docker Compose fournie par CAGIP avec licence embarquée), mais reconnait que c'est difficile à sécuriser vraiment.

### Proposition Thierry

- Package licence "developer" : estimer un nombre de développeurs potentiels (CA Groupe = ~3000 devs, hypothèse 10–30% → 300–1000), facturer un coût par tête (~2 vCPUs/dev, soit ~1500€/dev/an).
- Garantie contractuelle que ces licences restent sur postes dev et ne spawn pas de clusters prod.
- Ajustement régulier selon les métriques d'usage (Starburst ne contrôle pas la consommation réelle, mais CAGIP déclare les usages).
- **Prochaine étape** : Thierry travaille en interne sur la faisabilité de ce package avant septembre.

## Expansion licence — Commande septembre/octobre 2026

- Contrat actuel : ~150 vCPUs.
- Prochaine commande estimée par Gilles : **1000–1500 vCPUs** — probablement 1000 dans un premier temps, extension rapide vers 1500 à mesure que EDFG, l'Assurance, LCL et CATS "se réveillent".
- Tarif indicatif évoqué : ~750K$ pour 300 vCPUs (doublement) → 750K–1M$ pour la prochaine tranche sur 3 ans.
- Le seuil du million est un seuil de visibilité DSI chez CAGIP → nécessite l'accord du DSI cluster (pas uniquement Gilles). D'où l'urgence de l'événement octobre.
- **Kajip prépare une offre Starburst pure** : validée avec le CIPO ce matin même. Techniquement déjà faisable (spawn Starburst + MinIO dans des namespaces dédiés). Quelques travaux d'ingénierie financière restants avant fin septembre.

## Événement Starburst — Octobre 2026

- Initiative portée par **Antoine Rousseau** (CPO — Chief Program Officer CAGIP, responsable de tous les Product Owners) et Gilles.
- Objectif : mettre Starburst dans le viseur des **DSI cluster** (côté Kajip) avant de leur soumettre un budget >1M$.
- Format envisagé : type "Club Utilisateur Starburst" mais avec les DSI des entités + cluster — fédération, data marketplace, IA.
- Entités cibles : AVM, CATS, LCL, Assurance CA, EDFG.
- **Prochaine étape** : Gilles travaille avec Antoine Rousseau et ses adjoints pendant ses vacances (2 semaines). Pascal et Thierry à solliciter pour contenu et présence.

## OpenMetadata ↔ Starburst — Démo à construire

- Gilles soulève le sujet qu'il avait déjà posé : intégration OpenMetadata avec Starburst.
- Contexte interne : **EDFG** prépare un data catalogue / marketplace "statique" pour fin d'année. Gilles anticipe que le résultat sera décevant.
- Stratégie : arriver en "sauveur" avec une démo OpenMetadata ↔ Starburst convaincante au moment où EDFG déçoit.
- Gilles est prêt à co-investir (R&D partagée côté CAGIP + Starburst) pour préparer cette démo.
- **Interlocuteur Starburst côté PS** : Ravidu — à impliquer avec Pascal sur ce sujet.
- **Prochaine étape** : Pascal + Ravidu lancent le sujet ; Gilles organise un point dédié.

## Urbanisation Data Products — Besoin de matériel

- Gilles demande du matériel sur la modélisation des data products : comment structurer correctement (core vs dérivés, ownership, domains, RECS).
- Même besoin chez **LCL** (segmentation des usages, data products) et **Assurance CA** (>40 data domains en cours de modélisation).
- Thierry confirme que Starburst a du contenu : CDO (Chief Data Officer video), équipe PS Data Products.
- **Prochaine étape** : Thierry partage le matériel existant ; évaluer si une session PS est pertinente.

## Assurance CA — Hybridisation

- Gilles confirme que l'Assurance CA, qui risquait de partir sur BigQuery, est en train de revenir dans une logique d'hybridisation.
- CAGIP pousse vers une offre Starburst pure qui couvrirait toutes les entités, y compris l'Assurance.

## LCL — Retour dans le scope

- LCL travaille actuellement sur segmentation des usages et data products côté Kajip.
- LCL = ~39 cas d'usage identifiés — potentiel important.
- Pas de next step défini à ce stade, mais à surveiller.
