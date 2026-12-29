# felixprado.com

Personal CV and portfolio of Félix Prado, in English and Spanish. A static site served at <https://felixprado.com> from GitHub Pages: hand-written HTML and one stylesheet, no build step, no framework, and no JavaScript beyond two tiny inline scripts that remember and apply the language choice (a first visit from a Spanish browser goes to `/es/`).

## Preview

```sh
python3 -m http.server
```

Open <http://localhost:8000>. Use a server rather than `file://`, because the English page links to `./es/` as a directory.

## Structure

| Path | What it is |
|---|---|
| `index.html` | English page: profile, skills, experience (with three highlighted stories), certifications, education, beyond work, contact |
| `es/index.html` | Spanish page, a separate hand-written copy that mirrors the English one |
| `styles.css` | The only stylesheet, shared by both pages, with an automatic dark palette |
| `fonts/` | Self-hosted Inter (latin subset) |
| `images/` | Avatar, favicon fallback and the share image used for Open Graph |
| `favicon.svg`, `robots.txt`, `sitemap.xml` | Icon and SEO files |
| `files/FelixPrado_CV_en.pdf` | The CV, generated (see below) |
| `_cv/` | Source of the CV PDF. The leading underscore keeps it out of the published site |
| `_config.yml` | Keeps `README.md` and `CLAUDE.md` out of the published site |

## Keep both languages aligned

Every change to content, structure, links, metadata or styling hooks goes into both `index.html` and `es/index.html` in the same commit. They must keep the same section ids and the same number of entries and chips. CI checks this.

## The CV PDF

The PDF is built with ReportLab from `_cv/build_cv.py`; see `_cv/README.md`. To change it, edit the script and regenerate `files/FelixPrado_CV_en.pdf`, then keep the website wording and figures in sync. The CV must stay at exactly two pages.

## Checks

`.github/workflows/checks.yml` runs on pull requests, on pushes to `master` and every Monday:

- **HTML:** validation with the Nu validator, plus the EN/ES parity check.
- **Links:** lychee over both pages, so dead external links show up.
- **Lighthouse:** performance, accessibility and SEO thresholds from `.lighthouserc.json`.

## Analytics

[GoatCounter](https://www.goatcounter.com) (cookie-less, no consent banner), one script in each page.
