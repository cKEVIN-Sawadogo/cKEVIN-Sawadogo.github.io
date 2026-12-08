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
