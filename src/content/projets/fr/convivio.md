---
lang: fr
cle: convivio
titre: Convivio, plateforme de gestion d'événements
resume: "Une plateforme SaaS multi-locataire en production : invitations à code QR signé, confirmations de présence, plan de table, cagnotte, galerie photo et pointage à l'entrée."
role: "Produit, architecture et pilotage ; code écrit avec Claude Code sous ma direction"
equipe: 1
periode: "2026"
contexte: Projet personnel
technologies: [Flask, SQLAlchemy, React, PostgreSQL, Redis, Docker, Caddy, Stripe]
ordre: 4
vedette: true
preuves:
  - libelle: Convivio en production
    url: https://conviviotech.com
  - libelle: Code source
    url: https://github.com/cKEVIN-Sawadogo/convivio
  - libelle: Registres de décisions d'architecture
    url: https://github.com/cKEVIN-Sawadogo/convivio/tree/main/docs
  - libelle: Tests du serveur
    url: https://github.com/cKEVIN-Sawadogo/convivio/tree/main/backend/tests
---

## Le contexte et le problème

Organiser un mariage ou un gala, c'est souvent tenir une liste d'invités dans un tableur, envoyer les invitations une par une, ne pas savoir qui vient vraiment et improviser le contrôle à la porte. Convivio remplace ce bricolage par un seul cycle : l'invitation part avec un code QR signé, l'invité confirme, l'organisateur voit son plan de table se remplir, et le soir venu on scanne à l'entrée.

## Mon rôle

J'ai conçu le produit et l'architecture et je pilote le développement. Le code est écrit avec Claude Code sous ma direction. Je fais les revues, les tests et le déploiement. J'ai aussi conçu les interfaces de toutes les pages.

## Les décisions

Chaque décision importante est écrite dans un registre, avec son déclencheur.

1. **File de tâches pour la génération des invitations** (ADR-001) : la génération d'images bloquait le serveur lors d'un envoi groupé. Décision : une file RQ sur le Redis déjà en place, plus simple que Celery. Mise en œuvre différée jusqu'au premier envoi de plus de 200 invitations.
2. **Cagnotte par Stripe Connect** (ADR-002) : encaisser l'argent des invités sur le compte de la plateforme exposait à des risques réglementaires et fiscaux. Décision : chaque organisateur a son propre compte, la plateforme ne prélève que sa commission.
3. **Réutiliser la pile existante** (ADR-003) : pour la future galerie de souvenirs, aucune nouvelle technologie importée ; chaque besoin est couvert par une brique déjà en service.

## La qualité

- Environ 150 tests automatisés côté serveur (pytest).
- Documents d'exploitation : procédure d'exploitation, note de sécurité, conformité à la protection des données.
- Déploiement par Docker Compose derrière Caddy, avec certificats TLS automatiques, suivi des erreurs et mesure d'audience auto-hébergée.

## Le résultat

Convivio est en exploitation sur conviviotech.com. Prochaine étape : une intégration continue qui lance les tests à chaque modification.

## Ce que j'en retiens

Écrire une décision avec son déclencheur permet de la différer sans l'oublier.
