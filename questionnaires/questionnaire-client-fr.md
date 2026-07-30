# Questionnaire Sizing Starburst

_À compléter par le client avant le sizing — 10 minutes_

---

## 1. Utilisateurs & Charge

**1a. Combien d'utilisateurs simultanés au pic ?**
_(Ex : lundi matin 9h, fin de mois, début de trimestre)_

> Réponse :

**1b. Quel est le profil principal des utilisateurs ?**
- [ ] Analystes métier / BI (tableaux de bord, rapports)
- [ ] Data engineers / pipelines ETL
- [ ] Les deux
- [ ] Autre : _______________

---

## 2. Performance attendue

**2a. Quel est le temps de réponse acceptable pour une requête standard ?**
- [ ] Moins de 5 secondes (interactif)
- [ ] 5 à 30 secondes (acceptable)
- [ ] Batch / nuit (pas de contrainte)

**2b. Les mêmes tableaux de bord sont-ils consultés par plusieurs utilisateurs en même temps ?**
- [ ] Oui (profil BI homogène)
- [ ] Non (requêtes ad-hoc variées)
- [ ] Les deux

---

## 3. Volume de données

**3a. Quelle est la taille effective des données lues par une requête type ?**
- [ ] Moins de 2 Go
- [ ] 2 à 10 Go
- [ ] Plus de 10 Go

**3b. Travaillez-vous principalement sur des données récentes (fenêtre glissante) ou sur l'historique complet ?**
- [ ] Données récentes (ex : 3 derniers mois)
- [ ] Historique complet
- [ ] Les deux selon la requête

**3c. Quel est le taux de croissance annuel estimé de vos données ?**

> Réponse : _______ % / an

---

## 4. Infrastructure & Sources

**4a. Déploiement cible ?**
- [ ] Cloud (Galaxy — AWS / Azure / GCP)
- [ ] On-premises (K8s / VM)

**4b. Types de sources de données à connecter ?**
- [ ] Data lake / object storage (S3, ADLS, GCS, HDFS…)
- [ ] Bases de données relationnelles (Oracle, PostgreSQL, SQL Server…)
- [ ] Les deux

**4c. Environnements nécessaires ?**
- [ ] Production uniquement
- [ ] Production + Recette (UAT)
- [ ] Production + Recette + Développement

---

## 5. Disponibilité & Reprise

**5a. En cas de panne, combien de temps d'indisponibilité est acceptable ?**
- [ ] Aucun — continuité de service obligatoire (Active/Active)
- [ ] 15 à 30 minutes (Active/Passive Warm)
- [ ] Quelques heures (Active/Passive Cold)
- [ ] Pas de contrainte formelle

**5b. Existe-t-il une obligation réglementaire de Plan de Reprise d'Activité (PRA) ?**
- [ ] Oui — obligation légale ou contractuelle
- [ ] Non
- [ ] À confirmer

---

## Informations complémentaires

**Contexte ou contraintes particulières à signaler :**

> Réponse :
