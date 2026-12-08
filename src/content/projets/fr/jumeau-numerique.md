---
lang: fr
cle: jumeau-numerique
titre: Jumeau numérique de surveillance d'une boucle thermohydraulique
resume: "J'ai mené une équipe de huit pendant tout un trimestre pour livrer un outil d'aide à la décision : il détecte les dérives et les anomalies d'une boucle de refroidissement simulée, et garde de chaque alerte une trace impossible à falsifier."
role: Chargé de projet, scrum master et intégrateur
equipe: 8
periode: Automne 2026
contexte: "6GEN135 Ingénierie : méthodes et pratique 2"
technologies: [Python 3.13, Plotly Dash, SQLite, PlantUML, GitHub Actions]
ordre: 2
vedette: true
vignette:
  src: /images/vignettes/jumeau-numerique.webp
  alt: "Courbe en S du projet IMP2 : valeur planifiée, coût réel et valeur acquise jusqu'aux jalons J0 à J5"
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

## L’histoire

Ce cours nous plaçait dans la peau d'une vraie firme d'ingénierie : un mandat à mener de l'offre de service jusqu'au rapport final, avec un budget, des normes CSA, la sécurité du public et la Loi sur les ingénieurs à respecter. Le scénario est fictif, mais l'enjeu est sérieux : Hydro-Québec envisage de remettre en service la centrale Gentilly-2 et demande un prototype pour surveiller sa boucle thermohydraulique, le circuit qui refroidit le réacteur.

Notre prototype simule cette boucle, abîme les mesures comme le feraient de vrais capteurs, calcule en parallèle ce que le système devrait faire, puis compare les deux. À chaque seconde, il rend un verdict parmi quatre : normal, dérive, anomalie ou incertain. Il conseille l'opérateur ; il ne commande jamais un équipement.

## Mon rôle

J'étais chargé de projet, scrum master et intégrateur. Concrètement, j'ai tenu le cap d'une équipe de huit personnes pendant tout le trimestre : planifier, suivre, animer les révisions, et écrire l'orchestrateur, le chef d'orchestre qui fait tourner ensemble les six sous-systèmes. Les sous-systèmes eux-mêmes ont été réalisés par mes coéquipiers.

Pour garder huit personnes alignées, j'ai combiné deux façons de travailler :

- **Des sprints courts** avec un tableau GitHub Projects et un moment d'amélioration continue à chaque séance de laboratoire, pour avancer vite et corriger le tir souvent.
- **Six jalons fermes** pour les livrables du client, du plan de projet (J0) jusqu'au rapport et à la présentation (J5), inspirés de la méthode PRINCE2.
- **Des chiffres plutôt que des impressions** : 135 heures par membre, valorisées à 50 $/h. J'ai rédigé l'estimation des ressources, l'échéancier et la stratégie de gestion des versions, et je mesurais l'avancement par la valeur acquise, c'est-à-dire en comparant le travail réellement accompli à ce qui était prévu et à ce qu'il a coûté.

<figure><img src="https://raw.githubusercontent.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_preleminaire/Figure5-2_Courbe-en-S.png" alt="Courbe en S du projet : valeur planifiée, coût réel et valeur acquise du 31 août au 21 décembre" loading="lazy"><figcaption>Courbe en S au 13 novembre : valeur planifiée, coût réel et valeur acquise, avec les jalons J0 à J5.</figcaption></figure>

## Les choix qui ont compté

Le prototype est découpé en six sous-systèmes qui ne se parlent qu'à travers un contrat de données commun. L'orchestrateur les fait tourner une fois par seconde. Le 19 novembre, l'équipe a pris trois décisions d'architecture ; j'ai mis en œuvre la première dans l'orchestrateur et le cache partagé.

1. **Écrire d'abord, afficher ensuite.** L'écran de l'opérateur ne lit que des données déjà inscrites au journal. Il ne peut donc jamais voir quelque chose dont il ne restera aucune trace.
2. **Protéger le journal.** Chaque entrée est liée à la précédente par une empreinte SHA-256, et le tout est signé (Ed25519) tous les 60 cycles par un processus séparé, le seul à connaître la clé. Modifier une ligne après coup se verrait immédiatement.
3. **Pouvoir rejouer chaque essai.** Versions exactes des bibliothèques, et un en-tête au début de chaque journal : versions, commit Git, graine aléatoire et empreinte du scénario.

<figure><img src="https://raw.githubusercontent.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/figures/figure-2-1_composants.png" alt="Diagramme des composants : six sous-systèmes et l'orchestrateur" loading="lazy"><figcaption>Diagramme des composants, écrit en PlantUML. Les options, critères et limites de chaque décision sont documentés dans le dépôt : <a href="https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/Decisions-architecture.md">décisions d'architecture</a>.</figcaption></figure>

## Vérifier que ça marche

- **Personne ne valide son propre travail.** Chaque livrable a un auteur et un réviseur désigné, qui le relit avec une liste de vérification en six points. [Un exemple de révision](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/issues/88).
- **Des tests sur deux systèmes à chaque modification.** Chaque demande de fusion lance les tests sous Linux et sous Windows, puis une démonstration complète du prototype. [Voir le flux](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/.github/workflows/tests.yml).
- **Un gel des fonctionnalités au J3.** Une version étiquetée, 118 tests réussis, des paramètres figés et des résultats de référence pour cinq scénarios. [Lire la note de gel](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/Gel-J3.md).

## Le résultat

Le jalon J3 a été tenu le 20 novembre. Tout n'a pas été parfait, et nous l'avons écrit dans nos rapports plutôt que de le cacher : le jalon J2 a été manqué puis rattrapé avant le J3 ; l'image Docker prévue a été remplacée par des versions figées et l'en-tête de journal ; une fausse alarme du scénario normal a été conservée parce qu'elle reste dans le critère d'acceptation.

## Ce que j’en retiens

Un retard annoncé tôt, avec un plan de rattrapage daté, coûte beaucoup moins cher qu'un retard caché. Et une règle toute simple, « personne ne valide son propre travail », a fait plus pour la qualité que n'importe quel outil.

Équipe : Christian Kevin Sawadogo, Abdoul Raouf Kabre, Abdramane Drame, Aboubacar Sidiki Yansané, Djasra Wilson Thoroum, Ibrahima Diallo, Jérémie Arno Soppewe Tchawou et Rayane Arèmou Akorede.
