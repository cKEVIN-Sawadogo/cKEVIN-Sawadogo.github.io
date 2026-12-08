---
lang: en
cle: convivio
titre: Convivio, event management platform
resume: "My personal project, in production: a platform that follows an event from the first invitation to the scan at the door, with RSVPs, seating plans, a gift pool and a photo gallery."
role: "Product, architecture and direction; code written with Claude Code under my direction"
equipe: 1
periode: "2026"
contexte: Personal project
technologies: [Flask, SQLAlchemy, React, PostgreSQL, Redis, Docker, Caddy, Stripe]
ordre: 4
vedette: true
vignette:
  src: /images/vignettes/convivio.webp
  alt: "Convivio home page: its headline over a background of lanterns"
preuves:
  - libelle: Convivio in production
    url: https://conviviotech.com
  - libelle: Source code
    url: https://github.com/cKEVIN-Sawadogo/convivio
  - libelle: Architecture decision records (French)
    url: https://github.com/cKEVIN-Sawadogo/convivio/tree/main/docs
  - libelle: Server tests
    url: https://github.com/cKEVIN-Sawadogo/convivio/tree/main/backend/tests
  - libelle: Continuous integration
    url: https://github.com/cKEVIN-Sawadogo/convivio/blob/main/.github/workflows/ci.yml
---

## The story

Planning a wedding or a gala often means juggling a guest list in a spreadsheet, sending invitations one by one, never really knowing who will come and improvising at the door. I wanted to replace that patchwork with one simple flow: the invitation goes out with a signed QR code, the guest confirms in seconds, the organizer watches the seating plan fill up, and on the night, guests are scanned at the entrance.

That is how Convivio started. It is a personal project I keep growing outside my classes, and a multi-tenant SaaS platform: many organizers use it at the same time, each in their own space.

## My role

I designed the product and the architecture and I direct the development. The code is written with Claude Code under my direction. I do the reviews, the testing and the deployment. I also designed the interface of every page.

## The choices that mattered

I write every important decision in a log, together with what triggered it. There are twelve so far; three examples:

1. **A job queue for generating invitations** (ADR-001). During bulk sends, image generation blocked the server. I chose an RQ queue on the Redis instance already in place, simpler than Celery, and decided to implement it only at the first send of more than 200 invitations.
2. **A gift pool through Stripe Connect** (ADR-002). Routing guests' money through the platform's account carried regulatory and tax risks. Each organizer therefore has their own account, and the platform only takes its fee.
3. **Nothing new without a need** (ADR-003). For the upcoming memories gallery, no additional technology: every need is covered by a building block already in service.

## Making sure it works

- Nearly 700 automated server-side tests (pytest): payments, tenant isolation, QR signing, migrations replayed on simulated production data.
- About thirty test files for the interface: translation parity, creation flow, scanner, accessibility.
- Continuous integration runs both suites on every change, plus a weekly dependency audit, even when nobody touches the code.
- Deployment with Docker Compose behind Caddy, with automatic TLS certificates, error tracking and self-hosted analytics.

## The outcome

Convivio is live at conviviotech.com. Its code is public, with its full history since May 2026; only the business, operations and security documents stay private.

## What I learned

Writing a decision down with its trigger lets you postpone it without forgetting it: you know exactly when to come back to it.
