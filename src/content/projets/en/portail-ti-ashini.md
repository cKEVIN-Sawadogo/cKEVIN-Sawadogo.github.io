---
lang: en
cle: portail-ti-ashini
titre: Ashini Consultants IT portal
resume: "An IT asset management and help desk system I designed during my internship, tested, deployed to production for all staff and handed over to the company."
role: "Design, development, deployment and handover; code written with Claude Code under my direction"
equipe: 1
periode: "Summer 2026, updates until October 2026"
contexte: "Quality internship, Ashini Consultants (6STA101)"
technologies: [Laravel, PHP, MySQL, Nginx, Ubuntu Server, PowerShell, PHPUnit, PHPStan]
ordre: 1
vedette: true
preuves:
  - libelle: Portal demo with blurred data
    surDemande: true
  - libelle: Completion certificate from Ashini Consultants
    surDemande: true
---

## Context and problem

Ashini Consultants is an engineering consulting firm in Chicoutimi, Quebec. During my quality internship, the company needed a single tool to track its IT assets and staff support requests instead of scattered files.

The project belongs to the company: I describe what the portal does and how I built it, without code, data or details about its systems.

## My role

I designed the product and the architecture and I direct the development. The code is written with Claude Code under my direction. I do the reviews, the testing and the deployment.

In practice: gathering requirements, an improvement roadmap, delivery in batches, deployment on the company's server, user training, a user guide and a handover file.

## Decisions

1. **Sign in with the Microsoft 365 account.** No extra password to remember, and two-factor authentication is mandatory for accounts that administer the portal.
2. **Discover hardware automatically.** A PowerShell agent on workstations reports the inventory. It authenticates with a token compared in constant time so nothing leaks to an attacker.
3. **Prove that backups work.** Backups are automatic, and a test restore runs into a separate database, never the real one.
4. **No external service needed to render the interface.** UI libraries are hosted on the company's server.

## Quality

- **About thirty PHPUnit test files** running on an in-memory database, including security tests: an employee never sees another employee's request, user input cannot inject scripts, each role only reaches what it is allowed to.
- **Static analysis** with PHPStan and an audit script that checks, among other things, that every form is protected against request forgery.
- **One quality launcher**, identical on Windows and Linux, that chains audit, static analysis and tests before each delivery.

## Outcome

The portal has been in production since August 25, 2026, over HTTPS, for all staff. I trained three audiences (employees, management, IT team), wrote the user guide and a handover file written for someone who never followed the project. Improvements shipped in batches until the end of October.

## What I learned

Software is only done when someone else can run it without me: the handover matters as much as the code.
