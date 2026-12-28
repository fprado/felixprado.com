# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Félix Prado's personal CV/portfolio site, served at `felixprado.com` (see `CNAME`) as a static site, presumably via GitHub Pages. There is no build step, package manager, linter, or test suite. Edit the files directly.

To preview, open `index.html` in a browser or run `python3 -m http.server` from the repo root. Use a server rather than `file://`, because `index.html` links to `./es/` as a directory.

## Structure

- `index.html`: English page, about 650 lines of hand-written HTML.
- `es/index.html`: Spanish page, about 1400 lines. It is a full separate copy, not generated. Its section structure matches the English page, but the markup is formatted differently, so line numbers don't line up.
- `styles.css`: the only stylesheet, shared by both pages. The English page loads it as `styles.css` and the Spanish page presumably as `../styles.css`.
- `images/`, `files/`: static assets. The Spanish page references images with `../images/...`.
- Third-party libraries (Bootstrap 3.2, Font Awesome 4.7, jQuery 1.11, Lato) load from CDNs. Nothing is vendored.

Each page is a single-page layout with the sections `about`, `work-experience`, `skills`, `education`, `awards`, `volunteer-work` and `interests`. A floating nav built from those anchors uses the small inline script at the top of each page. The pages carry schema.org microdata (`itemscope`/`itemprop`).

## Things to know when editing

- **Keep the two languages in sync.** Any content change (a new job, skill, or education entry) must be made in both `index.html` and `es/index.html`. Neither is derived from the other.
- The CV PDF link points to the absolute URL `http://felixprado.com/files/FelixPrado_CV_en.pdf`. Only an English PDF exists, and the Spanish page links to the same file.
- Existing markup has typos, such as `class="""clear-margin-sm"` and `href="""https://..."` with tripled quotes in the work-experience links. The StatCounter snippet at the bottom is also malformed. Browsers tolerate these. Don't copy the patterns into new markup, and fix them only if asked.
- Entries use emoji as inline decoration, for example the education flags and degree icons. Follow that style when adding entries.
- The git log shows content-only commits with short conventional-style messages (`feat:`, `ops:`).
