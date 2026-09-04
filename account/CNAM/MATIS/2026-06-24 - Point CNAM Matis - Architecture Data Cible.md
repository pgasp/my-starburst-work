**Attendees:**
- Thierry Salmon-Legagneur — Starburst, AE
- Stéphane Henry — CNAM/Evreux, référent technique Starburst
- Pascal Gasp — Starburst, SA *(absent — en call simultané)*

**Action Items:**
- Pascal to répondre aux questions de Stéphane sur l'intégration SSO Lemon ↔ Starburst : automatisation des règles RLS/masking via l'API Lemon ou nécessité d'un annuaire LDAP intermédiaire
- Pascal to préparer un environnement de démo fédération de données + AIDA pour le comité d'architecture du 7 juillet (style journée chez CNAM)
- Thierry to planifier un point Pascal ↔ Stéphane (créneau : vendredi 27 juin après 15h ou mardi 30 juin après-midi)

**Meeting Summary:**
- Pascal absent — Thierry a tenu la réunion seul et a pris les notes pour lui
- Stéphane présente Matis (domaine données médicales) : accès aux données par profils avec RLS/masking, intégration SSO CNAM via Lemon — question ouverte : automatisation des règles et mapping profils Lemon → profils Starburst
- Un comité d'architecture est prévu le 7 juillet : des équipes (Sopra, Devoteam, Alexandre) veulent faire un POC croisement de données, mais les données disponibles (MIAM 42 = Rhône-Alpes-Auvergne, SNIRAM = Normandie) ne sont pas croisables géographiquement — Stéphane les en a avertis
- Thierry propose que Pascal prépare une démo de fédération + AIDA pour le 7 juillet, sur données synthétiques si nécessaire
- Projet MEPS : remplacement de l'existant par Astronomer + Starburst — session aujourd'hui pour finaliser l'alimentation du puits de traçabilité ; déploiement en prod prévu ensuite (sans ouverture utilisateurs dans un premier temps)
- Architecture data cible SIAM-ÉRASME : Stéphane a proposé en interne de positionner Starburst comme couche d'accès devant les entrepôts TAMART pour les caisses CPAM (refonte du système d'habilitation en cours, données en clair → criticité haute)
- Sentiment général : ça "bouge" davantage — data office (Cédric) commence à être sollicité sur plusieurs sujets, momentum positif même si Stéphane reste frustré par la lenteur de reconnaissance des capacités de Starburst en interne

*(No Chorus recording — call Zoom interne, Pascal absent)*

---------

# Point CNAM — Matis & Architecture Data Cible

Mardi, 24 Juin 2026

## Matis — Données médicales, RLS et intégration SSO Lemon

- **Matis** = domaine de données médicales CNAM
- Objectif : permettre aux utilisateurs d'accéder aux données selon différents profils, avec du **RLS (Row-Level Security)**, du **masking**, et un contrôle d'accès fin
- Authentification basée sur le **SSO CNAM — Lemon (LemonLDAP)**, qui expose une API permettant de récupérer des **profils applicatifs** déclarés

**Questions ouvertes pour Pascal :**

| Question | Contexte |
|---|---|
| Peut-on automatiser l'alimentation des règles RLS/masking depuis l'API Lemon ? | Règles potentiellement nombreuses — scripting ou alimentation à chaud ? |
| Le SSO Lemon suffit-il ou faut-il un annuaire LDAP intermédiaire ? | Lemon expose une API de profils applicatifs → mapping direct possible ? |
| Comment mapper les profils applicatifs Lemon aux profils Starburst ? | Stéphane a besoin d'une réponse de faisabilité + direction technique |

- Stéphane a déjà "vendu" la solution en interne — cherche des éléments de réponse concrets (pas forcément un POC complet, juste : "c'est faisable, voilà comment")
- Le pattern est réplicable sur d'autres contextes : données régionales (SIAMRÉSME), données CPAM

---

## Comité d'Architecture — 7 juillet 2026

- Des équipes internes (Sopra, Devoteam, Alexandre) veulent faire un **POC de croisement de données** pour montrer la fédération Starburst au comité d'architecture du 7 juillet
- **Problème** : les données disponibles pour le POC ne sont pas croisables
  - MIAM 42 : bénéficiaires Rhône-Alpes-Auvergne
  - SNIRAM disponible : données Normandie
  - Populations géographiquement distinctes → croisement peu pertinent (sauf cas d'un patient normand soigné en Auvergne)
- Stéphane les a avertis du problème de qualité/périmètre des données
- Thierry suggère que Pascal prépare un **environnement de démo** (style journée workshop chez CNAM) :
  - Fédération multi-sources sur données synthétiques
  - Démonstration AIDA (NLQ sur Data Products)
  - Soit Pascal fait la démo lui-même, soit il prépare l'environnement pour qu'un interlocuteur interne la fasse

> ⚠️ Délai court : comité le **7 juillet**, soit environ 2 semaines.

---

## Architecture Data Cible — SIAM-ÉRASME / Coeur ATA

- Domaines exposés dans l'architecture data cible CNAM :
  - **Matis** — données médicales
  - **Hippocrate**
  - **SIAM-ÉRASME** (= SNIRAM + SNDS) : données interrégimes, en clair pour certaines → criticité haute
  - **MEX / Cyclades** : sources existantes
- Cible : positionner **Starburst devant les entrepôts TAMART** pour faciliter l'accès aux agents des **caisses CPAM**
  - Les caisses font beaucoup de requêtes SQL avec différents profils et périmètres de données
  - CNAM pilote tout le décisionnel pour les CPAM (pas de données décisionnelles locales dans les caisses)
  - **Refonte du système d'habilitation** en cours pour les agents CPAM
- Stéphane a proposé Starburst comme élément central du coeur ATA — momentum positif en interne

---

## MEX / Pipeline — État d'avancement

- **MEPS** : projet de remplacement de l'existant par **Astronomer + Starburst** — en cours
- Session du jour (24 juin) : finaliser l'alimentation du **puits de traçabilité**
- Après clôture du onboarding : **déploiement en production** du composant (sans ouverture aux utilisateurs dans un premier temps)
- Extractions du **SNDS** prévues → mise en visibilité sur la plateforme Data
- **Data office (Cédric)** : commence à être sollicité sur de nombreux nouveaux sujets — signal positif pour l'expansion de l'usage Starburst

---

## LIA (Sopra) — Context

- Solution d'IA générative (chat documentaire) développée avec Sopra
- Task force récente (2 semaines) sur des problèmes d'ingestion de documents : certains types de documents ne passaient pas
- Objectif de la task force : comprendre les causes, améliorer le traitement, mettre des garde-fous
- Situation revenue à la normale
