**Attendees:**
- Christophe Xavier — Starburst, AE
- Hicham Guelai — Geodis, Platform/Data Architect
- Pascal Gasp — Starburst, SA (rejoint en cours de call, non invité initialement)

**Action Items:**
- Pascal to générer nouvelle licence Geodis avec les features portal correctement activées
- Pascal to re-ouvrir ticket Keda Scaler (coordinator-as-worker bug) conjointement avec Hicham et pousser auprès de l'engineering
- Hicham to faire un récap complet de tous les clusters (nodes, vCPU, scaling on/off, config K8s) + projection vCPU vs contrat
- Hicham to analyser la consommation par environnement avec le dataset Christophe — croisement avec configs fixes
- Christophe to mettre Hicham en contact avec Covea pour partage d'expérience migration Impala → Starburst

**Meeting Summary:**
- Licence portal non activée — les bonnes features n'ont pas été incluses à la génération de la licence Geodis
- Clarification modèle de facturation : VCPU-EAR = vCPUs actifs × temps, peu importe l'activité des requêtes — Hicham pensait payer à la requête, ce qui est incorrect
- Anomalie PRD02/AMS : doublement de consommation à dates répétitives — suspicion Blue-Green Deployment ; à investiguer
- Hors prod (~5% utilisation) : sous-utilisé, surtout en raison du bug Keda + coordinator-as-worker ; Pascal recommande "fix box" — vCPUs fixes sans Keda
- Palantir migration : Transoflex (filiale Allemagne, leaders logistique/pharma) migre toutes ses données Palantir → stack Geodis + Starburst — expansion vCPU à anticiper
- Covea : Hicham OK pour mise en relation afin de partager REX migration Impala → Starburst

*(No Chorus recording — call Teams ad hoc)*

---------

# Geodis — Point Consommation vCPU & Licence Portal

Mercredi, 02 Jul 26

## Licence Portal — Feature non activée

- Hicham : la licence générée par Starburst n'a pas les features portal activées
- Ce sujet avait été remonté à Pascal mais n'avait pas été traité
- Pascal : "they haven't activated the good features in the license" — il faut régénérer la licence en incluant les bonnes features (notamment le portal)
- **Action : Pascal à traiter en priorité**

## Modèle de facturation VCPU-EAR — Clarification

Le modèle de facturation Geodis est le **VCPU-EAR** (consommation réelle) :

| Point | Réalité |
|---|---|
| Unité facturée | vCPUs actifs × temps (heure) |
| Trigger de facturation | Cluster démarré (peu importe l'activité query) |
| Coordinator | **Inclus** dans la facturation |
| Scaling | Réduit la consommation uniquement si les nœuds sont arrêtés |

- Hicham croyait payer uniquement pour les vCPUs used by requests exécutées → **incorrect**
- Christophe aussi avait mal compris initialement : il croyait que le modèle consommation = facturation à la requête
- Pascal clarifie : à partir du moment où un cluster est démarré, tous ses vCPUs sont facturés, quelle que soit la charge
- Distinction avec le modèle capacitaire : ce dernier facture le **max provisionné** sur tous les clusters — le modèle Geodis (VCPU-EAR) est à l'heure active

## Analyse Consommation par Environnement

### PRD01 — Europe
- Nominal : **~3 360 vCPU-h/jour** — stable, 24/7
- Exception 21 mai : chute suivie d'accélération 22-30 mai (déjà identifié dans analyse juin)
- Prod bien rodée : 4 nœuds workers + coordinator dédié → **40-50% CPU en permanence**

### PRD02 — US / AMS
- Démarré en mai 2026, nominal : **~2 800-2 890 vCPU-h/jour**
- Anomalie répétitive : doublement de consommation (3 000 → 6 000) sur mêmes dates
- Cause probable : **Blue-Green Deployment** (Christophe) — double le nombre de nœuds actifs pendant la durée du déploiement
- PRD01 et PRD02 = séparés, tags différents (ne pas confondre)
- 2 clusters US au total : PRD02 + **PROD02DE** (data engineering)

### Hors Prod — DEV, UAT, QA
- Consommation CPU : **~5% en moyenne** → très sous-utilisé
- Cause principale : bug Keda Scaler + topology coordinator-as-worker (voir section suivante)
- Équipes concernées : India (exploitation 24/7), US (hors-prod Europe), ingénieurs France
- Plateforme tourne en quasi-24/7 car équipes mondiales — usage légitime mais à optimiser

## Bug Keda Scaler — Coordinator-as-Worker

**Problème** : Keda Scaler ne fonctionne pas correctement en mode coordinator+worker sur le même nœud.
- Keda ne détecte pas qu'il y a au moins 1 worker en cours → déclenche des yo-yo de scaling (scale-in/scale-out intempestifs)
- Le nœud coordinator-worker n'a pas le bon flag Kubernetes → Keda considère zéro workers actifs

**Historique** :
- Pascal a escaladé ce problème il y a ~2 ans → pushback engineering Starburst
- Suggestion de workaround : FTE (Fault-Tolerant Execution) — refusée par Pascal car impacte toutes les requêtes
- Nouvelle version FTE prévue : améliore cache/stockage mais ne résout pas le bug coordinator-as-worker ni les cas connectors incompatibles

**Plan d'action** :
- Pascal propose de **re-ouvrir le ticket conjointement avec Hicham** pour pousser auprès de l'engineering
- En attendant : Hicham veut explorer scaling via API (déclencher scale-up manuel instantané) — possible via Keda API mais nécessite du dev custom ; Pascal et Hicham à réfléchir

## Recommandation Pascal — Optimisation Hors Prod

> Arrêter de se battre contre le bug Keda sur les environnements hors-prod. Adopter le modèle "fix box" : fixer un nombre de vCPUs par environnement, supprimer Keda, s'aligner sur le vrai besoin.

- Licences Geodis non tinted (prod = dev = même pool) → ressources transposables
- Si SLA hors-prod est moins critique et utilisation < 5% → réduire les nœuds directement
- Transférer les vCPUs économisés vers la prod (prd01 + prd02) où la valeur est réelle
- Hicham : Geodis va re-ajuster le sizing hors-prod pour s'aligner avec le modèle de licence VCPU-EAR

## Migration Palantir → Starburst — Filiale Transoflex (Allemagne)

- **Transoflex** : filiale Geodis Allemagne — leaders logistique + pharma en Allemagne (90% du marché)
- Palantir utilisé pour gérer toutes les données logistique/pharma de Transoflex
- Palantir = format fermé/propriétaire (Foundry) — impossible de connecter directement au HDFS ; format verrouillé
- Coût Palantir : ~3M€/an de renouvellement → le groupe impose migration vers stack Geodis (Starburst)
- **Impact** : migration à venir → expansion vCPU Starburst à anticiper (use case critique, haute dispo requise)
- Pascal : si un cluster dédié est créé pour ce use case → argument fort pour expansion contractuelle

## Référence Client — Covea (Migration Impala → Starburst)

- Christophe a passé la journée chez Covea mardi 1 juillet
- Covea déjà client Starburst : peu de workloads migrés d'Impala → Starburst pour le moment
- REX Geodis : ~100 consommateurs data sur Starburst, très peu de problèmes vs Impala
- **Christophe met Hicham en contact avec Covea** pour partage d'expérience migration Impala → Starburst
- Hicham OK
