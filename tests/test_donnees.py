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
