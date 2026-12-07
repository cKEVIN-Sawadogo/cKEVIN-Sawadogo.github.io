---
lang: en
cle: jumeau-numerique
titre: Monitoring digital twin of a thermal-hydraulic loop
resume: "A fully simulated decision-support tool that detects drifts and anomalies in a cooling loop and keeps a tamper-evident record. It advises the operator; it controls no equipment."
role: Project lead, scrum master and integrator
equipe: 8
periode: Fall 2026
contexte: "6GEN135 Engineering Methods and Practice 2 (UQAC)"
technologies: [Python 3.13, Plotly Dash, SQLite, PlantUML, GitHub Actions]
ordre: 2
vedette: true
preuves:
  - libelle: Full project repository
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026
  - libelle: Project plan (PDF, French)
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Plan-de-projet_IMP2.pdf
  - libelle: Prototype code and run instructions
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/tree/ff5864b3967525a6530b33b2f573d31eaadced9a/logiciel
  - libelle: 33 merged pull requests
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/pulls?q=is%3Apr+is%3Amerged
  - libelle: Milestones and sprints
    url: https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/milestones
---

## Context and problem

The course requires running a real engineering mandate, from the service offer to the final report, under budget, public health and safety, CSA standards and Quebec's Engineers Act constraints. The fictional scenario: Hydro-Québec considers restarting the Gentilly-2 power plant and wants a monitoring prototype for its thermal-hydraulic loop.

The prototype simulates the loop, degrades measurements the way real sensors would, computes the expected behaviour with a second model, then classifies the system state as normal, drift, anomaly or uncertain.

## My role

I planned and tracked the mandate, ran the team and its reviews, and wrote the orchestrator that runs the six subsystems together. The subsystems themselves were built by my teammates.

### A hybrid management framework

- **Agile with Lean practices**: sprints, a GitHub Projects board, continuous improvement (Kaizen) and Lean stand-ups in lab sessions.
- **Waterfall milestones inspired by PRINCE2** for contractual deliverables: project plan (J0), requirements (J1), preliminary design (J2), development and freeze (J3), testing and verification (J4), report and presentation (J5).
- **Measured tracking**: 135 hours per member at a team rate of $50/h. I wrote the resource estimate, the schedule and the version control strategy; progress is measured with earned value.

<figure><img src="https://raw.githubusercontent.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_preleminaire/Figure5-2_Courbe-en-S.png" alt="Project S-curve: planned value, actual cost and earned value from August 31 to December 21" loading="lazy"><figcaption>S-curve on November 13: planned value, actual cost and earned value, with milestones J0 to J5 (labels in French).</figcaption></figure>

## Decisions

The prototype is split into six subsystems that communicate only through a data contract. An orchestrator runs them at a fixed rate of once per second. Three decisions, made as a team on November 19; I implemented the first one in the orchestrator and the shared cache.

1. **Log first, display second.** The interface reads a cache filled only after the log write. The operator never sees anything that is not already recorded.
2. **The sealer in a separate process.** The log is chained with SHA-256 and sealed with an Ed25519 signature every 60 cycles. Only a separate process holds the private key.
3. **Reproducible tests.** Exact library versions and a header at the top of every log (versions, Git commit, seed, scenario fingerprint).

<figure><img src="https://raw.githubusercontent.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/figures/figure-2-1_composants.png" alt="Component diagram: six subsystems and the orchestrator" loading="lazy"><figcaption>Component diagram written in PlantUML (labels in French). Options, criteria and limits of each decision are documented: <a href="https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/Decisions-architecture.md">architecture decisions</a>.</figcaption></figure>

## Quality

- **Nobody approves their own work.** Every deliverable has an author and a designated reviewer who checks it against a six-point checklist. [Sample review](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/issues/88).
- **Continuous integration on two operating systems.** Every pull request runs the tests on Linux and Windows, then a full demo run. [See the workflow](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/.github/workflows/tests.yml).
- **Feature freeze at J3.** Tagged release, 118 passing tests, frozen parameters and reference results for five scenarios. [Read the freeze note](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/Gel-J3.md).

## Outcome

Milestone J3 was met on November 20. Deviations are declared in the reports rather than hidden: J2 missed and recovered before J3, the planned Docker image replaced by pinned versions and the log header, and one false alarm in the nominal scenario kept because it stays within the acceptance criterion.

## What I learned

A delay declared early, with a dated recovery plan, costs less than a hidden one. And one simple rule, "nobody approves their own work", did more for quality than any tool.

Team: Christian Kevin Sawadogo, Abdoul Raouf Kabre, Abdramane Drame, Aboubacar Sidiki Yansané, Djasra Wilson Thoroum, Ibrahima Diallo, Jérémie Arno Soppewe and Rayane Arèmou Akorede.
