---
lang: fr
cle: portail-ti-ashini
titre: Portail TI d'Ashini Consultants
resume: "Pendant mon stage, j'ai mené de bout en bout un portail de gestion du parc informatique et de soutien technique : conçu, testé, mis en production pour tout le personnel, puis transmis à l'entreprise."
role: "Conception, développement, déploiement et passation ; code écrit avec Claude Code sous ma direction"
equipe: 1
periode: "Été 2026, mises à jour jusqu'en octobre 2026"
contexte: "Stage en qualité, Ashini Consultants (6STA101)"
technologies: [Laravel, PHP, MySQL, Nginx, Ubuntu Server, PowerShell, PHPUnit, PHPStan]
ordre: 1
vedette: true
vignette:
  src: /images/vignettes/portail-ti-ashini.webp
  alt: "Schéma de principe du Portail TI : les employés se connectent avec Microsoft 365, un agent PowerShell remonte l'inventaire des postes, avec tests et sauvegardes"
preuves:
  - libelle: Démonstration du portail, avec des données floutées
    surDemande: true
  - libelle: Attestation de réalisation d'Ashini Consultants
    surDemande: true
---

## L’histoire

Ashini Consultants est une firme de génie-conseil de Chicoutimi. Quand j'y suis arrivé comme stagiaire en qualité, l'entreprise suivait son parc informatique et les demandes de soutien de son personnel dans des fichiers dispersés. Il lui fallait un seul outil, simple, fiable et sûr. C'est devenu mon projet de l'été, et celui dont je suis le plus fier : pour la première fois, un logiciel que j'avais conçu servait chaque jour à toute une équipe.

Ce projet appartient à l'entreprise. Je raconte ici ce que fait le portail et comment je l'ai construit, sans code, sans données et sans détail sur ses systèmes.

## Mon rôle

J'ai conçu le produit et l'architecture et je pilote le développement. Le code est écrit avec Claude Code sous ma direction. Je fais les revues, les tests et le déploiement.

Concrètement, j'ai tout porté, de la première conversation à la passation : recueillir les besoins, tracer une feuille de route, livrer les évolutions par lots, déployer sur le serveur de l'entreprise, former les utilisateurs et écrire le guide et le dossier de reprise.

## Les choix qui ont compté

1. **Se connecter avec son compte Microsoft 365.** Personne n'a un mot de passe de plus à retenir, et la double authentification est obligatoire pour les comptes qui administrent le portail.
2. **Découvrir le matériel automatiquement.** Un petit agent PowerShell installé sur les postes remonte l'inventaire tout seul. Il s'identifie par un jeton, vérifié d'une façon qui ne laisse rien deviner à un attaquant.
3. **Prouver que les sauvegardes fonctionnent.** Une sauvegarde qu'on n'a jamais restaurée ne prouve rien. Les sauvegardes sont automatiques, et je fais des restaurations d'essai dans une base séparée, jamais dans la vraie.
4. **Ne dépendre d'aucun service extérieur pour l'affichage.** Toutes les bibliothèques d'interface sont hébergées sur le serveur de l'entreprise.

## Vérifier que ça marche

- **Une trentaine de fichiers de tests automatisés** (PHPUnit), dont des tests de sécurité : un employé ne voit jamais la demande d'un collègue, un texte saisi ne peut pas injecter de script, et chaque rôle n'accède qu'à ce qui lui revient.
- **Une analyse statique du code** (PHPStan) et un script d'audit qui vérifie, entre autres, que chaque formulaire est protégé contre la falsification de requêtes.
- **Un seul lanceur de qualité**, identique sous Windows et sous Linux, qui enchaîne l'audit, l'analyse et les tests avant chaque livraison.

## Le résultat

Le portail est en production depuis le 25 août 2026, en HTTPS, pour tout le personnel. J'ai formé trois publics (les employés, la direction et l'équipe TI), rédigé le guide d'utilisation et un dossier de reprise pensé pour quelqu'un qui n'a jamais vu le projet. Les évolutions ont continué d'arriver par lots jusqu'à la fin d'octobre.

## Ce que j’en retiens

Un logiciel n'est vraiment terminé que lorsque quelqu'un d'autre peut le faire vivre sans moi. La passation compte autant que le code.
