---
lang: en
cle: portfolio-teste
titre: This portfolio, tested automatically
resume: "The site you are reading checks itself: before every release, a test suite walks through it the way a recruiter would, and if a single test fails, nothing goes live."
role: "Design, test strategy and review; code written with Claude Code under my direction"
equipe: 1
periode: December 2026
contexte: Personal project
technologies: [Astro, TypeScript, Python, pytest, Playwright, axe-core, Typst, GitHub Actions, Lighthouse CI]
ordre: 3
vedette: true
vignette:
  src: /images/vignettes/portfolio-teste.webp
  alt: "Home page of this portfolio: introduction banner and key figures with their evidence"
preuves:
  - libelle: Site source code
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io
  - libelle: The test suite
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/tree/main/tests
  - libelle: The test and deployment workflow
    url: https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/blob/main/.github/workflows/ci-deploiement.yml
---

## The story

A portfolio makes a lot of claims. I wanted this one to prove them, including about itself. My goal: make it impossible to publish a broken page, a page without its translation, a figure without evidence, or confidential information.

It is also my way of showing how I work. Test automation is a field I am passionate about, and this site is its most direct demonstration.

## My role

I designed the site, its architecture and its test strategy, and I direct the development. The code is written with Claude Code under my direction. I do the reviews, the testing and the deployment.

## The choices that mattered

1. **One source for the facts.** Figures, skills and experience live in a single data file, read by both the site and the résumé. The résumé can never contradict the site.
2. **Test the site as people see it.** The tests do not read the code: they open the real pages in a real browser, the way a recruiter would.
3. **Keep confidential terms out of the repository.** Writing them in a public test would be enough to reveal them. The list lives in a CI secret, and the test refuses to pass if it is empty.

## Making sure it works

About a dozen families of checks run on every change:

- every page responds, has the right language and has its French twin;
- no internal link is broken, and the contact email is the same everywhere;
- the figures shown match the data exactly, and each one has its evidence;
- a course entry that is not validated is never published;
- no confidential term appears, in the pages or in the PDFs;
- no serious accessibility violation, and no horizontal overflow on phones, even with a wide font;
- the design system holds: colours and sizes go through variables, keyboard focus stays visible, no card is left alone on its row;
- both résumés are generated and up to date;
- Lighthouse scores at least 95 out of 100 in performance, accessibility, best practices and SEO.

## The outcome

A bilingual site, two résumés generated from the same data, and publishing blocked as long as a single test fails. On launch day, these tests blocked publishing three times, each time for a real reason: a configuration mistake, a type error and a title that overflowed on phones. All were fixed before the live site changed.

## What I learned

A useful test is decided before the code. Every important rule of this project became a test that fails as soon as it is broken, and that is what lets me change the site without fear.
