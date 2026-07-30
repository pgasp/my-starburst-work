**Attendees:**
- Dominique — BNP PA3i, Lead Data Architect
- Thierry Salmon-Legagneur — Starburst, AE
- Pascal Gasp — Starburst, SE
- Cyril (?) — Starburst ou BNP, Speaker 7

**Action Items:**
- Pascal + Thierry to échanger avec Dominique sur positionnement Denodo — en particulier sur la délégation d'authentification (Starburst supporte, Denodo ne sait pas faire)
- Pascal to attendre retour de Dominique en août pour cadrer l'implication Starburst sur Cash Management
- Pascal + Thierry to préparer la matrice de comparaison Starburst vs Denodo pour Son (Dominique confirme le besoin — la matrice doit permettre à Son de challenger Fortis)
- Thierry to faire le point MarTech avec Christophe Grosmaire

**Meeting Summary:**
- Suite directe de la réunion Son du 20 juillet — Dominique donne son interprétation des positions de Son
- **Pricing AI / Son** : Dominique l'explique comme une posture de manager, pas une objection fondamentale — Son challenge le surcoût (+40%) pour mesurer la valeur et justifier le ROI en interne
- **Fortis / Denodo** : situation complexe — deux équipes distinctes : une qui a adopté Denodo pour les data products (choix d'une équipe, GUI plus familière), une autre qui utilise Starburst pour l'AI et les data scientists. Augustin confirme que l'équipe data scientists veut continuer avec Starburst
- ⚠️ Speaker 5 (côté Starburst) rapporte que Fortis a demandé à retirer Starburst — Dominique nuance : l'équipe Augustin côté Fortis veut continuer à accéder via Starburst
- **Matrice Denodo vs Starburst** : Dominique confirme le besoin d'une matrice de comparaison à remettre à Son pour qu'il puisse challenger Fortis en interne
- **Vision vs feature matrix** : Pascal argue que la matrice feature-by-feature n'est pas suffisante — le vrai enjeu est l'alignement sur la vision PA3i 2030 ; une guerre de features sera toujours relative et Denodo peut produire la même en sens inverse
- **Problème d'adoption / "dernier kilomètre"** : Pascal identifie le vrai problème comme étant le change management et l'accompagnement dans les entités — la plateforme est disponible mais pas accompagnée sur les usages. Dominique partage ce diagnostic
- **Cash Management** : déjà en production avec Starburst depuis 6 mois (Query Access + Push Down) — pas un démarrage from scratch. Dominique revient en août pour définir l'implication Starburst. Timeline réaliste : pas de livraison avant fin Q3
- **Disponibilité** : Pascal disponible jusqu'au 5 août, puis Nice jusqu'au 10, puis vacances 15 jours. Dominique aussi en août

*(Pas d'enregistrement Chorus — transcript partiel)*

---------

# Suivi Dominique — Denodo / Fortis / Cash Management

Lundi, 21 Jul 26

## Lecture de Son par Dominique — pricing AI

Dominique contextualise la position de Son de la veille : Son "joue son rôle de manager" en challengeant le coût. L'objection sur le surcoût AI (+40-50%) est une posture pour mesurer la valeur et créer un argument interne, pas un refus de fond. Son veut être en mesure de dire à ses équipes : *"voilà ce que j'ai obtenu en négociant."*

Dominique souligne aussi : Dremio (racheté par SAP) et d'autres outils proposent des features AI sans coût additionnel — argument perçu comme comparaison par Son pour challenger Starburst.

## Fortis / Denodo — situation réelle

**Deux équipes, deux choix :**
- Une équipe data/business a adopté Denodo pour les data products — raison principale : interface plus familière, GUI drag-and-drop
- L'équipe data scientists / AI (autour d'Augustin) utilise Starburst et veut continuer

**Position Dominique** : les data scientists côté Fortis continuent à demander l'accès via Starburst. La situation n'est pas une sortie totale.

**Signal préoccupant** : Speaker 5 (côté Starburst) rapporte que Fortis aurait formellement demandé à retirer Starburst. Pas encore confirmé ou infirmé par Dominique avec certitude — *"c'est compliqué à moi."*

**Action Dominique** : Augustin (Fortis) lui a dit lors d'un workshop il y a deux semaines que son équipe est "fully adopted" côté Starburst.

## Positionnement Denodo — ce que Dominique apporte

Dominique donne un avantage technique concret à Starburst que Denodo ne sait pas reproduire :

> "Si tu attaques Starburst une fois connecté à Dominos [Denodo ?], tu te connectes directement à Starburst avec les droits associés. Si on fait ça avec Denodo, ils ne savent pas faire — ils nous ont contactés, ils ne savent pas."

**Délégation d'authentification** (SSO/credential pass-through) = différenciateur technique que Denodo ne maîtrise pas dans ce contexte.

## Débat vision vs matrice feature-by-feature

Dominique demande une matrice de comparaison Starburst vs Denodo, à remettre à Son pour qu'il puisse challenger Fortis en interne.

Pascal contre-argue : une matrice feature-by-feature est non-objective — Denodo peut produire le même document en sens inverse, avec des coefficients différents. Le vrai enjeu n'est pas "qui a la meilleure feature X", c'est l'alignement sur la vision PA3i 2030.

Thierry rejoint : *"faire une comparaison feature-by-feature va être vrai à un instant t, puis ça bougera. Un accompagnement en direct serait plus percutant."*

**Conclusion** : les deux livrables sont nécessaires :
1. La matrice (demandée par Son via Dominique) — mais formulée comme un outil de dialogue, pas de guerre
2. L'alignement vision — pour ancrer Starburst dans la roadmap PA3i plutôt que dans une comparaison toujours relative

## Problème d'adoption — "dernier kilomètre"

Pascal formule le vrai problème : la plateforme est construite et mise en production, mais il manque l'accompagnement des entités dans les usages. Sans change management / patterns d'usage concrets, on aura toujours les mêmes écueils (Fortis, Cardif...).

Dominique partage ce diagnostic et confirme que son travail actuel consiste précisément à développer les outils manquants pour couvrir ce "dernier kilomètre" : standards d'usage, patterns, délégation d'auth, etc.

Thierry note que la collaboration avec BCEF (Christophe Grosmaire) est un bon exemple de ce qui fonctionne : accompagnement direct + résolution de problèmes itérative.

## Cash Management — état réel

- Cash Management est **déjà sur Starburst depuis 6 mois** en mode Query Access + Push Down
- Ils construisent une plateforme cloud (cloud ERP) pour paiements monétiques + facturation
- Dominique confirme qu'il est peu réaliste de livrer quelque chose de significatif avant fin Q3
- Dominique revient vers Pascal et Thierry en août pour définir comment les impliquer
- Priorité Dominique : définir les priorités en août (il ne part pas en vacances en août)

## Signaux à retenir

- Son challenge sur le pricing est une posture de négociation — la vraie décision se prend sur la vision 2030, pas sur le coût d'une feature
- Fortis est un épiphénomène selon Pascal — mais il faut comprendre le "pourquoi Denodo" côté équipe data products pour pouvoir répondre
- Le change management / accompagnement entités est le vrai levier d'adoption identifié par tous les participants
- Cash Management est plus avancé que prévu — base saine pour un Workload Assessment
