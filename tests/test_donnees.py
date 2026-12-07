"""Les chiffres et expériences affichés viennent de profil.yaml et sont prouvés."""


def test_chiffres_affiches_egalent_profil(page, site_url, profil):
    attendus = [c["valeur"] for c in profil["chiffres"]]
    assert attendus
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        assert page.locator("[data-chiffre] strong").all_inner_texts() == attendus, chemin


def test_chaque_chiffre_a_une_preuve(page, site_url):
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        chiffres = page.locator("[data-chiffre]").all()
        assert chiffres, chemin
        for el in chiffres:
            assert el.locator("a[href^='https://']").count() == 1, chemin


def test_competences_ont_trois_preuves(page, site_url, profil):
    page.goto(site_url + "/")
    cartes = page.locator("[data-competence]").all()
    assert len(cartes) == len(profil["competences"]) >= 4
    for carte in cartes:
        assert carte.locator("a[href^='https://']").count() >= 3


def test_experience_cv_seulement_absente_du_site(page, site_url, urls_du_plan, profil):
    caches = [e["organisation"] for e in profil["experiences"] if e["visibilite"] == "cv"]
    assert caches
    for chemin in urls_du_plan:
        html = page.request.get(site_url + chemin).text()
        for org in caches:
            assert org not in html, (org, chemin)


def test_page_experience_liste_les_entrees_publiques(page, site_url, profil):
    publiques = [e for e in profil["experiences"] if e["visibilite"] == "public"]
    for chemin, lang in (("/experience/", "fr"), ("/en/experience/", "en")):
        page.goto(site_url + chemin)
        postes = page.locator("[data-experience] h2").all_inner_texts()
        attendus = [e["poste"][lang] for e in sorted(publiques, key=lambda e: e["debut"], reverse=True)]
        assert postes == attendus, chemin
