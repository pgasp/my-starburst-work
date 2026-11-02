# Synthèse — Formation SNDS DEMEX & Positionnement Starburst

**Source :** Support de formation CNAM/DSES/DATAD — Laure de Martini & Sophie Fantin (novembre 2024)  
**Objet :** Données d'extraction SNDS pour les accès sur projet (DEMEX)

---

## 1. Le SNDS — Vue d'ensemble

Le **Système National des Données de Santé** couvre **67M+ personnes** sur **20 ans d'historique maximum**, composé de plusieurs sources :

| Source | Contenu |
|---|---|
| **DCIR** (SNIIRAM) | Remboursements AM — tous les soins de ville, cliniques privées, médicaments |
| **PMSI** | Séjours hospitaliers publics et privés (MCO, SSR, PSY, HAD, ACE) |
| **CépiDc / INSERM** | Causes médicales de décès |
| **SIVAC / SI-DEP** | Vaccination Covid (depuis juin 2022), tests PCR (depuis déc. 2023) |
| **MDPH** | Données médico-sociales handicap (intégration en cours, 2ème sem. 2024) |

**Cadre légal :** Loi du 26 janvier 2016 + Loi OTSS du 24 juillet 2019 (élargissement aux bases "catalogue"). L'accès sur projet requiert une **autorisation CNIL** (examen CESREES) + habilitation CNAM (formation obligatoire).

**Données pseudonymisées ≠ anonymes.** La ré-identification reste possible par croisement d'identifiants potentiels (date de naissance, commune, date de décès) — d'où le référentiel sécurité à 6 principes.

---

## 2. L'accès DEMEX — Fonctionnement opérationnel

Les accès sur projet se font via un **espace projet dédié** (LIBFDEMX) sur le portail SNDS de la CNAM (ou système fils homologué CNIL) :

- **Outillage actuel :** SAS Guide (synchrone) + SAS asynchrone pour les traitements lourds
- **Exports :** uniquement agrégés/anonymisés — tout fichier individuel est bloqué automatiquement
- **Imports :** référentiels métier uniquement, avec validation manuelle CNAM
- **Profils d'accès :** 12 profils distincts selon historique autorisé (9 ou 19 ans) et croisement d'identifiants potentiels

---

## 3. Identifiants patients — Points de complexité

Un même patient peut avoir **plusieurs pseudo-NIR** (enfant sur carte Vitale des 2 parents, changement de statut, NIR provisoire → définitif). La gestion de cette multiplicité est critique :

| Variable | Rôle |
|---|---|
| `BEN_NIR_PSA` | Pseudo-NIR — pas unique par patient biologique |
| `BEN_NIR_ANO` | NIR bénéficiaire unique (identifiant de référence) |
| `NUM_ENQ` | Identifiant restitué dans l'extraction |
| `NUM_ENQ_ANO` | NIR unique dans l'extraction (cohortes sur critères) |

La table **IR\_BEN\_R** est la table pivot : elle fait la correspondance pseudo-NIR → NIR unique, et contient les caractéristiques administratives (sexe, âge, département, commune*, date de décès*). Recommandation CNAM : construire `NUM_ENQ_IDT = NUM_ENQ_ANO si existant, sinon NUM_ENQ||BEN_RNG_GEM`.

---

## 4. Tables disponibles

- **DCIR** : tables annuelles `ER_*` (prestations), `IR_BEN_R` (référentiel bénéficiaires), `IR_IMB_R` (référentiel médicalisé — ALD, invalidité, maternité)
- **PMSI MCO** : `MCO_T_*` — séjours, diagnostics CIM-10, actes CCAM, GHM
- **Causes de décès** : `KI_*`
- **Supplémentaires** : Cartographie des pathologies, ESMS, données vaccin Covid
- **ESND** : échantillon 2% des consommants (DCIR + PMSI, sur 9 ou 19 ans selon profil)

---

## 5. Positionnement Starburst dans la perspective SNDS

### 5.1 Le problème fondamental de l'architecture SNDS actuelle

L'architecture DEMEX souffre de plusieurs limitations structurelles que Starburst adresse directement :

| Limitation actuelle | Impact opérationnel |
|---|---|
| Extraction manuelle par l'équipe CNAM pour chaque projet | Délai de mise à disposition, goulot d'étranglement sur les équipes DATAD |
| SAS Guide comme seul outil analytique | Courbe d'apprentissage élevée, pas de connectivité moderne (BI, Python, REST) |
| Silos par projet (une extraction = un espace LIBFDEMX) | Impossibilité de croiser des résultats entre projets autorisés |
| Export bloqué sur données individuelles | Analytique confinée au portail, sans intégration dans les outils métier |
| Gouvernance manuelle des profils (117, 163-172) | Risque d'erreur humaine dans l'attribution des droits |

### 5.2 Starburst comme couche de requête fédérée sur le SNDS

Le cas d'usage SNDS est canonique pour Starburst : **des données volumineuses, multi-sources, réglementées, qui ne doivent pas être déplacées.**

**Fédération sans mouvement de données**
Starburst/Trino peut interroger en une seule requête SQL les tables DCIR (Oracle), les tables PMSI (fichiers plats ou bases relationnelles), les causes de décès et les données de vaccination — sans ETL, sans extraction intermédiaire. C'est une implémentation native du principe SNDS "interdiction de sortir des données non-anonymes" : les données ne bougent pas, la requête va à elles.

```sql
-- Exemple : jointure DCIR + PMSI + causes de décès en une requête Starburst
SELECT b.num_enq, b.ben_sex_cod, b.ben_nai_ann,
       SUM(p.prs_dep_mnt) AS total_depenses,
       m.mco_sejour_count,
       d.cau_deces
FROM dcir.ir_ben_r b
JOIN dcir.er_prs_f_2023 p ON b.num_enq = p.num_enq
JOIN pmsi.mco_summary m ON b.num_enq = m.num_enq
LEFT JOIN cepidc.ki_deces d ON b.num_enq = d.num_enq
WHERE b.ben_res_dpt = '75'
GROUP BY 1,2,3,7
```

**Performance sur données volumineuses**
Les analyses SNDS les plus complexes (67M bénéficiaires × 20 ans × jointures multi-tables) sont exactement le type de charge pour lequel Trino/MPP a été conçu. Starburst Warp Speed (cache intelligent) accélère drastiquement les requêtes répétées — critiques dans un contexte de recherche épidémiologique où les mêmes cohortes sont ré-analysées.

### 5.3 Gouvernance et sécurité alignées avec le référentiel SNDS

Le référentiel sécurité SNDS impose des contrôles que Starburst supporte nativement :

| Exigence SNDS | Capacité Starburst |
|---|---|
| Pseudonymisation des identifiants | **Column masking** : masquage automatique de BEN_NIR_PSA, BEN_NIR_ANO selon le rôle utilisateur |
| Identifiants potentiels selon avis CNIL | **Row/column policies** : BEN_NAI_MOI, BEN_RES_COM, BEN_DCD_DTE visibles uniquement pour les profils autorisés (ABAC) |
| Profils 117, 163-172 | **RBAC granulaire** : mapping 1:1 des profils SNDS sur des rôles Starburst avec périmètre d'historique et de croisement |
| Traçabilité de toutes les actions | **Query audit log** : toutes les requêtes loggées avec user, timestamp, tables accédées |
| Contrôle des traitements | **Query governor** : limites CPU/mémoire par rôle, prévention des requêtes abusives |
| Authentification forte | **SSO / MFA** : intégration avec les IdP existants (LDAP, OAuth, SAML) |

### 5.4 Data Products — Transformer le modèle DEMEX

Aujourd'hui, chaque projet DEMEX requiert une extraction manuelle dédiée. Avec Starburst Data Products, la CNAM peut **publier des datasets gouvernés et réutilisables** à destination des équipes de recherche autorisées :

**Le modèle actuel (extraction par projet) :**
```
Projet A → demande extraction CNAM → espace LIBFDEMX_A → SAS Guide (siloé)
Projet B → demande extraction CNAM → espace LIBFDEMX_B → SAS Guide (siloé)
```

**Le modèle Starburst Data Products :**
```
CNAM publie Data Products gouvernés :
  → "Parcours de soins diabète 2018-2023" (autorisé projet A + B)
  → "Cohorte oncologie PMSI" (autorisé projet C)
  → "Référentiel médicalisé ALD" (accès commun)

Chaque équipe projet consomme via SQL, Python, BI — sans extraction manuelle
Gouvernance : column masking des identifiants potentiels selon profil CNIL
```

Le data product **"CNAM Transport Anomaly Detection"** déjà présent sur l'environnement demo Starburst illustre cette capacité dans un contexte analogue (données publiques CNAM, gouvernance, self-service).

### 5.5 Remplacement de SAS — Modernisation de l'outillage

| SAS Guide | Starburst |
|---|---|
| Langage propriétaire SAS | SQL ANSI standard (Trino) |
| Aucune connectivité BI native | Connecteurs natifs Tableau, Power BI, Looker, etc. |
| Exécution asynchrone manuelle | Requêtes parallèles MPP, résultats en secondes |
| Pas de REST API | JDBC/ODBC + REST → intégration Python, R, dbt |
| Licences SAS coûteuses | Économie significative sur le TCO analytique |

### 5.6 Alignement avec la trajectoire HDH

Le **Health Data Hub** (HDH) est chargé d'héberger le "catalogue" SNDS élargi sur une plateforme moderne. La trajectoire annoncée converge directement avec le positionnement Starburst :

- **HDH construit un data lake (Iceberg/S3)** → Starburst est le moteur de requête SQL de référence sur Iceberg
- **HDH vise un accès self-service pour les chercheurs** → Data Products Starburst sont la couche de publication gouvernée
- **HDH doit respecter la souveraineté des données** → Starburst SEP déployable on-premise dans le périmètre sécurisé CNAM/HDH, sans données sortant vers le cloud public

### 5.7 Talk tracks

**Pour la DSI / DATAD (technique) :**
> "Votre architecture actuelle fait de chaque projet DEMEX une extraction silotée. Starburst vous permet de construire une couche de fédération sur DCIR, PMSI et CépiDc, avec gouvernance fine par profil CNIL. Résultat : les équipes projets consomment des Data Products en SQL standard, sans extraction manuelle, sans SAS, avec audit complet."

**Pour le Directeur des Données / C-level (stratégique) :**
> "Aujourd'hui, chaque accès SNDS génère un coût opérationnel élevé pour vos équipes DATAD et un délai pour les chercheurs. Avec Starburst, vous passez d'un modèle d'extraction projet-par-projet à un modèle de publication gouvernée de Data Products. Vous réduisez le temps d'accès aux données de semaines à jours, vous conservez un contrôle total sur les périmètres CNIL, et vous préparez votre convergence avec le HDH."
