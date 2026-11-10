**Objet :** POC Data Starburst — Lot 2 — analyse du périmètre proposé et positionnement Starburst — 5 novembre 2026

_Sources : mails « [Data] - Périmètre POC Starburst lot 2 - Une proposition » (Christophe Bechemil 21/10, remarques d'Olivier Calis 04/11, réponses de Christophe 05/11), « [Point perspective Starburst] - Atelier du 26/10 - Notes », « [Perspective Starburst] - Suite à notre échange du 26/10 » (05/11), CR du CSP du 28/10, [[_context]] et [[synthese_archi_cnam_starburst]]. Note préparée par l'agent sr-solution-architect à la demande de Pascal. Les analyses et propositions Starburst sont des inférences à valider, marquées _(inférence)_ quand elles ne viennent pas des sources._

**Attendees (fil de discussion) :**
- Christophe Bechemil — CNAM, Manager DAP (pôle Informationnel), porteur de la proposition
- Olivier Calis — CNAM, Directeur de projet DFID / DAP
- Laurence Auvray — CNAM (copie)
- Yannick Rousset — Sopra Steria
- Pascal Gasp, Victor Coustenoble — Starburst

**Action Items:**
- [ ] Pascal + Thierry : proposition commerciale « support Starburst au POC Lot 2 » (intervention de Pascal sur 4 mois à partir de début décembre) attendue par Christophe pour le mardi 10/11
- [ ] Christophe : planifier l'atelier avec le Data Office (CDO) sur la base de la proposition du 16/10
- [ ] Christophe : atelier DIDD / Sopra / Starburst pour « raffiner » le périmètre, après l'échange CDO (Olivier propose d'y consacrer un point du mercredi)
- [ ] Pascal : partager cette analyse de faisabilité avant l'atelier (réponse au fil du 21/10)
- [ ] Objectif CNAM : périmètre du lot 2 finalisé pour le 31/12

**Meeting Summary:**
- Le lot 2 élargit le lot 1 (vues sécurisées ERASME/SNIIRAM) vers les usages data scientist : consommation de Data Products Consumer (DPC) produits par la CDO, croisements multi-sources, outils R/Python, référentiels externes, publication d'un DPC résultat.
- Olivier Calis classe en **priorité 1** : consommer un DPC SAS/CSV à distance, y accéder via Starburst, le croiser avec Géoloc et SNIIRAM, intégrer un référentiel externe. En **priorité 2** : chiffrement/déchiffrement à la volée et outils R/Python.
- Deux débats ouverts : le déchiffrement à la volée « dans Starburst » (risque de dépendance, selon Olivier ; Christophe veut une réponse factuelle, tirée par SIDFAM) et le rôle de Starburst dans la production d'un DPC résultat (scénario 3 CDO).
- Exclus : données non structurées (scénario 6 CDO) et croisement avec ERASME.

---

## 1. Synthèse

| # | Besoin | Priorité (O. Calis) | Faisabilité Starburst _(inférence)_ | Point clé à lever |
|---|---|---|---|---|
| 1 | Consommer un DPC CDO en **table SAS ou CSV** sur l'espace projet (portail SNIIRAM), à distance, en ne ramenant que les variables utiles | P1 | ✅ CSV : oui si le fichier est sur stockage objet / HDFS. ⚠️ SAS : pas de connecteur natif ; possible via connecteur JDBC générique + driver SAS | Où et comment sont stockés les DPC (serveur SAS, partage de fichiers, S3) |
| 2 | Chiffrer une colonne côté métier (clé dédiée, script SAS) | P2 | Hors Starburst (fait par le métier) | Algorithme et gestion de la clé |
| 3 | Accéder au DPC via Starburst | P1 | ✅ Cœur de l'offre (catalogue + vue/Data Product) | Dépend du 1 |
| 4 | Utiliser les outils R et Python (Jupyter) | P2 | ✅ Clients standard (Python, R via ODBC/JDBC) | Définir « les outils standards du métier » |
| 5 | Déchiffrer la colonne à la volée **selon le profil** | P2 | ✅ Faisable : UDF de déchiffrement + masque BIAC par rôle | Clé hors Starburst ; réversibilité acceptée par la conformité |
| 6 | Croiser le DPC avec le DPC **Géoloc** et les données **SNIIRAM** (n° facture, n° PS) | P1 | ✅ Fédération multi-sources, cas d'usage cible de Starburst | Localisation du DPC Géoloc ; clés de jointure et pseudonymisation SNIIRAM |
| 7 | Intégrer un **référentiel externe** en fichier plat (ARS : transporteurs agréés) dans l'espace de l'utilisateur | P1 | ✅ Via stockage objet + table (CTAS / table externe) | Espace personnel ou espace de référentiels partagé ; mode de dépôt du fichier |
| 8 | Produire un **DPC résultat** et le mettre à disposition (scénario 3 CDO) | — | ✅ Data Products SEP ou vues matérialisées dans un espace partagé | Rôle de Starburst vs autre outil de publication (débat Olivier / Christophe) |

## 2. Analyse détaillée

### 2.1 DPC CDO en SAS ou CSV, interrogé à distance (P1)
- **Attendu (Olivier Calis)** : « savoir si on sait interroger à distance (requête depuis Starburst sur des tables SAS ou des fichiers CSV hébergés sur les espaces projet) en ne ramenant que les variables que l'on souhaite conserver sur la PF Data ». C'est la demande du Data Office.
- **Positionnement Starburst** _(inférence)_ :
  - **CSV** : lisible par le connecteur Hive (format texte/CSV) si le fichier est sur un stockage objet (S3) ou HDFS accessible au cluster. Un partage de fichiers Windows/NFS n'est pas lu directement : il faudrait copier ou monter le fichier sur un stockage accessible.
  - **SAS** : pas de connecteur natif aux fichiers `.sas7bdat`. Deux pistes : (a) requêter le serveur SAS (IOM) via le connecteur JDBC générique de Starburst et le driver JDBC SAS — un wrapper JDBC SAS déjà développé par l'équipe Starburst peut être réutilisé ; la projection (seules les colonnes demandées) est poussée à la source ; (b) exporter le DPC en CSV/Parquet sur stockage objet.
  - La piste (a) répond exactement à « interroger à distance sans copier ».
- **Questions** : où résident les DPC (serveur SAS du portail SNIIRAM, espace projet sur partage réseau, S3) ? Volumétrie ? Un accès réseau et un compte technique vers le serveur SAS sont-ils envisageables ?

### 2.2 Chiffrement et déchiffrement à la volée selon le profil (P2)
- **Attendu** : chiffrer une colonne côté métier (clé dédiée, script SAS) puis l'exposer chiffrée ou déchiffrée selon le profil. Christophe veut une réponse factuelle (besoin SIDFAM) ; Olivier craint d'embarquer des algorithmes de chiffrement dans Starburst.
- **Positionnement Starburst** _(inférence)_ :
  - Faisable avec une **UDF de déchiffrement** (plugin Java) appliquée par un **masque BIAC** selon le rôle : le profil autorisé voit la valeur en clair, les autres la valeur chiffrée. Le lot 1 a déjà validé le mécanisme masques/vues par profil et un plugin Passeport avec fonction de pseudonymisation (HMAC) ; le chiffrement réversible y est prévu.
  - Réponse à l'objection d'Olivier : la **clé reste hors de Starburst** (KMS ou coffre de secrets), Starburst n'exécute que l'appel ; l'algorithme est standard (AES), donc réversible par tout autre outil. La dépendance est limitée à la règle d'accès.
  - Condition : utiliser le même algorithme et le même format que le script SAS de chiffrement.
- **Questions** : algorithme et mode utilisés côté SAS ? Gestion de la clé (où, rotation, qui y accède) ? Avis conformité/DPO sur un déchiffrement à la volée ?

### 2.3 Outils R et Python (P2)
- **Attendu** : élargir l'expérience au-delà de l'éditeur SQL, vers les outils standards des data scientists (Olivier : Jupyter).
- **Positionnement Starburst** _(inférence)_ : pas de « Python dans Starburst » ; ce sont les notebooks qui interrogent Starburst — client Python Trino / SQLAlchemy / PyStarburst (DataFrame) depuis Jupyter, R via ODBC ou JDBC. Les droits BIAC du lot 1 s'appliquent à l'identique.
- **Questions** : liste des outils standards (Jupyter, RStudio, versions) et mode d'authentification (Keycloak/Okta, jeton) depuis la PF Data.

### 2.4 Croisement DPC CDO × Géoloc × SNIIRAM (P1)
- **Attendu** : croiser plusieurs DPC sources via un n° de facture ou un n° de PS. Olivier : « là nous sommes vraiment dans ce que nous voulons faire avec Starburst ». Couvre partiellement le scénario 5 CDO (pas d'accès SIAMiste dans ce cas d'usage).
- **Positionnement Starburst** _(inférence)_ : fédération native (une requête, plusieurs sources) ; le SNIIRAM est déjà connecté au POC (catalogue Oracle) ; chaque DPC peut être exposé comme Data Product avec sa documentation et ses droits.
- **Questions** : où est le DPC Géoloc (la synthèse d'architecture cite la géolocalisation VSL/ABA) ? Les clés de jointure (n° facture, n° PS) sont-elles en clair ou pseudonymisées de façon cohérente entre sources ? Le lot 1 a montré qu'un hash salé par utilisateur empêche les jointures entre utilisateurs : il faudra une pseudonymisation commune (clé partagée) pour croiser des sources pseudonymisées.

### 2.5 Référentiel externe en fichier plat (P1)
- **Attendu** : intégrer le référentiel ARS des transporteurs agréés dans l'environnement de l'utilisateur. Question d'Olivier : espace du data scientist ou espace partagé de référentiels ?
- **Positionnement Starburst** _(inférence)_ : dépôt du fichier sur un stockage objet, puis table externe ou `CREATE TABLE AS` dans un schéma dédié. Le lot 1 a validé le modèle d'**espace partagé réservé à un profil** (`coeur_data.espace_libre`, droits CREATE/DROP/SELECT/REFRESH) : il se transpose en « espace personnel » et/ou « espace de référentiels partagé ».
- **Questions** : qui dépose le fichier et comment (pas d'import de fichier depuis l'interface SEP, à vérifier) ? Référentiel personnel ou commun ? Fréquence de mise à jour ?

### 2.6 DPC résultat mis à disposition (scénario 3 CDO)
- **Attendu** : produire un DPC « V0 » issu des croisements et le partager. Débat : Olivier ne voit pas le rôle de Starburst ; Christophe veut justement savoir le positionner, et sinon « comment ».
- **Positionnement Starburst** _(inférence)_ : deux niveaux — (a) **vue matérialisée** dans un espace partagé pour un partage rapide entre data scientists (validé au lot 1, avec ses limites : la vue contient les données vues par son créateur) ; (b) **Data Product SEP** pour une publication gouvernée (propriétaire, description, droits, découverte). La publication vers DataGalaxy (catalogue descriptif de la cible CA Cœur Data) est à étudier.
- **Questions** : où doit vivre le DPC résultat (Exadata, S3) ? Qui le valide avant partage ? Lien avec DataGalaxy ?

## 3. Fil rouge proposé _(inférence)_
Un scénario « transport sanitaire » relierait la plupart des besoins : DPC CDO (SAS/CSV) + DPC Géoloc (VSL/ABA) + factures SNIIRAM (n° facture, n° PS) + référentiel ARS des transporteurs agréés → DPC résultat partagé, consulté depuis Jupyter, avec une colonne sensible déchiffrée selon le profil. Il démontrerait les priorités 1 en une seule histoire métier.

```mermaid
flowchart LR
  subgraph Sources
    SAS["DPC CDO<br/>table SAS / CSV<br/>(espace projet)"]
    GEO["DPC Géoloc"]
    SNI["SNIIRAM<br/>(Oracle / Exadata)"]
    ARS["Référentiel ARS<br/>(fichier plat)"]
  end
  subgraph Starburst["Starburst (PF Data)"]
    CAT["Catalogues<br/>JDBC SAS · Hive/Iceberg · Oracle"]
    SEC["BIAC : profils, colonnes,<br/>filtres, déchiffrement par profil"]
    ESP["Espace personnel /<br/>référentiels partagés"]
    DP["DPC résultat<br/>(vue matérialisée / Data Product)"]
  end
  subgraph Usages
    SQL["Éditeur SQL"]
    NB["Jupyter (Python) · R"]
  end
  SAS --> CAT
  GEO --> CAT
  SNI --> CAT
  ARS --> ESP
  CAT --> SEC --> DP
  ESP --> SEC
  DP --> SQL
  DP --> NB
```

## 4. Prérequis et questions pour l'atelier
1. Localisation et format des DPC CDO (serveur SAS, partage, S3), volumétrie, accès réseau.
2. DPC Géoloc : source, format, clés.
3. Clés de jointure entre DPC et SNIIRAM : en clair ou pseudonymisées ? Pseudonymisation commune ?
4. Chiffrement : algorithme, clé, KMS, avis conformité.
5. Outils data scientist (Jupyter, R) et authentification.
6. Espace de référentiels : personnel ou partagé ; mode de dépôt.
7. Publication du DPC résultat : stockage, validation, lien DataGalaxy.
8. Profils d'accès du lot 2 (reprise des profils lot 1 ?) et groupes Okta par profil (limite constatée au lot 1).

## 5. Points d'attention _(inférence)_
- **SAS** : la piste JDBC dépend d'un accès au serveur SAS et du comportement du driver ; à valider tôt (risque n°1 sur une priorité 1).
- **Pseudonymisation** : le croisement de sources pseudonymisées suppose une clé commune ; c'est aussi la cible du CA Cœur Data (« clé de chiffrement unique pour les DP »).
- **Déchiffrement à la volée** : sujet sensible (conformité) ; le traiter comme une démonstration factuelle, comme le souhaite Christophe.
- **Dépendance des priorités 1 aux accès réseau et comptes** : le lot 1 a montré que les ouvertures de flux et la bulle d'habilitation sont sur le chemin critique.

## 6. Calendrier et engagement Starburst
- Périmètre à finaliser pour le **31/12/2026** ; atelier Data Office puis atelier DIDD / Sopra / Starburst.
- Intervention de Pascal souhaitée par la CNAM **sur 4 mois à partir de début décembre** (atelier du 26/10) ; proposition commerciale demandée pour le **10/11**.
- En parallèle, lot 1 : tests métier du 12/11 au 11/12, restitution le 12/11.
