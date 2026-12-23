# Editing the home page

The home page is `index.html`. Its parts, from top to bottom:

- **Introduction**: the one-line statement, which is the page's main heading, and the role in `intro-head` (the name is only
  in the menu bar); the paragraphs in `intro-text`, and the
  photo, emails and profiles in `intro-side`.
- **Research**: the CAST figure and one block per aim (`aim-c`, `aim-a`, `aim-s`, `aim-t`), each with a sentence and
  papers linked by their id in `data/publications.json`. Below them, "Questions I work on now" and "Where this is going".
- **Recent papers**: filled by `scripts/build_publications.py` with the first eight records of
  `data/publications.json`. Do not edit it by hand; add a `summary` to a record to change its sentence.
- **Experience and education**, **Honors and fellowships**, and the Sanskrit line with its small loop.

The CAST figure is drawn by `scripts/cast_figure.py`. Run it after changing it; it rewrites the part of `index.html`
between the `cast:start` and `cast:end` comments. Its signals run through the network once, when the figure first comes
into view, and then it stays still.

The publications, patents and blog pages copy the header and footer from `index.html`. After changing the menu, run
`build_publications.py`, `build_patents.py` and `build_blog.py`, or push: the GitHub Actions run them.

After changing `styles.css` or `script.js`, change the `?v=...` text in `index.html`, so that browsers fetch the new file.

`assets/social-card.png` is the picture shown when the site is shared: a screenshot of `scripts/social-card.html`, 1200
by 630 pixels. The full career history stays in the CV.
