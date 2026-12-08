"""Le site se partage proprement : LinkedIn visible partout, aperçu (og:image) sur chaque page."""
import json
from pathlib import Path

import pytest
from PIL import Image

DIST = Path(__file__).resolve().parent.parent / "dist"
LINKEDIN = "https://www.linkedin.com/in/christian-kevin-sawadogo/"


def test_linkedin_dans_le_profil(profil):
    assert profil["linkedin"] == LINKEDIN


def test_linkedin_dans_le_pied_de_chaque_page(page, site_url, urls_du_plan):
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        assert page.locator(f"footer a[href='{LINKEDIN}']").count() == 1, chemin


def test_linkedin_sur_l_accueil_et_dans_les_donnees_structurees(page, site_url):
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        assert page.locator(f"main section.entete a[href='{LINKEDIN}']").count() >= 1, chemin
        blocs = page.locator('script[type="application/ld+json"]').all_inner_texts()
        personne = next(d for d in map(json.loads, blocs) if d.get("@type") == "Person")
        assert LINKEDIN in personne["sameAs"], chemin


def test_apercu_de_partage_sur_chaque_page(page, site_url, urls_du_plan):
    """LinkedIn, Slack ou un courriel affichent une image : og:image absolue, dans la bonne langue, qui existe."""
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        image = page.get_attribute("meta[property='og:image']", "content")
        assert image and image.startswith("https://ckevin-sawadogo.github.io/images/partage-"), chemin
        lang = "en" if chemin.startswith("/en/") else "fr"
        assert image.endswith(f"-{lang}.png"), chemin
        assert page.get_attribute("meta[property='og:image:alt']", "content"), chemin
        assert page.get_attribute("meta[name='twitter:card']", "content") == "summary_large_image", chemin
        fichier = DIST / image.removeprefix("https://ckevin-sawadogo.github.io/")
        assert fichier.exists(), image


@pytest.mark.parametrize("lang", ["fr", "en"])
def test_image_de_partage_au_bon_format(lang):
    with Image.open(DIST / "images" / f"partage-{lang}.png") as im:
        assert im.size == (1200, 630)
    assert (DIST / "images" / f"partage-{lang}.png").stat().st_size < 300_000
