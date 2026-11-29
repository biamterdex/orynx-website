# tools/

Development helpers. Nothing here is needed to serve the site (it stays plain HTML/CSS/JS, no build step).

## `check_site.py`: run before every commit

```sh
python3 tools/check_site.py
```

Standard library only. Checks internal links and anchors, hreflang pairs, required meta tags, JSON-LD,
`insights/index.json` and `ar/insights/index.json`, and `sitemap.xml`. Exit code 0 means OK.
See `docs/CONTENT_CONTRACT.md` for what the content engine must produce.

## `make_card.py`: Open Graph images and article cards (1200×630)

Needs Pillow with libraqm (for Arabic shaping) and three OFL fonts in `tools/fonts/` (not committed):

```sh
mkdir -p tools/fonts
curl -L -o tools/fonts/Inter "https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf"
curl -L -o tools/fonts/IBMPlexSansArabic-Bold.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsansarabic/IBMPlexSansArabic-Bold.ttf
curl -L -o tools/fonts/IBMPlexSansArabic-Regular.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsansarabic/IBMPlexSansArabic-Regular.ttf
```

Then, from the repo root:

```sh
python3 tools/make_card.py '[["assets/og/insights-ar.jpg", "ar", "المقالات", "عنوان البطاقة", "سطر فرعي اختياري"]]'
```

The emblem is cut from `assets/logo-banner.jpeg` (the logo source; its bottom-right corner has a small
watermark, which the crop leaves out).
