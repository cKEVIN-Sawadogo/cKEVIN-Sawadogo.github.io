"""Compile les deux CV dans dist/cv/ (Windows et Linux) : python scripts/cv.py"""
from pathlib import Path

import typst

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "dist" / "cv"


def main() -> None:
    SORTIE.mkdir(parents=True, exist_ok=True)
    for lang in ("fr", "en"):
        cible = SORTIE / f"christian-sawadogo-cv-{lang}.pdf"
        typst.compile(str(RACINE / "cv" / "cv.typ"), output=str(cible), root=str(RACINE), sys_inputs={"lang": lang})
        print(f"CV {lang} : {cible.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
