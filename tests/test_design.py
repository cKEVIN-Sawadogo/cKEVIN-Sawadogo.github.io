"""Le système de design tient ses promesses : jetons, focus visible, grilles sans orphelin, en-tête compact."""
import re
from pathlib import Path

import pytest

CSS = Path(__file__).resolve().parent.parent / "src" / "styles" / "global.css"


def _hors_racine(css: str) -> str:
    """Le CSS sans le bloc :root, où vivent les jetons."""
    return re.sub(r":root\s*\{[^}]*\}", "", css, count=1)


def test_couleurs_tailles_et_arrondis_passent_par_des_jetons():
    css = _hors_racine(CSS.read_text(encoding="utf-8"))
    assert not re.findall(r"#[0-9a-fA-F]{3,8}\b", css), "couleur en dur hors de :root"
    assert not re.findall(r"rgba?\(", css), "couleur rgb en dur hors de :root"
    tailles = re.findall(r"font-size:\s*([^;}]+)", css)
    assert tailles and all(t.strip().startswith("var(--") for t in tailles), tailles
    rayons = re.findall(r"border-radius:\s*([^;}]+)", css)
    assert rayons and all(r.strip().startswith("var(--") for r in rayons), rayons


def test_echelle_typographique_courte():
    racine = re.search(r":root\s*\{([^}]*)\}", CSS.read_text(encoding="utf-8")).group(1)
    assert 5 <= len(re.findall(r"--taille-[a-z0-9-]+:", racine)) <= 8


def _luminance(couleur: str) -> float:
    r, g, b = (int(x) / 255 for x in re.findall(r"\d+", couleur)[:3])
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b)]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


@pytest.mark.parametrize("zone,sombre", [(".entete .bouton", True), (".nav .marque", False), (".pied .bouton", True)])
def test_focus_clavier_bien_visible(page, site_url, zone, sombre):
    page.goto(site_url + "/")
    cible = page.locator(zone).first
    cible.focus()
    page.keyboard.press("Shift+Tab")
    page.keyboard.press("Tab")
    style = cible.evaluate("e => { const s = getComputedStyle(e); return [s.outlineStyle, s.outlineWidth, s.outlineColor, document.activeElement === e] }")
    style_contour, largeur, couleur, actif = style
    assert actif, zone
    assert style_contour == "solid" and float(largeur.rstrip("px")) >= 2, (zone, style)
    if sombre:
        assert _luminance(couleur) > 0.4, (zone, couleur)
    else:
        assert _luminance(couleur) < 0.3, (zone, couleur)


def test_titres_de_cartes_ni_coupes_ni_soulignes(page, site_url):
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        for titre in page.locator(".carte h3").all():
            assert titre.evaluate("e => getComputedStyle(e).hyphens") != "auto", chemin
        for lien in page.locator(".projet h3 a").all():
            assert lien.evaluate("e => getComputedStyle(e).textDecorationLine") == "none", chemin


def test_aucune_carte_orpheline(page, site_url):
    page.set_viewport_size({"width": 1280, "height": 900})
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        for grille in page.locator(".grille-2").all():
            enfants = grille.locator(":scope > *").all()
            if len(enfants) % 2 == 1:
                largeur_grille = grille.bounding_box()["width"]
                assert enfants[-1].bounding_box()["width"] > 0.9 * largeur_grille, chemin


def test_chaque_projet_a_une_vignette(page, site_url):
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        cartes = page.locator(".projet").all()
        assert len(cartes) >= 5
        for carte in cartes:
            img = carte.locator("img.vignette")
            assert img.count() == 1, carte.inner_text()[:40]
            assert (img.get_attribute("alt") or "").strip()


@pytest.mark.parametrize("police", ["systeme", "large"])
def test_en_tete_compact_sur_telephone(page, site_url, police):
    page.set_viewport_size({"width": 375, "height": 800})
    for chemin in ("/", "/projets/jumeau-numerique/", "/en/education/"):
        page.goto(site_url + chemin)
        if police == "large":
            page.add_style_tag(content='*{font-family:"DejaVu Sans",Verdana,sans-serif !important}')
        assert page.locator("header.nav").bounding_box()["height"] <= 96, chemin


def test_vignettes_de_taille_raisonnable(page, site_url):
    """Même la carte qui prend toute la largeur garde une vignette de hauteur modeste."""
    page.set_viewport_size({"width": 1280, "height": 900})
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        for img in page.locator(".projet img.vignette").all():
            img.scroll_into_view_if_needed()
            assert img.bounding_box()["height"] <= 320, chemin


@pytest.mark.parametrize("police", ["systeme", "large"])
def test_liens_de_navigation_tous_visibles_sur_telephone(page, site_url, police):
    page.set_viewport_size({"width": 375, "height": 800})
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        if police == "large":
            page.add_style_tag(content='*{font-family:"DejaVu Sans",Verdana,sans-serif !important}')
        assert page.locator("[data-lien-langue]").bounding_box()["x"] + page.locator("[data-lien-langue]").bounding_box()["width"] <= 375, chemin
        largeur_contenu, largeur_visible = page.locator(".nav nav").evaluate("e => [e.scrollWidth, e.clientWidth]")
        assert largeur_contenu <= largeur_visible, (chemin, largeur_contenu, largeur_visible)
