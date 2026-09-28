**Attendees:**
- Clément BOULAY — Sopra Steria, Développeur Big Data (clement.boulay@soprasteria.com)
- Clément GRISEL — CNAM / Evreux (clement.grisel@assurance-maladie.fr)
- Joyce LAMBERT — CNAM / Evreux (joyce.lambert@assurance-maladie.fr)
- Thierry Salmon-Legagneur — Starburst, AE Sud
- Pascal Gasp — Starburst, SA

⚠️ **Qualité de transcription** : diarisation très défaillante (mélange FR/EN, très nombreuses hésitations/incompréhensions, contenu technique fragmentaire). Le locuteur étiqueté "Clementine Boulay" dans le transcript brut correspond en réalité à **Clément Boulay** (Sopra Steria) — la présence de deux personnes prénommées Clément (Boulay et Grisel) dans la réunion explique probablement une partie de la confusion de diarisation. Clément Grisel n'apparaît pas nommément dans les échanges retranscrits. Résumé reconstitué à partir d'un contenu très bruité — plusieurs détails techniques (chemins exacts, versions) sont approximatifs et à vérifier.

**Action Items:**
- **Clément Boulay / équipe CNAM** — Tester la commande `wget` directement sur la machine pour confirmer que le téléchargement du driver fonctionne, avant de finaliser le déploiement
- **Clément Boulay / équipe CNAM** — Envoyer un message si le catalogue Oracle apparaît bien dans le cluster le lendemain matin → caler un point rapide de suivi
- **Pascal** — Montrer/documenter plus tard l'approche par sidecar comme alternative à la méthode de déploiement direct testée en séance (mentionné en séance : "I'll show you how to do it later" — non confirmé si fait depuis)

**Meeting Summary:**
- Session de travail technique en direct (pas un point de suivi formel) : mise à jour du driver JDBC Oracle sur le cluster Starburst CoeurData, dans le contexte du problème de connexion à la base Erasme évoqué par Pascal (chiffrement incompatible avec la version de driver en place) — probablement lié à [[../2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168)|2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168)]]
- Approche testée : récupération d'un jar driver Oracle (version mentionnée ~21.26/21.23, source Maven Repo plutôt qu'Oracle directement) et remplacement du jar existant dans le répertoire du plugin Oracle du cluster (chemin approximatif `/usr/lib/starburst/plugin/oracle/`), via un init container
- Deux approches de déploiement évoquées par Pascal : une méthode "directe/brutale" testée en séance, et une approche par sidecar présentée comme alternative à documenter plus tard
- Blocages techniques rencontrés en séance :
  - Absence de `curl` dans l'image Alpine utilisée → bascule sur `wget`
  - Erreurs de syntaxe `wget` (option `--password` non reconnue selon la version, gestion des guillemets, nécessité d'un header User-Agent)
  - Versions de `wget` différentes entre environnements (ex. 1.21 vs une version plus récente)
  - Un pod est parti en crash loop après une tentative de modification pendant qu'un rollback était encore en cours
- Fin de séance sans confirmation de succès : plan convenu de tester la commande `wget` directement sur la machine pour valider que le téléchargement fonctionne, puis finaliser le déploiement le lendemain

*(Pas d'enregistrement Chorus mentionné — transcript brut fourni directement par Pascal)*

---------

# Workshop CoeurData — Mise à jour Driver JDBC Oracle Erasme

Jeudi, 24 septembre 2026

## Contexte

Session hands-on visant à mettre à jour le driver JDBC Oracle utilisé par le catalogue Starburst connecté à la base Erasme, dans le cadre du problème de chiffrement/compatibilité driver documenté le même jour dans [[../2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168)|2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168)]] (chiffrement 3DES168 imposé côté serveur Oracle EDS, driver récent qui retire les algorithmes faibles par défaut).

## Déroulé technique

- Récupération du jar driver Oracle (version ~21.26, ou 21.23 selon un autre passage du transcript — incohérence non résolue) depuis Maven Repo
- Plan de déploiement dans le cluster : remplacer le jar existant du plugin Oracle via un init container plutôt qu'un rebuild d'image complet
- Difficultés d'exécution en direct : absence de `curl` dans l'image Alpine → bascule sur `wget`, puis plusieurs itérations sur la syntaxe (`--password`, guillemets, header User-Agent, versions de `wget` incompatibles)
- Incident : un pod est passé en crash loop après une tentative de modification pendant qu'un rollback de release était encore en cours

## Points ouverts / suite

- Succès du déploiement non confirmé en fin de séance
- Plan : tester `wget` directement sur la machine pour isoler le problème, puis finaliser le déploiement
- Si le catalogue Oracle apparaît dans le cluster le lendemain matin → point de suivi rapide à caler
- Pascal doit revenir sur l'approche sidecar comme alternative documentée

**Suite (mails Clément Boulay, 24/09 après-midi)** : le remplacement direct du jar dans l'image Starburst a finalement échoué (classe non trouvée, même en remplaçant les jars associés). Contournement trouvé via le connecteur `generic-jdbc` — connexion établie, mais schéma/table avec les bons droits pas encore identifié parmi 940 schémas. Détail complet → [[2026-09-24 - Diagnostic Connexion Oracle EDS Dijon (3DES168)]] section "Mise à jour 24/09".
