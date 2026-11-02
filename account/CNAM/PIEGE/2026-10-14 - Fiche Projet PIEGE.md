# Fiche projet — PIÈGE (CNAM)

_Préparée le 2026-10-14 par l'agent sr-solution-architect à la demande de Pascal. Statut : **signal non qualifié** — tout ce qui n'est pas sourcé ci-dessous est une hypothèse ou une question ouverte. Confidentiel (interne Starburst)._

## Identité
| Champ | Valeur |
|---|---|
| Client | CNAM |
| Nom | PIÈGE — signification de l'acronyme **inconnue** |
| Statut | Signal commercial, non qualifié |
| Première mention | 2026-10-07, par Kader Kassed (rapporté par Pascal à Thierry sur Slack) |
| Horizon évoqué | « d'ici fin d'année », a priori 2026 — **à confirmer** |
| Décision côté CNAM | « en cours de décision » (07/10) |

## Ce que l'on sait (sourcé)
- **07/10 — Slack Pascal ↔ Thierry** ([lien](https://starburstdata.slack.com/archives/D03NEKH27PW/p1791380401835679)) : Kader annonce deux nouveaux projets d'ici la fin de l'année, « un SEP pour ERASM et un SEP pour projet Piege (en cours de décision) ». Thierry n'en avait jamais entendu parler.
- **12/10 — Point bi-mensuel** ([[poc/coeurdata/2026-10-12 - Point bi-mensuel - Blocage Dijon et Architecture Transitoire]]), transcription de mauvaise qualité :
  - PIÈGE serait lié à la **police judiciaire** et constituerait une **entité juridique propre** — d'où l'idée d'un Starburst dédié, sur le modèle de Matis ;
  - porteur présumé : **Aziz Jahah**, Solution Architect dans l'équipe de Christophe Bechemil ;
  - **Alexandre Douillet** (même équipe) estime que PIÈGE pourrait passer par le Starburst « global » placé devant Erasme, avec un profil dédié, ce qui impliquerait selon lui une licence **Stargate** ;
  - Stéphane Monlibert n'a **aucune expression de besoin** pour ce projet et doit se rapprocher d'Aziz et de Cécile Favre.
- **13/10 — Mail d'Alexandre Douillet** ([[poc/coeurdata/2026-10-13 - Analyse Mail Evolution Stockage DIDD Coeur Data]]) : la cible chiffrée (3 SEP + Stargate) **ne mentionne pas PIÈGE** ; il serait absorbé par le « SEP côté ERASME ou au Cœur Data » si l'on suit la piste d'Alexandre — à vérifier.

## Contexte CNAM utile
- **Erasme** : un SEP devant Erasme est envisagé (architecture « transitoire » de CoeurDATA, discutée le 12/10) ; hébergement possible à Strasbourg, VM ou conteneurs non tranché.
- **Matis** : précédent d'un cluster Starburst dédié à un périmètre (Scénario 4, cluster + S3 dédiés sur OpenShift Prod) → [[MATIS/2026-08-28 - Cadrage Projet Matis]].
- **Budget** : budgets 2026 non bouclés, 2027 non commencés ; 2027 année électorale. Un besoin non exprimé maintenant risque de ne pas être financé avant 2028.
- **Stockage** : S3 à Évreux sans PRA à Strasbourg ; migration Dell ECS → Hitachi HCP en cours dans la refonte de la plateforme data.

## Scénarios d'architecture (hypothèses à valider)
| | A — Cluster dédié | B — Mutualisé avec le Starburst Erasme |
|---|---|---|
| Principe | SEP propre à PIÈGE, comme Matis | Profil(s) dédié(s) sur le SEP placé devant Erasme |
| Argument | Isolement juridique et sécurité de l'entité | Pas de nouvelle infra, réutilise la sécurité déjà conçue |
| Licence | Nouveau cluster | Selon Alexandre : Stargate — **à préciser** (Stargate relie des clusters distincts ; il ne serait nécessaire que si PIÈGE garde son propre cluster ou consomme un autre cluster) |
| Point clé | Budget infra + licence à inscrire maintenant | La séparation juridique est-elle compatible avec un cluster partagé ? |

## Questions de qualification (pour Aziz Jahah)
1. **Objet** : que signifie PIÈGE, quel est le besoin métier, qui sont les utilisateurs (nombre, profils) ?
2. **Données** : quelles sources (Erasme ? SNIIRAM ? autres) et quelles tables ; volumétrie ; besoin de copie ou de requête en place ?
3. **Cadre juridique** : statut de l'entité, contraintes réglementaires (données de santé, finalité police judiciaire, CNIL), exigences d'isolement, d'hébergement et de traçabilité.
4. **Sécurité** : filtrage et masquage attendus ; lien avec les règles par champ d'Émilie Le Tullier et Kader, et avec Passeport.
5. **Hébergement** : site (Strasbourg, Évreux), OpenShift ou VM, S3 disponible ?
6. **Calendrier** : jalons 2026, date de décision, dépendance au projet Erasme.
7. **Gouvernance** : sponsor, décideur final du besoin SEP, ligne budgétaire (2026 ou 2027).
8. **Relation avec le SEP Erasme** : même projet, même équipe, même calendrier ?

## Enjeux pour Starburst
- Opportunité de licence nouvelle (cluster ou Stargate) à un moment où CNAM n'exprime aucun besoin budgétaire.
- Argument pour le point avec le VP Europe : PIÈGE et le SEP Erasme sont les seuls signaux de nouveaux besoins identifiés à ce jour.
- Questions de Thierry du 07/10 toujours ouvertes : avec qui discuter de l'acquisition du cluster Erasme ; qu'est-ce que PIÈGE et qui décide du besoin de SEP.

## Risques
- Projet mal connu, porté par une seule source indirecte (Kader) ; risque de confusion avec le projet Erasme.
- Calendrier budgétaire : sans demande exprimée avant la fin de l'exercice, report probable à 2028.
- Sensibilité des données : exigences juridiques potentiellement fortes, susceptibles d'imposer le scénario A.

## Prochaines étapes proposées
- [ ] Pascal : obtenir un échange avec Aziz Jahah (via Alexandre Douillet ou Christophe Bechemil) avec les questions ci-dessus
- [ ] Stéphane Monlibert : retour de son échange avec Aziz et Cécile Favre
- [ ] Thierry : intégrer PIÈGE au point VP Europe comme signal à qualifier
- [ ] Mettre à jour cette fiche après qualification
