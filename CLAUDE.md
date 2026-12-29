# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Félix Prado's personal CV/portfolio site, served at `felixprado.com` (see `CNAME`) as a static site, presumably via GitHub Pages. There is no build step, package manager, linter, or test suite. Edit the files directly.

To preview, open `index.html` in a browser or run `python3 -m http.server` from the repo root. Use a server rather than `file://`, because `index.html` links to `./es/` as a directory.

## Structure

- `index.html`: English page, hand-written semantic HTML. A single page: hero, `about`, `skills`, `work-experience`, `certifications`, `education`, `community`.
- `es/index.html`: Spanish page. It is a separate hand-written copy, not generated, and mirrors the English page exactly (same ids, same number of entries, chips and `<details>`).
- `styles.css`: the only stylesheet, shared by both pages (referenced as `/styles.css`; site-internal links, images and fonts use root-relative paths). Plain CSS with custom properties at the top (`--bg`, `--text`, `--muted`, `--line`, `--accent`) and an automatic dark palette via `prefers-color-scheme`. Single reading column (`--measure`), sticky header, no JavaScript.
- `favicon.svg` (monogram "FP", follows the colour scheme), `images/apple-touch-icon.png`, `images/og-image.jpg` (1200x630 share card, same for both languages; regenerate it if the title or tagline changes), `robots.txt`, `sitemap.xml` (lists both pages with hreflang; update it if pages are added).
- `.github/workflows/checks.yml` + `.lighthouserc.json`: CI on PRs/pushes and weekly. Jobs: HTML validation (vnu), EN/ES parity (ids, `<li>`, `<article>`, chips), link check (lychee) and Lighthouse (performance/a11y/SEO thresholds). The avatar `images/felixprado.jpg` is 224x224 (2x of the 112 px it is shown at); keep it small.
- `images/`, `files/`: static assets. The Spanish page references images with `../images/...`.
- No frameworks, icon fonts or scripts of our own (Bootstrap, jQuery and Font Awesome were removed in the 2026-12 redesign). The Inter font is self-hosted (`fonts/inter-latin.woff2`, latin subset, variable weight, declared in `styles.css` and preloaded in both pages). The only third-party resource is the cookie-less GoatCounter script (`felixprado.goatcounter.com`, same snippet in both pages).

**Highlights** (inside the Mindcurv entry): case studies are written in generalised terms. Never name the client, the internal platform, repositories, hosts, colleagues or tool names that identify them; figures are rounded and must be backed by sources (the "more than 50% faster" figure and PACT were removed because nothing supported them; do not re-add them). Order inside the entry: impact figures, one bullet list, the stack line, then the Highlights block (`div.highlights`, set apart by a thin accent rule on the left; keep the bullets together and do not interleave them with the cases). Each case is a `div.mini-case` (title and two-line summary) with a `<details class="story">` that holds the full story and a flow strip; they live inside the current role because all three are that job's work, so do not add a separate portfolio section that would repeat it. Older jobs are folded in one `<details class="earlier">` under the Mindcurv entry (no JavaScript). Skills come right after the profile; the four tagline themes stay in the hero because the profile is deliberately transversal, so do not replace them with a single slogan.

Each page is a single-page layout with the sections `about` (profile), `work-experience`, `skills` (grouped by category, no level bars), `certifications`, `education` and `community`. The sticky header links to those anchors and to the other language. Page structure: `header.site-header`, then `main` with `.hero`, then one `section.section` per id. Jobs and education use `article.entry` (dates in `.entry-dates`, content in `.entry-body`, `.bullets`, `.stack` with one `span.s` per technology); skills are a `dl.skills`; impact figures are `ul.impact`. The pages carry schema.org microdata (`itemscope`/`itemprop`).

## Things to know when editing

- **Always keep the two languages aligned.** Every change, whether content, structure, links, metadata or styling hooks, must be applied to both `index.html` and `es/index.html` in the same batch, without being asked. Neither is derived from the other. Before finishing, check that both pages still have the same section ids and the same number of entries and chips.
- The CV PDF link points to the absolute URL `https://felixprado.com/files/FelixPrado_CV_en.pdf`. Only an English PDF exists, and the Spanish page links to the same file.
- Mindcurv's "Acquired by Accenture Song in 2025" note sits to the right of the company name, not in the subtitle line.
- Don't publish the phone number or Telegram on the site (removed on purpose). Own subdomains (`photos.`, `ideas.`, `quotes.`) and LinkedIn are the only social links. Past employers, universities, papers and talks are deliberately not linked (the links added nothing and rotted); no employer is linked, not even the current one (Mindcurv). Do not re-add them. Use `https://` for all links.
- **The CV (`files/FelixPrado_CV_en.pdf`) is the main reference for content, not gospel.** Keep job titles, dates and figures consistent with it by default, but the owner has said the site may deviate when something reads better or is more accurate; suggest improvements to the CV wording too. Known deviation: the site says **4 engineers led** (profile stat and Mindcurv bullet "team of 4 engineers") where the PDF still says 6; the PDF cannot be edited in place (ReportLab output, source script not in the repo), so it needs regenerating. When the site and the CV differ, point it out so the PDF can be updated.
- The impact figures (`.impact`) belong to the Mindcurv entry, not to the profile: they are results of that role. Keep them there in both languages.
- **CV PDF is generated**: the source is `_cv/build_cv.py` (see `_cv/README.md`). To change the CV, edit that script and regenerate `files/FelixPrado_CV_en.pdf`, then keep website figures and wording in sync. The `_cv/` folder is not published by GitHub Pages. `files/cv-generator.zip` is only a local transfer copy and is git-ignored.
- Entries use emoji as inline decoration, for example the education flags and degree icons. Follow that style when adding entries, but keep it light: the design is meant to feel calm (the stack line and section headings carry no emoji).
- **Design intent: minimalism, serenity, clarity.** One accent colour, generous spacing, no boxes or badges (the only pill is the "In progress" tag). Keep the tagline as one independent theme per line (`ul.tagline`, no pairing) and keep each stack item unbreakable so lines never wrap awkwardly. Check changes in light and dark mode and at ~500 px width.
- The git log shows content-only commits with short conventional-style messages (`feat:`, `ops:`).
