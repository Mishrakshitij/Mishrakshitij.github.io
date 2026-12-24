# Editing the home page

The home page is `index.html`. Its parts, from top to bottom:

- **Menu bar**: the CAST figure in small, which leads to the home page, and the menu. The name is not repeated here.
- **Introduction**: the name, which is the page's main heading, the role, the one-line statement and the contact links in
  `intro-head`; the paragraphs in `intro-text`; the photo; and below it, in `intro-cv`, experience, education, honors and
  fellowships.
- **Research**: the CAST figure and one block per aim (`aim-c`, `aim-a`, `aim-s`, `aim-t`), each with a sentence and
  papers linked by their id in `data/publications.json`. Below them, "Questions I work on now" and "Where this is going".
- **Recent papers**: filled by `scripts/build_publications.py` with the first eight records of
  `data/publications.json`. Do not edit it by hand; add a `summary` to a record to change its sentence.
- **The Sanskrit line** with its small loop.

The CAST figure is drawn by `scripts/cast_figure.py`. Run it after changing it; it rewrites the part of `index.html`
between the `cast:start` and `cast:end` comments, and `assets/cast-symbol.svg`, the same figure in small for the menu bar.
Its signals run through the network once, when the figure first comes into view, and then it stays still.

The publications, patents and blog pages copy the header and footer from `index.html`. After changing the menu, run
`build_publications.py`, `build_patents.py` and `build_blog.py`, or push: the GitHub Actions run them.

After changing `styles.css`, `script.js` or the symbol, change the `?v=...` text in `index.html`, so that browsers fetch the
new file.

`assets/social-card.png` is the picture shown when the site is shared: a screenshot of `scripts/social-card.html`, 1200
by 630 pixels. The full career history stays in the CV.
