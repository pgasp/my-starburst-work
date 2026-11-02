**Date :** 12 octobre 2026, 15h00–15h30 (Teams)
**Objet :** préparation de la session « BNPP CIB - Starburst Data Products » du ven. 16/10 (11h30–12h30)

**Attendees :**
- Pascal Gasp — Starburst, SA
- Thierry Salmon-Legagneur — Starburst, AE
- Joao Manuel Alves — BNP Paribas CIB, Directeur d'Agence (champion)

**Action Items :**
- [ ] **Pascal** — Préparer la démo end-to-end sur un cas bancaire (fraude corporate / AML), sources multiples (S3/Iceberg + PostgreSQL), virtualisation + vues matérialisées → Data Product
- [ ] **Pascal** — Ajouter une slide « natif vs intégré » sur les 7 étapes (domaine → datasets → ownership → sémantique → contrat/lineage → consommation)
- [ ] **Pascal** — Ajouter une slide sur les deux patterns d'intégration au catalogue d'entreprise (MCP vers le catalogue / agent client qui fédère catalogue + Starburst MCP)
- [ ] **Pascal / Thierry** — Ajouter une slide sur le cas BNPP ITSM (agent maison + Starburst MCP), proposée par Thierry — citation nommée validée par Pascal le 13/10
- [ ] **Pascal** — Présenter en anglais ; Thierry ne prend pas la parole

**Meeting Summary :**
- **Origine** : après la présentation du 07/07 (CDO + Chef Enterprise Architecture), l'Architecture CIB (Ludovic Maurillon) délègue à **Wassila Rabiha** et **Marie Orhategaray** — plus techniques, membres du comité de validation IT, connaissent Starburst. Marie était auparavant chez BNPP Securities Services ; à l'architecture CIB depuis 2 ans.
- **Enjeu** : démontrer que Starburst peut être **la plateforme stratégique de CIB** pour construire des Data Products et les exposer aux agents IA. L'ESG/Impact reste un use case actif et une porte d'entrée, mais n'est plus le sujet.
- **Contexte Architecture CIB** : travaille sur le data mesh comme concept et sur sa mise en œuvre de bout en bout ; évalue ce que chaque éditeur apporte à chaque étape. CIB est peu mature sur le sujet.
- **Position de Joao** : champion, inchangé — c'est au-dessus de lui que la position avait changé. Sait que Starburst est utilisé avec succès ailleurs dans le groupe.
- **Démo attendue** :
  - Cas bancaire plutôt qu'ESG (fraude, AML, données financières)
  - Sources multiples (S3, PostgreSQL ; Kafka cité puis jugé non indispensable), virtualisation + vues matérialisées → Data Product
  - Cartographie, maintenance, ownership du DP (comme pendant le POC, mais avec les nouveautés)
  - Gouvernance externe (Collibra…) : **une explication conceptuelle suffit**, idéalement avec un exemple chez un client
- **Natif vs intégré — le bon message (validé par Joao)** :
  - Bottom-up, Starburst le fait nativement ; top-down (catalogue, contrats), le client complète en interne ou avec un autre éditeur. Ce n'est « pas un killer ».
  - Ce qui compte : comment Starburst **facilite** cette intégration — exposer les métadonnées des DP, respecter un contrat qui vit ailleurs.
  - Distinction à faire apparaître : **catalogue de Data Products** (Starburst) ≠ **catalogue de données d'entreprise** (un niveau d'abstraction au-dessus).
- **Position Pascal sur le data contract** : le contrat doit être porté par le catalogue de données, pas par le Data Product. Joao valide, à condition de montrer comment Starburst le facilite.
- **Deux patterns d'intégration catalogue** présentés : (1) la couche Starburst va chercher dans le catalogue via MCP ; (2) comme l'équipe ITSM de BNPP, l'agent du client agrège catalogue + Starburst MCP. Joao : Wassila et Marie comprendront les deux.
- **Context Studio** évoqué comme vision (agrégation catalogue + Confluence vers le DP) — rester concret sur l'existant.
- **Vision à l'échelle** présentée (slide « Data Products At Scale ») : DP par domaine/équipe → DP qualifiés poussés dans une marketplace d'entreprise ; un contrat = une politique propagée partout ; une seule technologie de consommation ; référence à une autre grande banque, non nommée. Joao : « exactement le bon ton ».
- **Format** : brève intro suffit (pas de deep dive moteur) ; 1 h ; en anglais.
- **Cloud** : Joao ne sait pas s'il y a une initiative cloud provider côté CIB → à mentionner sans insister.
- **Jeu de démo identifié** : Data Product fraude corporate CIB déjà préparé en juillet (questions type sur flux hors horaires, délais de règlement, concentration).

**Liens :**
- Mail de demande (Joao, 08/10) : « Follow up presentation on Starburst »
- Deck du 07/07 : https://docs.google.com/presentation/d/1ffMHxHj-HYJsaWYgm-s23jNdM1vxg_ufCEBSiQQJagQ
- Data Product de démo : `dataproduct/BNPP/CIB/bnpp-cib-fraude-corporate-dp.yaml`
- Note précédente : [[2026-07-06 - BNPP CIB Starburst Presentation]]

*(Source : transcript fourni par Pascal le 13/10/2026 — reconnaissance vocale partiellement dégradée ; noms restitués d'après les notes précédentes)*
