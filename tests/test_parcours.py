"""Page Parcours : tous les cours listés, fiches non validées jamais publiées."""
from pathlib import Path

import yaml

COURS = Path(__file__).resolve().parent.parent / "src" / "content" / "cours"


def _fiches(lang):
    fiches = {}
    for f in (COURS / lang).glob("*.md"):
        _, entete, corps = f.read_text(encoding="utf-8").split("---", 2)
        fiches[f.stem] = yaml.safe_load(entete)
    return fiches


def test_fiches_de_cours_dans_les_deux_langues():
    fr, en = _fiches("fr"), _fiches("en")
    assert len(fr) == 26
    assert set(fr) == set(en)
    for sigle in fr:
        assert fr[sigle]["valide"] == en[sigle]["valide"], sigle


def test_tous_les_cours_sont_listes(page, site_url):
    for chemin, lang in (("/parcours/", "fr"), ("/en/education/", "en")):
        page.goto(site_url + chemin)
        sigles = set(page.locator("[data-cours]").evaluate_all("els => els.map(e => e.dataset.cours)"))
        assert sigles == set(_fiches(lang)), chemin


def test_fiche_non_validee_invisible(page, site_url):
    for chemin, lang in (("/parcours/", "fr"), ("/en/education/", "en")):
        html = page.request.get(site_url + chemin).text()
        for sigle, f in _fiches(lang).items():
            if not f["valide"]:
                assert f["retiens"] not in html, (chemin, sigle)
                assert f["applique"] not in html, (chemin, sigle)


def test_liens_applique_menent_a_un_projet(page, site_url):
    for chemin in ("/parcours/", "/en/education/"):
        page.goto(site_url + chemin)
        for href in page.locator("[data-projet-lie] a").evaluate_all("els => els.map(e => e.getAttribute('href'))"):
            assert page.request.get(site_url + href).status == 200, href


def test_fin_prevue_affichee_au_bon_mois(page, site_url, profil):
    # finPrevue "2028-04" : le fuseau horaire ne doit pas faire reculer d'un mois.
    for chemin, attendu in (("/parcours/", "avril 2028"), ("/en/education/", "April 2028")):
        page.goto(site_url + chemin)
        assert attendu in page.locator("main").inner_text(), chemin


def test_fiche_validee_publiee_en_entier(page, site_url):
    """Une fiche validée affiche ses trois volets ; Christian a validé les 26 fiches le 8 décembre 2026."""
    for chemin, lang in (("/parcours/", "fr"), ("/en/education/", "en")):
        fiches = _fiches(lang)
        assert all(f["valide"] for f in fiches.values()), lang
        page.goto(site_url + chemin)
        for sigle, f in fiches.items():
            bloc = page.locator(f"[data-cours='{sigle}']")
            texte = bloc.inner_text()
            for champ in ("fait", "retiens", "applique"):
                assert f[champ] in texte, (chemin, sigle, champ)


def test_du_cours_au_terrain_nomme_les_projets(page, site_url):
    """Le tableau « Du cours au terrain » montre le titre du projet, pas son identifiant technique."""
    for chemin in ("/parcours/", "/en/education/"):
        page.goto(site_url + chemin)
        liens = page.locator("[data-projet-lie] a").all_inner_texts()
        assert len(liens) >= 3, chemin
        assert not any("-" in l and " " not in l for l in liens), (chemin, liens)


def test_ce_que_j_ai_appris_le_plus(page, site_url, profil):
    """Le bloc « Ce que j'ai appris le plus » ouvre la page Parcours, en entier, dans chaque langue."""
    bloc = profil["appris"]
    assert len(bloc["lecons"]) >= 3
    for chemin, lang in (("/parcours/", "fr"), ("/en/education/", "en")):
        page.goto(site_url + chemin)
        section = page.locator("#appris")
        texte = " ".join(section.inner_text().split())
        assert " ".join(bloc["intro"][lang].split()) in texte, chemin
        for lecon in bloc["lecons"]:
            assert lecon["titre"][lang] in texte and " ".join(lecon["texte"][lang].split()) in texte, (chemin, lecon["titre"][lang])
        # Le bloc vient avant le fil des sessions.
        assert section.bounding_box()["y"] < page.locator(".frise").bounding_box()["y"], chemin
