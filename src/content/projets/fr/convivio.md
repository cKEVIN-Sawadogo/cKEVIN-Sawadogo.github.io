---
lang: fr
cle: convivio
titre: Convivio, plateforme de gestion d'événements
resume: "Mon projet personnel, en production : une plateforme qui accompagne un événement du premier carton d'invitation jusqu'au scan à l'entrée, avec confirmations de présence, plan de table, cagnotte et galerie photo."
role: "Produit, architecture et pilotage ; code écrit avec Claude Code sous ma direction"
equipe: 1
periode: "2026"
contexte: Projet personnel
technologies: [Flask, SQLAlchemy, React, PostgreSQL, Redis, Docker, Caddy, Stripe]
ordre: 4
vedette: true
vignette:
  src: /images/vignettes/convivio.webp
  alt: "Page d'accueil de Convivio : « L'hôte des grandes fêtes », sur fond de lanternes"
preuves:
  - libelle: Convivio en production
    url: https://conviviotech.com
  - libelle: Code source
    url: https://github.com/cKEVIN-Sawadogo/convivio
  - libelle: Registres de décisions d'architecture
    url: https://github.com/cKEVIN-Sawadogo/convivio/tree/main/docs
  - libelle: Tests du serveur
    url: https://github.com/cKEVIN-Sawadogo/convivio/tree/main/backend/tests
  - libelle: Intégration continue
    url: https://github.com/cKEVIN-Sawadogo/convivio/blob/main/.github/workflows/ci.yml
---

## L’histoire

Organiser un mariage ou un gala, c'est souvent jongler avec une liste d'invités dans un tableur, envoyer les invitations une à une, ne jamais savoir qui vient vraiment et improviser le contrôle à la porte. J'ai eu envie de remplacer ce bricolage par un parcours simple : l'invitation part avec un code QR signé, l'invité confirme en quelques secondes, l'organisateur voit son plan de table se remplir, et le soir venu, on scanne les invités à l'entrée.

Convivio est né de cette envie. C'est un projet personnel que je fais grandir en dehors de mes cours, et une plateforme SaaS multi-locataire : plusieurs organisateurs s'en servent en même temps, chacun dans son propre espace.

## Mon rôle

J'ai conçu le produit et l'architecture et je pilote le développement. Le code est écrit avec Claude Code sous ma direction. Je fais les revues, les tests et le déploiement. J'ai aussi conçu les interfaces de toutes les pages.

## Les choix qui ont compté

J'écris chaque décision importante dans un registre, avec ce qui l'a déclenchée. Il y en a douze aujourd'hui ; trois exemples :

1. **Une file d'attente pour générer les invitations** (ADR-001). Lors d'un envoi groupé, la création des images bloquait le serveur. J'ai choisi une file RQ sur le Redis déjà en place, plus simple que Celery, et j'ai décidé de ne la mettre en œuvre qu'au premier envoi de plus de 200 invitations.
2. **Une cagnotte par Stripe Connect** (ADR-002). Faire transiter l'argent des invités par le compte de la plateforme posait des risques réglementaires et fiscaux. Chaque organisateur a donc son propre compte, et la plateforme ne prélève que sa commission.
3. **Rien de nouveau sans nécessité** (ADR-003). Pour la future galerie de souvenirs, aucune technologie supplémentaire : chaque besoin est couvert par une brique déjà en service.

## Vérifier que ça marche

- Près de 700 tests automatisés côté serveur (pytest) : paiements, isolation entre clients, signature des QR, migrations rejouées sur des données de production simulées.
- Une trentaine de fichiers de tests pour l'interface : parité des traductions, parcours de création, scanner, accessibilité.
- Une intégration continue qui lance les deux suites à chaque modification, et un audit des dépendances chaque semaine, même quand personne ne touche au code.
- Un déploiement par Docker Compose derrière Caddy, avec certificats TLS automatiques, suivi des erreurs et mesure d'audience auto-hébergée.

## Le résultat

Convivio est en ligne sur conviviotech.com. Son code est public, avec tout son historique depuis mai 2026 ; seuls les documents d'affaires, d'exploitation et de sécurité restent privés.

## Ce que j’en retiens

Écrire une décision avec son déclencheur permet de la reporter sans l'oublier : on sait exactement quand y revenir.
