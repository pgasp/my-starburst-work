
# Suivi Projets FLH — Crédit Agricole
> Squad Kompute · Offre Flexible LakeHouse (Starburst)
> Dernière mise à jour : 2026-06-16

---

## Synthèse

| Entité               | Projet(s)                                                   | Cluster         | Statut                                                                           | Action ouverte                                               |
| -------------------- | ----------------------------------------------------------- | --------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| AVEM                 | Data Platform                                               | CLP (Prod + HP) | 🟡 CAGIP en prod — AVEM en Hors-Prod                                             | Collecter consommation · Pitcher Data Product                |
| CAA                  | Modernisation Analytics · Data Hub · Fédération GCP/on-prem | GEA             | ⏸️ En pause — non validé CAA                                                     | PoV 10j PS data federation + Stargate · Trouver sponsor      |
| CACI *(filiale CAA)* | Fédération C3/C4 · requêtage on-prem données médicales      | *(FLH/GEA ?)*   | 🔵 Découverte — discussion interne Analytics Modernization en cours              | Attendre retour Arnaud + Paul                                |
| CACIB                | Optimus · CDH · CMTP · FCP · CM IT · POC Data Factory       | CIB             | 🟠 Mixte — CDH + Data Factory actifs · CMTP + FCP en pause · Optimus clos        | CDH cluster en livraison · Data Factory livraison mi-juillet |
| CA Egypte            | Data Platform / LakeHouse                                   | BCP             | 🟡 Architecture soumise au groupe cette semaine — phase commerciale après approbation | Suivre approbation architecture                              |
| CAGIP                | Data Platform (CMDB)                                        | CAGIP           | 🟡 Cluster Hors-Prod livré                                                       | Identifier cluster Prod · intégrateur                        |
| CALF                 | Réversibilité data plateforme                               | CFS (SFS)       | ⏸️ En veille — dernier contact sept. 2025                                        | Reprendre contact                                            |
| CAPFM (ex CACF)      | France + Corp (réversibilité Snowflake)                     | CFS (SFS)       | ⚠️ Snowflake en place — finops + refacturation entités · réversibilité à engager | Contacts à compléter                                         |
| CAPS                 | Data Platform                                               | CLP             | 🔵 En cours — accompagné Accenture                                               |                                                              |
| CASA                 | BALE IV · SR · Maestro · EDFG · CORTEX                      | CXI             | 🟡 En cours — go-live fin 2026                                                   | Pitcher EDFG via Zapelinnie                                  |
| CATS                 | Sortie Cloudera · TA Data · Halo · AI Studio                | BCR (BPCR)      | 🟠 Mixte — AI Studio Dev livré · Halo + TA PoC livrés · Cloudera sans statut     | Statut Sortie Cloudera à clarifier                           |
| LCL                  | EasyPart · EasyPro · POC IIMO · Sortie Cloudera             | BPC             | ⏸️ En pause — POC IMMO redémarre · EasyPart/EasyPro migration GCP                | Suivre redémarrage POC IMMO                                  |

---

## AVEM

**Statut :** 🟡 Infrastructure FLH (CAGIP) en production — AVEM reste en Hors-Prod

| Champ | Détail |
|-------|--------|
| **Livraison** | Cluster FLH CAGIP en production — workloads AVEM encore en Hors-Prod |
| **Use case** | PowerBI online — **repriorisé** |
| **Clusters** | 2 clusters prévus : **Prod** + **Hors-Prod** |
| **Template cluster Prod** | Starburst FLH — 4 nœuds × 16 cœurs × 64 Go RAM |
| **Actions ouvertes** | Collecter la consommation des 2 clusters |
| | 📍 Organiser une rencontre pour pitcher **Data Product** |

### Contacts
| Rôle | Programme | Cluster CLP |
|------|-----------|-------------|
| Directeur de programme | DAIRAIN, Morgane | |
| Chef de Projet | | DOUCIN, Charlotte |
| Architecte | DUFOURNEL, Fabien | EL GORCHE, Farid |
| Tech Lead | | |
| Responsable de Production | | |
| AppOps | | |
| Astreinte Run | | |

### Notes
> *(à compléter)*

---

## CAA

**Statut :** ⏸️ En pause — non validé par CAA à ce jour

| Champ                | Détail                                                                                                                         |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **Projet(s)**        | Modernisation Analytics · Data Hub · Fédération de données GCP/on-prem                                                         |
| **Clusters**         | GEA (x2)                                                                                                                       |
| **Use case**         | Fédération de données hybride GCP / on-prem — données C4                                                                       |
| **Contexte**         | Demande de porter Starburst sur GCP pour hybridation — sujet mis en pause, non validé CAA                                      |
| **Cluster actuel**   | Cluster PoC Trino en place                                                                                                     |
| **Basculement**      | Passage Starburst prévu **juin/juillet 2026** — cluster Dev                                                                    |
| **Cadrage en cours** | Cluster Starburst on-prem dans FLH, toutes données C4                                                                          |
| **Option 1**         | Utiliser le hub d'intégration pour pousser les données dans le cloud                                                           |
| **Option 2**         | Mise en place de batchs pour push data dans le cloud                                                                           |
| **Actions ouvertes** | 📍 Proof of Value : prototype 10 jours PS — data federation + Stargate pour démontrer la valeur de Starburst sur l'hybridation |
|                      | 📍 Gilles + Thierry : trouver un sponsor pour démontrer la valeur                                                              |

### Contacts
| Rôle | Modernisation Analytics | Data Hub |
|------|------------------------|----------|
| Directeur de programme | | |
| Chef de Projet | | |
| Architecte | | |
| Tech Lead | | |
| Chef de Projet cluster (GEA) | PHILIPPON, Eric | |
| Architecte cluster | BONNEVIE, Sébastien | |
| Responsable de Production | | |
| AppOps | | |
| Astreinte Run | | |

### Notes
> Architecte CAA : Yannick Godin (à confirmer).
> Basculement Trino → Starburst (cluster Dev) en urgence juin/juillet.
> Fédération GCP/on-prem (données C4) : en pause — prototype 10j PS + recherche sponsor (Sabine Boucher côté assurances, Julien Legrand côté offre).

---

## CACI *(filiale CAA)*

**Statut :** 🔵 Découverte — pas encore de vision Starburst · next step : discussion interne Analytics Modernization

| Champ | Détail |
|-------|--------|
| **Description** | Assurance emprunteur + autres produits · créée suite à une acquisition · basée à Dublin · 100% dans l'écosystème CA |
| **Lien CAA** | Filiale de Crédit Agricole Assurances |
| **Use case** | Requêtage données C4 on-prem · fédération C3/C4 pour accès métier sans friction |
| **Données C4** | Pathologies, sinistres, données médicales — **interdites de cloud** · vision très conservatrice |
| **Contexte** | Domaines de données en cours de construction, fortement indexés sur GCP · besoin de lier C4 au reste de l'archi GCP |
| **Pain point** | Données hétérogènes (formats variés) venant de partenaires · pas de vision customer journey · pas d'intégration Starburst dans le stack analytics |
| **Intérêt Starburst** | Requêtage on-prem des données C4 sans les monter dans le cloud |
| **Actions ouvertes** | 📍 Arnaud + Paul : discussion avec équipe Analytics Modernization (approche C4 dans contexte GCP groupe) avant de revenir vers nous |

### Contacts
| Nom | Rôle |
|-----|------|
| NUJURALLY, Arnaud | Business — ex CAAS, maintenant CACI |
| QUIRKE, Paul | Technique — homologue d'Arnaud |

### Notes
> Arnaud Nujurally rencontré en **février 2026** quand il était chez CAAS. Maintenant chez CACI côté business. Revenu de congé paternité le 15/06/2026.
> Recommandation : aller les voir à Dublin en personne.
> Gilles envoie mail à Arnaud pour reprendre contact.

---

## CACIB

**Statut :** 🟠 Mixte — CDH + Data Factory actifs · CMTP + FCP en pause · Optimus clos

| Champ                | Détail                                                                                                                                               |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Projet(s)**        | Optimus (Vyne) · **Compliance Data Hub (CDH)** · CMTP · Fast Coding Platform (FCP) · Data Platform Capital Market (CM IT) · POC Data Factory · ESG ? |
| **Clusters**         | CIB (tous projets)                                                                                                                                   |
| **Use case**         |                                                                                                                                                      |
| **Actions ouvertes** |                                                                                                                                                      |

### Contacts
| Rôle                      | Optimus (Vyne)               | CDH                                                              | CMTP              | FCP           | CM IT                                 | POC Data Factory         |
| ------------------------- | ---------------------------- | ---------------------------------------------------------------- | ----------------- | ------------- | ------------------------------------- | ------------------------ |
| Directeur de programme    | HUGON, Aurélien              |                                                                  |                   |               |                                       | DALLAIRE, Jean-Philippe  |
| Architecte                |                              | ELGHERBI, Lotfi                                                  |                   |               | COUDERC, Aurélien / HARDOUIN, Vincent | CHENNAKRISHNAN, Yuvaraja |
| Tech Lead                 | HOANG, Son                   | LE CADRE, Benoit / DESCOMBES, Joel                               |                   |               |                                       |                          |
| Chef de Projet cluster    | BOURDON, Yvan / EL GAMA, Rim | PINSON, Fabien ? / ABOU EL FADEL, Majda / GONTIER, Marie Laure ? |                   | BOURDON, Yvan | Adel / Karim                          | AMIRAT, Amirouch         |
| Architecte cluster        |                              | KABAK, Samuel ?                                                  |                   |               |                                       |                          |
| Responsable de Production |                              | JAN, Olivier ?                                                   | SOUBIEN, Julien ? |               |                                       |                          |

### Notes
>**Compliance Data Hub**
> cluster Starburst en cours de livraison pour Compliance Data Hub. 
> **Data Factory** 
> Migration PBI online, Jean Phillipe Daher. passe en mode projet, livraion mi-juillet FLH inclu Starburst
> **Capital market : Data Plateforme** 
> Il s'agit de la reversibilite de GCP 
>  **CMTP** 
>  En pause 
>  **Fast Coding Platform (FCP)**
>  Data plateforme pour les Data engineer de trading pour fast coding.  en pause 
>  **Optimus (Vyne)**
>  Projet clos - use case non adapter

---

## CA Egypte

**Statut :** 🟡 Architecture en cours d'approbation groupe — phase commerciale à venir

| Champ | Détail |
|-------|--------|
| **Projet(s)** | Data Platform / LakeHouse |
| **Clusters** | BCP |
| **Use case** | |
| **Actions ouvertes** | |

### Contacts
| Rôle | Data Platform / LakeHouse |
|------|--------------------------|
| Directeur de programme | |
| Chef de Projet | |
| Architecte | |
| Chef de Projet cluster (BCP) | |
| Architecte cluster | |
| Responsable de Production | |
| AppOps | |
| Astreinte Run | |

### Notes
> Infatech a revu et amélioré l'architecture suite aux commentaires du groupe CA.
> Soumission au groupe pour approbation prévue semaine du 16/06/2026.
> Phase commerciale démarrera après approbation.
> Contact côté CA : Clément Wozniak (mentionné).

---

## CAGIP

**Statut :** 🟡 Cluster Hors-Prod livré

| Champ | Détail |
|-------|--------|
| **Projet(s)** | Data Platform (CMDB) — collecte données techniques infrastructure |
| **Clusters** | CAGIP *(cluster Prod à identifier)* |
| **Use case** | |
| **Actions ouvertes** | Identifier le cluster / intégrateur |

### Contacts
| Rôle | Data Platform (CMDB) |
|------|---------------------|
| Chef de Projet | GILLIN, Benedicte |
| Architecte | XAMBO, Benjamin |
| Chef de Projet cluster | |
| Architecte cluster | |
| Responsable de Production | |
| AppOps | |
| Astreinte Run | |

### Notes
> Plateforme data pour les donnees CAGIP. Toutes les data technique vont etre collecter les data de l'infrastructure pour alimenter la CMDB. 
> CLuster de Hors prod livre

---

## CALF

**Statut :** ⏸️ En veille — dernier contact septembre 2025

| Champ | Détail |
|-------|--------|
| **Projet(s)** | ? *(à identifier)* |
| **Clusters** | CFS (SFS) |
| **Use case** | |
| **Actions ouvertes** | Identifier le projet |

### Contacts
| Rôle | Projet ? |
|------|---------|
| Directeur de programme | |
| Chef de Projet | |
| Architecte | |
| Chef de Projet cluster (CFS) | |
| Architecte cluster | |
| Responsable de Production | |
| AppOps | |
| Astreinte Run | |

### Notes
> reversibilité de leur data platforme. rien d'engager. Dernier ping spetembre 2025

---

## CAPFM (ex CACF)

**Statut :** ⚠️ Snowflake en place — gestion finops + refacturation aux entités · réversibilité à engager

| Champ                | Détail                                                            |
| -------------------- | ----------------------------------------------------------------- |
| **Projet(s)**        | France (réversibilité Snowflake) · Corp (réversibilité Snowflake) |
| **Clusters**         | CFS (SFS)                                                         |
| **Use case**         | Réversibilité Snowflake                                           |
| **Actions ouvertes** |                                                                   |

### Contacts
| Rôle | France | Corp |
|------|--------|------|
| Directeur de programme | | |
| Chef de Projet | | |
| Architecte | | |
| Chef de Projet cluster (CFS) | | |
| Architecte cluster | | |
| Responsable de Production | | |
| AppOps | | |
| Astreinte Run | | |

### Notes
>tres content de snowflake car beaucoup de finops, ils refacturent a grain fin a leur clients
---

## CAPS

**Statut :** 🔵 En cours — construction data plateforme, accompagné Accenture

| Champ | Détail |
|-------|--------|
| **Projet(s)** | Data Platform ? |
| **Clusters** | CLP |
| **Use case** | |
| **Actions ouvertes** | Confirmer Directeur de programme |

### Contacts
| Rôle | Data Platform |
|------|--------------|
| Directeur de programme | SOMMERVOGEL, Eric ? / LIGERON, Stéphane ? |
| Chef de Projet | |
| Architecte | |
| Architecte cluster (CLP) | EL GORCHE, Farid |
| Responsable de Production | |
| AppOps | JUBENOT, Michael |
| Astreinte Run | |

### Notes
> accompagner par Accenture.  construction de data plateforme

---

## CASA

**Statut :** 🟡 En cours — go-live fin 2026 · pitch EDFG via Zapelinnie

> ⚠️ Les MOE (Études) pour BALE IV, System Risk et Maestro sont portés par **CACIB**, pas CASA.

| Champ | Détail |
|-------|--------|
| **Projet(s)** | BALE IV · System Risk (SR) · Maestro (ex Bolero) · EDFG · CORTEX |
| **Clusters** | CXI |
| **Use case** | |
| **Actions ouvertes** | |

### Contacts
| Rôle | BALE IV | System Risk (SR) | Maestro | EDFG | CORTEX |
|------|---------|-----------------|---------|------|--------|
| Directeur de programme | AUTORD-ROMERO, Florence | DEVILLE, Laurence | | | |
| Chef de Projet | BLANC, Virginie | | | | |
| Architecte | EL BOUZIRI, Zakaria | | | | |
| Tech Lead | DALE, Emmanuel / TALHA, Mohamed | MAR, Mbaye | | | |
| Chef de Projet cluster (CXI) | MAHMOUD, Ali | MAHMOUD, Ali | MAHMOUD, Ali | | |
| Architecte cluster | | NGUYEN, Anh Tai | | | |
| Responsable de Production | RAJAONA, Serge | | | | |
| AppOps | NTSAME OBIANG, Lady-Oscar / ABIDI, Rym / EL OIAABANE, Hafssa | | | | |
| Astreinte Run | | | | | |

### Notes
> Prod livrée côté CAGIP pour BALE IV / SR / Maestro — bascule progressive par les entités, go-live fin 2026.
> EDFG : projet sur 4 ans, démarrage. Cortex : démarrage.
> **Zappellini** = cible stratégique pour pitcher EDFG — vision marketplace + LLM cross-selling alignée avec notre archi. À adresser via les Ateliers Dataliya groupe CA.
> Rémy Colin (architecte CASA) = bon contact.
> **Julien Legrand** = sponsor offre FLH — à convaincre que la fédération fait partie de l'offre.

---

## CATS

**Statut :** 🟠 Mixte — AI Studio Dev livré · Halo + TA PoC livrés · Sortie Cloudera sans statut

| Champ | Détail |
|-------|--------|
| **Projet(s)** | Sortie Cloudera · TA Data · Halo · AI Studio |
| **Clusters** | BCR (BPCR) |
| **Use case** | |
| **Actions ouvertes** | |

### Contacts
| Rôle | Sortie Cloudera | TA Data | Halo | AI Studio |
|------|----------------|---------|------|-----------|
| Directeur de programme | ORY, Jean-François | | | |
| Architecte | PAILLUSSON, Damien | LAGNEAU, Nicolas ? | PAILLUSSON, Damien ? | |
| Chef de Projet cluster (BCR) | | | TON, Gilbert / SALAME, Gilbert | SALAME, Michel |
| Architecte cluster | MABILLOT, David / CALMELLY, Jérôme | MABILLOT, David ? | MABILLOT, David ? / THINSELIN, Vincent | |
| Responsable de Production | | | | |
| AppOps | | | | |
| Astreinte Run | | | | |

### Notes
> AI Studio - cluster de Dev livré
> Halo - cluster de Poc livre
> TA - Tour Applicative - Cluster de Poc
> Sortie Cloudera : pas de status 
> 

---

## LCL

**Statut :** ⏸️ En pause — POC IMMO redémarre · EasyPart/EasyPro migration GCP

| Champ                | Détail                                                |
| -------------------- | ----------------------------------------------------- |
| **Projet(s)**        | EasyPart ? · EasyPro ? · POC IIMO ? · Sortie Cloudera |
| **Clusters**         | BPC                                                   |
| **Use case**         |                                                       |
| **Actions ouvertes** |                                                       |

### Contacts
| Rôle | EasyPart | EasyPro | POC IIMO | Sortie Cloudera |
|------|----------|---------|----------|----------------|
| Directeur de programme | | | | COLLOT, Benoit ? |
| Architecte | MUSCAT, Stéphane ? | | | |
| Architecte cluster (BPC) | ALSADI, Qassam / GRENIER, Jordan ? | | | |
| Responsable de Production | | | | |
| AppOps | GAUSSEN, Myriam / BOURAS, El Mostafa ? | GAUSSEN, Myriam | | |
| Astreinte Run | | | | |

### Notes
> Tout est en Pause, POC immo redemarrer , 
> EasyPart / EasyPro  passe en cloud public GCP / 

---

## Mapping Cluster CAGIP / Entités

| Cluster CAGIP | Entités |
|---------------|---------|
| BPC | LCL |
| BPCR / BCR | CATS |
| CIB (ex GRC) | CACIB |
| CLP | CAPS · AVEM |
| CXI (ex GRC) | CASA |
| GEA | CAA |
| SFS / CFS | CAPFM (ex CACF) · CALF |
| CAGIP | FLH · CAGIP |

---

## Actions ouvertes consolidées

| Priorité | Entité | Action |
|----------|--------|--------|
| 🔴 | AVEM | Collecter consommation clusters Prod + Hors-Prod |
| 🔴 | AVEM | Organiser rencontre — pitcher **Data Product** |
| 🔴 | CALF | Identifier le projet et les contacts |
| 🔴 | CA Egypte | Compléter tous les contacts |
| 🔴 | CAGIP | Identifier le cluster / intégrateur |
| 🟠 | CAPFM | Compléter les contacts |
| 🟠 | CAPS | Confirmer le Directeur de programme |
| 🟠 | CAA | **Gilles** → mail à Sabine/Céline Boucher (sponsor assurances) pour hybridation |
| 🟠 | CAA | **Gilles** → aligner Julien Legrand sur la fédération comme axe de l'offre FLH |
| 🟠 | CAA | **Pascal + Thierry** → prototype 10j PS data federation + Stargate (financement via budget cluster) |
| 🟠 | CACI | **Gilles** → mail à Arnaud Nujurally pour reprendre contact (rentré congé paternité 15/06) |
| 🟠 | CACI | **Thierry** → organiser visite à Dublin chez CACI |
| 🟠 | CASA | **Gilles** → participer Ateliers Dataliya groupe CA — contacter Zappellini |
| 🟡 | CAA | Compléter les contacts programme — Yannick Godin (architecte, à confirmer) |
| 🟡 | CA Egypte | Suivre approbation architecture par le groupe (attendue semaine du 16/06) |
| 🟡 | CACIB | Confirmer les contacts marqués "?" |
| 🟡 | CATS | Clarifier statut Sortie Cloudera |
| 🟡 | LCL | Confirmer les projets et contacts marqués "?" |
