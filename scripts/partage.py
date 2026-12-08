"""Génère les images d'aperçu (og:image, 1200 × 630) : python scripts/partage.py

Les images sont versionnées dans public/images/ : ce script ne tourne qu'à la main,
quand le titre ou le texte d'accroche change. Il dessine une page HTML avec les
couleurs du site et la photographie avec Playwright.
"""
from io import BytesIO
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "public" / "images"

TEXTES = {
    "fr": {
        "etiquette": "Portfolio · ckevin-sawadogo.github.io",
        "titre": "Étudiant en génie informatique à l'UQAC",
        "axes": "Automatisation des tests · Architecture logicielle · Gestion de projet",
        "preuve": "Un site qui ne se publie que si tous ses tests passent.",
        "pastille": "Disponible pour un stage d'été 2027",
    },
    "en": {
        "etiquette": "Portfolio · ckevin-sawadogo.github.io/en/",
        "titre": "Computer Engineering Student at UQAC",
        "axes": "Test Automation · Software Architecture · Project Management",
        "preuve": "A site that only goes live when every test passes.",
        "pastille": "Available for a Summer 2027 internship",
    },
}

GABARIT = """<!doctype html><html><head><meta charset="utf-8"><style>
* {{ margin: 0; box-sizing: border-box; }}
body {{ width: 1200px; height: 630px; font-family: Inter, sans-serif; background: #14213d; color: #ffffff;
  display: flex; flex-direction: column; justify-content: space-between; padding: 72px 80px; position: relative; }}
body::before {{ content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 14px; background: #0f766e; }}
.etiquette {{ color: #8fd3cb; font-size: 26px; font-weight: 600; letter-spacing: .02em; }}
h1 {{ font-size: 76px; font-weight: 800; line-height: 1.05; margin-top: 28px; letter-spacing: -.01em; }}
.titre {{ font-size: 36px; color: #d6dbe4; margin-top: 18px; font-weight: 500; }}
.axes {{ font-size: 28px; color: #ffffff; margin-top: 26px; font-weight: 600; }}
.bas {{ display: flex; justify-content: space-between; align-items: center; gap: 32px; }}
.preuve {{ font-size: 24px; color: #a3abb8; max-width: 560px; }}
.pastille {{ background: #0f766e; color: #ffffff; font-size: 26px; font-weight: 700; padding: 16px 28px; border-radius: 999px; white-space: nowrap; }}
</style></head><body>
<div><div class="etiquette">{etiquette}</div><h1>Christian Kevin Sawadogo</h1>
<div class="titre">{titre}</div><div class="axes">{axes}</div></div>
<div class="bas"><div class="preuve">{preuve}</div><div class="pastille">{pastille}</div></div>
</body></html>"""


def main() -> None:
    SORTIE.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        navigateur = p.chromium.launch()
        page = navigateur.new_page(viewport={"width": 1200, "height": 630})
        for lang, textes in TEXTES.items():
            page.set_content(GABARIT.format(**textes))
            page.wait_for_timeout(200)
            brut = page.screenshot(type="png")
            image = Image.open(BytesIO(brut)).convert("RGB").quantize(colors=128)
            cible = SORTIE / f"partage-{lang}.png"
            image.save(cible, optimize=True)
            print(f"{cible.relative_to(RACINE)} : {cible.stat().st_size // 1024} Ko")
        navigateur.close()


if __name__ == "__main__":
    main()
