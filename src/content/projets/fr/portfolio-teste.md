---
lang: fr
cle: portfolio-teste
titre: Ce portfolio, testé automatiquement
resume: "Le site que vous lisez se vérifie lui-même : avant chaque publication, une suite de tests le parcourt comme le ferait un recruteur, et si un seul test échoue, rien n'est mis en ligne."
role: "Conception, stratégie de test et revue ; code écrit avec Claude Code sous ma direction"
equipe: 1
periode: Décembre 2026
contexte: Projet personnel
technologies: [Astro, TypeScript, Python, pytest, Playwright, axe-core, Typst, GitHub Actions, Lighthouse CI]
ordre: 3
vedette: true
vignette:
  src: /images/vignettes/portfolio-teste.webp
  alt: "Page d'accueil de ce portfolio : bandeau de présentation et chiffres clés avec leurs preuves"
preuves:
  - libelle: Code source du site
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io
  - libelle: La suite de tests
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/tree/main/tests
  - libelle: Le flux de tests et de déploiement
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/blob/main/.github/workflows/ci-deploiement.yml
---

## L’histoire

Un portfolio affirme beaucoup de choses. Je voulais que celui-ci les prouve, y compris sur lui-même. Mon objectif : qu'il soit impossible de publier une page cassée, une page sans sa traduction, un chiffre sans preuve ou une information confidentielle.

C'est aussi ma façon de montrer comment je travaille. L'automatisation des tests est un domaine qui me passionne, et ce site en est la démonstration la plus directe.

## Mon rôle

J'ai conçu le site, son architecture et sa stratégie de test, et je pilote le développement. Le code est écrit avec Claude Code sous ma direction. Je fais les revues, les tests et le déploiement.

## Les choix qui ont compté

1. **Une seule source pour les faits.** Les chiffres, les compétences et les expériences vivent dans un seul fichier de données, que lisent à la fois le site et le CV. Le CV ne peut donc jamais contredire le site.
2. **Tester le site tel qu'on le voit.** Les tests ne lisent pas le code : ils ouvrent les vraies pages dans un vrai navigateur, comme le ferait un recruteur.
3. **Garder les termes confidentiels hors du dépôt.** Les écrire dans un test public suffirait à les révéler. La liste vit dans un secret de l'intégration continue, et le test refuse de passer si elle est vide.

## Vérifier que ça marche

Une douzaine de familles de vérifications tournent à chaque modification :

- chaque page répond, porte la bonne langue et a sa jumelle en anglais ;
- aucun lien interne n'est cassé, et le courriel de contact est le même partout ;
- les chiffres affichés sont exactement ceux des données, et chacun a sa preuve ;
- une fiche de cours non validée n'est jamais publiée ;
- aucun terme confidentiel n'apparaît, ni dans les pages ni dans les PDF ;
- aucune violation grave d'accessibilité, et aucun débordement sur téléphone, même avec une police large ;
- le système de design est respecté : couleurs et tailles passent par des variables, le focus clavier reste visible, aucune carte n'est orpheline ;
- les deux CV sont générés et à jour ;
- Lighthouse donne au moins 95 sur 100 en performance, accessibilité, bonnes pratiques et référencement.

## Le résultat

Un site bilingue, deux CV générés à partir des mêmes données, et une publication bloquée tant qu'un seul test échoue. Le jour de la mise en ligne, ces tests ont bloqué trois fois la publication, chaque fois pour une vraie raison : une erreur de configuration, une erreur de type et un titre qui débordait sur téléphone. Tout a été corrigé avant que le site ne change.

## Ce que j’en retiens

Un test utile se décide avant le code. Chaque règle importante de ce projet est devenue un test qui échoue dès qu'on l'enfreint, et c'est ce qui me permet de modifier le site sans crainte.
