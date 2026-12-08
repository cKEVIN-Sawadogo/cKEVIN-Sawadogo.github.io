"""Chaque page du plan du site répond et a une structure minimale correcte."""
import re


def test_chaque_page_repond(page, site_url, urls_du_plan):
    for chemin in urls_du_plan:
        reponse = page.goto(site_url + chemin)
        assert reponse.status == 200, chemin
        assert page.title().strip(), chemin
        attendu = "en" if chemin.startswith("/en/") else "fr"
        assert page.locator("html").get_attribute("lang") == attendu, chemin
        assert page.locator("h1").count() == 1, chemin


def test_urls_en_ascii(urls_du_plan):
    assert urls_du_plan
    for chemin in urls_du_plan:
        assert re.fullmatch(r"/[a-z0-9/-]*", chemin), chemin
