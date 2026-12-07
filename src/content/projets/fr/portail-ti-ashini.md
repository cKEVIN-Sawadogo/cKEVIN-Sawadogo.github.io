---
lang: fr
cle: portail-ti-ashini
titre: Portail TI d'Ashini Consultants
resume: "Un système de gestion du parc informatique et de soutien technique, conçu pendant mon stage, testé, mis en production pour tout le personnel et transmis à l'entreprise."
role: "Conception, développement, déploiement et passation ; code écrit avec Claude Code sous ma direction"
equipe: 1
periode: "Été 2026, mises à jour jusqu'en octobre 2026"
contexte: "Stage en qualité, Ashini Consultants (6STA101)"
technologies: [Laravel, PHP, MySQL, Nginx, Ubuntu Server, PowerShell, PHPUnit, PHPStan]
ordre: 1
vedette: true
preuves:
  - libelle: Démonstration du portail, avec des données floutées
    surDemande: true
  - libelle: Attestation de réalisation d'Ashini Consultants
    surDemande: true
---

## Le contexte et le problème

Ashini Consultants est une firme de génie-conseil de Chicoutimi. Pendant mon stage en qualité, l'entreprise avait besoin d'un outil unique pour suivre son parc informatique et les demandes de soutien de son personnel, plutôt que des fichiers dispersés.

Ce projet appartient à l'entreprise : je décris ici ce que fait le portail et comment je l'ai construit, sans code, sans données et sans détail sur ses systèmes.

## Mon rôle

J'ai conçu le produit et l'architecture et je pilote le développement. Le code est écrit avec Claude Code sous ma direction. Je fais les revues, les tests et le déploiement.

Concrètement : recueil des besoins, feuille de route des évolutions, développement par lots, déploiement sur le serveur de l'entreprise, formation des utilisateurs, guide et dossier de reprise.

## Les décisions

1. **Se connecter avec son compte Microsoft 365.** Personne n'a de mot de passe de plus à retenir, et la double authentification est obligatoire pour les comptes qui administrent le portail.
2. **Découvrir le matériel automatiquement.** Un agent PowerShell sur les postes remonte l'inventaire. Il s'authentifie par un jeton, comparé en temps constant pour ne rien révéler à un attaquant.
3. **Prouver que les sauvegardes fonctionnent.** Les sauvegardes sont automatiques et une restauration d'essai se fait dans une base distincte, jamais dans la base réelle.
4. **Ne dépendre d'aucun service externe pour l'affichage.** Les bibliothèques d'interface sont hébergées sur le serveur de l'entreprise.

## La qualité

- **Une trentaine de fichiers de tests PHPUnit**, lancés sur une base en mémoire, dont des tests de sécurité : un employé ne voit jamais la demande d'un autre, le contenu saisi ne peut pas injecter de script, chaque rôle n'accède qu'à ce qui lui revient.
- **Analyse statique** avec PHPStan et un script d'audit qui vérifie, entre autres, que chaque formulaire est protégé contre la falsification de requêtes.
- **Un seul lanceur de qualité**, identique sous Windows et Linux, qui enchaîne audit, analyse statique et tests avant chaque livraison.

## Le résultat

Le portail est en production depuis le 25 août 2026, en HTTPS, pour tout le personnel. J'ai formé trois publics (employés, direction, équipe TI), rédigé le guide d'utilisation et un dossier de reprise écrit pour quelqu'un qui n'a pas suivi le projet. Les évolutions ont été livrées par lots jusqu'à la fin d'octobre.

## Ce que j'en retiens

Un logiciel n'est fini que lorsque quelqu'un d'autre peut l'exploiter sans moi : la passation compte autant que le code.
