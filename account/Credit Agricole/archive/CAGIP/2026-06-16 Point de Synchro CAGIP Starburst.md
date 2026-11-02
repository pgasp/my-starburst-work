# Point de Synchro CAGIP Starburst

Lundi 16 juin 2026

## Attendees
- Gilles Barthe (CAGIP — Lead FLH)
- Thierry Salmon-Legagneur (Starburst AE)
- Pascal Gasp (Starburst SA)

## Action Items
- **Gilles** → Envoyer mail à Arnaud Nujurally (CACI) pour reprendre contact (vient de rentrer congé paternité le 15/06)
- **Gilles** → Mail à Sabine/Céline Boucher (assurances CA) pour sponsor hybridation
- **Gilles** → Aligner Julien Legrand sur la fédération/hybridation comme axe de l'offre FLH
- **Gilles** → Participer aux Ateliers Dataliya groupe CA — point de contact politique Zappellini
- **Pascal + Thierry** → Prototype 10j PS : data federation + Stargate — financement via budget cluster existant
- **Pascal + Gilles** → Point de consolidation des notes post-réunion
- **Thierry** → Explorer visite à Dublin chez CACI (recommandation forte de Gilles)

## Meeting Summary
Revue complète du portefeuille FLH avec Gilles. Point entité par entité — statuts, contacts, enjeux techniques et politiques. Deux sujets transversaux majeurs : (1) la fédération hybride GCP/on-prem (données C4) comme axe à valider avec Julien Legrand, (2) la navigation politique autour de Zappellini et de la nouvelle entité data CA groupe en création (CAGIP = bras armé, ~100M€).

---

## Points d'avancement par entité

### AVEM
- Cluster FLH CAGIP en production — AVEM reste en Hors-Prod
- 2 clusters prévus : Prod + Hors-Prod
- **Use case confirmé :** PowerBI Online → Power BI Gateway → ODBC → Starburst (agrégation)
- En mode projet, livraison Starburst imminente
- Contacts cluster CLP confirmés : Charlotte Doucin (CdP), Farid El Gorche (Architecte)
- **Prochaine étape :** pitcher Data Products → Data Marketplace

### CAA (Crédit Agricole Assurances)
- Cluster PoC Trino en place — basculement Starburst prévu juin/juillet 2026 (cluster Dev), urgence signalée
- Demande fédération GCP/on-prem données C4 : **en pause**, non validé par CAA
- Cadrage on-prem FLH en cours : Option 1 hub d'intégration / Option 2 batch
- Architecte CAA : Yannick Godin (à confirmer)
- **Action PoV :** prototype 10j PS data federation + Stargate ; Gilles + Thierry trouvent sponsor

### CACI *(filiale CAA — assurance emprunteur, Dublin)*
- Filiale CAA créée suite à rachat, basée à Dublin, pleinement dans l'écosystème CA
- Arnaud Nujurally (business) — rencontré en **février 2026** quand il était encore chez CAAS, maintenant chez CACI. Revenu de congé paternité le **15 juin 2026**.
- Paul Quirke = homologue technique d'Arnaud
- Données C4 (pathologies, sinistres, médicales) — **interdites de cloud**, vision très conservatrice
- Pas de vision customer journey ni d'intégration Starburst dans le stack analytics
- Domaines de données en construction autour de GCP ; enjeu : lier C4 on-prem au reste de l'archi GCP
- **Intérêt Starburst :** requêtage C4 on-prem, permettre aux BU d'accéder C3+C4 sans friction
- Recommandation : aller les voir **à Dublin** en personne
- **Next step :** Gilles envoie mail à Arnaud ; Arnaud + Paul discutent d'abord avec Analytics Modernization groupe

### CACIB
- **CDH (Compliance Data Hub)** : cluster Starburst en livraison, Lotfi Elgherbi contact, onboarding en cours. Migration vers v480 LTS envisagée juste après livraison. Benoît Le Cadre + Joël Descombes (TL) contents.
- **Data Factory** : migration depuis Power BI, livraison **mi-juillet** avec Starburst inclus. Jean-Philippe Dallaire contact.
- **CM IT (Capital Markets)** : réversibilité GCP — à suivre
- **CMTP** : en pause, horizon fin d'année
- **FCP (Fast Coding Platform)** : en pause — Yvan Bourdon (sponsor) parti, projet probablement migré vers cloud public (Colab/GCP)
- **Optimus (Vyne)** : projet clos — use case non adapté

### CA Egypte
- Infatech a revu et amélioré l'architecture suite aux commentaires du groupe CA
- Soumission au groupe pour approbation prévue **cette semaine** (semaine du 16 juin)
- Phase commerciale démarrera après approbation de l'architecture
- Contact CA côté: Clément Wozniak (mentionné)

### CAGIP *(entité)*
- Cluster Hors-Prod livré
- Objectif CMDB : collecter toutes les données techniques de l'infrastructure
- Benjamin Xambo = architecte data CAGIP
- **Enjeu politique :** nouvelle entité data CA groupe en cours de création (~100M€) — CAGIP = bras armé désigné. Enjeux de gouvernance et de positioning à surveiller.

### CALF
- Réversibilité data plateforme — rien d'engagé
- Dernier ping : septembre 2025
- À relancer

### CAPFM (ex CACF)
- Très contents de Snowflake : gestion finops + refacturation entre métiers via crédits
- Réversibilité Snowflake = analyse de gap + criticité, pas encore engagé

### CAPS
- Construction data plateforme accompagnée par Accenture
- Ping reçu le matin du 16 juin
- Accenture = acteur très influent dans les décisions (agenda propre — point de vigilance)

### CASA
- Prod livrée côté CAGIP pour BALE IV / SR / Maestro ; bascule progressive par les entités (fin d'année cible)
- EDFG : go-live fin 2026, projet sur 4 ans
- Cortex : démarrage
- **Cible stratégique : Zappellini** — vision marketplace + LLM cross-selling alignée avec notre architecture. À pitcher via Ateliers Dataliya groupe CA.
- Rémy Colin (architecte CASA) = bon contact
- **Julien Legrand** = sponsor offre FLH — à convaincre que la fédération fait partie de l'offre

### CATS
- AI Studio : cluster Dev livré
- Halo : cluster PoC livré
- TA Data (Tour Applicative) : cluster PoC
- Sortie Cloudera : pas de statut — à clarifier

### LCL
- Tout en pause
- POC IMMO : redémarre
- EasyPart / EasyPro : migration vers cloud public GCP

---

## Enjeux transversaux

**Fédération hybride GCP/on-prem (données C4)**
Sujet critique pour CAA, CACI, et plusieurs autres entités. Gilles ne peut pas avancer sans sponsor validé côté CA. Stratégie : prototype 10j (Pascal + Mohamed), en parallèle Gilles + Thierry cherchent le bon sponsor (Sabine Boucher côté assurances, Julien Legrand côté offre FLH). Ne pas se retrouver avec un démonstrateur sans débouché.

**Accenture**
Très présent et influent (CAPS, CAA). Agenda propre, ne facilite pas l'accès à Starburst. Approche recommandée : prototype prouvant la valeur, puis convaincre par le bas.

**Nouvelle entité data CA groupe**
En cours de création (~100M€). CAGIP = bras armé désigné. Enjeux politiques forts autour de qui la porte (Zappellini ?). Starburst doit arriver chez le bon interlocuteur avant que les décisions soient prises.

**Julien Legrand**
Sponsor de l'offre FLH, offre en croissance exponentielle. Mais freine sur la fédération car aucune décision n'est prise — personne ne veut prendre le risque. À convaincre que la fédération est dans l'offre.
