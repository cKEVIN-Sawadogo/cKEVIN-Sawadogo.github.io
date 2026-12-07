"""Liens internes valides, ancienne adresse redirigée, gabarit d'étude de cas respecté."""

SECTIONS_FR = ["En bref", "Le contexte et le problème", "Mon rôle", "Les décisions",
               "La qualité", "Le résultat", "Ce que j’en retiens", "Les preuves"]
SECTIONS_EN = ["At a glance", "Context and problem", "My role", "Decisions",
               "Quality", "Outcome", "What I learned", "Evidence"]


def test_aucun_lien_interne_casse(page, site_url, urls_du_plan):
    vus = set()
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        for href in page.locator("a[href^='/']").evaluate_all("els => els.map(e => e.getAttribute('href'))"):
            cible = href.split("#")[0]
            if cible.startswith("/cv/"):  # CV compilés à la tâche B10, qui retire cette exception
                continue
            if cible in vus:
                continue
            vus.add(cible)
            assert page.request.get(site_url + cible).status == 200, (chemin, href)


def test_imp2_redirige(page, site_url):
    page.goto(site_url + "/imp2.html")
    page.wait_for_url("**/projets/jumeau-numerique/")


def test_gabarit_etude_de_cas(page, site_url):
    page.goto(site_url + "/projets/jumeau-numerique/")
    assert page.locator("main h2").all_inner_texts() == SECTIONS_FR
    page.goto(site_url + "/en/projects/jumeau-numerique/")
    assert page.locator("main h2").all_inner_texts() == SECTIONS_EN


def test_accueil_liste_les_projets(page, site_url):
    page.goto(site_url + "/")
    assert page.locator("#projets a[href='/projets/jumeau-numerique/']").count() >= 1
