"""WCAG 2.1 AA : aucune violation grave détectée par axe-core."""
from axe_playwright_python.sync_playwright import Axe

GRAVES = {"serious", "critical"}


def test_axe_sans_violation_grave(page, site_url, urls_du_plan):
    axe = Axe()
    problemes = []
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        resultat = axe.run(page, options={"runOnly": {"type": "tag", "values": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]}})
        for v in resultat.response["violations"]:
            if v["impact"] in GRAVES:
                problemes.append((chemin, v["id"], [n["target"] for n in v["nodes"]][:3]))
    assert not problemes, problemes
