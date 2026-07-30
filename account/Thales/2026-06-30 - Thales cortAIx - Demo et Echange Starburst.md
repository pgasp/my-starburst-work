**Attendees:**
- Thierry Salmon-Legagneur — Starburst, AE
- Sacha Bertrand — Starburst, BDR
- Pascal Gasp — Starburst, SA
- HUYOT Benoît — Thales, Design Authority Data & IA (Engineering & Digital + cortAIx Factory)

**Action Items:**
- _Aucun action item formel défini — appel introductif, Benoît reste en veille_

**Meeting Summary:**
- Premier échange avec Benoît HUYOT (cortAIx Factory) — profil Design Authority Data & IA chez Thales, aide les entités à avancer sur les sujets data et IA
- Trino déjà connu et utilisé côté civil/DSI pour du data mesh (RH, engineering) — Starburst inconnu jusqu'ici
- Distinguition nette civil vs militaire : côté militaire, approche "bunker" (monolithes souverains, pas de data mesh, homologation = blocage principal)
- Databricks en cours d'abandon chez Thales (coût + souveraineté) ; Snowflake non utilisé
- Sur le civil : GCP (Looker + Gemini) utilisé — Benoît a trouvé la génération de dashboards Looker+Gemini plus impressionnante que la démo AIDA (rapidité, raisonnement Gemini, génération dashboard complet)
- Sur l'on-prem : Mistral + MCP déployés sur serveurs — usage croissant
- Benoît a bien compris la valeur : fédération sécurisée, data products, AIDA — mais blocage réseau on-prem empêcherait le data mesh dans les environnements contraints
- Conclusion : échange informatif, pas de next step immédiat — Thales en veille, Starburst ancré dans la mémoire de Benoît

*[Watch on Chorus](https://chorus.ai) — lien non fourni*

---------

# Thales cortAIx — Démo et Échange Starburst

Lundi, 30 Jun 26

## Contexte — cortAIx

Benoît HUYOT est Design Authority Data & IA sur le périmètre Engineering & Digital et cortAIx Factory :

- **Cortex Lab** : recherche autour de l'intelligence artificielle
- **Cortex Factory** : industrialisation de l'IA dans les produits et systèmes vendus par le groupe
- **Cortex Sensor** : amélioration de la qualité des capteurs grâce à l'IA
- **cortAIx Factory France** : joint venture Thales + Naval Group + Dassault (+ autres acteurs BITD) — entité spécifique France
- Starburst Benoît confondait avec le Starburst de l'AID (Agence Innovation Défense) — incubateur localisé près de Ballard

## Stack Technique Thales (civil vs militaire)

| Dimension | Civil (interne) | Civil (produits clients) | Militaire |
|---|---|---|---|
| Data lake / DWH | Data lake + DWH | Les deux | Silos monolithes, bunkerisation |
| Data mesh / fédération | Trino (DSI) | _à qualifier_ | ❌ Réseau ne le permet pas |
| LLM / IA | GCP (Gemini), Databricks (en cours d'abandon) | Mode hébergé OU mode éditeur | Mistral on-prem + MCP |
| Dashboards | Looker + Gemini | — | Locaux |
| Databricks | En cours d'abandon (coût + souveraineté) | — | — |
| Snowflake | ❌ Non utilisé | — | — |

**Trino déjà utilisé** : côté civil/DSI pour data mesh sur données non unifiées (RH, engineering, etc.) — choix civil car côté militaire, l'homologation des nouvelles technos est la principale barrière.

**Agents internes (EA)** : initiative interne "EA" pour donner aux ingénieurs la capacité d'utiliser des agents pour améliorer leur productivité — dashboards agentiques remplaçant Power BI.

## Démo Starburst (Pascal)

Sujets couverts :
- Architecture data mesh / couches sémantiques / data products
- Fédération cross-BU avec isolation par cluster et propagation de sécurité
- RBAC, RLS, masking cohérent sur tous les silos
- Data products avec documentation enrichie par LLM (Claude Sonnet 4.5)
- AIDA : interface conversationnelle sur data products — démonstration sur use case santé (risque dossier assurance incomplet)
- MCP server intégré à AIDA — envoi de rapport par mail (démo avec bug mineur : email non envoyé)
- Bring Your Own Model : OpenAI API ou Bedrock — compatible Mistral on-prem, LikeLLM, Olama

**Réaction Benoît** : a trouvé Looker + Gemini (GCP) plus impressionnant sur la génération de dashboards complets et la rapidité. Sur l'on-prem, Mistral + MCP sont leur approche actuelle — pas encore de référence de comparaison.

## Blocages identifiés pour Thales

1. **Réseau on-prem** : les règles réseau dans les environnements militaires ne permettent pas le data mesh — approche locale (une BDD + un dashboard local) est la norme
2. **Homologation** : expliquer en quoi une techno comme Trino/Starburst est sécurisée reste un défi dans les environnements défense
3. **GCP / Gemini déjà en place** côté civil — Starburst doit se différencier sur la gouvernance et la souveraineté
4. **Pas de contact décisionnel** dans cet échange — Benoît est en rôle de veille / conseil interne

## Positionnement retenu

- **Angle principal** : fédération sécurisée cross-BU avec ownership distribué des data products — valeur vs Trino open source sur la gouvernance, le catalogue, et l'interface AIDA
- **Angle souveraineté** : déploiement on-prem K8s/air-gap, intégration Mistral on-prem via API OpenAI-compatible
- **Différenciation vs Gemini/Looker** : sécurité portée par la plateforme (pas par Looker), impersonation utilisateur, filtrage à la source

## Conclusion

Appel introductif — pas de next step immédiat. Benoît en mode veille. Contact à relancer si un projet data mesh ou IA interne émerge dans son périmètre cortAIx Factory.
