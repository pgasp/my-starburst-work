---
name: account-bnpp
description: "BNP Paribas Groupe — ITG, Fresh, Cardif, PA3i, Fortis, BCEF — deal status, champions, risques, jalons"
metadata: 
  node_type: memory
  type: project
  last_updated: 2026-05-18
  originSessionId: cbcf4ea3-85d2-49a5-92ac-31b42b9c3771
  modified: 2026-08-27T08:04:32.411Z
---

## Vue groupe
ARR : $550,710 (36 mois, nov. 2024 → nov. 2027). TCV : $1,652,130. AE : Thierry Salmon-Legagneur.
Croissance historique forte : $77K (2021) → $550K (2024). Objectif ELA en cours de définition.
Opportunité SAS take-out estimée +$500K ARR (budget SAS BNPP ~€10M).
Starburst porte un coût/vCPU élevé vs Spark — stratégie de rééquilibrage pluriannuelle engagée avec Cyrille.

## ITG (groupe)
Champion : Cyrille Dupuydauby (Head Architect Groupe — orchestrateur de toutes les entités).
Contacts stratégiques : Xuan-Son NGUYEN (CTO AI & IT Innovation) + Dominique DO (Lead Data Architect).
Deadline budget : 27 mai 2026 — Cyrille doit répondre à Fresh sur capacité 2027.
Contexte : BNPP en phase de consolidation après période d'innovation libérale — gouvernance et optimisation coûts prioritaires.

## ITG FRESH
Phase : double front — Power BI RS (solution trouvée : ODBC Import + compte de service) + SAS migration 4 phases.
Contact : David Pedoussaut. Draft réponse SAS (4 questions) disponible dans le vault — email du 5 mai sans réponse.
Signal fort : fort intérêt AIDA + demande de doublement capacité 2027 (timeline potentiellement accélérée).

## PA3i (AIDA POC)
Phase : kick-off 11 mai 2026. Champions : Hamza CHTIOUI (PO) + Toan Khanh-Toan Tran (SA).
Contexte : démo AIDA du 11 mai a généré un intérêt fort — fenêtre à exploiter rapidement.

## Cardif
Phase : ODBC v3 Linux/SAS — bugs non totalement résolus (crash jointures complexes + résultats erronés).
Contact principal : Olivier Besnard (CoPil à organiser).
Risque : désynchronisation avec Laurent Poulain (Engineering) — Pascal doit faire le point avec Laurent AVANT le CoPil avec Olivier.

## MarTech / Adobe
Sponsor : Thierry Laborde (C-suite). Architecture validée : mTLS via Apigee + Private Link.
Statut : documentation mTLS envoyée le 28 avril — validation CDF (cybersec) + revue architecture ITJ en cours chez Dominique DO.

## Fortis ⚠️ Risque actif
Confirmé 11 mai 2026 : Fortis réduit son footprint Starburst au profit de Denodo (Data Marketplace).
Risque de contagion : Fortis est une entité PA3i QaaS — signal négatif possible pour autres entités.
Counter-argument : Denodo ne couvre pas les use cases AI/AIDA — différencier sur couche agentic.
Contacts à activer : Dominique DO + Xuan-Son NGUYEN. Thierry doit identifier Michael Khyber (Fortis).

## BCEF
2 SOWs PS confirmés (Pierre BAJAC) : Architecture Assessment + Data Product Advisory.
Expansion significative prévue (volumes BCEF : 8-10M clients).

## Kantox
Entité du groupe BNP Paribas. Suivi par Victor Coustenoble (Staff SA, SEMEA Team Lead) pendant les congés Pascal (10-26/08/2026) — Pascal en cc uniquement, pas de reprise de suivi assumée par défaut au retour.
Contact côté client : Nicolas Aguilar. Sujet en cours mi-août 2026 : architecture Trino sur AWS EKS, flux de group-filtering, scénario de POC (config Kubernetes + Lakekeeper côté client-side enforcement).

**Why:** Synthèse des signaux non formalisés entre sessions — complète les notes vault.
**How to apply:** Charger avant toute interaction BNPP. Le risque Fortis/Denodo est le signal le plus urgent. La désynchronisation Laurent Poulain / Olivier Besnard (Cardif) est un piège à éviter.
