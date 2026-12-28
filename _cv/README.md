# CV generator

Generates `files/FelixPrado_CV_en.pdf` (2 pages, A4) with ReportLab.

This folder starts with `_` on purpose: GitHub Pages (Jekyll) does not publish it, so the script, fonts and photo stay out of the public site.

```bash
python3 -m venv .venv && .venv/bin/pip install -r _cv/requirements.txt
.venv/bin/python _cv/build_cv.py files/FelixPrado_CV_en.pdf
```

- Content: edit the texts in `build_cv.py` (each job is one `entry(...)` call).
- Fonts in `fonts/` (Carlito and DejaVu Sans Mono, free licences). Photo: `assets/photo_circle.png`.
- After changing content, check that the PDF is still 2 pages (`pdfinfo files/FelixPrado_CV_en.pdf`).
- Keep the figures in sync with the website (`index.html` and `es/index.html`).
