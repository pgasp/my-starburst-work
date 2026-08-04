# Questionnaire Discovery — Migration SAS vers Starburst

_Pascal Gasp · Starburst Data · [MOIS ANNÉE]_
_À compléter par [PRÉNOM NOM] — [CLIENT]_

---

[PRÉNOM],

Suite à notre échange du [DATE], voici le questionnaire de discovery pour cadrer l'exercice de modernisation de votre parc SAS. L'objectif : cartographier votre environnement SAS actuel pour (1) identifier les workloads et datasets migrables vers Starburst, (2) qualifier les contraintes techniques et réglementaires, et (3) construire un TCO comparatif chiffré.

Pas d'inquiétude si certaines réponses sont approximatives — une fourchette vaut mieux qu'un blanc. Retournez-le à pascal.gasp@starburstdata.com quand vous avez les éléments.

---

## 1. Inventaire du parc SAS

**1a. Versions SAS déployées :**
- [ ] SAS 9.2 / 9.3 / 9.4 (préciser : _______)
- [ ] SAS Viya 3.x
- [ ] SAS Viya 4.x
- [ ] Plusieurs versions coexistent (préciser) : _______________

**1b. Modules SAS en production :**

| Module SAS | Statut (actif / installé / non utilisé) | Criticité (critique / secondaire) |
|---|---|---|
| SAS Base (DATA step, PROC SQL) | | |
| SAS/STAT (PROC REG, PROC MIXED, PROC LOGISTIC…) | | |
| SAS/ETS (séries temporelles, économétrie) | | |
| SAS/OR (recherche opérationnelle) | | |
| SAS Enterprise Miner (ML) | | |
| SAS Visual Analytics (reporting) | | |
| SAS Grid Manager (ordonnancement distribué) | | |
| SAS Connect / Remote Submit | | |
| SAS/ACCESS (connecteurs SGBD) | | |
| Autres (préciser) | | |

→ Les modules Base + PROC SQL sont directement migrables. Les PROCs statistiques avancées (STAT, ETS, OR) nécessitent une réécriture Python/Spark — à qualifier à part.

**1c. Topologie serveur :**

| Composant | Détail |
|---|---|
| Nombre de serveurs SAS (physiques ou VMs) | |
| vCPUs / serveur | |
| RAM / serveur (GB) | |
| OS (RHEL, AIX, Windows…) | |
| SAS Grid ? (nb nœuds grid) | |
| Type d'hébergement (on-prem baremetal / VM / cloud) | |

---

## 2. Modèle de licensing et coûts

_Ces informations sont la donnée ROI #1. Une fourchette suffit._

**2a. Modèle de licensing SAS :**
- [ ] Licence perpétuelle (achat one-shot + maintenance annuelle)
- [ ] Abonnement annuel (SAS Viya / SaaS)
- [ ] Contrat Enterprise Agreement (EA) groupe
- [ ] BYOL sur cloud
- [ ] Difficile à isoler (contrat groupe) : _______________

**2b. Coût de licence SAS annuel (maintenance + abonnement) :**
- [ ] Moins de 100 k€ / an
- [ ] 100 k€ à 300 k€ / an
- [ ] 300 k€ à 700 k€ / an
- [ ] 700 k€ à 1,5 M€ / an
- [ ] Plus de 1,5 M€ / an
- [ ] Difficile à isoler (contrat groupe)

**2c. Coût d'infrastructure annuel dédié au parc SAS :**

| Poste | Coût annuel estimé (k€) |
|---|---|
| Serveurs (amortissement ou location) | |
| Stockage (NAS, SAN, filesystem SAS) | |
| Réseau | |
| Datacenter (rack, énergie, refroidissement) | |
| **Total infra** | |

**2d. Charge interne dédiée à SAS :**

> _______ ETP développeurs / data engineers SAS
> _______ ETP administrateurs SAS / infrastructure
> Coût ETP moyen annuel chargé : _______ k€

**2e. Coût de support SAS (contrat support annuel) :**

> _______ k€ / an

**2f. Autres coûts associés (formations, prestataires, outillage) :**

> _______ k€ / an

---

## 3. Inventaire des fichiers .sas7bdat

**3a. Volume total du filesystem SAS :**

> Espace total alloué : _______ To
> Espace effectivement utilisé : _______ To

**3b. Organisation du filesystem — domaines fonctionnels :**

_(Lister les grands répertoires / bibliothèques et leur usage fonctionnel approximatif)_

| Domaine / Bibliothèque SAS | Usage (finance / risque / marketing / RH…) | Volume estimé (Go / To) | Criticité |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |

**3c. Nombre de fichiers .sas7bdat (ordre de grandeur) :**
- [ ] Moins de 500
- [ ] 500 à 2 000
- [ ] 2 000 à 10 000
- [ ] Plus de 10 000
- [ ] Inconnu

**3d. Taille des plus grands fichiers .sas7bdat :**

> Fichier le plus volumineux : _______ Go / To
> Nombre de fichiers > 10 Go : _______

**3e. Le filesystem SAS est-il accessible depuis un autre serveur via montage réseau (NFS, CIFS) ?**
- [ ] Oui — déjà monté sur d'autres serveurs
- [ ] Techniquement possible mais non configuré
- [ ] Non — filesystem local uniquement
- [ ] Inconnu

→ Un point de montage réseau est requis pour connecter le filesystem SAS aux workers Starburst (Step 1).

---

## 4. Profil des programmes SAS

**4a. Nombre de programmes SAS actifs en production (ordre de grandeur) :**
- [ ] Moins de 100
- [ ] 100 à 500
- [ ] 500 à 2 000
- [ ] Plus de 2 000
- [ ] Inconnu

**4b. Classification des programmes par type :**

| Type de programme | % estimé du parc | Exemples |
|---|---|---|
| PROC SQL / DATA step analytiques (migrables en SQL) | | Agrégations, jointures, filtres |
| PROCs statistiques (PROC REG, PROC MIXED, PROC LOGISTIC…) | | Modèles de régression, scoring |
| PROCs actuarielles / métier spécifique (PROC LIFETEST, PROC PHREG…) | | Modèles risque / assurance |
| DATA steps de transformation ETL (alimentation d'autres systèmes) | | Préparation de fichiers plats, exports |
| Macros SAS complexes (logique paramétrique) | | Macros réutilisables, frameworks internes |

→ Seuls les PROC SQL et DATA steps analytiques simples sont directement migrables en vues SQL Starburst. Les PROCs statistiques nécessitent une réécriture Python/Spark.

**4c. LIBNAME write operations — identification critique :**

> Les programmes SAS qui écrivent des datasets via LIBNAME (`DATA mylib.output; RUN;`) échoueront si cette LIBNAME est redirigée vers Starburst (connecteur read-only). Ces programmes doivent être identifiés **avant** le Step 1.

- [ ] Inventaire des LIBNAME write operations disponible — nombre estimé : _______
- [ ] Inventaire à réaliser (pas encore fait)
- [ ] Inconnu

**4d. Y a-t-il des programmes SAS soumis via SAS Grid Manager ?**
- [ ] Oui — _______ jobs grid actifs
- [ ] Non
- [ ] Incertain

**4e. Orchestrateur de batchs SAS :**
- [ ] SAS Grid Manager
- [ ] Control-M
- [ ] Autosys / TWS
- [ ] Script shell / cron
- [ ] Autre : _______________

---

## 5. Format catalogs et transcodification (.sas7bcat)

_Section critique pour la conformité réglementaire. Les fichiers .sas7bdat stockent des codes numériques bruts pour les variables catégorielles (ex. : code pays, statut client, catégorie risque). SAS applique des format libraries (.sas7bcat) à la lecture pour afficher des libellés lisibles. Le connecteur Starburst retourne les codes bruts — un mapping explicite est requis avant tout usage en production ou soumission réglementaire._

**5a. Utilisez-vous des format libraries SAS (.sas7bcat) en production ?**
- [ ] Oui — pour la majorité des datasets
- [ ] Oui — pour certains domaines seulement (préciser) : _______________
- [ ] Non / marginal
- [ ] Inconnu

**5b. Les format libraries sont-elles documentées / centralisées ?**
- [ ] Oui — répertoire centralisé connu
- [ ] Partiellement — dispersées par projet
- [ ] Non documentées

**5c. Quels datasets utilisent des variables catégorielles codées dans des soumissions réglementaires ou des rapports de production ?**

> Domaines concernés (ex. : Risque de crédit COREP, reporting Solvency II, tableaux de bord direction) :
> _______________

→ Ces datasets nécessitent un **format catalog alignment** complet (inventaire .sas7bcat → table de mapping labels déployée dans Starburst) avant tout basculement en production.

---

## 6. Consommateurs et outils connectés à SAS

**6a. Qui consomme des données depuis SAS aujourd'hui ?**

| Consommateur | Mode d'accès | Criticité | Nombre d'utilisateurs |
|---|---|---|---|
| Équipes BI / reporting (tableaux de bord, rapports) | Extraction SAS → fichier / BDD | | |
| Data scientists / analystes (notebooks, Python, R) | Export CSV / SAS dataset | | |
| Outils BI (Power BI, Tableau, Business Objects…) | Export SAS → source BI | | |
| ETL / pipelines de données (Informatica, DataStage…) | Export SAS → staging | | |
| Applications métier (consultation de résultats SAS) | API / fichier plat | | |
| Autres équipes SAS (inter-équipes) | LIBNAME partagée | | |

**6b. Quels outils BI sont connectés à SAS (directement ou via export) ?**
- [ ] Power BI
- [ ] Tableau
- [ ] Business Objects / SAP BO
- [ ] MicroStrategy
- [ ] Cognos
- [ ] Outil interne / sur mesure
- [ ] Autre : _______________

**6c. Les équipes consommatrices ont-elles accès à SQL et à des outils modernes (Python, notebooks) ?**
- [ ] Oui — la majorité des équipes
- [ ] Partiellement — certaines équipes uniquement
- [ ] Non — SAS est le seul outil disponible aujourd'hui

---

## 7. Couplage avec systèmes externes

**7a. SAS lit-il depuis des bases de données via SAS/ACCESS ou LIBNAME Pass-Through ?**

| Système source | Type de connexion | Volume de lectures / jour (estimation) | Criticité |
|---|---|---|---|
| Teradata | LIBNAME / Pass-Through | | |
| Oracle | LIBNAME / Pass-Through | | |
| SQL Server | LIBNAME / Pass-Through | | |
| DB2 / Mainframe | LIBNAME / Pass-Through | | |
| Autres (préciser) | | | |

→ Ces connexions constituent les dépendances de migration : si SAS est remplacé, Starburst doit fédérer ces mêmes sources.

**7b. SAS alimente-t-il d'autres systèmes en sortie ?**

| Système destinataire | Format de sortie | Fréquence | Criticité |
|---|---|---|---|
| Entrepôt de données (Teradata, Oracle, SQL Server…) | INSERT / fichier plat | | |
| Fichiers de reporting réglementaire (COREP, FINREP…) | CSV / Excel / XML | | |
| Applications métier | API / fichier | | |
| Autre SAS (inter-équipes) | .sas7bdat | | |

---

## 8. Contraintes techniques

**8a. Fichiers .sas7bdat encryptés ou compressés non-standard :**

> Le connecteur Starburst ne peut pas lire les fichiers SAS avec chiffrement SAS-level ou compression non-standard — une pré-conversion est nécessaire.

- [ ] Des fichiers encryptés existent — nombre estimé : _______ / domaines : _______________
- [ ] Des fichiers avec compression non-standard (ZLIB personnalisé, etc.) existent
- [ ] Non — tous les fichiers sont en format standard non encrypté
- [ ] Inconnu — un scan de compatibilité est à réaliser

**8b. Dates SAS — présence de colonnes date :**

> SAS stocke les dates en entiers (jours depuis le 1960-01-01). Un CAST explicite est requis lors de la migration vers Iceberg (`date_add('day', CAST(date_col AS bigint), DATE '1960-01-01')`).

- [ ] Oui — de nombreuses colonnes date dans les datasets
- [ ] Oui — quelques colonnes date dans certains domaines
- [ ] Non / marginal

**8c. Accès au filesystem SAS — live vs. replica :**

> Accéder directement au filesystem SAS de production depuis Starburst peut impacter les performances des batchs SAS pendant les fenêtres de pic. Une replica (snapshot ou NFS read-only) est recommandée pour les workloads analytiques lourds.

- [ ] Une replica du filesystem SAS peut être mise en place
- [ ] Accès au filesystem live seulement — les impacts de performance devront être évalués
- [ ] Inconnu

**8d. Performance réseau entre les serveurs Starburst (à déployer) et le filesystem SAS :**

> Bande passante réseau estimée disponible entre les futurs workers Starburst et le NAS/SAN SAS : _______ Gbit/s

---

## 9. Contraintes réglementaires et conformité

**9a. SAS est-il utilisé pour des soumissions réglementaires ?**

| Cadre réglementaire | Datasets SAS concernés | Fréquence de soumission |
|---|---|---|
| BCBS 239 (agrégation risques) | | |
| Solvency II (assurance) | | |
| COREP / FINREP (reporting bancaire) | | |
| DORA (résilience opérationnelle) | | |
| IFRS 9 / 17 | | |
| Autres (préciser) | | |

**9b. SAS est-il le système de référence (golden record) pour des calculs réglementaires ?**
- [ ] Oui — SAS est le système audité pour _______ (préciser)
- [ ] Non — SAS consolide des données issues d'autres systèmes de référence
- [ ] Partiellement

→ Si SAS est le système de référence, une **phase de réconciliation formelle** (validation résultat à résultat Starburst vs. SAS, sign-off data owners + compliance) est obligatoire avant toute soumission réglementaire sur la nouvelle plateforme.

**9c. Données personnelles / RGPD dans les datasets SAS :**
- [ ] Oui — des datasets contiennent des données à caractère personnel
  - Données pseudonymisées : [ ] Oui [ ] Non
  - Données en clair (nom, IBAN, NIR…) : [ ] Oui [ ] Non
- [ ] Non — données agrégées ou anonymisées uniquement

**9d. Contraintes de localisation / souveraineté des données :**
- [ ] Les données doivent rester on-premise (cloud de confiance interdit)
- [ ] Cloud privé autorisé (IBM, OVH, Orange…)
- [ ] Pas de contrainte de localisation
- [ ] À clarifier avec la DSSI / DPO

---

## 10. Planning et appétit de migration

**10a. Y a-t-il un horizon de réduction ou de sortie SAS formalisé ?**
- [ ] Oui — objectif de sortie SAS d'ici : _______________
- [ ] Oui — réduction partielle (certains modules / domaines) d'ici : _______________
- [ ] En cours de définition
- [ ] Non — pas de mandat formalisé aujourd'hui

**10b. Y a-t-il un mandat de réduction de coûts data / analytics formalisé ?**
- [ ] Oui — objectif : _______ % de réduction d'ici _______________
- [ ] En cours de définition
- [ ] Non

**10c. Niveau de maturité Python / SQL des équipes data :**
- [ ] Forte maturité — la majorité des équipes travaille déjà en Python / SQL
- [ ] Maturité partielle — coexistence SAS / Python
- [ ] SAS-first — peu de compétences Python / SQL disponibles aujourd'hui

**10d. Résistance au changement anticipée :**
- [ ] Forte — les équipes SAS sont attachées à leurs outils
- [ ] Modérée — ouverture à la modernisation si la continuité est garantie
- [ ] Faible — les équipes souhaitent elles-mêmes évoluer

**10e. Avez-vous une cible de stockage objet pour accueillir les données migrées (Step 3) ?**
- [ ] IBM Cloud Object Storage (COS)
- [ ] AWS S3
- [ ] Azure ADLS / Blob
- [ ] MinIO on-prem
- [ ] Pas encore décidé

---

## 11. Données prioritaires avant le workshop ROI

| Priorité | Donnée | Pourquoi c'est bloquant |
|---|---|---|
| 🔴 1 | Coût licence SAS annuel (section 2b) | Donnée ROI #1 — sans elle, pas de business case |
| 🔴 2 | Inventaire LIBNAME write operations (section 4c) | Bloquant Step 1 — programs qui écriront doivent être redirigés avant bascule |
| 🔴 3 | Accessibilité filesystem SAS via NFS/CIFS (section 3e + 8c) | Prérequis infrastructure Step 1 |
| 🔴 4 | Datasets utilisés en soumissions réglementaires + présence .sas7bcat (sections 5 + 9a) | Format catalog alignment obligatoire avant prod |
| 🟡 5 | Classification programmes (PROC SQL vs. PROCs statistiques) — section 4b | Détermine le périmètre migratable réel en Step 2 |
| 🟡 6 | Couplage Teradata / Oracle via SAS/ACCESS (section 7a) | Identifie les dépendances fédération Starburst |
| 🟡 7 | Coûts infrastructure + ETP SAS (sections 2c–2d) | TCO comparatif complet |
| 🟡 8 | Présence fichiers encryptés / compressés non-standard (section 8a) | Compatibility scan à planifier en Step 1 |
| 🟢 9 | Volume filesystem .sas7bdat + nombre fichiers (section 3) | Estimation effort migration Step 3 |
| 🟢 10 | Planning et mandat coût (section 10a–10b) | Qualification urgence et budget |

---

## Informations complémentaires

**Ce que vous souhaitez conserver depuis l'environnement SAS (workflows, interfaces, rapports) :**

> Réponse :

**Ce que vous souhaitez impérativement ne pas reproduire (dette technique, rigidité, dépendances) :**

> Réponse :

**Autres contextes ou contraintes non couverts ci-dessus :**

> Réponse :

---

_Retournez ce questionnaire complété à [pascal.gasp@starburstdata.com](mailto:pascal.gasp@starburstdata.com). Ces données alimenteront directement l'assessment ROI SAS → Starburst et le cadrage du Step 1._

---

## Différences clés vs. les questionnaires Cloudera et Teradata

**vs. Cloudera :** Le questionnaire SAS introduit deux sections absentes du Cloudera — §5 (format catalogs / transcodification .sas7bcat, critique pour la conformité réglementaire) et §4c (LIBNAME write operations, bloquant Step 1). Le profil des programmes (§4b) distingue les PROCs migrables en SQL des PROCs statistiques qui nécessitent Python/Spark — distinction sans équivalent dans un parc Cloudera analytique.

**vs. Teradata :** Teradata est un DWH SQL — la migration est essentiellement un problème de licensing, de workload segmentation (OLTP vs. BI), et de couplage mainframe. SAS est un environnement de calcul propriétaire avec formats binaires (.sas7bdat/.sas7bcat), logique non-SQL (PROCs statistiques, macros), et des soumissions réglementaires où SAS est souvent le système de référence audité. Le questionnaire SAS est donc plus orienté conformité, inventaire de code, et contraintes de montage filesystem — là où le Teradata est centré sur le coût de licence et la segmentation workload.

**Spécificité FSI :** La section §9 (conformité BCBS 239 / Solvency II / DORA / IFRS) est propre au questionnaire SAS. Elle reflète le fait que dans les banques et assurances, SAS est souvent le système audité pour les calculs réglementaires — toute migration nécessite une phase de réconciliation formelle avec sign-off compliance, sans équivalent dans une migration Cloudera ou Teradata.
