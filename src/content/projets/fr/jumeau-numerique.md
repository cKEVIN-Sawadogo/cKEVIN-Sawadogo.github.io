---
lang: fr
cle: jumeau-numerique
titre: Jumeau numérique de surveillance d'une boucle thermohydraulique
resume: "Un outil d'aide à la décision, entièrement simulé, qui détecte les dérives et les anomalies d'une boucle de refroidissement et en garde une trace inviolable. Il conseille l'opérateur ; il ne commande aucun équipement."
role: Chargé de projet, scrum master et intégrateur
equipe: 8
periode: Automne 2026
contexte: "6GEN135 Ingénierie : méthodes et pratique 2"
technologies: [Python 3.13, Plotly Dash, SQLite, PlantUML, GitHub Actions]
ordre: 2
vedette: true
preuves:
  - libelle: Dépôt complet du projet
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026
  - libelle: Plan de projet (PDF)
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Plan-de-projet_IMP2.pdf
  - libelle: Code du prototype et instructions pour le lancer
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/tree/ff5864b3967525a6530b33b2f573d31eaadced9a/logiciel
  - libelle: 33 demandes de fusion intégrées
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/pulls?q=is%3Apr+is%3Amerged
  - libelle: Jalons et sprints
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/milestones
---

## Le contexte et le problème

Le cours demande de mener un vrai mandat d'ingénierie, de l'offre de service jusqu'au rapport final, sous des contraintes de budget, de santé et sécurité du public, de normes CSA et de la Loi sur les ingénieurs. Le scénario, fictif, est le suivant : Hydro-Québec envisage la remise en service de la centrale Gentilly-2 et veut un prototype de surveillance de sa boucle thermohydraulique.

Le prototype simule la boucle, dégrade les mesures comme le feraient de vrais capteurs, calcule le comportement attendu avec un second modèle, puis décide de l'état du système parmi quatre : normal, dérive, anomalie ou incertain.

## Mon rôle

J'ai planifié et suivi le mandat, j'ai animé l'équipe et ses révisions, et j'ai écrit l'orchestrateur qui fait tourner les six sous-systèmes ensemble. Les sous-systèmes eux-mêmes ont été réalisés par mes coéquipiers.

### Un cadre de gestion hybride

- **Agile avec des pratiques Lean** : sprints, tableau GitHub Projects, amélioration continue (Kaizen) et minutes Lean en séance de laboratoire.
- **Jalons en cascade inspirés de PRINCE2** pour les livrables contractuels : plan de projet (J0), cahier des charges (J1), conception préliminaire (J2), développement et gel (J3), essais et vérification (J4), rapport et présentation (J5).
- **Un suivi chiffré** : 135 heures par membre, à un taux fixé par l'équipe à 50 $/h. J'ai rédigé l'estimation des ressources, l'échéancier et la stratégie de contrôle des versions ; l'avancement est mesuré par la valeur acquise.

<figure><img src="https://raw.githubusercontent.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_preleminaire/Figure5-2_Courbe-en-S.png" alt="Courbe en S du projet : valeur planifiée, coût réel et valeur acquise du 31 août au 21 décembre" loading="lazy"><figcaption>Courbe en S au 13 novembre : valeur planifiée, coût réel et valeur acquise, avec les jalons J0 à J5.</figcaption></figure>

## Les décisions

Le prototype est découpé en six sous-systèmes qui communiquent uniquement par un contrat de données. Un orchestrateur les fait tourner à cadence fixe, une fois par seconde. Trois décisions, prises en équipe le 19 novembre ; j'ai mis en œuvre la première dans l'orchestrateur et le cache partagé.

1. **Le journal d'abord, l'affichage ensuite.** L'interface lit un cache alimenté seulement après l'écriture au journal. L'opérateur ne voit jamais rien qui ne soit déjà tracé.
2. **Le scelleur dans un processus séparé.** Le journal est chaîné par SHA-256 et scellé par une signature Ed25519 tous les 60 cycles. Seul un processus distinct connaît la clé privée.
3. **Des essais reproductibles.** Versions exactes des bibliothèques et un en-tête au début de chaque journal (versions, commit Git, graine, empreinte du scénario).

<figure><img src="https://raw.githubusercontent.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/figures/figure-2-1_composants.png" alt="Diagramme des composants : six sous-systèmes et l'orchestrateur" loading="lazy"><figcaption>Diagramme des composants, écrit en PlantUML. Les options, critères et limites de chaque décision sont documentés dans le dépôt : <a href="https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/Decisions-architecture.md">décisions d'architecture</a>.</figcaption></figure>

## La qualité

- **Personne ne valide son propre travail.** Chaque livrable a un auteur et un réviseur désigné, qui relit avec une liste de vérification en 6 points. [Exemple de révision](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/issues/88).
- **Intégration continue sur deux systèmes.** Chaque demande de fusion lance les tests sous Linux et sous Windows, puis un essai de démonstration complet. [Voir le flux](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/.github/workflows/tests.yml).
- **Gel des fonctionnalités au J3.** Version étiquetée, 118 tests réussis, paramètres gelés et résultats de référence pour cinq scénarios. [Lire la note de gel](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/Gel-J3.md).

## Le résultat

Le jalon J3 a été tenu le 20 novembre. Les écarts sont déclarés dans les rapports plutôt que masqués : le jalon J2 manqué puis rattrapé avant le J3, l'image Docker prévue remplacée par des versions figées et l'en-tête de journal, une fausse alarme du scénario nominal conservée parce qu'elle reste dans le critère d'acceptation.

## Ce que j'en retiens

Un retard déclaré tôt, avec un plan de rattrapage daté, coûte moins cher qu'un retard caché. Et une règle simple, « personne ne valide son propre travail », a fait plus pour la qualité que n'importe quel outil.

Équipe : Christian Kevin Sawadogo, Abdoul Raouf Kabre, Abdramane Drame, Aboubacar Sidiki Yansané, Djasra Wilson Thoroum, Ibrahima Diallo, Jérémie Arno Soppewe et Rayane Arèmou Akorede.
