import source from "../data/profil.yaml?raw";
import { parse } from "yaml";
import { z } from "zod";

const Texte = z.object({ fr: z.string().min(1), en: z.string().min(1) });
const Mois = z.string().regex(/^\d{4}-\d{2}$/);

export const ProfilSchema = z.object({
  nom: z.string(),
  courriel: z.email(),
  github: z.url(),
  linkedin: z.url(),
  ville: z.string(),
  formation: z.array(
    z.object({ diplome: Texte, etablissement: z.string(), debut: Mois, finPrevue: Mois }),
  ),
  formationAnterieure: z.array(
    z.object({ diplome: Texte, etablissement: z.string(), debut: Mois, fin: Mois }),
  ),
  langues: z.array(z.object({ langue: Texte, niveau: Texte })),
  recit: z.object({ fr: z.array(z.string().min(1)).min(3), en: z.array(z.string().min(1)).min(3) }),
  appris: z.object({ intro: Texte, lecons: z.array(z.object({ titre: Texte, texte: Texte })).min(3) }),
  chiffres: z.array(z.object({ valeur: z.string(), libelle: Texte, preuve: z.url() })).min(1),
  competences: z
    .array(
      z.object({
        cle: z.string(),
        ordre: z.object({ fr: z.number(), en: z.number() }),
        titre: Texte,
        resume: Texte,
        preuves: z.array(z.object({ libelle: Texte, url: z.url() })).min(3),
      }),
    )
    .min(4),
  experiences: z.array(
    z.object({
      cle: z.string(),
      poste: Texte,
      organisation: z.string(),
      periode: Texte,
      debut: Mois,
      description: Texte,
      cv: Texte,
      visibilite: z.enum(["public", "cv"]),
    }),
  ),
  cv: z.object({
    titre: Texte,
    projets: z.array(z.object({ titre: Texte, contexte: Texte, resume: Texte })).min(1),
    outils: z.array(z.string()).min(1),
    certifications: z.array(Texte),
  }),
});

export type Profil = z.infer<typeof ProfilSchema>;

let cache: Profil | undefined;

/** Lit et valide src/data/profil.yaml ; une erreur arrête la construction. */
export function getProfil(): Profil {
  if (!cache) {
    const brut = parse(source);
    const resultat = ProfilSchema.safeParse(brut);
    if (!resultat.success) {
      throw new Error("profil.yaml invalide :\n" + JSON.stringify(resultat.error.issues, null, 2));
    }
    cache = resultat.data;
  }
  return cache;
}
