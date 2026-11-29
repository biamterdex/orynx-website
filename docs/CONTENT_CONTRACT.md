# Content contract: orynx-content-engine → orynxrobotics.com

This is what `biamterdex/orynx-content-engine` must produce for each article so the site stays valid.
The site repo is the source of truth: **always read the templates from this repo at publish time**, never from a cached copy,
so header, footer and SEO tags stay in step with the rest of the site.

Run `python3 tools/check_site.py` from the repo root before every commit. It must exit with code 0.

---

## 1. One article = one bilingual pair

Every article is published in **English and Arabic at the same time, in the same commit**. Never publish one language alone:
each page declares the other as its `hreflang` alternate, so a missing twin is a broken link and a failed check.

The Arabic text is written natively in Modern Standard Arabic, not translated word for word. Product names stay in Latin script
(`LeRobot`, `SO-101`, `Orynx Robotics`), digits stay Western (`2026`, not `٢٠٢٦`).

## 2. Paths and slugs

| What | Path |
|---|---|
| English article | `/insights/<slug>.html` |
| Arabic article | `/ar/insights/<slug>.html` |
| English card image | `/assets/cards/YYYY/MM/<slug>.en.jpg` |
| Arabic card image | `/assets/cards/YYYY/MM/<slug>.ar.jpg` |
| English list | `/insights/index.json` |
| Arabic list | `/ar/insights/index.json` |
| Sitemap | `/sitemap.xml` |

**Slug rules**

- Lowercase ASCII letters, digits and single hyphens: `^[a-z0-9]+(?:-[a-z0-9]+)*$`, at most 80 characters.
- Written in English, and **the same slug for both languages** (the Arabic page uses the English slug).
- Unique across the site. Never reused, never changed once published (it is the permanent URL).
- `sample-` is reserved for the template sample and must not be used.
- `index` is reserved.

`YYYY/MM` is the publication year and month in Muscat time (UTC+4), e.g. `2026/11`.

## 3. Templates and placeholders

Templates: `/templates/article.en.html` and `/templates/article.ar.html`.

Copy the template for each language and replace **every** placeholder. Do not change anything else in the file.
Placeholders are `{{UPPER_SNAKE_CASE}}`; a placeholder may appear several times, so replace all occurrences.
No `{{…}}` may remain in the output (the check fails).

| Placeholder | Content | Escaping | Example |
|---|---|---|---|
| `{{SLUG}}` | the slug (section 2) | none (it's ASCII) | `teaching-ai-with-real-robots` |
| `{{TITLE}}` | article title, plain text, ideally ≤ 60 characters | **HTML-escaped** | `Teaching AI with real robots` |
| `{{TITLE_JSON}}` | same title | **JSON string-escaped**, no surrounding quotes | `Teaching AI with \"real\" robots` |
| `{{DESCRIPTION}}` | 1–2 sentence summary, 120–160 characters, plain text | **HTML-escaped** | |
| `{{DESCRIPTION_JSON}}` | same description | **JSON string-escaped**, no quotes | |
| `{{CARD_IMAGE}}` | site-relative path of this language's card | none | `/assets/cards/2026/11/teaching-ai-with-real-robots.en.jpg` |
| `{{CARD_IMAGE_ALT}}` | alt text describing the card | **HTML-escaped** | |
| `{{PUBLISHED_ISO}}` | publication time, ISO 8601 with offset | none | `2026-11-29T09:00:00+04:00` |
| `{{MODIFIED_ISO}}` | last change, same format; equals `PUBLISHED_ISO` on first publish | none | |
| `{{PUBLISHED_DISPLAY}}` | human date (see below) | none | `29 November 2026` / `29 نوفمبر 2026` |
| `{{ROBOTS}}` | `index, follow` for real articles | none | `index, follow` |
| `{{BODY_HTML}}` | the article body (section 4) | HTML fragment | |
| `{{SOURCES_HTML}}` | `<li>` items for the sources list (section 5) | HTML fragment | |

**HTML-escaped** means `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`, `'` → `&#x27;`.
**JSON string-escaped** means the output of a JSON encoder without the outer quotes; also replace `</` with `<\/` so
the text can never close the `<script>` tag.

**Display dates**

- English: `D Month YYYY`, e.g. `29 November 2026`.
- Arabic: `D <month> YYYY` with Western digits and these month names:
  يناير، فبراير، مارس، أبريل، مايو، يونيو، يوليو، أغسطس، سبتمبر، أكتوبر، نوفمبر، ديسمبر.

What the template already contains, so the engine must not add it again: `<title>`, meta description, canonical,
hreflang `en` / `ar` / `x-default` (x-default = the English URL), Open Graph and Twitter tags (`og:image` = the card),
`article:published_time` / `article:modified_time`, JSON-LD `Article` and `BreadcrumbList`, the visible breadcrumb,
the site header and footer, and the fixed "About Orynx Robotics" block with the **Book a demo lesson** button.

## 4. `{{BODY_HTML}}` rules

- Starts at `<h2>`: the page `<h1>` is the title, so never use `<h1>` in the body.
- Allowed elements: `p h2 h3 ul ol li a strong em blockquote figure figcaption img table thead tbody tr th td code br`.
- Not allowed: `script`, `style`, `iframe`, `form`, inline `style="…"`, `on…=` event attributes, `class` attributes (`sample-banner` is reserved for the template sample).
- Internal links are root-relative and stay in the same language: `/education.html`, `/ar/education.html`, `/insights/<slug>.html`.
  Every internal link must resolve to an existing file.
- External links: `target="_blank" rel="noopener"`.
- Images in the body: under `/assets/cards/YYYY/MM/`, with `alt`, `width`, `height` and `loading="lazy"`.
- Arabic body: wrap a Latin phrase in `<bdi dir="ltr">…</bdi>` if it starts or ends a line or sits next to punctuation,
  so it doesn't break the right-to-left order.
- **Never invent facts.** Every statistic, quote or claim about a third party needs a source in section 5.
  No testimonials, client names, student numbers, prices, partnerships or accreditations. On the Ministry of Education,
  the strongest wording allowed is: "designed with the priorities of Oman's Ministry of Education AI framework in mind
  (responsible AI, digital literacy, teacher training)".
- **No photos of students**, ever, unless written consent from parents and the school is on file.

## 5. `{{SOURCES_HTML}}`

One `<li>` per source, in the order cited:

```html
            <li><a href="https://example.org/report" target="_blank" rel="noopener">Publisher: Title of the source (Year)</a></li>
```

In the Arabic page add `dir="ltr"` to the `<a>` when the source title is in a Latin-script language.
If an article has no sources, use a single `<li>` that says so (`No external sources.` / `لا توجد مصادر خارجية.`).

## 6. Images

| | Card (`og:image` and article header) | Images in the body |
|---|---|---|
| Size | exactly **1200 × 630** px | max 1600 px wide |
| Format | JPEG (progressive), sRGB | JPEG or WebP |
| Weight | ≤ 200 KB | ≤ 250 KB |
| Path | `/assets/cards/YYYY/MM/<slug>.<lang>.jpg` | `/assets/cards/YYYY/MM/<slug>-<n>.<ext>` |

- One card per language (the Arabic card carries Arabic text). Keep text away from the outer 60 px; social sites crop.
- Style: the site's look: sand background `#FAF7F2`, ink `#1C1E24`, terracotta `#B84A22`, gold `#C28E2B`,
  the Orynx emblem, `orynxrobotics.com`. The sample cards in `/assets/cards/2026/11/` show the layout.

## 7. Updating `index.json`

Each language has its own file. Format (UTF-8, 2-space indent):

```json
{
  "version": 1,
  "language": "en",
  "articles": [
    {
      "slug": "teaching-ai-with-real-robots",
      "title": "Teaching AI with real robots",
      "description": "Same text as the page's meta description.",
      "published": "2026-11-29T09:00:00+04:00",
      "modified": "2026-11-29T09:00:00+04:00",
      "path": "/insights/teaching-ai-with-real-robots.html",
      "image": "/assets/cards/2026/11/teaching-ai-with-real-robots.en.jpg",
      "image_alt": "Same as CARD_IMAGE_ALT, unescaped"
    }
  ]
}
```

- `title`, `description` and `image_alt` are **plain text** (not HTML-escaped). The page renders them safely.
- `path` must be exactly `/insights/<slug>.html` (or `/ar/insights/<slug>.html` in the Arabic file).
- Keep the array **sorted newest first** by `published`. Insert, don't append.
- One entry per slug. The same slugs must appear in both files.
- On an update, change `modified` (and the page's `{{MODIFIED_ISO}}`), keep `published`.
- `"sample": true` marks the template sample only; real articles leave it out.

The Insights pages and `/links.html` read these files in the browser: the newest entry becomes the "latest article" on `/links.html`.

## 8. Updating `sitemap.xml`

Add **two** `<url>` entries per article (one per language), each listing both alternates and `x-default`.
Insert them before `</urlset>`. Also set `<lastmod>` of `/insights/` and `/ar/insights/` to the publication date.

```xml
  <url>
    <loc>https://orynxrobotics.com/insights/teaching-ai-with-real-robots.html</loc>
    <lastmod>2026-11-29</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="https://orynxrobotics.com/insights/teaching-ai-with-real-robots.html"/>
    <xhtml:link rel="alternate" hreflang="ar" href="https://orynxrobotics.com/ar/insights/teaching-ai-with-real-robots.html"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://orynxrobotics.com/insights/teaching-ai-with-real-robots.html"/>
  </url>
  <url>
    <loc>https://orynxrobotics.com/ar/insights/teaching-ai-with-real-robots.html</loc>
    <lastmod>2026-11-29</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="https://orynxrobotics.com/insights/teaching-ai-with-real-robots.html"/>
    <xhtml:link rel="alternate" hreflang="ar" href="https://orynxrobotics.com/ar/insights/teaching-ai-with-real-robots.html"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://orynxrobotics.com/insights/teaching-ai-with-real-robots.html"/>
  </url>
```

`<lastmod>` is a date (`YYYY-MM-DD`). Do not add `noindex` pages to the sitemap.

## 9. Validation (must pass before commit)

`python3 tools/check_site.py` checks all of this; the engine may also implement it itself.

1. **Required tags** on each article: `<title>`, meta description, canonical, hreflang `en` + `ar` + `x-default`,
   `og:title`, `og:description`, `og:url`, `og:type=article`, `og:image` (file exists), `twitter:card`, `twitter:image`,
   `article:published_time`, `robots`, JSON-LD `Article` and `BreadcrumbList` that parse, visible breadcrumb.
2. **No leftover placeholders** (`{{…}}`).
3. **Internal links resolve**: every root-relative `href`/`src` points to an existing file; `#anchors` exist on the target.
4. **The hreflang pair exists**: both pages exist and each points to the other and to itself.
5. **index.json**: parses, required fields present, `path` and `image` exist, sorted newest first, same slugs in both languages.
6. **sitemap.xml**: parses, every `<loc>` and alternate exists, every indexable page is listed.
7. Titles and meta descriptions are unique across the site.
8. Slug matches the rule in section 2.

## 10. Commit and deploy

- One commit per article pair: `insights: add <slug>` (or `insights: update <slug>`).
- The commit contains: both HTML pages, both cards (plus any body images), both `index.json` files, `sitemap.xml`.
- GitHub Pages deploys `main` automatically. Pushing is publishing.

## 11. Before launch: remove the sample

The template sample must be removed before the site goes live:

- `/insights/sample-what-is-the-so-101-robot-arm.html`
- `/ar/insights/sample-what-is-the-so-101-robot-arm.html`
- `/assets/cards/2026/11/sample-what-is-the-so-101-robot-arm.en.jpg` and `.ar.jpg`
- its entry in `/insights/index.json` and `/ar/insights/index.json` (leave `"articles": []` if nothing else is published)

The sample pages are `noindex` and not in the sitemap. `tools/check_site.py` warns while the sample is still listed.
