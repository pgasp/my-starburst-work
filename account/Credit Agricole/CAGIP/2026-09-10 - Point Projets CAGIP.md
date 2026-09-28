**Attendees:**
- BARTHE Gilles — CA-GIP, responsable plateforme data (FLH / Starburst)
- Thierry Salmon-Legagneur — Starburst, Account Executive
- Pascal Gasp — Starburst, Sr Solution Architect

**Action Items:**
- Thierry — Préparer/sécuriser la commande de +200 vCPUs à passer avant le 31 octobre 2026 (urgence confirmée avec Gilles, condition ferme côté Starburst pour la reconnaissance de revenu)
- Thierry — Construire la proposition de ramp incrémental sur le contrat 3 ans : 800 → 1000 → 1200 vCPUs (négociation interne en cours côté Starburst)
- Thierry — Avancer la bascule vers la licence Elite/Agentic (indiqué comme acquis en interne côté Starburst)
- Thierry — Poursuivre le montage du package licence "developer" (dev local Mac / Docker Compose / minikube) — hypothèse ~200 développeurs pour la première année, 4 vCPU/dev
- Gilles — Finaliser la collecte des besoins vCPU par projet/entité (CAGIP, CATS, LCL, Assurance, BPCR...) pour une vue consolidée fin septembre 2026 ; tableau de suivi transmis par Thierry à compléter
- Gilles — Traiter en urgence le sujet achats/procurement pour sécuriser la commande avant le 31 octobre
- Gilles — Clarifier le projet "Nova" (infra cible GCP ou AWS — incertain sur l'appel) et suivre le besoin CATS (ML sur données Prometheus, ~200 To)

**Meeting Summary:**
- Discussion centrale : stratégie de commande de licences vCPU CAGIP sur un contrat de 3 ans, avec contrainte de reconnaissance de revenu Starburst (les paliers ne peuvent pas être conditionnés à un déploiement effectif)
- Séquence proposée : +200 vCPUs urgents avant le 31 octobre 2026 (fin d'année), puis ramp sur 3 ans : **800 → 1000 → 1200 vCPUs**
- Passage vers la licence Elite/Agentic évoqué comme acquis par Thierry côté négociation interne Starburst
- Sujet licence "developer" toujours en discussion (poste Mac, Docker Compose/minikube) — hypothèse ~200 devs la première année, 4 vCPU/dev
- Exercice de cadrage lancé projet par projet : t-shirt sizing minimal 64 vCPU (coordinateur + 3 workers de 16), ventilé par entité (CAGIP, CATS, LCL, Assurance, BPCR) — objectif : vue consolidée fin septembre 2026
- Projets mentionnés : CATS (besoin ML sur données Prometheus, ~200 To), BPCR (Banque de Proximité et Caisse Régionale, à l'étude, mis à 0 pour l'instant), LCL (mis à 0 pour l'instant), "Nova" (infra cible GCP ou AWS incertaine)
- Point réversibilité évoqué pour un client (CNF/CPFM) : réversibilité validée, pas d'engagement supplémentaire immédiat de leur part

*(No Chorus recording — transcript brut fourni par Pascal)*

---------

# Point Projets CAGIP

Jeudi, 10 septembre 2026

> ⚠️ **Note qualité source** : le transcript brut fourni est un ASR Zoom très dégradé (nombreux bégaiements, mots interrompus, diarization peu fiable — plusieurs tours de parole non attribués : Speaker 4/5/6/7/8). Le contenu ci-dessous reflète les échanges les plus clairs ; les chiffres 800/1000/1200 vCPUs ont été confirmés par Pascal. Certains détails secondaires (noms de projets, attribution précise de certaines répliques) restent incertains et à vérifier si besoin.

## Commande urgente — 200 vCPUs avant le 31 octobre 2026

- Gilles souligne le problème récurrent d'écart de six mois entre l'engagement contractuel et la consommation réelle des entités (chronogrammes projets imprécis, dates de consommation non tenues).
- Accord de principe : commander **200 vCPUs supplémentaires avant le 31 octobre 2026**, pour couvrir le besoin fin d'année (échéance jugée impérative par Thierry côté reconnaissance de revenu Starburst).
- Thierry explique la contrainte interne : toute condition de facturation liée à un déploiement effectif empêche la reconnaissance du revenu côté Starburst — d'où la préférence pour un engagement ferme et progressif plutôt que conditionné.

## Ramp incrémental sur le contrat 3 ans — 800 / 1000 / 1200 vCPUs

- Discussion sur le phasage de l'expansion : après les 200 vCPUs de fin 2026, ramp progressif sur les 3 années du contrat vers **800 → 1000 → 1200 vCPUs**.
- Thierry indique pouvoir proposer un mécanisme incrémental (année par année, voire par trimestre/semestre) pour lisser l'engagement plutôt qu'un seul palier massif.
- Gilles évoque une option de dates de démarrage décalées (paliers à 3-6 mois) pour sécuriser le fait que les projets CAGIP prennent régulièrement du retard, sans casser la reconnaissance de revenu côté Starburst.

## Licence Elite / Agentic

- Thierry confirme en interne que la bascule vers la licence **Elite (tier Agentic)** est actée pour CAGIP.
- Objectif interne de Thierry (non communiqué formellement) : inclure la composante "Agentic" dans le forfait +30% de l'Elite, plutôt que de la facturer en supplément — non garanti à ce stade.

## Licence "developer" — Dev local Mac / Docker Compose

- Sujet relancé par un participant (attribution incertaine dans le transcript) : où en est-on sur le besoin des postes développeurs ?
- Contexte rappelé : pratiques cloud "par porosité", développeurs qui font tourner des mini-environnements locaux (Docker Compose/minikube) devenus quasi des mini-productions personnelles.
- Hypothèse de dimensionnement : ~200 développeurs pour la première année, **4 vCPU par développeur**, soit environ 50 développeurs équivalents "actifs" pour démarrer.
- Piste évoquée : distribuer la licence via l'image Docker (licence embarquée dans l'image) plutôt que distribuée séparément, pour éviter la prolifération incontrôlée.
- Idée complémentaire : déployer une télémétrie interne pour que les postes se connectent à un serveur de suivi, avec dégradation du service si déconnecté.

## Cadrage projet par projet — t-shirt sizing

- Exercice lancé pour ventiler les besoins vCPU par projet et par environnement (Prod / hors-Prod), avec une projection fin d'année.
- T-shirt sizing minimal retenu : **64 vCPU** (coordinateur + 3 workers de 16 vCPU) — taille plancher, ajustée à la hausse selon les projets.
- Entités couvertes dans l'exercice : CAGIP, CATS, LCL, Assurance CA, BPCR.
- Projets évoqués :
  - **CATS** — projet Machine Learning sur données issues de Prometheus, besoin exprimé de ~200 To de stockage (objet).
  - **BPCR** (Banque de Proximité et Caisse Régionale) — projet à l'étude, mis à 0 vCPU pour l'instant.
  - **LCL** — mis à 0 vCPU pour l'instant dans ce premier cadrage grosse maille.
  - **"Nova"** — projet mentionné avec une incertitude sur l'infrastructure cible (GCP ou AWS selon les intervenants).
- Objectif : disposer d'une première vue projet consolidée d'ici fin septembre 2026, affinée ensuite projet par projet pour les plus gros besoins.

## Réversibilité — point client (CNF/CPFM)

- Retour évoqué sur un exercice de réversibilité mené avec un client (transcrit "CNF"/"CPFM" — nom à confirmer) : bien passé, répond au besoin d'information sur la réversibilité.
- Clarification demandée : la réversibilité validée signifie-t-elle un engagement à changer, ou simplement la disponibilité de l'option si le groupe l'impose ? Réponse : c'est une option documentée ("on sait faire"), pas un projet engagé — comptabilisé à 0 pour l'instant.

## Transition Starburst — accompagnement PS

- Gilles sollicite un accompagnement côté Starburst (PS) pour aider certains projets à basculer vers Starburst plutôt que de rester sur l'existant, avec mention de Mohamed comme interlocuteur CAGIP côté embarquement technique — échéance évoquée : 2027.
- Discussion sur le fait que ces projets sont parfois "paumés" face à la complexité (Data Products, modèles embarqués) — accompagnement présentation/PS jugé utile pour faciliter la transition.
