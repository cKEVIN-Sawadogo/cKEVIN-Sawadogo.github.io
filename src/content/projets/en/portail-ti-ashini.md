---
lang: en
cle: portail-ti-ashini
titre: Ashini Consultants IT portal
resume: "During my internship, I carried an IT asset management and help desk portal from start to finish: designed, tested, deployed to production for all staff, then handed over to the company."
role: "Design, development, deployment and handover; code written with Claude Code under my direction"
equipe: 1
periode: "Summer 2026, updates until October 2026"
contexte: "Quality internship, Ashini Consultants (6STA101)"
technologies: [Laravel, PHP, MySQL, Nginx, Ubuntu Server, PowerShell, PHPUnit, PHPStan]
ordre: 1
vedette: true
vignette:
  src: /images/vignettes/portail-ti-ashini-en.webp
  alt: "How the IT portal works: employees sign in with Microsoft 365, a PowerShell agent reports workstation inventory, with tests and backups"
preuves:
  - libelle: Portal demo with blurred data
    surDemande: true
  - libelle: Completion certificate from Ashini Consultants
    surDemande: true
---

## The story

Ashini Consultants is an engineering consulting firm in Chicoutimi, Quebec. When I joined as a quality intern, the company tracked its IT assets and its staff's support requests in scattered files. It needed one tool, simple, reliable and secure. That became my project for the summer, and the one I am proudest of: for the first time, software I had designed was used every day by a whole team.

This project belongs to the company. I describe what the portal does and how I built it, without code, data or details about its systems.

## My role

I designed the product and the architecture and I direct the development. The code is written with Claude Code under my direction. I do the reviews, the testing and the deployment.

In practice, I carried it from the first conversation to the handover: gathering requirements, drawing a roadmap, shipping improvements in batches, deploying to the company server, training users, and writing the user guide and the takeover file.

## The choices that mattered

1. **Sign in with your Microsoft 365 account.** Nobody has one more password to remember, and two-factor authentication is mandatory for the accounts that administer the portal.
2. **Discover hardware automatically.** A small PowerShell agent on each computer reports the inventory on its own. It identifies itself with a token, checked in a way that gives nothing away to an attacker.
3. **Prove the backups work.** A backup that has never been restored proves nothing. Backups are automatic, and I run test restores into a separate database, never the real one.
4. **Depend on no outside service for the interface.** All interface libraries are hosted on the company's own server.

## Making sure it works

- **About thirty automated test files** (PHPUnit), including security tests: an employee never sees a colleague's request, typed text cannot inject a script, and each role only reaches what belongs to it.
- **Static code analysis** (PHPStan) and an audit script that checks, among other things, that every form is protected against request forgery.
- **One quality launcher**, identical on Windows and Linux, that runs the audit, the analysis and the tests before every release.

## The outcome

The portal has been in production since August 25, 2026, over HTTPS, for all staff. I trained three audiences (employees, management and the IT team), wrote the user guide and a takeover file meant for someone who has never seen the project. Improvements kept shipping in batches until the end of October.

## What I learned

Software is only truly finished when someone else can keep it running without me. The handover matters as much as the code.
