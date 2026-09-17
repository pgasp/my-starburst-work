**Attendees:**
- Justin Borgman — Starburst, Co-founder & CEO
- Son — BNP Paribas / PA3i, CTO & CIO AI + Data (rapporte à Mark Cameron, Global CIO, et Jean-Michel Cazart, Global CTO)
- Thierry — Starburst, AE
- Pascal — Starburst, SA

⚠️ **Qualité de transcription** : la diarisation automatique n'a pas fonctionné (quasi toutes les lignes taguées `[You]`, aucune attribution fiable par locuteur). Le résumé ci-dessous reconstitue les thèmes abordés à partir du contenu, pas d'une attribution exacte des citations. À faire valider/compléter par Thierry ou Pascal sur les points sensibles avant diffusion.

**Action Items:**
- Starburst (PS) — proposer un audit du pipeline de déploiement PA3i/BNPP au regard de leurs contraintes de sécurité, pour identifier des gains d'efficacité (référence : assessment similaire déjà fait pour BCF, ~30-40K€)
- Justin/Starburst — mettre en relation Son avec Matt Fuller (co-fondateur Starburst) sur le sujet extraction de données non-structurées → SQL
- Justin — solliciter l'équipe d'ingénierie Starburst sur l'idée de Son (hybridation client/serveur, exploiter la puissance de calcul inutilisée des postes de travail pour réduire la charge serveur)
- Starburst — partager une étude coût/bénéfice financière CPU vs GPU (Starburst sur Nvidia) avant que BNPP n'envisage l'usage de GPU inactifs pour du batch analytics
- Son/BNPP — formaliser une feuille de route de consolidation technologique (HDP, Teradata, SAS → Starburst), préalable identifié par Son avant de considérer un ELA illimité
- Starburst — relancer la discussion ELA une fois cette feuille de route clarifiée (déjà évoquée avec Jean-Michel Cazart, ouvert mais attend de voir "quand ça devient intéressant")

*(Pas d'enregistrement Chorus — transcript fourni directement par Pascal, dossier nabu_data)*

---------

# Meeting Justin Borgman x Son (PA3i) — Stratégie Data & AI

Lundi 14 sept. 2026

## Contexte et présentation Son

Justin Borgman (CEO Starburst) en tournée Paris/Londres, clientèle principalement FSI. Son présente l'organisation IT de BNP Paribas : la banque de détail (BCF), CIB et IPS (assurance) sur 64 pays, avec des fonctions transverses dont l'IT, dirigée par Mark Cameron (Global CIO) et Jean-Michel Cazart (Global CTO). Son est CTO et CIO sur le périmètre AI & Data — il fournit la plateforme AI/data que toutes les entités utilisent.

Stratégie "Data Hub D2" construite principalement sur Starburst depuis l'arrivée de Son (~2 ans). Prochain défi cité : passer à l'échelle globale au-delà du marché initial.

## Tendances métier structurant la stratégie

Trois axes cités par Son :
1. **Nouvelle génération de consommateurs / agents** — préparer les services IT pour que les agents (internes/externes) puissent consommer la donnée
2. **Efficacité / coût** — objectif de réduction d'effectif (150 → cible -50 personnes d'ici 2030, transfert vers l'Inde), rationalisation technologique
3. **Régulation** — cadre AI toujours mouvant

Réponse en trois axes : agentification/data-based company, la donnée comme "moat" (question qualité/gouvernance), et stratégie cloud/compute.

## Compute — GPU, token factory, hybride on-prem/cloud

BNP Paribas dispose d'une "token factory" (centaines de GPU, mix A100/H100). Approche hybride : données confidentielles restent on-prem, routage possible pour données moins sensibles.

Justin annonce une nouveauté Starburst récente (dernier mois) : exécution possible sur GPU (partenariat Nvidia), pour valoriser la capacité GPU inactive (batch analytics/reporting). Son se montre prudent : pas encore vu d'étude financière solide démontrant l'intérêt coût/performance GPU vs CPU pour ce type de charge — expérience personnelle citée : un traitement 4×CPU est 2x plus rapide mais 3x plus cher qu'en 1-2×CPU, d'où l'usage de microservices sur peu de CPU quand il n'y a pas de contrainte de time-to-market. Starburst indique collecter des données pour analyser ça, mais l'usage actuel constaté chez les clients est surtout l'exploitation de GPU déjà achetés (capacité déjà payée), pas un nouvel investissement dédié.

## Coût — chiffres cités par Son

- Réduction de coût globale pour le groupe : objectif mentionné, corrigé en séance de "50" à "15" points (formulation ambiguë dans le transcript — **à faire confirmer**, probablement 15%)
- Data lake banque de détail française : 400 To, ~2,5 M€ tout compris (licences incluses), majoritairement coût humain (Son estime l'infrastructure à environ 10% du coût total)
- Comparaison citée : entité Asset Investment Management, même volume (400 To) → 800 K€ (plus de 2x moins cher)
- Autre exemple cité : Nikko Bank, ~400 To → 100 K€ (infrastructure uniquement)

Message de Son : besoin d'un "arbre de décision" clair sur ce qui doit rester confidentiel/on-prem vs ce qui peut être optimisé ailleurs, et volonté de converger vers **un seul instrument technologique** (au lieu de HDP, Teradata, SAS, etc. en parallèle) pour réduire le coût de maintien de multiples technologies.

## Roadmap Starburst — Control Plane et effort de déploiement

Point reconnu par Justin/Thierry : la complexité de déploiement chez PA3i vient des contraintes de sécurité/infrastructure de BNPP, pas d'un manque d'efficacité de l'équipe. Le "control plane" Starburst (en roadmap, pas encore SaaS mais pouvant s'en rapprocher) vise à simplifier la gestion des déploiements de cluster. Proposition de faire auditer le pipeline de déploiement par l'équipe PS Starburst (référence : assessment similaire déjà réalisé pour BCF, ~30-40K€) pour identifier des gains d'efficacité concrets.

## ELA illimité

Justin propose un ELA (Enterprise License Agreement) illimité — argument : le modèle de déploiement Starburst (sur l'infrastructure du client) permet de lisser le coût incrémental à l'usage, contrairement à Databricks selon Justin. Son indique avoir déjà évoqué le sujet avec Jean-Michel Cazart (son N+1), ouvert mais qui attend de voir "quand ça devient intéressant" — pas prêt aujourd'hui, une feuille de route de consolidation technologique (HDP/Teradata/SAS) est identifiée comme préalable. Son évoque un ordre de grandeur indicatif ("si je paie 500K, je suis prêt à payer 200K de plus pour l'AI et des licences additionnelles pas encore nécessaires, pour l'agilité future") sans que ce soit un chiffrage ferme.

## Requête en langage naturel / alternative aux couches sémantiques

Discussion sur l'accès aux données en langage naturel ("ask your data"). Référence à une personne ("Amda", orthographe incertaine) responsable data/IT côté BNPP. Point de vue exprimé : mettre le data catalog dans un simple fichier MD en contexte LLM serait plus efficace que des couches sémantiques lourdes ou des systèmes RAG classiques (référence à un podcast d'ingénieurs data allant dans ce sens) — vision partiellement débattue en séance ("I'm not agree" / "we can challenge that").

## Idée : hybridation client/serveur

Idée soumise par Son : exploiter la puissance de calcul disponible côté client (navigateur/laptop, à la manière de DuckDB/WASM) pour réduire la charge serveur et le trafic réseau — analogie faite avec l'évolution historique du web (tout côté serveur → répartition client/serveur). Accueil positif ("bonne idée"), Justin/Thierry indiquent vouloir remonter le point à l'équipe d'ingénierie Starburst.

## Données non structurées / OCR

Son (ex-Ministère de l'Économie) partage un besoin récurrent : harmoniser des données capturées sous des formats hétérogènes (ex. cartes d'identité, formats différents par département) vers une structure unique, indépendamment du format source, pour réduire la dépendance à l'OCR (coûteux). Justin propose une mise en relation avec **Matt Fuller** (co-fondateur Starburst), qui travaille activement sur l'extraction de données non structurées vers SQL — sujet déjà évoqué par Son avec Matt directement lors d'un appel la semaine précédente.

## Data Products — auto-création

Référence à une discussion antérieure avec "Monica" (contact Starburst, à confirmer) sur la difficulté de créer des Data Products à partir de données legacy. Starburst travaille sur une automatisation de la modélisation/création de Data Products à partir de jeux de données existants — présenté comme un "quick win" potentiel une fois Starburst déployé.

## Divers

- Mention de "DataLM" (Google) — outil pas encore disponible publiquement, l'équipe d'ingénierie Starburst l'aurait déjà regardé
- Comparaison de coût mentionnée avec BigQuery — Starburst indiqué généralement moins cher, dépendant des remises Google du client
- Référence à un investissement Starburst en cours sur le moteur lui-même (comparé au "Photon" de Databricks), partage attendu vers la fin d'année
