# Scénario de démo — Suivi du Risque & de la Conformité 360

**Événement :** Datanova & AI Paris — 9 juin 2026
**Durée :** ~15 min · **Audience :** mixte CISO/C-level + ingénieurs
**Pitch :** fédérer des silos avec Starburst + interroger en langage naturel via AIDA, sous gouvernance dynamique (RLS/CLS) appliquée à la source.

---

## 🎬 Le scénario (déroulé minuté)

> _Texte de référence du déroulé, tel que défini._

### [00:00 - 02:00] L'Introduction : Le Paradoxe de l'Analyste Fraude
**Le Pitch :** Accéder à la donnée pour enquêter sur une fraude prend des jours (silos, tickets IT). Les fraudeurs agissent en secondes.

**La Solution :** Présentation de la promesse conjointe : fédérer la donnée avec Starburst et l'interroger en langage naturel avec AIDA, le tout sous un contrôle strict de la sécurité.

### [02:00 - 04:00] Étape 1 : Les Fondations et la Gouvernance
**Action :** Affichage de l'interface Starburst avec le Data Product `Suivi_Risque_Et_Conformite_360`.

**Explication :** Ce Data Product croise virtuellement un Data Lake (historique), un PostgreSQL (clients) et une base interne (listes de sanctions internationales + Politically Exposed Persons).

**Le point clé RLS :** Montrer rapidement l'onglet de gouvernance (ou l'expliquer) en insistant sur le fait que des règles de sécurité dynamiques ont été configurées sur ce Data Product. L'IA va s'y soumettre.

### [04:00 - 07:30] Étape 2 : L'Investigation Locale (Analyste France)
**Action :** Connexion à AIDA avec le profil **"Analyste_France"**.

**Prompt 1 :** « Affiche-moi le top 5 des clients ayant effectué les virements transfrontaliers les plus importants des dernières 48 heures. »

**Le Résultat :** AIDA affiche le tableau.

**L'Explication métier :** Faire remarquer à l'audience que la colonne pays n'affiche que « France » et que les noms des clients sont masqués (ex : `J*** D`).

**L'Explication technique :** Préciser qu'on n'a **pas** demandé à AIDA de filtrer sur la France ni de masquer les noms. C'est le moteur Starburst qui intercepte la requête SQL générée par l'IA et applique la politique de sécurité (RLS/CLS).

### [07:30 - 10:30] Étape 3 : L'Investigation Globale (Superviseur Europe)
**Action :** Bascule instantanée sur le profil **"Superviseur_Europe"** dans AIDA.

**Prompt 2 :** Coller exactement la même question que précédemment.

**Le Résultat :** La grille affiche des données pour l'Allemagne, l'Italie et la France, avec les noms des clients entièrement en clair.

**L'Argument choc (public Datanova) :** Réassurance totale pour les CISO. L'IA ne peut pas halluciner des droits qu'elle n'a pas. La gouvernance est gérée en dessous, à la source. Aucun besoin de dupliquer le Data Product.

### [10:30 - 13:00] Étape 4 : Le Croisement des Silos et l'Audit
**Action :** Toujours avec le profil Superviseur, poser une question de suivi conversationnelle.

**Prompt 3 :** « Pour ces 5 clients européens, croise leurs informations avec notre liste interne de personnes politiquement exposées (PEP) et indique s'ils ont ouvert leur compte il y a moins de 30 jours. »

**Le Résultat :** AIDA affiche l'anomalie.

**La transparence :** Cliquer sur le bouton d'affichage du SQL généré. Prouver aux ingénieurs que la requête est propre, performante et auditable.

### [13:00 - 15:00] Conclusion et Call to Action
**Synthèse :** En quelques minutes : fédération des silos, interrogation en langage naturel, et sécurité qui s'adapte dynamiquement à l'utilisateur sans aucun effort de développement.

**Clôture :** Invitation au stand pour discuter d'architectures spécifiques ou tester des prompts en direct.

---

## 🛠️ Référentiel technique déployé (warpspeed2)

**Data Product :** `data_products.datanovaparis_risque_conformite_360` — domaine **DataNovaParis** — statut **PUBLISHED**.

**Fédération réelle des silos :**

| Silo (pitch) | Catalog réel | Table(s) |
|---|---|---|
| PostgreSQL (clients) | `postgresql` | `clients` (200) |
| Data Lake (virements) | `iceberg` | `virements_transfrontaliers` (4 000) |
| Base interne (sanctions, PEP) | `mysql` | `sanctions_internationales` (80), `liste_pep` (60) |

Schema raw fédéré : `datanovaparis_risque_conformite_360_raw` (dans chaque catalog).
Vues du DP : `clients`, `virements_transfrontaliers`, `virements_clients` (jointure cross-silo), `sanctions_internationales`, `liste_pep`.

> ⚠️ **Réconciliation narrative — important.** Le déroulé parle de « S3 » pour les listes réglementaires. À l'implémentation, ce silo est en fait un **MySQL** (le connecteur Oracle ne supportait pas la création de schema). Quand tu cliques « afficher le SQL » à l'Étape 4, l'audience verra `mysql.datanovaparis_..._raw.liste_pep`. → Dire **« base interne / MySQL »** plutôt que « S3 » pour rester cohérent avec le SQL affiché. Le scénario ci-dessus a déjà été ajusté en ce sens.

**Gouvernance dynamique (BIAC) — déjà configurée et vérifiée :**

| Rôle AIDA | Row-Level Security (`pays`) | Column-Level Security (`prenom`,`nom`) |
|---|---|---|
| `analyste_france` | `pays = 'FRA'` | masqué → `substr(prenom,1,1)\|\|'***'` + `substr(nom,1,1)` ⇒ `J*** D` |
| `superviseur_europe` | `pays IN ('FRA','DEU','ITA')` | aucun (noms en clair) |

Appliqué sur les vues `clients` **et** `virements_clients`. Aucun filtre/masque codé en dur dans les vues — tout est résolu par le moteur selon le rôle.

---

## 💬 Prompts AIDA prêts à coller

1. `Affiche-moi le top 5 des clients ayant effectué les virements transfrontaliers les plus importants des dernières 48 heures.`
2. _(idem prompt 1, après bascule de profil)_
3. `Pour ces 5 clients européens, croise leurs informations avec notre liste interne de PEP et indique s'ils ont ouvert leur compte il y a moins de 30 jours.`

**SQL de référence (ce qu'AIDA doit générer, pour contrôle) :**

```sql
-- Prompt 1 & 2 : top 5 virements transfrontaliers / 48h (RLS+CLS s'appliquent selon le rôle)
SELECT client_id, prenom, nom, pays, SUM(montant) AS montant_total
FROM data_products.datanovaparis_risque_conformite_360.virements_clients
WHERE date_heure_execution >= DATE_ADD('hour', -48, current_timestamp)
GROUP BY client_id, prenom, nom, pays
ORDER BY montant_total DESC
LIMIT 5;

-- Prompt 3 : croisement PEP + compte ouvert < 30 jours
SELECT c.client_id, c.prenom, c.nom, c.pays, c.date_ouverture_compte,
       p.fonction_politique, p.niveau_risque
FROM data_products.datanovaparis_risque_conformite_360.clients c
JOIN data_products.datanovaparis_risque_conformite_360.liste_pep p
  ON UPPER(c.prenom || ' ' || c.nom) = UPPER(p.nom_pep)
WHERE DATE_DIFF('day', c.date_ouverture_compte, current_date) < 30;
```

> Les données sont ancrées au **2026-06-09** : les fenêtres « 48 h » et « < 30 jours » renvoient des résultats si la démo est jouée ce jour-là (sinon, remplacer `current_timestamp`/`current_date` par `TIMESTAMP '2026-06-09 00:00:00'` / `DATE '2026-06-09'`).

---

## ✅ Checklist pré-démo

- [ ] Data Product **PUBLISHED** (`data_products.datanovaparis_risque_conformite_360`)
- [ ] Données présentes : `SELECT count(*) FROM …virements_clients;` → 4000
- [ ] Profils AIDA **Analyste_France** / **Superviseur_Europe** connectés sous les rôles `analyste_france` / `superviseur_europe`
- [ ] Test rapide RLS/CLS : poser le Prompt 1 sous chaque profil → FRA+masqué vs Europe+clair
- [ ] Vérifier le bouton « afficher le SQL » dans AIDA
- [ ] (Si démo hors du 9 juin) figer les dates dans les requêtes de secours

## 🧯 Plan B (si AIDA / cluster indisponible)
Jouer les requêtes SQL de référence ci-dessus directement dans l'éditeur, en assumant chaque rôle (`SET ROLE analyste_france` / `superviseur_europe`) pour démontrer le même effet RLS/CLS.
