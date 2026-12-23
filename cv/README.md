# Public CV source

LaTeX source of `assets/Kshitij_Mishra_CV.pdf`, in the colors and typefaces of the website. It grew out of a CurVe
template by LianTze Lim.

## Build

From the repository root:

```sh
python3 scripts/build_cv.py
```

The script regenerates the publication lists and counts from `data/publications.json`, compiles `cv-public.tex` with
Tectonic (or latexmk and XeLaTeX), and writes `assets/Kshitij_Mishra_CV.pdf`. The **Rebuild publication pages** GitHub
Action runs it on every push that changes the CV source or the publication data.

## Edit

- **Publications:** add or correct records in `data/publications.json`, the same file the website uses. The
  `publications-conference.tex`, `publications-journal.tex` and `publications-counts.tex` files are regenerated on every
  build, so do not edit them. The optional `cvLabel` field gives a journal's short name, e.g. `Neurocomp.`.
- **Everything else:** edit the section files: `header.tex`, `profile.tex` (research interests), `employment.tex`,
  `education.tex`, `misc.tex` (honors), `patent.tex`, `systems.tex`, `teaching.tex`, `service.tex` and `skills.tex`.
  Their order is set in `cv-llt.tex`; layout and colors are in `settings.sty`.

The full CV also loads `manuscripts.tex` and `referee-full.tex`, which hold unpublished work and referee contacts. They
are intentionally not in this public repository; keep them in the private CV project. `cv-public.tex` never loads them.

Fonts: Source Sans 3 and Source Serif 4 by Adobe, under the SIL Open Font License; see `fonts/`.
