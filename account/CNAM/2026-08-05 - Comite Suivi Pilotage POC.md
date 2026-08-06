**Attendees:**
- Claire Beaumet — Soprasteria, PM / coordination CSP
- Emilie Letullier — CNAM, expert fonctionnel DIDD (en congé, retour semaine du 10 août)
- Guillaume Lenoble — CNAM
- Inès Bouhassoune — CNAM
- Kader Kassed — CNAM / Évreux
- Laurence Auvray — CNAM, responsable périmètre fonctionnel
- Olivier Calis — CNAM, admin Starburst
- Ravidhu Dissanayake — Starburst Professional Services
- Yannick Rousset — Soprasteria
- Pascal Gasp — Starburst SE

**Action Items:**
- Olivier Calis to prolonger l'expiration du compte service Dijon : 30/09 → 30/11
- Olivier Calis to envoyer l'invitation atelier Starburst lundi 10 août 16h — inclure email Ravidhu Dissanayake
- Laurence Auvray to investiguer la volumétrie côté Dijon (tables VACT, VPRN_BDO, VPRA, VPIJ)
- Yannick Rousset to compléter la matrice plan de test avec les 3 types : technique / performance / fonctionnel
- Claire Beaumet to envoyer le CR avec lien SharePoint de la note d'architecture + rappel des actions avant le prochain CSP
- Joyce Lambert to (début septembre) masquer toutes les colonnes hors périmètre requêtes Emilie — Step 1 habilitations
- Stéphane Roussel to (retour congé) définir la stratégie d'accès réseau : IP fixe / firewall / bounce server dédié
- Clément Grisel to (retour congé) valider la complétude du plan de test
- Pascal Gasp to envoyer l'audit colonnes/tables à Laurence — **FAIT** (cf. `CNAM-POC-Colonnes-Requises.md`)

**Meeting Summary:**
- Joyce Lambert a 6 semaines de retard sur ses tâches (habilitations Starburst) → débutera début septembre, finira le 11 septembre
- Nouveau calendrier : environnement technique prêt le **28 septembre**, tests du 28/09 au **9 octobre**, ouverture métier ~**26 octobre**, partage des résultats **mi-novembre** (période Toussaint)
- DDS : ouverture fin septembre
- Comptes service Évreux et Dijon créés ✅ ; expiration compte Dijon à prolonger (30/09 → 30/11)
- Action habilitations scindée en deux étapes (Step 1 : colonnes des requêtes Emilie uniquement ; Step 2 : atelier exploratoire élargi)
- Atelier Starburst planifié lundi **10 août 16h** — Olivier envoie l'invitation avec Ravidhu en copie
- Gel MEP jusqu'au 18 août ; accès direct (pas de rebond via serveur DI)
- Plan de test enrichi : 3 catégories (technique / performance / fonctionnel) — matrice à compléter par Yannick
- Note d'architecture : version initiale sur SharePoint Laurence — chaque responsable d'action à maintenir à jour au fil de l'eau
- VACT est une **vue Oracle** (pas une table physique)
- Prochain CSP : mercredi **12 août**

*(Pas d'enregistrement Chorus — réunion interne CSP)*

---------

# Comité Suivi Pilotage POC Starburst — CNAM

Mardi, 05 août 2026

## Calendrier — impact retard Joyce Lambert

Joyce Lambert (responsable configuration rôles et masking Starburst) a accumulé 6 semaines de retard sur ses tâches POC. Elle débutera les habilitations **début septembre** et finira le **11 septembre**.

Conséquence sur le planning global :

| Jalon | Date révisée |
|---|---|
| DDS ouverture réseau | Fin septembre |
| Environnement technique disponible | 28 septembre |
| Exécution tests | 28 septembre → 9 octobre |
| Ouverture service métier (DIDD) | ~26 octobre |
| Partage des résultats | Mi-novembre |

L'ouverture métier de mi-novembre chevauche la période Toussaint — point de vigilance pour la disponibilité des sachants.

## Comptes service et accès réseau

- Compte service Évreux (I4XVR1) : ✅ créé
- Compte service Dijon (IDMM42ZP) : ✅ créé — mais expiration fixée au **30/09** → Olivier à prolonger au **30/11**
- Accès réseau Évreux : ✅ DDS ouverte (Big Data → Évreux)
- Accès réseau Dijon : ❌ DDS à ouvrir — Stéphane Roussel (en congé) responsable de la stratégie : IP fixe / firewall / bounce server dédié
- Mode d'accès confirmé : **accès direct** depuis le Starburst de production, sans rebond via le serveur DI
- MEP gelée jusqu'au **18 août**
- DIDD (hors-prod) accède au Starburst **hors-prod** en premier ; métier accède au Starburst **prod**

## Plan d'habilitations — deux étapes

L'action 6 (configuration des rôles Starburst et masking par Joyce Lambert) est scindée en deux étapes :

**Étape 1 — Périmètre strict des requêtes Emilie (debut sept.)**
Pascal fournit à Joyce la liste des colonnes utilisées dans les 4 requêtes SQL du POC.
Joyce configure Starburst pour ne donner accès qu'à ces colonnes uniquement — toutes les autres colonnes des tables/vues concernées sont masquées.
→ Périmètre : colonnes référencées dans `CNAM-POC-Colonnes-Requises.md`

**Étape 2 — Accès exploratoire élargi (atelier Emilie + Sécu, sept.)**
Atelier avec Emilie Letullier et l'équipe Sécurité CNAM pour définir un accès exploratoire plus large : sous-liste de tables et de colonnes autorisant une navigation croisée Évreux ↔ Dijon au-delà des seules requêtes POC.
L'objectif final du POC est bien de donner une liberté exploratoire sécurisée à l'utilisateur, pas uniquement d'exécuter les 4 requêtes fournies.

## Atelier Starburst — 10 août 16h

Atelier de travail avec Starburst planifié pour le **lundi 10 août à 16h**.
Olivier Calis envoie l'invitation — inclure l'email de Ravidhu Dissanayake (Starburst PS).

## Plan de test — enrichissement

Yannick Rousset (Soprasteria) complète la matrice de plan de test fournie par Christophe.
Trois catégories de tests à documenter :

| Type | Moment | Contenu |
|---|---|---|
| **Technique** | Avant ouverture de service | Vérification accès, connectivité, configuration — doit passer avant que les premiers utilisateurs se connectent |
| **Performance** | En usage | Mesure des temps de réponse, comparaison Phase 1 vs Phase 2 (avec vues matérialisées) |
| **Fonctionnel** | Après ouverture accès | Validation minimale que les requêtes cross-catalog retournent des résultats cohérents |

BDD (équipe DIDD) : rôle d'exécuteur principal du plan de test.
Sachants (Emilie + équipe fonctionnelle) : en appui pour la validation fonctionnelle.

## Note d'architecture — maintien à jour

Une version initiale de la note d'architecture est disponible sur le **SharePoint de Laurence**.
Règle convenue : chaque responsable d'action macro doit mettre à jour la note au fil de la mise en place de ses actions.
La note doit documenter les exigences de sécurité, les modes de connexion, et les décisions d'architecture.
Claire Beaumet communiquera le lien SharePoint dans le CR du CSP.

## Clarification technique — VACT

VACT est une **vue créée au niveau Oracle** (pas une table physique).
Impact : Starburst accédera à cette vue via le connecteur Oracle — pas de différence fonctionnelle pour le POC, mais à confirmer que la vue est accessible avec le compte service Dijon.

## Prochain CSP

Mercredi **12 août** — Claire Beaumet enverra un rappel des actions à prévoir dans le CR de ce CSP.
