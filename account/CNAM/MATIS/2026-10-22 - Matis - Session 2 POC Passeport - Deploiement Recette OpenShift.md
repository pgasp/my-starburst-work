**Attendees:**
- Christophe VALMIR — CNAM (prestataire externe), OpenShift
- DIEGO BARON — CNAM (Évreux), DNS / base PostgreSQL
- Pascal Gasp — Starburst, SA
- Stephane Henry — CNAM, Responsable Applications
- Thierry Salmon-Legagneur — Starburst, Account Executive (invité)

**Action Items:**
- Diego Baron à créer la base PostgreSQL de persistance (Insights / BIAC) et à transmettre les éléments de connexion à Stephane Henry et Christophe Valmir
- Admin OpenShift CNAM (Christophe Valmir / Paul) à faire transmettre les en-têtes `X-Forwarded-*` par la route / l'ingress du namespace Matis (erreur 406 non résolue en fin de séance)
- Christophe Valmir à ajouter la configuration de graceful shutdown (délai de terminaison) sur coordinator et workers pour accélérer les redéploiements
- Pascal à livrer la nouvelle version du plugin Passeport (release GitHub) et le fragment de configuration OAuth2 / OIDC
- Stephane Henry / Christophe Valmir à finaliser la configuration SSO (client et secret obtenus par auto-inscription sur le SSO web CNAM)
- Pascal à repasser le repo GitHub du plugin en privé après téléchargement par la CNAM (annoncé en séance)
- Point de suivi le lendemain (vendredi 23/10) après-midi

**Meeting Summary:**
- Recette Matis déployée sur OpenShift (namespace dédié `matis-starburst-rfonc`), images Starburst rapatriées dans le Harbor CNAM ; l'image 482 introuvable dans leur Harbor → démarrage conseillé en 479-e.4 en attendant
- Démarrage **sans persistance** (`persistence=false`) faute de base PostgreSQL : pas de BIAC tant que la base n'existe pas ; objectif immédiat = valider le SSO
- Erreurs corrigées en séance : entrée DNS mal saisie (domaine dupliqué, astérisque), secret de licence au base64 tronqué, secret de communication interne absent (mis en secret global), nom du secret TLS de l'ingress mal orthographié, discovery des workers repassée en HTTP interne (terminaison TLS sur l'ingress)
- Point non résolu en fin de séance : erreur 406 — la route OpenShift ne transmet pas les en-têtes `X-Forwarded` (aucune annotation forwarded sur la route)
- SSO : OAuth2 / OIDC sur le SSO web CNAM, client et secret générés par auto-inscription ; web UI en `oauth2`, API en `oauth2,password` ; principal via le claim `preferred_username` (faute d'orthographe repérée sur « preferred ») ; audience non nécessaire
- Istio annoncé par la sécurité CNAM (sidecar automatique) : recommandation Pascal = Istio en gateway d'entrée acceptable, en sidecar sur les pods SEP risqué pour la communication coordinator ↔ workers
- Plugin livré via GitHub : repo passé en public le temps du téléchargement, deux comptes CNAM ajoutés en collaborateurs
- Opportunité évoquée : remplacement de MEPS (extraction SAS planifiée, en PHP, bloquée par la sécurité) par Starburst / DEMEX

---------

# Session 2 POC Passeport Matis — Déploiement de la recette sur OpenShift

Jeudi 22 oct. 2026 — 2 h 57

## Déploiement et infrastructure

La session a été consacrée au premier déploiement de Starburst sur la recette Matis, sur le cluster OpenShift de la CNAM, dans un namespace dédié. Les charts Helm sont prêts et les images ont été rapatriées dans le Harbor interne. La version 482 n'étant pas visible dans leur Harbor, Pascal a proposé de démarrer en 479-e.4 et de monter de version ensuite.

La base PostgreSQL n'existe pas encore (création à la charge de Diego Baron). Pour avancer, le cluster est démarré sans persistance : il repart de zéro à chaque redémarrage et BIAC n'est pas disponible. L'objectif immédiat est de valider le SSO.

Une série d'erreurs de configuration a été corrigée en direct :
- DNS : entrée mal saisie (domaine en double, astérisque en trop dans le nom), corrigée par Diego Baron ;
- licence : secret K8s au contenu base64 tronqué ;
- communication interne : secret partagé absent après « ménage » du fichier de values — remis sous forme de secret global (à terme, secret par coordinator/worker selon les bonnes pratiques) ;
- ingress : nom du secret TLS mal orthographié dans les values ;
- discovery des workers : repassée en HTTP interne sur le port 8080, la terminaison TLS étant portée par l'ingress.

Les redéploiements sont lents faute de configuration du graceful shutdown : les anciens pods restent longtemps en terminaison.

## Point bloquant en fin de séance : en-têtes X-Forwarded

L'accès par la route renvoie une erreur 406 : le serveur refuse de traiter les en-têtes forwarded. Le diagnostic en séance montre qu'aucune annotation forwarded n'est posée sur la route OpenShift du namespace. Le correctif relève de l'administration OpenShift (Christophe Valmir / Paul). Non résolu en fin de séance.

## SSO (OAuth2 / OIDC)

Le SSO web de la CNAM fournit un client et un secret par auto-inscription. Configuration retenue : type OAuth2 / OIDC, web UI en `oauth2`, API en `oauth2,password`, nom d'utilisateur pris dans le claim `preferred_username`. L'audience n'est pas nécessaire (elle ne sert qu'à partager une authentification entre deux realms, cas Keycloak / JupyterHub évoqué précédemment avec Stéphane Monlibert).

## Sécurité réseau : Istio

L'équipe sécurité de la CNAM prévoit d'introduire Istio pour sécuriser les flux internes au cluster OpenShift, avec injection automatique de sidecar. Position de Pascal : en gateway d'entrée, pas de problème ; en sidecar sur les pods SEP, risque sur la communication coordinator ↔ workers. Calendrier non arrêté, impact global à évaluer côté CNAM.

## Livraison du plugin Passeport

Le plugin est livré via une release GitHub. Le repo, privé, a été passé en public le temps du téléchargement, avec deux comptes CNAM ajoutés en collaborateurs. Pascal a présenté l'installation : renseigner le code application, l'endpoint Passeport et le certificat (déjà présent sur leurs machines), puis vérifier par un `SELECT` de la fonction de périmètre au démarrage ; un cache est intégré. Un initContainer basé sur une image Alpine de leur Harbor est prévu pour récupérer le plugin.

## Opportunité : remplacement de MEPS

Stephane Henry évoque un sujet de remplacement de MEPS — composant d'extraction depuis des programmes SAS avec ordonnancement et habilitations, développé en PHP et bloqué par la sécurité — par Starburst / DEMEX. Population et périmètre de données proches de DEMEX. Frein signalé : forte résistance au changement des équipes métier.

## Points d'attention (analyse post-séance, à confirmer)

- *Déduction* — Le plugin est compilé pour le SPI 482 / Java 25 : il ne se chargera pas sur une 479-e.4. Vérifier la version SEP réellement déployée. → **Levé en session 3** : la recette tourne en 482.
- *Déduction* — Sans persistance, les tests BIAC T01–T03 ne sont pas jouables sur la recette avant la création de la base PostgreSQL ; seuls la résolution des groupes et T07 le sont.
- *Déduction* — Si les pods n'ont pas d'accès internet, le téléchargement du plugin depuis GitHub par l'initContainer échouera : privilégier une archive hébergée en interne ou une image dérivée (option B d'`INTEGRATION.md`).
- *À confirmer* — Le `preferred_username` transmis par le SSO doit correspondre exactement à l'UPN attendu par l'API Passeport.
- *À faire en fin de POC* — Révoquer les accès collaborateurs GitHub des comptes CNAM.

## Prochaine étape

Point de suivi le vendredi 23 octobre après-midi.
