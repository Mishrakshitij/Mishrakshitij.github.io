# Kshitij Mishra

Personal academic website for Kshitij Mishra, Postdoctoral Associate at MBZUAI.

The site has a home page, publications, a blog, patents and the CV. CAST, short for Consistent, Adaptive, Strategic and Trustworthy, names the four aims of the research, and the figure on the home page shows them around one learning agent. The menu bar shows the same figure in small.

## Website

Live address: **https://mishrakshitij.github.io/**

The repository is named `Mishrakshitij.github.io` to serve the account root. GitHub Pages publishes the static files from `main` at `/(root)`. Relative asset paths also support a future custom domain.

## Edit the site

| File | Purpose |
| --- | --- |
| `index.html` | Home page: introduction, research, recent papers, background. See `scripts/PROFILE.md` |
| `blog/posts/` | Blog posts in Markdown, one file each; `_template.md` shows everything a post can contain |
| `blog/images/` | Pictures used in posts |
| `scripts/build_blog.py` | Builds the blog pages, the feed (`blog/feed.xml`) and `sitemap.xml` from the posts |
| `.github/workflows/build-blog.yml` | Runs that script on GitHub when a post is pushed |
| `data/publications.json` | Public bibliography and author contribution metadata |
| `publications.html`, `patents.html` | Generated pages; do not edit by hand |
| `scripts/build_publications.py`, `scripts/build_patents.py` | Regenerate those two pages; the first also fills **Recent papers** on the home page |
| `.github/workflows/rebuild-pages.yml` | Rebuilds them and the CV on GitHub after the data, CV source, or shared header changes |
| `cv/` | LaTeX source of the public CV; see `cv/README.md` |
| `scripts/build_cv.py` | Regenerates the CV's publication lists from `data/publications.json` and compiles the CV |
| `scripts/cast_figure.py` | Draws the two rings of the home page (CAST and curiosity), the symbol in the menu bar, and the figure in the share image |
| `styles.css` | All styles; colors and fonts are at the top |
| `script.js` | Phone menu, the motion of the two rings, blog topic filter, copy button |
| `publications.js` | Year ordering, venue filters, and publication search |
| `assets/fonts/` | Source Serif 4, Source Sans 3 and, for the Sanskrit line, Tiro Devanagari Sanskrit, with their open licenses |
| `assets/kshitij-mishra.png` | Portrait, original; the pages use the two smaller `.webp` copies made from it |
| `assets/social-card.png` | Picture shown when the site is shared, made from `scripts/social-card.html` |

All essential information is available without JavaScript. The site respects reduced-motion preferences and works with the keyboard.

## Write a blog post

**On GitHub:** open `blog/posts/`, choose *Add file → Create new file*, name it `2027-01-15-short-name.md`, paste `_template.md` into it, write, and commit. About a minute later the post is live at `https://mishrakshitij.github.io/blog/short-name/`.

**On your computer**, with a private draft first:

```sh
pip install markdown pygments latex2mathml                  # once
python3 scripts/build_blog.py --new "A working title"       # creates blog/drafts/<date>-a-working-title.md
python3 scripts/build_blog.py --drafts                      # preview: serve the folder, open _preview/blog/
python3 scripts/build_blog.py --publish a-working-title     # moves it, with its pictures, to blog/posts/
git add blog sitemap.xml && git commit -m "New post" && git push
```

- This repository is public. Anything in `blog/posts/` can be read on GitHub, so keep unfinished text in `blog/drafts/`, which Git ignores. Those drafts exist only on your computer.
- The first lines of a post, between the two `---`, hold its `title` and `summary` (both required), `tags`, and optionally `updated`, `cover`, `cover_alt` and `papers` (ids from `data/publications.json`, listed at the end of the post).
- **A post that explains a paper** has the line `explains: <paper id>`. The paper then appears in a box at the top of the post, and the paper's title on the home page and the publications page leads to the post.
- Drawings saved as `.svg` in `blog/images/` are placed into the page itself, so they stay sharp and use the page's font. On phones they can be moved sideways.
- Posts can contain headings, pictures with captions, tables, code in color, footnotes, boxes for side remarks, and maths between `$` or `$$`. Write `\$` for a dollar sign when two of them are on the same line.
- Three or more `##` headings give the post a table of contents. The reading time, the citation, the feed entry and the links to the neighboring posts are added automatically.
- To change a post, edit its file. To remove it, delete the file. A mistake in the first lines, a missing picture or an unknown paper id stops the build with an explanation, and the site stays as it was.

## Add a publication

Add one record at the top of `data/publications.json` (newest first) and push to `main`:

```json
{
  "id": "short-name",
  "title": "SHORT-NAME: Full Paper Title",
  "summary": "One plain sentence on what the paper does.",
  "year": 2027,
  "venue": "ICLR 2027",
  "kind": "conference",
  "status": "accepted",
  "authors": [{"name": "Kshitij Mishra", "first": true}, {"name": "Co-author Name"}],
  "url": null,
  "code": null
}
```

The **Rebuild publication pages** GitHub Action then regenerates `publications.html` and the CV from that record and commits them; GitHub Pages publishes the result about a minute later. Pull before your next local edit, since the Action adds that commit. To preview first, run `python3 scripts/build_publications.py` and `python3 scripts/build_cv.py` locally; the Action then finds nothing to change.

Everything on the publications page is computed from the records: the total, the conference/journal/workshop split, per-year counts, and one venue tag per venue with its paper count. A venue that appears for the first time gets its own tag automatically. The Action log and the local run print the resulting tags. A malformed record stops the build with a list of problems instead of publishing a broken page.

- `id`: lowercase letters, digits, and hyphens; it becomes the paper's anchor, e.g. `publications.html#probe`.
- `venue`: the exact venue as cited, e.g. `NeurIPS 2026`, `Findings of EMNLP 2026`, or a journal name. The tag is the venue without its year (`NeurIPS`); set `venueGroup` to choose a different tag, e.g. a journal abbreviation such as `IEEE TCSS`.
- `kind`: `conference`, `journal`, or `workshop`. `status`: `published` or `accepted`; accepted papers are marked "To appear" until you set them to `published`.
- A paper that is only on arXiv gets `"kind": "preprint"`, `"status": "preprint"` and a venue such as `Preprint, arXiv 2026`. Only the blog post that explains it uses the record: the paper box and the citation. The publications page, the home page and the CV leave it out until you change these three fields to the venue that accepted it.
- `first` marks the first listed author; `coFirst` marks explicitly documented equal contributions. Both default to false.
- Optional: `summary` (one plain sentence, shown under the title), `metadata` (journal volume and pages), `url` (paper link), `code` (repository link), `cvLabel` (a short journal name for the CV's left column, e.g. `Neurocomp.`), `cite` (what the official record adds to the citation, e.g. `{"pages": "89173--89192", "volume": "306", "publisher": "PMLR"}`).

A blog post that explains a paper ends with the citation of that paper, with all its authors, made from the same record.

Tags combine main-conference and Findings papers under the conference name and group IEEE Transactions journals under IEEE Txns.; IEEE SMC remains a separate conference. `VENUE_ORDER` at the top of `scripts/build_publications.py` sets the tag order; unlisted venues follow automatically. The website prints Kshitij Mishra in bold and an asterisk after authors who share first authorship. The CV uses the same records for its publication lists and counts. **Recent papers** on the home page shows the first eight records, so a new paper at the top of the file appears there by itself.

## Other edits

`scripts/PROFILE.md` explains how to edit the home page, the picture at the top and the shared menu. The patent entry is in `scripts/build_patents.py`. The **CV** link opens `assets/Kshitij_Mishra_CV.pdf`.

## Preview locally

From this directory:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000 in a browser. Check a narrow mobile viewport before publishing edits.

## Public content

The downloadable CV contains the public professional record. Work under review and unpublished technical details are excluded. The research section describes an evolving agenda.

The website has no analytics, advertising, contact-form backend, or embedded tracking widgets. Contact links open the visitor's email application or the linked professional profile.

## Moving to a new address

Keep relative asset paths. Update the canonical URL and Open Graph URL/image in `index.html`, and `SITE` in `scripts/build_blog.py`. Configure a custom domain in GitHub Pages settings before adding a `CNAME` file. Update links from the GitHub profile after the new address is live.
