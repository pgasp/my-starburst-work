# Draft — Réponse à David Pedoussaut (Migration SAS)

**De :** Pascal Gasp  
**À :** david.pedoussaut@bnpparibas.com  
**CC :** radu.cernaianu@bnpparibas.com, thierry.salmonlegagneur@starburstdata.com  
**Sujet :** Re: [BNP Prométhée] Connexion Starburst Power BI RS  
**Date brouillon :** 2026-05-13

---

Bonjour David,

Toutes mes excuses pour ce délai — tes questions méritaient mieux. Voici mes réponses.

**1. Exécution de programmes SAS natifs par Starburst**

Pour être précis : Starburst ne ré-exécute pas le code SAS. Ce que le connecteur permet, c'est de lire les fichiers de données SAS (format .sas7bdat) stockés sur NAS, DW ou stockage objet S3-compatible, directement via SQL — sans serveur SAS.

Le décommissionnement SAS se joue donc sur deux axes distincts :
- **Données** : les assets .sas7bdat restent accessibles et interrogeables via Starburst, sans migration physique.
- **Traitements** : les programmes SAS (DATA steps, PROCs) doivent être réécrits en SQL ou Python — c'est le travail de migration applicative, séparé de la couche données.

**2. Limitations identifiées à date**

- Accès en lecture seule — pas d'écriture dans des fichiers .sas7bdat
- Les fonctions SAS spécifiques (macros, PROCs statistiques, DATA step conditionnel complexe) n'ont pas d'équivalent direct SQL et doivent être portées manuellement
- Le catalogue SAS (bibliothèques, metadata) n'est pas importé automatiquement — il faut le reprendre dans les data products Starburst

**3. Futurs modèles et outillage**

Oui, les nouveaux développements devront s'appuyer sur un autre outillage. Starburst est un moteur de requête SQL fédéré — pas un environnement de développement analytique. Pour la modélisation et le ML, l'intégration naturelle se fait avec Dataiku, des notebooks Python/Spark, ou directement via SQL sur Starburst pour les cas purement analytiques.

**4. Maturité du connecteur SAS**

Le connecteur est en production chez des clients Starburst. Il a été initialement développé par une société externe et Starburst est en cours de finalisation de son acquisition — il sera ensuite intégré directement dans notre offre.

Je te mettrai en relation avec la personne qui l'a mis en place lors de notre Club Utilisateur du 9 juin — retour d'expérience concret garanti.

---

Je te propose que nous organisions un workshop sur site avec tes équipes la deuxième semaine de juin pour approfondir ces sujets sur vos cas d'usage concrets — donne-nous tes disponibilités.

Cordialement,  
Pascal Gasp
