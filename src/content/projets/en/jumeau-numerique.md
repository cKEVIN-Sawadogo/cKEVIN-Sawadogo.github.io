---
lang: en
cle: jumeau-numerique
titre: Monitoring digital twin of a thermal-hydraulic loop
resume: "I led a team of eight for a full semester to deliver a decision-support tool: it detects drifts and anomalies in a simulated cooling loop and keeps a tamper-proof record of every alert."
role: Project lead, scrum master and integrator
equipe: 8
periode: Fall 2026
contexte: "6GEN135 Engineering Methods and Practice 2 (UQAC)"
technologies: [Python 3.13, Plotly Dash, SQLite, PlantUML, GitHub Actions]
ordre: 2
vedette: true
vignette:
  src: /images/vignettes/jumeau-numerique.webp
  alt: "IMP2 project S-curve: planned value, actual cost and earned value up to milestones J0 to J5"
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

## The story

This course put us in the shoes of a real engineering firm: one mandate, from the service proposal to the final report, with a budget, CSA standards, public safety and Quebec's Engineers Act to respect. The scenario is fictional, but the stakes are real: Hydro-Québec is considering restarting the Gentilly-2 nuclear plant and asks for a prototype to monitor its thermal-hydraulic loop, the circuit that cools the reactor.

Our prototype simulates that loop, degrades the readings the way real sensors would, computes in parallel what the system should be doing, then compares the two. Every second, it returns one of four verdicts: normal, drift, anomaly or uncertain. It advises the operator; it never controls any equipment.

## My role

I was project lead, scrum master and integrator. In practice, I kept a team of eight on course for the whole semester: planning, tracking, running reviews, and writing the orchestrator, the conductor that runs the six subsystems together. The subsystems themselves were built by my teammates.

To keep eight people aligned, I combined two ways of working:

- **Short sprints** with a GitHub Projects board and a continuous improvement moment in every lab session, to move fast and adjust often.
- **Six firm milestones** for the client deliverables, from the project plan (J0) to the report and presentation (J5), inspired by PRINCE2.
- **Numbers rather than impressions**: 135 hours per member, valued at $50/h. I wrote the resource estimate, the schedule and the version control strategy, and I tracked progress with earned value, comparing the work actually done with what was planned and what it cost.

<figure><img src="https://raw.githubusercontent.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_preleminaire/Figure5-2_Courbe-en-S.png" alt="Project S-curve: planned value, actual cost and earned value from August 31 to December 21" loading="lazy"><figcaption>S-curve as of November 13: planned value, actual cost and earned value, with milestones J0 to J5.</figcaption></figure>

## The choices that mattered

The prototype is split into six subsystems that only talk through a shared data contract. The orchestrator runs them once per second. On November 19, the team made three architecture decisions; I implemented the first one in the orchestrator and the shared cache.

1. **Write first, display second.** The operator's screen only reads data already written to the log. It can never show something that leaves no trace.
2. **Protect the log.** Each entry is linked to the previous one by a SHA-256 hash, and the whole is signed (Ed25519) every 60 cycles by a separate process, the only one holding the key. Changing a line after the fact would show immediately.
3. **Make every run replayable.** Exact library versions, and a header at the start of each log: versions, Git commit, random seed and scenario fingerprint.

<figure><img src="https://raw.githubusercontent.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/figures/figure-2-1_composants.png" alt="Component diagram: six subsystems and the orchestrator" loading="lazy"><figcaption>Component diagram, written in PlantUML. The options, criteria and limits of each decision are documented in the repository: <a href="https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/Decisions-architecture.md">architecture decisions</a> (French).</figcaption></figure>

## Making sure it works

- **Nobody approves their own work.** Every deliverable has an author and an assigned reviewer, who checks it against a six-point checklist. [A review example](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/issues/88).
- **Tests on two operating systems for every change.** Each pull request runs the tests on Linux and Windows, then a full demo run of the prototype. [See the workflow](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/.github/workflows/tests.yml).
- **A feature freeze at J3.** A tagged release, 118 passing tests, frozen parameters and reference results for five scenarios. [Read the freeze note](https://github.com/cKEVIN-Sawadogo/IMP-II-Automne-2026/blob/ff5864b3967525a6530b33b2f573d31eaadced9a/Ingenierie_detaillee/Gel-J3.md) (French).

## The outcome

Milestone J3 was met on November 20. Not everything went perfectly, and we wrote it down in our reports instead of hiding it: J2 was missed, then recovered before J3; the planned Docker image was replaced by pinned versions and the log header; one false alarm in the normal scenario was kept because it stays within the acceptance criterion.

## What I learned

A delay reported early, with a dated recovery plan, costs far less than a hidden one. And one simple rule, "nobody approves their own work", did more for quality than any tool.

Team: Christian Kevin Sawadogo, Abdoul Raouf Kabre, Abdramane Drame, Aboubacar Sidiki Yansané, Djasra Wilson Thoroum, Ibrahima Diallo, Jérémie Arno Soppewe Tchawou and Rayane Arèmou Akorede.
