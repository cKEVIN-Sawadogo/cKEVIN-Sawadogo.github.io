# Portfolio de Christian Kevin Sawadogo

[![Tests et déploiement](https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/actions/workflows/ci-deploiement.yml/badge.svg)](https://github.com/cKEVIN-Sawadogo/cKEVIN-Sawadogo.github.io/actions/workflows/ci-deploiement.yml)

Site : **https://ckevin-sawadogo.github.io** (français) et **https://ckevin-sawadogo.github.io/en/** (English).

Ce dépôt est lui-même une preuve : le site est construit avec Astro, son contenu vit en Markdown et en YAML, et **chaque modification est testée automatiquement** avant d'être publiée. Si un test échoue, rien n'est déployé.

## Architecture

| Élément | Rôle |
| --- | --- |
| `src/data/profil.yaml` | Source unique des faits : récit de l'accueil, chiffres clés, compétences et leurs preuves, expériences (version racontée pour le site, version courte pour le CV), formation, courriel. Le site **et** le CV la lisent. |
| `src/content/projets/{fr,en}/` | Études de cas, une par projet et par langue, validées par un schéma. |
| `src/content/cours/{fr,en}/` | Une fiche par cours du baccalauréat. Une fiche n'est publiée qu'une fois validée (`valide: true`). |
| `src/i18n/` | Libellés d'interface et correspondance des pages entre les deux langues. |
| `cv/cv.typ` | CV en Typst, compilé en PDF français et anglais à chaque construction. |
| `tests/` | Suite pytest et Playwright, lancée contre le site construit (`dist/`). |
| `.github/workflows/` | Tests puis déploiement sur GitHub Pages ; vérification hebdomadaire des liens externes. |

## Stratégie de test

| Famille | Ce qui est vérifié |
| --- | --- |
| Fumée | Chaque page répond, a un titre, la bonne langue et un seul `h1` ; adresses en ASCII. |
| Bilinguisme | Chaque page a sa jumelle, les `hreflang` sont réciproques, le lien de langue mène à la page équivalente, la navigation marche sans JavaScript. |
| Liens | Aucun lien interne cassé ; l'ancienne adresse `/imp2.html` redirige ; gabarit des études de cas respecté. |
| Données | Les chiffres affichés sont ceux de `profil.yaml` et ont chacun leur preuve ; le récit de l'accueil est complet dans les deux langues ; un seul courriel de contact sur toutes les pages ; une expérience « CV seulement » n'apparaît nulle part sur le site. |
| Parcours | Tous les cours sont listés ; une fiche non validée n'est jamais publiée, une fiche validée l'est en entier. |
| Design | Couleurs, tailles de texte et arrondis passent par les variables de `:root` ; focus clavier visible sur fond clair et sombre ; aucune carte orpheline ; chaque projet a une vignette ; en-tête compact sur téléphone ; 404 avec en-tête et pied de page. |
| Confidentialité | Aucun terme interdit, code permanent ni adresse IP privée dans les pages et les PDF. La liste des termes vit dans un secret, jamais dans le dépôt. |
| Accessibilité | axe-core : aucune violation grave (WCAG 2.1 AA). |
| Affichage | Aucun débordement horizontal à 375, 768 et 1280 px, avec la police du système et avec une police large ; images avec texte alternatif et légères. |
| CV | Les deux PDF existent, tiennent en une ou deux pages, contiennent toutes les expériences et en impriment la version courte. |
| Lighthouse | Au moins 95 sur 100 en performance, accessibilité, bonnes pratiques et SEO. |

## Lancer le site et les tests en local

Prérequis : Node 24, Python 3.13.

```bash
npm ci
pip install -r requirements-dev.txt
python -m playwright install chromium
npm run build          # site + CV dans dist/
pytest                 # suite complète
npm run dev            # aperçu en direct
```

Sous Windows (PowerShell), les mêmes commandes fonctionnent telles quelles.

Le test de confidentialité a besoin de la liste des termes interdits : variable d'environnement `TERMES_INTERDITS` (un terme par ligne) ou fichier local `.termes-interdits.txt`, ignoré par Git.

## Comment ce site est fait

J'ai conçu le site, son architecture et sa stratégie de test, et je pilote le développement. Le code est écrit avec Claude Code sous ma direction. Je fais les revues, les tests et le déploiement.

## Contact

christiankevinsawadogo@gmail.com

## In English

Source of my bilingual portfolio. Content lives in Markdown and YAML, the résumé is generated from the same data, and a pytest + Playwright suite (bilingual parity, links, accessibility, confidentiality, layout, résumé) gates every deployment to GitHub Pages.
