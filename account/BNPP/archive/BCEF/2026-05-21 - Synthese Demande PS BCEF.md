# Synthèse — Demande PS BCEF

## Contexte

BCEF (filiale retail de BNP Paribas) vient de finaliser sa migration Hadoop → COS (Datahub V2). La plateforme Starburst est déjà en place comme couche de fédération. BCEF entre dans une **phase critique de mise en production à grande échelle** : 15+ applications onboardées simultanément, avec des deadlines métier fermes sous le programme **Martec**.

**Deal PS signé :** $25,500 — Architecture Assessment & Performance Optimization
**Deal team :** Thierry Salmon-Legagneur (AE) + Pascal Gasp (SA)

---

## Besoin 1 — Architecture Assessment & Performance Optimization *(priorité max, ASAP)*

**Objectif :** Sécuriser la mise en production des use cases migrés de V1 vers V2, avant que les problèmes de performance ne deviennent critiques en production.

**Périmètre :**
- Audit des usages Starburst / Query as a Service en place chez BCEF
- Analyse du tuning applicatif et du paramétrage de l'offre QaaS
- Recommandations post-audit (configuration, bonnes pratiques, compléments éventuels)
- Suivi en proximité de la mise en œuvre des recommandations avec BCEF IT et PA3I

**Pourquoi maintenant :** plusieurs workloads lourds arrivent simultanément (self-service BI, AI/Data Science, Data Products), avec potentiellement la migration de Teradata et SAS. Il n'y a pas de marge pour découvrir des problèmes de sizing sous charge production.

---

## Besoin 2 — Data Strategy & Platform Advisory *(dans la foulée du besoin 1)*

**Objectif :** Sécuriser la stratégie Data à moyen terme autour des Data Products et du Self-Service BI/IA.

**Périmètre :**
- Conseil architecture Starburst pour les usages Self-Service BI et Data Science (Data Analysts, Data Scientists)
- Isolation des traitements entre workloads
- Intégration Starburst / Tableau
- Design et gouvernance des Data Products
- Outillage et rôle de DBA Starburst

---

## Deadlines imposées par BCEF

| Milestone | Date |
|---|---|
| Self-service BI en prod | Fév 2026 |
| AI / Data Science en prod | Mars 2026 |
| Scale-up complet BI + AI | Fin H1 2026 |

---

## Interlocuteur principal

**Pierre Bajac** — Responsable Squad Socles Data (BCEF IT – 2DAI2)
`pierre.bajac@bnpparibas.com` / 06 43 71 20 00
