---
lang: fr
cle: portfolio-teste
titre: Ce portfolio, testé automatiquement
resume: "Le site que vous lisez est construit avec Astro et vérifié par une suite de tests pytest et Playwright avant chaque publication : si un test échoue, rien n'est déployé."
role: "Conception, stratégie de test et revue ; code écrit avec Claude Code sous ma direction"
equipe: 1
periode: Décembre 2026
contexte: Projet personnel
technologies: [Astro, TypeScript, Python, pytest, Playwright, axe-core, Typst, GitHub Actions, Lighthouse CI]
ordre: 3
vedette: true
preuves:
  - libelle: Code source du site
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io
  - libelle: La suite de tests
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/tree/main/tests
  - libelle: Le flux de tests et de déploiement
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/blob/main/.github/workflows/ci-deploiement.yml
---

## Le contexte et le problème

Un portfolio affirme des choses. Je voulais que celui-ci les prouve, y compris sur lui-même : qu'il soit impossible de publier une page cassée, une page sans sa traduction, un chiffre sans preuve ou une information confidentielle.

## Mon rôle

J'ai conçu le site, son architecture et sa stratégie de test, et je pilote le développement. Le code est écrit avec Claude Code sous ma direction. Je fais les revues, les tests et le déploiement.

## Les décisions

1. **Une seule source pour les faits.** Les chiffres, les compétences et les expériences vivent dans un fichier YAML que lisent à la fois le site et le CV. Le CV ne peut donc pas contredire le site.
2. **Tester le site construit, pas le code.** Les tests visitent les vraies pages produites, comme un recruteur le ferait, dans un vrai navigateur.
3. **Garder la liste des termes confidentiels hors du dépôt.** L'écrire dans un test public suffirait à la révéler ; elle vit dans un secret de l'intégration continue.

## La qualité

Dix familles de vérifications tournent à chaque modification : chaque page répond et porte la bonne langue ; chaque page a sa jumelle anglaise ; aucun lien interne n'est cassé ; les chiffres affichés sont ceux des données ; une fiche de cours non validée n'est jamais publiée ; aucun terme confidentiel n'apparaît dans les pages ni dans les PDF ; aucune violation grave d'accessibilité ; aucun débordement sur téléphone ; les deux CV sont générés et à jour ; Lighthouse donne au moins 0,95 partout.

## Le résultat

Un site bilingue de neuf pages, deux CV générés, et une publication bloquée tant qu'un seul test échoue.

## Ce que j'en retiens

Un test utile se décide avant le code : chaque règle importante du projet est devenue un test qui échoue si on l'enfreint.
