---
lang: en
cle: portfolio-teste
titre: This portfolio, tested automatically
resume: "The site you are reading is built with Astro and checked by a pytest and Playwright suite before every release: if a test fails, nothing is deployed."
role: "Design, test strategy and review; code written with Claude Code under my direction"
equipe: 1
periode: December 2026
contexte: Personal project
technologies: [Astro, TypeScript, Python, pytest, Playwright, axe-core, Typst, GitHub Actions, Lighthouse CI]
ordre: 3
vedette: true
preuves:
  - libelle: Site source code
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io
  - libelle: The test suite
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/tree/main/tests
  - libelle: The test and deployment workflow
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/blob/main/.github/workflows/ci-deploiement.yml
---

## Context and problem

A portfolio makes claims. I wanted this one to prove them, including about itself: it should be impossible to publish a broken page, a page without its translation, a figure without evidence or confidential information.

## My role

I designed the site, its architecture and its test strategy, and I direct the development. The code is written with Claude Code under my direction. I do the reviews, the testing and the deployment.

## Decisions

1. **One source of truth for facts.** Figures, skills and experience live in one YAML file read by both the site and the résumé, so the résumé cannot contradict the site.
2. **Test the built site, not the code.** Tests visit the real generated pages in a real browser, the way a recruiter would.
3. **Keep the confidential term list out of the repository.** Writing it in a public test would reveal it; it lives in a CI secret.

## Quality

Ten families of checks run on every change: every page responds in the right language; every page has its English twin; no internal link is broken; displayed figures match the data; an unvalidated course sheet is never published; no confidential term appears in pages or PDFs; no serious accessibility violation; no overflow on phones; both résumés are generated and current; Lighthouse scores at least 0.95 everywhere.

## Outcome

A nine-page bilingual site, two generated résumés, and publishing blocked as long as a single test fails.

## What I learned

A useful test is decided before the code: every important rule of the project became a test that fails when the rule is broken.
