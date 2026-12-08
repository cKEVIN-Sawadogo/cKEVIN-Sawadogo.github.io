"""Une adresse inconnue renvoie une page 404 bilingue qui ramène au site."""


def test_page_404(page, site_url):
    reponse = page.goto(site_url + "/nexiste-pas/")
    assert reponse.status == 404
    assert page.locator("h1").count() == 1
    assert page.locator("a[href='/']").count() >= 1
    assert page.locator("a[href='/en/']").count() >= 1


def test_page_404_garde_l_en_tete_et_le_pied(page, site_url):
    page.goto(site_url + "/nexiste-pas/")
    assert page.locator("header.nav").count() == 1
    assert page.locator("footer.pied").count() == 1
