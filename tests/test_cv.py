"""Les deux CV sont générés depuis profil.yaml, courts et à jour."""
from pathlib import Path

import pytest
from pypdf import PdfReader

DIST = Path(__file__).resolve().parent.parent / "dist"


def _texte(lang):
    pdf = PdfReader(DIST / "cv" / f"christian-sawadogo-cv-{lang}.pdf")
    return pdf, " ".join((p.extract_text() or "") for p in pdf.pages)


@pytest.mark.parametrize("lang", ["fr", "en"])
def test_cv(lang, profil):
    pdf, texte = _texte(lang)
    assert 1 <= len(pdf.pages) <= 2
    assert profil["nom"] in texte and profil["courriel"] in texte


@pytest.mark.parametrize("lang", ["fr", "en"])
def test_cv_contient_toutes_les_experiences(lang, profil):
    _, texte = _texte(lang)
    for e in profil["experiences"]:
        assert e["organisation"].split(",")[0] in texte, e["cle"]


def _debut(texte, n=6):
    return " ".join(texte.split()[:n])


@pytest.mark.parametrize("lang", ["fr", "en"])
def test_cv_garde_la_version_courte_des_experiences(lang, profil):
    """Le site raconte, le CV résume : chaque expérience a une version courte, et c'est elle qu'imprime le CV."""
    _, texte = _texte(lang)
    texte = " ".join(texte.split())
    for e in profil["experiences"]:
        assert "cv" in e, e["cle"]
        assert len(e["cv"][lang]) <= 320, e["cle"]
        assert _debut(e["cv"][lang]) in texte, e["cle"]
        if e["cv"][lang] != e["description"][lang]:
            assert _debut(e["description"][lang]) not in texte, e["cle"]


@pytest.mark.parametrize("lang", ["fr", "en"])
def test_cv_mentionne_linkedin_et_tout_le_parcours(lang, profil):
    """L'en-tête du CV donne LinkedIn ; la formation va jusqu'à Ouagadougou ; les certifications incluent IBM."""
    _, texte = _texte(lang)
    texte = " ".join(texte.split())
    assert "linkedin.com/in/christian-kevin-sawadogo" in texte
    assert "Ouagadougou" in texte
    assert "Data Fundamentals" in texte
