# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Félix Prado's personal CV/portfolio site, served at `felixprado.com` (see `CNAME`) as a static site, presumably via GitHub Pages. There is no build step, package manager, linter, or test suite. Edit the files directly.

To preview, open `index.html` in a browser or run `python3 -m http.server` from the repo root. Use a server rather than `file://`, because `index.html` links to `./es/` as a directory.

## Structure

- `index.html`: English page, about 650 lines of hand-written HTML.
- `es/index.html`: Spanish page. It is a separate hand-written copy, not generated, and its **content is stale** (as of 2026-12 it still lists Solera as the current job and has no Mindcurv entry or the 2025 skills). It shares the same section ids and the shared `../styles.css`.
- `styles.css`: the only stylesheet, shared by both pages (`styles.css` from the English page, `../styles.css` from the Spanish one).
- `images/`, `files/`: static assets. The Spanish page references images with `../images/...`.
- Third-party libraries (Bootstrap 3.2, Font Awesome 4.7, jQuery 1.11, Lato) load from CDNs. Nothing is vendored.

Each page is a single-page layout with the sections `about`, `work-experience`, `skills`, `education`, `awards`, `volunteer-work` and `interests`. A floating nav built from those anchors uses the small inline script at the top of each page. The pages carry schema.org microdata (`itemscope`/`itemprop`).

## Things to know when editing

- **Keep the two languages in sync.** Any content change (a new job, skill, or education entry) must be made in both `index.html` and `es/index.html`. Neither is derived from the other.
- The CV PDF link points to the absolute URL `https://felixprado.com/files/FelixPrado_CV_en.pdf`. Only an English PDF exists, and the Spanish page links to the same file.
- Don't publish the phone number or Telegram on the site (removed on purpose). Own subdomains (`photos.`, `ideas.`, `quotes.`) and LinkedIn are the only social links. Use `https://` for all links.
- StatCounter uses the same project id (12451629) in both pages.
- Entries use emoji as inline decoration, for example the education flags and degree icons. Follow that style when adding entries.
- The git log shows content-only commits with short conventional-style messages (`feat:`, `ops:`).
