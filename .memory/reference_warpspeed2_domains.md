---
name: reference-warpspeed2-domains
description: Data domains disponibles sur warpspeed2 (sbe-official-demo-warp-speed2.fieldeng.starburstdata.net) — à utiliser dans dataDomainName du YAML
metadata: 
  node_type: memory
  type: reference
  originSessionId: acc531eb-1b5a-41a1-9904-ff20fe41be27
---

Data domains disponibles sur warpspeed2 au 2026-05-19 :

- Cybersecurity
- Manufacturing & Logistics
- France Travail
- CNAM Transport Control
- Customer
- **Hôpital Universitaire** ← à utiliser pour les demos santé/PMSI (pas `Healthcare`)
- Insurance
- Banking
- Logistique et Maintenance
- Systèmes de Défense
- Risque de Crédit Bâle IV
- Assurance
- Sports
- healthcare ← existe aussi (lowercase), mais préférer `Hôpital Universitaire` pour PMSI
- Sales
- Finance
- Energy
- telco
- Risk
- Usage
- Data Enginnering
- Meta

**Why:** `Healthcare` (capital H, valeur générique du skill) n'existe pas sur ce cluster — erreur DATA_DOMAIN_NOT_FOUND au déploiement. Utiliser `Hôpital Universitaire` pour les demos santé.

**How to apply:** Avant de déployer un Data Product YAML sur warpspeed2, vérifier que `dataDomainName` est dans cette liste. Si le skill génère `Healthcare`, corriger en `Hôpital Universitaire` pour ce cluster.
