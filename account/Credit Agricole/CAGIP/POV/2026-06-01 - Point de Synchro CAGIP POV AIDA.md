**Attendees:**
- Pascal Gasp — Starburst, SA
- Mohamed Biane (PRESTATAIRE) — CA-GIP

**Action Items:**
- Pascal to demander à Thierry extension/renouvellement de la licence CAGIP POV AIDA (expire ce soir)
- Pascal to participer au workshop Power BI — Mohamed organise, invite Pascal
- Pascal & Mohamed to tester Vault AppRole authentication (lundi 8 juin)
- Pascal & Mohamed to retester Spark + REST catalog sur SEP 4.80
- Mohamed to déployer SEP 4.80 avant le prochain point
- Mohamed to configurer connecteurs CIB cette semaine
- Mohamed to évaluer options HMS avec KSIB (exposition ingress ou migration pod)
- Mohamed to transférer invitation User Club 9 juin aux personnes intéressées

**Meeting Summary:**
- Demo AIDA réalisée avec succès : 130 personnes sur Teams (toutes les squads LPI connectées), use case BALE 4, très bien reçu — les participants ont apprécié les axes d'analyse générés au-delà de la question initiale
- Plusieurs personnes de CASA ont contacté Mohamed pour avoir plus de détails — intérêt fort au niveau groupe
- La démo n'a pas encore montré AIDA (agent conversationnel) — c'est l'étape suivante, plus complexe mais plus impressionnante
- Deux problèmes techniques résolus avant la démo : (1) bug UI toggle/checkbox (corrigé en 4.80 LTS), (2) endpoint LLM Mixtral ne supportait pas le system prompt → changé vers un autre déploiement (GMA/Gemma)
- Licence actuelle expire ce soir — Pascal doit contacter Thierry pour renouvellement
- Prochain point planifié : lundi 8 juin, 10h–11h (Mohamed envoie l'invitation)

*(Enregistrement Chorus non disponible — appel Teams direct)*

---------

# Point de Synchro CAGIP — POV AIDA

Lundi, 1er juin 2026

## Bilan de la démo AIDA (LPI — 130 personnes)

Mohamed a préparé et livré une démo complète devant 130 personnes des squads LPI sur Teams, la dernière semaine avant ses congés (resté jusqu'à 20h le vendredi).

**Contenu de la démo :**
- Exploration des connecteurs et fédération de données (partie "classique")
- Use case BALE 4 (analyse avec le modèle ball4) : génération automatique d'axes d'analyse supplémentaires — très bien reçu
- La démo a montré le chat avec les data products, **pas encore AIDA** (agent conversationnel) — c'est l'étape d'après

**Réception :**
- 130 participants, beaucoup de retours positifs
- Plusieurs personnes de CASA ont contacté Mohamed pour intégrer la solution
- L'aspect "génération d'axes d'investigation supplémentaires" a particulièrement frappé les métiers

## Problèmes techniques résolus pour la démo

**1. Bug UI toggle/checkbox**
- Le toggle pour activer le mode système était inversé
- Corrigé dans la **SEP 4.80 LTS** (déjà sortie). La 4.80 inclut aussi Guardrail et d'autres améliorations.

**2. Endpoint LLM / changement de modèle**
- Problème : ils restaient sur l'endpoint Mixtral même en changeant de modèle, car le changement ne modifiait pas l'endpoint
- Solution : changer complètement le déploiement vers un modèle qui supporte le system prompt (GMA/Gemma)
- Nécessitait de changer tout l'endpoint — résolu côté leur infrastructure

## Mise à niveau vers SEP 4.80

À déployer avant le prochain point. Points importants :
- AIDA (agent conversationnel) intégré nativement dans la 4.80 avec la licence — `/agent` disponible directement
- Vault AppRole authentication disponible (à tester ensemble)
- Guardrail inclus
- Pascal envoie le lien de téléchargement

## Power BI

Mohamed veut connecter Power BI pour des utilisateurs intéressés.

**Clarification du contexte :**
- Ils utilisent **Power BI Service** (pas Desktop)
- Pascal a partagé la documentation ODBC v3 dans le chat

**Options de connexion :**
1. Connecteur natif Power BI Starburst (téléchargeable depuis le portail Starburst)
2. Connexion ODBC (driver déclaré sur la machine Windows)

**Plan :** Mohamed organise un workshop avec les utilisateurs Power BI et invite Pascal — l'objectif est de comprendre leur méthode d'installation et définir les prérequis.

## Authentification Vault / AppRole

**Situation :** Data Catalog Dynamics était bloqué sur les secrets. Ils utilisaient un token Vault qui expire.

**Solution à tester :** AppRole authentication (role ID + secret ID) via HashiCorp Vault. Pascal a ouvert un ticket interne sur le sujet (Chicoop Secret Pool / AppRole).

**À faire ensemble :** tester sur la 4.80 — Pascal a partagé le lien de documentation AppRole.

## Demo MCP Server (Pascal → Mohamed)

Pascal a fait une demo live de l'intégration MCP dans AIDA 4.80 :
- Starburst expose un MCP server (d'autres systèmes peuvent s'y connecter)
- Starburst peut intégrer des MCP externes (Gmail, Jira, etc.)
- Demo : AIDA analyse des données, envoie l'analyse par email via MCP Gmail
- Possibilités : ouvrir un ticket Jira, déclencher un pipeline, faire une recherche web (Tavily Search MCP)

Mohamed a demandé si les MCP sont supportés → oui, en intégration entrante et sortante.

## Connecteur HMS pour KSIB

Un client de Mohamed (KSIB) a besoin d'un connecteur Hive Metastore. Ils ont envoyé leur connecteur.

**Problème d'accès :** le HMS KSIB est dans leur Kubernetes — accès réseau à clarifier.

**Options :**
1. **KSIB expose leur HMS via ingress** → Starburst se connecte directement, migration one-shot via Starburst Catalog. Option la plus simple sur le papier, mais ouverture de flux = potentiellement 1 mois.
2. **Migration pod** : récupérer leur image HMS temporairement dans le Kubernetes CAGIP, Starburst s'y connecte, migration one-shot.

**Note :** le proxy CAGIP permet peut-être l'accès sans ouverture de flux (comme pour les appels LLM). Le certificat de KSIB a le même CN Crédit Agricole Groupe — accès probablement possible.

**Point clé :** si KSIB n'a que des tables (pas de vues), la découverte S3 suffit. Si vues présentes, il faut accéder au HMS. À clarifier avec KSIB.

## Connecteurs CAGIP / KSIB — revue épic

Mohamed a passé en revue son épic (réorganisée par quelqu'un pendant ses congés) :
- Intégration client : OK, activé
- Connexion LDAP : à faire en exemple avec Pascal
- Data Catalog Dynamics : bloqué → AppRole Vault (cf. section dédiée)
- Finalisation connecteurs : en cours
- Style / tuning : à voir avec le vrai usage en prod
- Backup/restore : à planifier

## Performance queries — variabilité inexpliquée

Même cluster, mêmes données, mêmes requêtes → parfois très rapide, parfois très lent.

**À investiguer** avec le **query plan analyzer** de Pascal (outil JSON qui analyse le plan d'exécution et propose des optimisations — arrive prochainement dans la plateforme). Pascal a fait une demo live : on prend le JSON de la requête depuis Query Overview, on le balance dans l'outil, il identifie les full table scans, les partitions manquantes, etc.

## Spark + REST catalog

Testé il y a quelques temps mais à reprendre : le REST API catalog est maintenant disponible dans la 4.80, ce qui simplifie significativement la configuration Spark. À retester sur la 4.80.

## TLS coordinator/workers

Mohamed envisage d'activer le TLS entre coordinateur et workers. Pascal note que :
- Il existe déjà un chiffrement de base (grain de sel partagé dans la conf)
- TLS complet = coût en performance
- À évaluer selon le niveau de sécurité requis vs impact perf

## CIB — configuration connecteurs

Mohamed devait voir l'équipe CIB la semaine passée mais était en congé + préparation démo. Rendez-vous cette semaine pour configurer leurs connecteurs.

## User Club — 9 juin

Pascal fera la démo MCP Server + AIDA au User Club le 9 juin (Emma Tippet, R&D Chief of Staff, sera présente). Mohamed peut transférer l'invitation à des personnes de CAGIP intéressées — elles seront acceptées.

## Licence

La licence actuelle de Mohamed expire ce soir ou demain. Pascal demande à Thierry pour l'extension. Si urgent, Pascal peut envoyer une nouvelle licence directement. Plusieurs personnes de CAGIP commencent à demander des démos → besoin d'une licence élargie à discuter avec Thierry.

## Prochain point

**Lundi 8 juin — 10h à 11h**
Mohamed envoie l'invitation.
Agenda : mise à niveau 4.80, test Vault AppRole, Power BI workshop prep, HMS KSIB.
