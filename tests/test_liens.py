"""Liens internes valides, ancienne adresse redirigée, gabarit d'étude de cas respecté."""

SECTIONS_FR = ["En bref", "L’histoire", "Mon rôle", "Les choix qui ont compté",
               "Vérifier que ça marche", "Le résultat", "Ce que j’en retiens", "Les preuves"]
SECTIONS_EN = ["At a glance", "The story", "My role", "The choices that mattered",
               "Making sure it works", "The outcome", "What I learned", "Evidence"]


def test_aucun_lien_interne_casse(page, site_url, urls_du_plan):
    vus = set()
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        for href in page.locator("a[href^='/']").evaluate_all("els => els.map(e => e.getAttribute('href'))"):
            cible = href.split("#")[0]
            if cible in vus:
                continue
            vus.add(cible)
            assert page.request.get(site_url + cible).status == 200, (chemin, href)


def test_imp2_redirige(page, site_url):
    page.goto(site_url + "/imp2.html")
    page.wait_for_url("**/projets/jumeau-numerique/")


def test_gabarit_etude_de_cas(page, site_url, urls_du_plan):
    etudes = [u for u in urls_du_plan if u.startswith(("/projets/", "/en/projects/"))]
    assert len(etudes) >= 2
    for chemin in etudes:
        page.goto(site_url + chemin)
        attendu = SECTIONS_EN if chemin.startswith("/en/") else SECTIONS_FR
        assert page.locator("main h2").all_inner_texts() == attendu, chemin


def test_accueil_liste_les_projets(page, site_url):
    page.goto(site_url + "/")
    assert page.locator("#projets a[href='/projets/jumeau-numerique/']").count() >= 1


def test_role_de_christian_sur_l_amplificateur(page, site_url):
    """La part de chacun est dite clairement : la carte et les commandes par Christian, le rapport à deux."""
    attendus = {
        "/projets/amplificateur-bluetooth/": ["Altium", "routage", "JLCPCB", "ensemble"],
        "/en/projects/amplificateur-bluetooth/": ["Altium", "routing", "JLCPCB", "together"],
    }
    for chemin, mots in attendus.items():
        page.goto(site_url + chemin)
        role = page.locator("h2:has-text('rôle'), h2:has-text('role')").first.locator("xpath=following-sibling::*[position()<=3]").all_inner_texts()
        texte = " ".join(role)
        for mot in mots:
            assert mot in texte, (chemin, mot)


def test_etude_convivio_a_jour(page, site_url):
    """L'étude de cas décrit le vrai dépôt : près de 700 tests, intégration continue en place, lien vers la CI."""
    for chemin, attendu, perime in (
        ("/projets/convivio/", "700 tests", "150 tests"),
        ("/en/projects/convivio/", "700 automated", "150 automated"),
    ):
        page.goto(site_url + chemin)
        texte = page.inner_text("main")
        assert attendu in texte and perime not in texte, chemin
        assert "Next step: continuous integration" not in texte and "Prochaine étape : une intégration continue" not in texte, chemin
        assert page.locator("a[href='https://github.com/cKEVIN-Sawadogo/convivio/blob/main/.github/workflows/ci.yml']").count() >= 1, chemin
