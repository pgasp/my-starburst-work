**Attendees:**
- CHTIOUI Hamza — BNP Paribas PA3i
- TRAN Khanh-Toan — BNP Paribas PA3i
- Thierry Salmon-Legagneur — Starburst, AE
- Frédéric — BNP Paribas PA3i (attendu, absent en début de call — "il va revenir" / absence confirmée par Hamza en fin de session : "on a que des internes là, autour de la table")

⚠️ **Qualité de transcription** : diarisation défaillante, la majorité des lignes attribuées à "Speaker 1" (contenu technique — accompagnement Data Products, "mon manager" nécessitant une justification de réquisition de ressources). Le contenu et le style suggèrent fortement qu'il s'agit de **Pascal**, bien qu'il ne soit pas listé explicitement dans les métadonnées de convocation transmises. Une ligne d'ouverture ("Et voilà, Pascal." / "Il va revenir, je pense.") suggère un problème de connexion en début d'appel. À confirmer avant diffusion externe de cette note. Résumé reconstitué à partir du contenu, pas d'une attribution fiable par locuteur — transcript brut fourni directement par Pascal (pas d'enregistrement Chorus mentionné).

**Action Items:**
- **Pascal** — 🔴 Accompagner Hamza/Toan (pas l'équipe de Manu directement) sur le cadrage des scénarios de test du PoC (Data Products / fédération référentiels fraude) — nécessaire pour justifier en interne (management Pascal) la prolongation de licence, qui expire ce soir ou demain
- **Thierry** — Rédiger le document de PoC officiel (scénarios de test précis) requis en interne Starburst pour obtenir la prolongation de licence — s'appuyer sur Pascal pour le contenu technique
- **Hamza** — Consolider rapidement la "liste de courses" (objectifs + 2-3 scénarios de test, format léger — max 15 min de rédaction) et transmettre à Thierry ; revue prévue la semaine prochaine
- **Hamza** — Voir Manu ce soir ou demain matin pour relayer les informations de pricing déjà communiquées à Son
- **Thierry** — Recontacter Son (pas Hamza, à la demande de Son lui-même) pour confirmer le volume cible de licences/vCPU et valider la progression proposée (voir détail licences ci-dessous)

**Meeting Summary:**
- Point bi-hebdo PA3i, essentiellement deux volets distincts abordés : (1) prolongation du PoC technique de l'équipe "Manu" (référentiels fraude, agents), (2) stratégie de licences/négociation commerciale PA3i
- Contexte technique : l'équipe de Manu a réalisé un premier PoC et souhaite continuer à travailler sur la plateforme Starburst. Connecteur ServiceNow (OpenAPI Connector, mis en place par Abdou côté BNPP) fonctionnel pour récupérer des données, mais la pertinence/complétude des données récupérées n'a pas encore été vérifiée par le client — reste à tester
- TigerGraph : mentionné comme point bloquant passé ("l'histoire avec le Tiger Graph qui était coincé") — cohérent avec l'abandon déjà noté le 2026-08-05 dans `_context.md` (pas d'API REST exposée)
- Position technique portée en séance (cf. note qualité transcription ci-dessus) : l'accès brut via connecteur (ServiceNow) ne suffit pas — nécessité d'accompagner la conception des Data Products en amont. Risque identifié si le client enchaîne plusieurs agents entre eux sans fédération réelle via Starburst : le problème de performance est simplement déplacé, pas résolu ; et une vraie fédération deviendrait impossible s'il faut d'abord tout extraire de ServiceNow puis des autres systèmes séparément
- Gouvernance Data Product évoquée côté BCEF (banque de détail) : contrairement au data catalogue (propriétaire facilement identifiable), la propriété des Data Products n'est pas portée par une équipe unique — plusieurs équipes impliquées, sujet laissé à l'organisation cliente ("la CIA" — nom d'équipe/acronyme non identifié avec certitude, à vérifier)
- Enjeu politique PA3i : Hamza et Toan veulent rester le point d'entrée unique entre Starburst et l'équipe métier de Manu, pour ne pas fragiliser le narratif de plateforme PA3i et la défense budgétaire en interne. Précédent cité : Cardif (contact direct client-Starburst acceptable car déjà client payant en production) — jugé différent du cas de l'équipe de Manu (pas encore client payant, risque de "nuire à la plateforme" si le métier valorise l'usage direct sans repasser par l'offre PA3i)
- Présentation faite "hier" par l'équipe PA3i à **Jean-Michel Garcia** [Global CTO Groupe — confirmé via la note du 2026-05-06 : « JMG Production » = Jean-Michel Garcia Production] : très bien reçue selon Hamza ("il ne dit pas de gros mots, il n'engueule personne" — première fois qu'il assiste à un tel accueil). Message porté à Jean Michel : plateforme PA3i + plateforme Starburst ensemble ("Fuel for AI") nécessaires pour atteindre le déploiement à l'échelle — sans Starburst, PA3i ne peut pas monter à l'échelle avec du MCP local/LLM Opencode seul
- Urgence exprimée par Hamza : capitaliser rapidement sur cette dynamique positive avant qu'elle ne retombe — d'où la demande de prolongation de licence PoC "le plus rapidement possible"
- Process interne Starburst rappelé par Thierry : besoin d'un document de PoC officiel et obligatoire précisant les scénarios de test, pour pouvoir obtenir une extension de licence — pas de complexité excessive requise (2-3 scénarios suffisent)

**Volet licences / négociation commerciale**
- Structure de licence actuelle : 1 500 vCPU (dont 500 déjà ajoutés cette année) sur tarif SEP (Starburst Enterprise Platform) datant de 2024
- Offre envoyée par Thierry (élaborée avec un directeur commercial US sur un deal de référence à plusieurs millions/an, adapté à l'échelle BNPP) : passage vers la licence AI en évitant la hausse standard de +69% (30% + 30% cumulés lors du passage CP → AI) — plafonnée à **+10,7%** par rapport au tarif actuel
- Progression proposée sur 3 ans : +500 vCPU cette année (base 1 500 → 2 000), +800 l'année suivante, jusqu'à **5 000 vCPU en année 3**, avec convergence vers un **ELA en année 3**
- ⚠️ Cohérence à vérifier avec la cible ELA "minimum $1,5M incluant l'ARR existant $550K" évoquée le 2026-09-14 avec Justin Borgman/Son — même négociation PA3i vue sous un angle différent (commercial/licences ici vs stratégique CEO-to-CTO le 14/09), à confirmer que les deux fils convergent bien vers le même deal
- Point ouvert non tranché : le volume cible de 5 000 vCPU en année 3 est une première estimation ("peut-être 4 000, peut-être 6 000") — Thierry doit confirmer ce chiffre directement avec Son
- Process de décision : Hamza a transmis la responsabilité de cette négociation à Thierry en direct avec Son, à la demande explicite de Son lui-même ("je préfère que toi tu le fasses")

*(Pas d'enregistrement Chorus — transcript fourni directement par Pascal)*
