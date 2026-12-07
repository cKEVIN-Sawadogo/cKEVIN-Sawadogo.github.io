"""Aucun terme confidentiel dans le site construit ni dans les CV.

La liste des termes n'est jamais versionnée : l'écrire ici la rendrait publique.
Elle vient du secret GitHub TERMES_INTERDITS (un terme par ligne) ou, en local,
du fichier .termes-interdits.txt, ignoré par Git.
"""
import os
import re
import unicodedata
from pathlib import Path

from pypdf import PdfReader

RACINE = Path(__file__).resolve().parent.parent
DIST = RACINE / "dist"

MOTIFS_PUBLICS = {
    "code permanent": re.compile(r"\b[A-Z]{4}\d{8}\b"),
    "adresse IP privée": re.compile(r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
}


def _normaliser(texte: str) -> str:
    sans_accents = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()
    return re.sub(r"[\s_-]+", " ", sans_accents).lower()


def charger_termes() -> list[str]:
    brut = os.environ.get("TERMES_INTERDITS")
    fichier = RACINE / ".termes-interdits.txt"
    if not brut and fichier.exists():
        brut = fichier.read_text(encoding="utf-8")
    return [_normaliser(t).strip() for t in (brut or "").splitlines() if t.strip()]


def _textes_publies():
    for f in DIST.rglob("*"):
        if f.suffix in {".html", ".xml", ".txt", ".json"}:
            yield f, f.read_text(encoding="utf-8", errors="ignore")
        elif f.suffix == ".pdf":
            yield f, "".join(p.extract_text() or "" for p in PdfReader(f).pages)


def test_liste_presente():
    assert charger_termes(), "TERMES_INTERDITS absent : ce test ne doit jamais passer à vide"


def test_aucun_terme_interdit():
    termes = charger_termes()
    for fichier, texte in _textes_publies():
        propre = _normaliser(texte)
        for terme in termes:
            assert terme not in propre, f"terme interdit dans {fichier.relative_to(DIST)}"


def test_aucun_motif_sensible():
    for fichier, texte in _textes_publies():
        for nom, motif in MOTIFS_PUBLICS.items():
            assert not motif.search(texte), f"{nom} dans {fichier.relative_to(DIST)}"
