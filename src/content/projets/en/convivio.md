---
lang: en
cle: convivio
titre: Convivio, event management platform
resume: "A multi-tenant SaaS platform in production: invitations with signed QR codes, RSVPs, seating plans, group gifts, photo gallery and check-in at the door."
role: "Product, architecture and direction; code written with Claude Code under my direction"
equipe: 1
periode: "2026"
contexte: Personal project
technologies: [Flask, SQLAlchemy, React, PostgreSQL, Redis, Docker, Caddy, Stripe]
ordre: 4
vedette: true
preuves:
  - libelle: Convivio in production
    url: https://conviviotech.com
  - libelle: Source code
    url: https://github.com/cKEVIN-Sawadogo/convivio
  - libelle: Architecture decision records (French)
    url: https://github.com/cKEVIN-Sawadogo/convivio/tree/main/docs
  - libelle: Server tests
    url: https://github.com/cKEVIN-Sawadogo/convivio/tree/main/backend/tests
---

## Context and problem

Organizing a wedding or a gala often means keeping the guest list in a spreadsheet, sending invitations one by one, not knowing who will really come and improvising check-in at the door. Convivio replaces that with a single cycle: the invitation goes out with a signed QR code, the guest confirms, the organizer watches the seating plan fill up, and on the night guests are scanned at the door.

## My role

I designed the product and the architecture and I direct the development. The code is written with Claude Code under my direction. I do the reviews, the testing and the deployment. I also designed the interface of every page.

## Decisions

Every important decision is recorded with its trigger.

1. **A task queue for invitation generation** (ADR-001): image generation blocked the server during bulk sends. Decision: an RQ queue on the Redis already in production, simpler than Celery. Implementation deferred until the first send above 200 invitations.
2. **Group gifts through Stripe Connect** (ADR-002): collecting guests' money on the platform account carried regulatory and tax risks. Decision: each organizer has their own account and the platform only takes its fee.
3. **Reuse the existing stack** (ADR-003): the future memory wall imports no new technology; every need maps to a component already in service.

## Quality

- About 150 automated server tests (pytest).
- Operations documents: runbook, security note, data protection compliance.
- Docker Compose deployment behind Caddy with automatic TLS, error tracking and self-hosted analytics.

## Outcome

Convivio runs on conviviotech.com. Next step: continuous integration running the tests on every change.

## What I learned

Recording a decision with its trigger lets you defer it without forgetting it.
