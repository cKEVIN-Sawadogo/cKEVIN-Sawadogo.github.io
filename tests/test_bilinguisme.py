"""Chaque page existe en français et en anglais, et les deux se désignent."""
from conftest import equivalent


def test_chaque_page_a_sa_jumelle(urls_du_plan):
    fr = {u for u in urls_du_plan if not u.startswith("/en/")}
    en = {u for u in urls_du_plan if u.startswith("/en/")}
    assert fr and en
    assert {equivalent(u) for u in fr} == en


def test_hreflang_reciproques(page, site_url, urls_du_plan):
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        lang = "en" if chemin.startswith("/en/") else "fr"
        autre = "fr" if lang == "en" else "en"
        soi = page.locator(f'link[rel="alternate"][hreflang="{lang}"]').get_attribute("href")
        jumelle = page.locator(f'link[rel="alternate"][hreflang="{autre}"]').get_attribute("href")
        defaut = page.locator('link[rel="alternate"][hreflang="x-default"]').get_attribute("href")
        assert soi.endswith(chemin), chemin
        assert jumelle.endswith(equivalent(chemin)), chemin
        assert defaut.endswith(chemin if lang == "fr" else equivalent(chemin)), chemin


def test_lien_de_langue_mene_a_la_page_equivalente(page, site_url, urls_du_plan):
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        page.locator("[data-lien-langue]").click()
        assert page.url == site_url + equivalent(chemin), chemin


def test_navigation_sans_javascript(browser, site_url):
    contexte = browser.new_context(java_script_enabled=False)
    page = contexte.new_page()
    for depart in ("/", "/en/"):
        page.goto(site_url + depart)
        liens = [a.get_attribute("href") for a in page.locator("header a").all()]
        assert liens, depart
        for href in liens:
            if href.startswith("/"):
                assert page.request.get(site_url + href).status == 200, href
    contexte.close()
