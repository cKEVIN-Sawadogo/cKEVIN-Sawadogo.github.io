"""Aucune page ne déborde horizontalement, du téléphone au bureau.

Le site n'embarque pas de police : chaque visiteur voit sa police système.
On teste donc aussi avec une police large (DejaVu Sans), le pire cas réaliste
sous Linux, pour que le résultat ne dépende pas des polices installées.
"""
import pytest

POLICE_LARGE = '*{font-family:"DejaVu Sans",Verdana,sans-serif !important}'


@pytest.mark.parametrize("police", ["systeme", "large"])
@pytest.mark.parametrize("largeur", [375, 768, 1280])
def test_pas_de_debordement(page, site_url, urls_du_plan, largeur, police):
    page.set_viewport_size({"width": largeur, "height": 900})
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        if police == "large":
            page.add_style_tag(content=POLICE_LARGE)
        debord = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        assert debord <= 0, (chemin, largeur, police, debord)
