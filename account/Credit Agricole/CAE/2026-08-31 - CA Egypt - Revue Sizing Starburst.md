**Attendees:**
- Ahmed Talaat — CA Egypt (ahmed.talaat@ca-egypt.com)
- Tamer Hanna — CA Egypt, Chief Technology Officer
- Aly Ghobashy — CA Egypt
- Mohamed Abdalla — CA Egypt, Manager Customer's Rights & Protection / Prev Customer Experience
- Mohamed Elbendary — CA Egypt
- Mohamed Elnaggar — CA Egypt
- Mostafa Haggag — CA Egypt
- Thierry Salmon-Legagneur — Starburst, Account Executive
- Pascal Gasp — Starburst, SA

**Action Items:**
- **Pascal** — Envoyer à Thierry, en fin de meeting, le questionnaire de sizing à transmettre à CAE
- **Thierry** — Transmettre le questionnaire à l'autorité CAE (Ahmed Talaat / équipe projet) après réception de Pascal
- **CAE (équipe projet)** — Compléter le questionnaire de sizing en collaboration avec Starburst, retour souhaité au plus vite (deadline de réception du document par CAE : au plus tard la première semaine de septembre, confirmée par Ahmed Talaat — 07/09/2026)
- **Thierry** — Fournir à Tamer Hanna la liste des entités Crédit Agricole clientes Starburst (au-delà de Kajib), après consultation du collègue en charge de la région Egypte/MEA
- **CAE (Mohamed Hassan, chef de projet)** — Partager un calendrier révisé du projet une fois le sizing corrigé et le calcul de ROI refait

**Meeting Summary:**
- CAE conteste le sizing Starburst reçu via les deux partenaires intégrateurs (InfaTech et IDC) — pas de visibilité sur la méthodologie utilisée (nombre de hits attendus ? taille du data lake ? autre ?)
- Tamer Hanna (CTO) : le projet démarre avec un scope volontairement petit (peu de cas d'usage, peu d'utilisateurs) — le sizing Starburst reçu semble excessif par rapport à ce périmètre initial
- Clarification obtenue en séance (partage d'écran du document envoyé par Thierry le 19 août) : la liste des systèmes sources listée (CBS complet, etc.) représente les systèmes **accessibles/fédérables**, pas des données à migrer intégralement dans le data lake — source de confusion identifiée côté CAE
- Pascal a réexpliqué le principe de dimensionnement Starburst : le volume du data lake n'est **pas** le facteur dimensionnant (architecture ne scale pas avec le volume stocké) — les vrais drivers sont : (1) nombre d'utilisateurs concurrents (pas le nombre d'utilisateurs total), (2) temps de réponse cible, (3) volume de données réellement scanné par requête
- CAE avait fourni "10 à 15 utilisateurs" — à clarifier si c'est un chiffre de concurrence réelle ou d'utilisateurs totaux (règle usuelle évoquée par Pascal : ~10-15% des utilisateurs totaux sont concurrents)
- Tamer Hanna confirme que le facteur dimensionnant dominant est bien le temps de réponse (2-10s standard, <30s interactif) plutôt que le volume — juge le <30s "un peu agressif" pour des requêtes sur data lake/historique
- Ahmed Talaat demande explicitement une approche de démarrage progressif (foundation layer minimal, montée en charge Année 1 → 2 → 3) plutôt qu'un sizing large d'emblée
- Thierry confirme que le sizing existant est déjà décliné par année (Y1/Y2/Y3) et propose un ramp-up encore plus progressif en tout début d'Année 1 (les 3 premiers mois de mise en œuvre ne nécessitent pas la pleine capacité)
- **TCO Starburst = license + infrastructure**, et le facteur dominant des deux est confirmé être le **vCPU** (Thierry et Pascal) — réviser le sizing hardware revient à réviser le coût de license dans les mêmes proportions
- Pascal rappelle le point DR : le document CAE demande 99,9% de disponibilité, ce qui implique un second cluster — Starburst a déjà appliqué une optimisation (cluster "warm", pas une réplication complète) ; à documenter plus explicitement dans le questionnaire
- CAE ne peut pas partager de chiffres de budget à ce stade (tender en cours entre les 2 partenaires, discussion budgétaire soumise à comité procurement avec légal/finance) — mais confirme en "ballpark" que Starburst est **la composante dominante du coût total du projet**
- Tamer Hanna : le calcul de ROI de CAE est actuellement fragilisé par l'incertitude sur le sizing — doit être refait une fois le sizing corrigé, ce qui va décaler le calendrier de décision (déjà repoussé par rapport au plan initial)
- Accord des deux parties : Starburst envoie son questionnaire de sizing (plus fin que les documents déjà transmis) à CAE aujourd'hui même ; CAE le complète avec l'équipe projet ; un nouveau point sera fixé pour valider un sizing révisé
- Tamer Hanna demande la liste des autres entités Crédit Agricole clientes Starburst (au-delà de Kajib) pour appuyer la discussion interne — Thierry cite Kajib, CACIB (CIB), CATS, Crédit Agricole Assurance, projet global EDFG ; doit vérifier côté marché égyptien spécifiquement

*(Transcript brut fourni par Pascal — pas de lien Chorus)*

---------

# CA Egypt — Revue Sizing Starburst

Lundi 31 août 2026

## Contexte

Meeting de clarification suite à la réception par CAE des propositions techniques des deux partenaires intégrateurs (InfaTech et IDC), toutes deux basées sur le sizing Starburst transmis par Thierry le 19 août. CAE juge ce sizing "excessif" par rapport à un projet qu'ils décrivent comme démarrant petit (peu de cas d'usage, peu d'utilisateurs).

## Malentendu identifié sur le périmètre data lake

Le document de sizing liste les systèmes sources accessibles (dont le CBS complet) — CAE avait initialement compris cette liste comme représentant les données à migrer intégralement dans le data lake, ce qui gonflait leur perception du volume réel concerné. Confirmé en séance : ce sont les systèmes **fédérables**, pas un périmètre de migration complète.

## Rappel des facteurs de dimensionnement (Pascal)

Le volume du data lake n'est pas le facteur dimensionnant pour Starburst (architecture query-on-demand, ne grossit pas avec la volumétrie stockée). Facteurs réels :
1. Nombre d'utilisateurs **concurrents** (pas le nombre total d'utilisateurs)
2. Temps de réponse cible par type de requête
3. Volume de données réellement scanné par requête (fenêtre de données, pas volume total)

Point ouvert : le chiffre "10-15 utilisateurs" fourni par CAE doit être clarifié — utilisateurs totaux ou déjà une estimation de concurrence.

## TCO — license et infrastructure couplés au vCPU

Confirmé conjointement par Thierry et Pascal : le vCPU est le facteur dominant des deux lignes de coût (license Starburst + infrastructure Kubernetes). Réviser le sizing à la baisse réduit mécaniquement les deux. CAE confirme (sans donner de chiffres) que Starburst est la composante dominante du coût total du projet (vs Informatica/Kafka/implémentation InfaTech).

## Disaster Recovery

Le document CAE demande 99,9% de disponibilité → nécessite un second cluster. Starburst a déjà appliqué une optimisation (DR "warm", pas une réplication intégrale de la capacité PROD) — à documenter plus clairement dans le questionnaire pour que CAE évalue si ce niveau de DR est réellement requis.

## Prochaines étapes

1. Pascal envoie le questionnaire de sizing à Thierry (aujourd'hui, 31/08) → Thierry transmet à Ahmed Talaat / équipe projet CAE
2. CAE complète le questionnaire avec l'équipe projet, avec support Starburst si besoin (Thierry propose des sessions de travail conjointes)
3. Starburst retravaille le sizing sur la base des réponses
4. Nouveau meeting de validation du sizing révisé
5. CAE refait son calcul de ROI une fois le sizing stabilisé → calendrier de décision projet à revoir en conséquence (déjà glissé par rapport au plan initial)

## Calendrier CAE

- Décision initialement attendue plus tôt — repoussée du fait de l'incertitude sur le sizing et du recalcul ROI en cours
- Pas de nouvelle date cible communiquée en séance ; Mohamed Hassan (chef de projet CAE) doit la partager une fois le sizing stabilisé
- Ahmed Talaat souhaite recevoir le questionnaire au plus tard la première semaine de septembre (07/09/2026) — objectif déjà couvert par l'envoi du jour même
