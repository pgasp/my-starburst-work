	# Questionnaire Sizing Starburst — France Travail

_Pascal Gasp · Starburst Data · juillet 2026_
_À compléter par Guillaume Brisard / Agathe Ravilly_

---

Bonjour Guillaume, Agathe,

Suite à notre démo d'avril, voici un questionnaire rapide (10 min) qui nous permettra de vous proposer un dimensionnement de cluster Starburst adapté à votre contexte. Vos réponses resteront confidentielles et serviront uniquement à calibrer la recommandation.

---

## 1. Utilisateurs & Charge

**1a. Combien d'utilisateurs simultanés au pic ?**
_(Ex : lundi matin 9h, en période de forte activité sur les données d'emploi)_

> Réponse :

**1b. Quel est le profil principal des utilisateurs de la plateforme data ?**
- [ ] Analystes métier / BI (tableaux de bord, rapports emploi)
- [ ] Data engineers / pipelines ETL (alimentation, transformation)
- [ ] Les deux
- [ ] Autre : _______________

---

## 2. Performance attendue

**2a. Quel est le temps de réponse acceptable pour une requête standard ?**
- [ ] Moins de 5 secondes (navigation interactive)
- [ ] 5 à 30 secondes (acceptable pour l'analyse)
- [ ] Batch / nuit (pas de contrainte temps réel)

**2b. Les mêmes tableaux de bord sont-ils consultés simultanément par plusieurs utilisateurs ?**
- [ ] Oui — rapports partagés consultés en même temps
- [ ] Non — requêtes ad-hoc individuelles
- [ ] Les deux

---

## 3. Volume de données

**3a. Taille effective des données lues par une requête type ?**
- [ ] Moins de 2 Go
- [ ] 2 à 10 Go
- [ ] Plus de 10 Go

**3b. Travaillez-vous principalement sur des données récentes ou sur l'historique complet des demandeurs / offres ?**
- [ ] Données récentes — fenêtre glissante (ex : 12 derniers mois)
- [ ] Historique complet (multi-années)
- [ ] Les deux selon la requête

**3c. Taux de croissance annuel estimé de vos données ?**

> Réponse : _______ % / an

---

## 4. Infrastructure & Sources

**4a. Déploiement cible ?**
- [ ] Cloud managé (AWS / Azure / GCP)
- [ ] On-premises (infrastructure France Travail)

**4b. Types de sources de données à fédérer via Starburst ?**
- [ ] Data lake / object storage (S3, HDFS, MinIO…)
- [ ] Bases de données relationnelles (Oracle, PostgreSQL, autres…)
- [ ] Les deux

**4c. Environnements nécessaires ?**
- [ ] Production uniquement
- [ ] Production + Recette (UAT)
- [ ] Production + Recette + Développement

---

## 5. Disponibilité & Reprise d'Activité

**5a. En cas de panne, durée d'indisponibilité acceptable ?**
- [ ] Aucune — continuité de service obligatoire (Active/Active)
- [ ] 15 à 30 minutes (Active/Passive Warm)
- [ ] Quelques heures (Active/Passive Cold)
- [ ] Pas de contrainte formelle

**5b. Obligation réglementaire de Plan de Reprise d'Activité (PRA) ?**
- [ ] Oui — obligation légale (service public / DNUM)
- [ ] Non
- [ ] À confirmer avec la DSI

---

## Informations complémentaires

**Contexte ou contraintes particulières (sécurité, air-gap, LDAP/SSO, Kerberos…) ?**

> Réponse :

---

_Retournez ce questionnaire complété à pascal.gasp@starburstdata.com — nous vous adresserons la recommandation de sizing sous 48h._
