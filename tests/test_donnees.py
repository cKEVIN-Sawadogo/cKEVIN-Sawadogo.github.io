"""Les chiffres et expériences affichés viennent de profil.yaml et sont prouvés."""


def test_chiffres_affiches_egalent_profil(page, site_url, profil):
    attendus = [c["valeur"] for c in profil["chiffres"]]
    assert attendus
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        assert page.locator("[data-chiffre] strong").all_inner_texts() == attendus, chemin


def test_chaque_chiffre_a_une_preuve(page, site_url):
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        chiffres = page.locator("[data-chiffre]").all()
        assert chiffres, chemin
        for el in chiffres:
            assert el.locator("a[href^='https://']").count() == 1, chemin


def test_competences_ont_trois_preuves(page, site_url, profil):
    page.goto(site_url + "/")
    cartes = page.locator("[data-competence]").all()
    assert len(cartes) == len(profil["competences"]) >= 4
    for carte in cartes:
        assert carte.locator("a[href^='https://']").count() >= 3


def test_experience_cv_seulement_absente_du_site(page, site_url, urls_du_plan, profil):
    caches = [e["organisation"] for e in profil["experiences"] if e["visibilite"] == "cv"]
    assert caches
    for chemin in urls_du_plan:
        html = page.request.get(site_url + chemin).text()
        for org in caches:
            assert org not in html, (org, chemin)


def test_page_experience_liste_les_entrees_publiques(page, site_url, profil):
    publiques = [e for e in profil["experiences"] if e["visibilite"] == "public"]
    for chemin, lang in (("/experience/", "fr"), ("/en/experience/", "en")):
        page.goto(site_url + chemin)
        postes = page.locator("[data-experience] h2").all_inner_texts()
        attendus = [e["poste"][lang] for e in sorted(publiques, key=lambda e: e["debut"], reverse=True)]
        assert postes == attendus, chemin


def _textes_bilingues(noeud, chemin="profil"):
    """Parcourt profil.yaml et renvoie chaque objet qui contient une clé fr ou en."""
    if isinstance(noeud, dict):
        if "fr" in noeud or "en" in noeud:
            yield chemin, noeud
        else:
            for cle, valeur in noeud.items():
                yield from _textes_bilingues(valeur, f"{chemin}.{cle}")
    elif isinstance(noeud, list):
        for i, valeur in enumerate(noeud):
            yield from _textes_bilingues(valeur, f"{chemin}[{i}]")


def test_textes_bilingues_complets(profil):
    # Une virgule non protégée dans « { fr: a, b, en: c } » crée des clés parasites.
    for chemin, texte in _textes_bilingues(profil):
        assert set(texte) == {"fr", "en"}, chemin
        if chemin.endswith(".ordre"):  # ordre d'affichage par langue : des nombres
            assert all(isinstance(v, int) for v in texte.values()), chemin
        elif chemin.endswith(".recit"):  # récit : autant de paragraphes dans chaque langue
            assert len(texte["fr"]) == len(texte["en"]), chemin
            assert all(isinstance(p, str) and p.strip() for v in texte.values() for p in v), chemin
        else:
            assert all(isinstance(v, str) and v.strip() for v in texte.values()), chemin


def test_donnees_structurees_person(page, site_url, profil):
    import json
    for chemin in ("/", "/en/"):
        page.goto(site_url + chemin)
        blocs = page.locator('script[type="application/ld+json"]').all_inner_texts()
        personnes = [d for d in map(json.loads, blocs) if d.get("@type") == "Person"]
        assert len(personnes) == 1, chemin
        assert personnes[0]["name"] == profil["nom"]
        assert profil["github"] in personnes[0]["sameAs"]


COURRIEL = "christiankevinsawadogo@gmail.com"


def test_courriel_de_contact_partout(page, site_url, urls_du_plan, profil):
    """Un seul courriel, celui de profil.yaml, sur chaque page et dans chaque lien mailto."""
    assert profil["courriel"] == COURRIEL
    for chemin in urls_du_plan:
        page.goto(site_url + chemin)
        liens = page.eval_on_selector_all("a[href^='mailto:']", "els => els.map(e => e.getAttribute('href'))")
        assert liens, chemin
        assert all(l == "mailto:" + COURRIEL for l in liens), (chemin, liens)
        assert "christiansawadogo@" not in page.content(), chemin


def test_recit_affiche_sur_l_accueil(page, site_url, profil):
    """Le récit de profil.yaml est raconté sur l'accueil, en entier, dans chaque langue."""
    for lang, chemin in (("fr", "/"), ("en", "/en/")):
        paragraphes = profil["recit"][lang]
        assert len(paragraphes) >= 3, lang
        page.goto(site_url + chemin)
        affiches = page.locator("#histoire p").all_inner_texts()
        assert affiches == paragraphes, chemin
