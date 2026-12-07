"""Chaque image a un texte alternatif ; les images du site sont légères."""
from pathlib import Path
from urllib.parse import urlparse

DIST = Path(__file__).resolve().parent.parent / "dist"
POIDS_MAX = 300 * 1024


def test_images_alt_et_poids(page, site_url, urls_du_plan):
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        for img in page.locator("img").all():
            assert (img.get_attribute("alt") or "").strip(), (chemin, img.get_attribute("src"))
            src = img.get_attribute("src")
            if src.startswith("/"):
                fichier = DIST / urlparse(src).path.lstrip("/")
                assert fichier.stat().st_size < POIDS_MAX, (chemin, src)
