**Attendees:**
- Pascal Gasp — Starburst, SA South EMEA
- Thierry — Starburst, AE
- Dominique Dao — BNP Paribas, Architecte / Référent Technique
- Ignacio — BNP Paribas, Technical Office (équipe Chemin)
- Cyril — (Starburst ?)

**Action Items:**
- Dominique to vérifier si un NAS/bank share est disponible pour monter un volume dans Kubernetes — répondre vendredi 2026-07-11
- Dominique to tester le throughput Express Route (Azure → on-prem) pour valider l'option 2 (Unity → Starburst → copie on-prem)
- Pascal to impliquer l'équipe APIM/Apigee pour designer le flux d'authentification (service account + mTLS) — pipeline Adobe Analytics → Starburst via APIM (BCF MarTech POC)
- Pascal to organiser un point avec Dominique + Ignacio pour cadrer les attentes du SAS connector (périmètre POC engineering)

**Meeting Summary:**
- Connexion Starburst → Unity Catalog : référencer Unity comme catalog REST/Iceberg, authentification par-dessus — lecture ET écriture désormais possibles (create table dans Unity depuis Starburst)
- Propagation d'identité (WebSSO) : court terme = service account, gestion des habilitations dans Starburst ; long terme = propagation token WebSSO quand toute la stack sera unifiée
- Architecture Azure ↔ On-Prem : 3 options discutées — option retenue à court terme = copie fichier résultat simulation via Express Route (100G dédié, non internet), 20 Go/mois, Iceberg push → on-prem
- APIM/MarTech : architecture Adobe Analytics → APIM → Starburst (JDBC/Trino) — défi double couche d'auth (APIM + Starburst) — solution = service account + mTLS, à designer avec équipe APIM
- SAS Connector POC : Starburst sur Kubernetes ne peut pas accéder à un système de fichiers VM → workaround = NAS/bank share monté comme PVC Kubernetes — Dominique vérifie d'ici vendredi

*(Pas de lien Chorus)*

---

# Point Technique BNP Paribas — Dominique Dao

Mercredi 09 juillet 2026

## 1. Connexion Starburst → Unity Catalog (Databricks)

**Question de Dominique :** faut-il déclarer un application user dans Unity ou autre chose ?

**Réponse Pascal :**
- Référencer Unity Catalog comme un catalog **REST ou Iceberg** dans Starburst
- L'authentification se pose par-dessus (OOT supporté également)
- Nouveauté : depuis peu, Starburst peut **créer des tables dans Unity** (et non plus seulement lire) → `CREATE TABLE` dans Unity depuis Starburst, visible dans Databricks

**Sur HMS vs Unity sur les mêmes données :**
- ⚠️ Utiliser HMS et Unity pour lire les mêmes tables Iceberg = **non recommandé** (2 catalogs pour la même définition)
- Approche correcte : traiter Unity comme un metastore/database distinct — Starburst calcule sur les fichiers référencés par Unity

**Performance :**
- Pas de pushdown vers Databricks — Starburst récupère et calcule localement
- Databricks reste plus performant sur son format natif Delta ; Starburst plus mature sur Iceberg

---

## 2. Propagation d'identité (WebSSO / Wavacaso)

**Besoin Dominique :** propager le token utilisateur de Starburst vers Databricks (identité unifiée).

**Contrainte Pascal :** la propagation d'identité requiert **le même mécanisme d'authentification sur toute la stack**. Si les systèmes utilisent des IdP différents, le token expirera.

**Stratégie en 2 temps :**
- **Court terme** : service account, propagation du service account, gestion des habilitations (droits lecture/écriture) dans Starburst
- **Long terme** : quand toute la stack sera sur WebSSO → propagation du token possible — "ça sera magique"

---

## 3. Architecture Azure ↔ On-Prem — 3 options

**Contexte :** BNP veut utiliser Starburst pour rapatrier les résultats de simulation depuis Azure (ADLS Gen2) vers on-prem (IBM). Volume : ~20 Go/mois (format plat Iceberg). Express Route dédiée à 100G (non internet).

| # | Option | Statut |
|---|---|---|
| 1 | Deux Starburst (Azure + on-prem) + Stargate | ❌ Trop complexe — écarté |
| 2 | Starburst on-prem → Unity Catalog via Express Route → copie Azure → on-prem | ✅ Option court terme retenue |
| 3 | Lambda/process pousse le fichier Iceberg on-prem → Starburst découvre | ✅ Plus simple — pas d'ouverture réseau supplémentaire |

**Conclusion :** tester d'abord le throughput Express Route (option 2) avant de choisir entre 2 et 3. Le Stargate (option 1) reste une piste long terme intéressante mais prématurée.

**Vision long terme Dominique :** quand Power BI sera ouvert, les utilisateurs pourront requêter les données Azure directement via Unity sans les rapatrier — Starburst on-prem accessible depuis Power BI via endpoint.

---

## 4. MarTech / APIM — Adobe Analytics → Starburst (BCF POC)

**Architecture cible :**
```
Adobe Analytics (Azure) → APIM/Apigee → Starburst (JDBC/Trino driver)
```

**Défi :** double couche d'authentification — APIM auth + Starburst auth.

**Solution discutée :**
- Service account créé dans Starburst (authentification par certificat)
- APIM prend en charge l'authentification côté client et forward le service account vers Starburst via **mTLS** (mutual TLS)
- Starburst reconnaît le service account → utilisateur authentifié

**Next step :** inviter l'équipe APIM/Apigee pour designer le flux précisément — Pascal à organiser avec BCF.

---

## 5. SAS Connector POC

**Demande PM Starburst :** BNP peut-il faire un POC du SAS connector en lisant des fichiers depuis S3 (système de fichiers) ?

**Blocage Dominique :** Starburst tourne sur Kubernetes, les fichiers SAS sont sur un système de fichiers VM → connexion directe impossible.

**Workaround identifié :**
- Utiliser un **NAS/bank share** monté comme volume dans Kubernetes (PVC)
- Dominique vérifie la disponibilité d'ici **vendredi 2026-07-11**

**Contexte engineering :** l'équipe engineering veut valider les fonctionnalités du connector sur de vrais fichiers BNP (large format) avant de valider la connexion S3 — POC uniquement, pas production.
