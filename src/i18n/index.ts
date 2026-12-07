import fr from "./fr.json";
import en from "./en.json";

export type Langue = "fr" | "en";

const libelles: Record<Langue, Record<string, string>> = { fr, en };

/** Libellé d'interface ; une clé absente est une erreur de construction. */
export function t(lang: Langue, cle: string): string {
  const valeur = libelles[lang][cle];
  if (valeur === undefined) throw new Error(`Libellé manquant : ${lang}.${cle}`);
  return valeur;
}

export function autreLangue(lang: Langue): Langue {
  return lang === "fr" ? "en" : "fr";
}

const paires: Record<string, string> = {
  "/": "/en/",
  "/experience/": "/en/experience/",
  "/parcours/": "/en/education/",
};

/** Adresse de la même page dans la langue cible. */
export function cheminEquivalent(chemin: string, cible: Langue): string {
  const versEn = cible === "en";
  const deja = versEn ? chemin.startsWith("/en/") : !chemin.startsWith("/en/");
  if (deja) return chemin;
  if (versEn) {
    if (paires[chemin]) return paires[chemin];
    if (chemin.startsWith("/projets/")) return "/en/projects/" + chemin.slice("/projets/".length);
  } else {
    const inverse = Object.entries(paires).find(([, en]) => en === chemin);
    if (inverse) return inverse[0];
    if (chemin.startsWith("/en/projects/")) return "/projets/" + chemin.slice("/en/projects/".length);
  }
  throw new Error(`Pas de page jumelle pour ${chemin}`);
}

/** Lien localisé vers une page désignée par son adresse française. */
export function lien(lang: Langue, cheminFr: string): string {
  return cheminEquivalent(cheminFr, lang);
}
