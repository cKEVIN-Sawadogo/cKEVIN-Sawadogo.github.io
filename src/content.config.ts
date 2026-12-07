import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";

const Preuve = z
  .object({ libelle: z.string(), url: z.string().url().optional(), surDemande: z.literal(true).optional() })
  .refine((p) => Boolean(p.url) !== Boolean(p.surDemande), {
    message: "Une preuve est soit un lien (url), soit « sur demande » (surDemande: true), jamais les deux.",
  });

const projets = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/projets" }),
  schema: z.object({
    lang: z.enum(["fr", "en"]),
    cle: z.string().regex(/^[a-z0-9-]+$/),
    titre: z.string(),
    resume: z.string(),
    role: z.string(),
    equipe: z.number().int().min(1),
    periode: z.string(),
    contexte: z.string(),
    technologies: z.array(z.string()).min(1),
    preuves: z.array(Preuve).min(1),
    ordre: z.number(),
    vedette: z.boolean(),
    image: z.object({ src: z.string(), alt: z.string().min(1), credit: z.string() }).optional(),
  }),
});

export const collections = { projets };
