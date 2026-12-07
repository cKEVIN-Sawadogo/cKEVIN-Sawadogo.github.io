"""Aucune page ne déborde horizontalement, du téléphone au bureau."""
import pytest


@pytest.mark.parametrize("largeur", [375, 768, 1280])
def test_pas_de_debordement(page, site_url, urls_du_plan, largeur):
    page.set_viewport_size({"width": largeur, "height": 900})
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        debord = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        assert debord <= 0, (chemin, largeur, debord)
