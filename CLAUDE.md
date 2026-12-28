# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Félix Prado's personal CV/portfolio site, served at `felixprado.com` (see `CNAME`) as a static site, presumably via GitHub Pages. There is no build step, package manager, linter, or test suite. Edit the files directly.

To preview, open `index.html` in a browser or run `python3 -m http.server` from the repo root. Use a server rather than `file://`, because `index.html` links to `./es/` as a directory.

## Structure

- `index.html`: English page, about 650 lines of hand-written HTML.
- `es/index.html`: Spanish page. It is a separate hand-written copy, not generated. Since the 2026-12 content refresh it mirrors the English page exactly (same ids, same number of entries and chips).
- `styles.css`: the only stylesheet, shared by both pages (`styles.css` from the English page, `../styles.css` from the Spanish one).
- `images/`, `files/`: static assets. The Spanish page references images with `../images/...`.
- Third-party libraries (Bootstrap 3.2, Font Awesome 4.7, jQuery 1.11, Lato) load from CDNs. Nothing is vendored.

Each page is a single-page layout with the sections `about` (profile), `work-experience`, `skills` (grouped by category, no level bars), `certifications`, `education` and `community`. A floating nav built from those anchors uses the small inline script at the top of each page. The pages carry schema.org microdata (`itemscope`/`itemprop`).

## Things to know when editing

- **Always keep the two languages aligned.** Every change, whether content, structure, links, metadata or styling hooks, must be applied to both `index.html` and `es/index.html` in the same batch, without being asked. Neither is derived from the other. Before finishing, check that both pages still have the same section ids and the same number of entries and chips.
- The CV PDF link points to the absolute URL `https://felixprado.com/files/FelixPrado_CV_en.pdf`. Only an English PDF exists, and the Spanish page links to the same file.
- Mindcurv's "Acquired by Accenture Song in 2025" note sits to the right of the company name, not in the subtitle line.
- Don't publish the phone number or Telegram on the site (removed on purpose). Own subdomains (`photos.`, `ideas.`, `quotes.`) and LinkedIn are the only social links. Use `https://` for all links.
- StatCounter uses the same project id (12451629) in both pages.
- **The CV (`files/FelixPrado_CV_en.pdf`) is the main reference for content, not gospel.** Keep job titles, dates and figures consistent with it by default, but the owner has said the site may deviate when something reads better or is more accurate; suggest improvements to the CV wording too. Known deviation: the site says **4 engineers led** (profile stat and Mindcurv bullet "team of 4 engineers") where the PDF still says 6; the PDF cannot be edited in place (ReportLab output, source script not in the repo), so it needs regenerating. When the site and the CV differ, point it out so the PDF can be updated.
- The impact figures (`.impact`) belong to the Mindcurv entry, not to the profile: they are results of that role. Keep them there in both languages.
- **CV PDF is generated**: the source is `_cv/build_cv.py` (see `_cv/README.md`). To change the CV, edit that script and regenerate `files/FelixPrado_CV_en.pdf`, then keep website figures and wording in sync. The `_cv/` folder is not published by GitHub Pages. `files/cv-generator.zip` is only a local transfer copy and is git-ignored.
- Entries use emoji as inline decoration, for example the education flags and degree icons. Follow that style when adding entries.
- The git log shows content-only commits with short conventional-style messages (`feat:`, `ops:`).
