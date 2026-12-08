// CV généré depuis src/data/profil.yaml ; langue choisie par --input lang=fr|en.
#let lang = sys.inputs.at("lang", default: "fr")
#let p = yaml("/src/data/profil.yaml")
#let fr = lang == "fr"
#let tr(t) = t.at(lang)
#let accent = rgb("#0f766e")
#set document(title: p.nom + if fr { " · CV" } else { " · Résumé" }, author: p.nom)
#set page(paper: "us-letter", margin: (x: 1.6cm, y: 1.4cm))
#set text(font: ("Libertinus Serif", "New Computer Modern"), size: 10.5pt, lang: lang)
#set par(justify: false, leading: 0.55em)
#show heading.where(level: 2): it => block(above: 0.9em, below: 0.4em)[
  #text(fill: accent, size: 11pt, weight: "bold", upper(it.body))
  #v(-0.6em) #line(length: 100%, stroke: 0.5pt + accent)
]

#align(center)[
  #text(size: 20pt, weight: "bold")[#p.nom] \
  #tr(p.cv.titre) \
  #p.courriel · #p.ville \
  #p.linkedin.replace("https://www.", "").trim("/", at: end) · #p.github.replace("https://", "") · ckevin-sawadogo.github.io
]

== #if fr [Formation] else [Education]
#for f in p.formation [
  *#tr(f.diplome)*, #f.etablissement #h(1fr) #f.debut.slice(0, 4) – #if fr [fin prévue] else [expected] #f.finPrevue.slice(0, 4) \
]
#for f in p.formationAnterieure [
  #tr(f.diplome), #f.etablissement #h(1fr) #f.debut.slice(0, 4) – #f.fin.slice(0, 4) \
]

== #if fr [Expérience] else [Experience]
#for e in p.experiences.sorted(key: e => e.debut).rev() [
  *#tr(e.poste)*, #e.organisation #h(1fr) #tr(e.periode) \
  #text(size: 9.5pt)[#tr(e.cv)]
  #v(0.25em)
]

== #if fr [Projets] else [Projects]
#for pr in p.cv.projets [
  *#tr(pr.titre)* #h(1fr) #tr(pr.contexte) \
  #text(size: 9.5pt)[#tr(pr.resume)]
  #v(0.2em)
]

== #if fr [Compétences] else [Skills]
#p.cv.outils.join(", ").

== #if fr [Langues et certifications] else [Languages and certifications]
#p.langues.map(l => tr(l.langue) + " (" + lower(tr(l.niveau)) + ")").join(", ").
#for c in p.cv.certifications [ #tr(c). ]
