# orynxrobotics.com v2: Brief for Claude Code

*Written 29 November 2026. Save it in the website repo as `docs/WEBSITE_BRIEF.md`.*

## 1. Context

Orynx Robotics (Mohamed Karim Ziadi Investment S.O.C, Muscat, Oman) has a static site on GitHub Pages, served from this repo.

### What the site has today
- **English only.** One long homepage written for industrial buyers.
- **Homepage sections:** hero; industrial automation and systems integration; autonomous mobility and R&D; Physical AI; Maha Bot; engineering pedigree; vibration isolation; discovery call and booking (Google Calendar appointment page plus WhatsApp); footer.
- **Other pages:** `privacy.html` and `terms.html`.
- **Broken menu links:** the anchors `#showcase` and `#architecture` don't point to any labelled section.

### The new business focus
The first revenue line is **robotics and AI education** for private schools, universities and CSR sponsors in Oman, then the wider Gulf.

### The content pipeline
A separate repo (`biamterdex/orynx-content-engine`) will publish bilingual articles into this site automatically:
- English: `/insights/<slug>.html`
- Arabic: `/ar/insights/<slug>.html`
- Card images: `/assets/cards/YYYY/MM/`

This site has to provide the templates and structure that pipeline relies on.

## 2. Goals
1. Add an **Education** offer that a school principal can understand in 30 seconds and act on ("Book a demo lesson").
2. Add **Arabic** (right-to-left) for every page aimed at parents and schools.
3. Add an **Insights** section and a documented article template for the content engine.
4. Fix the navigation, SEO and broken anchors, and keep the industrial content intact.

## 3. Hard rules
- **Keep the stack:** plain HTML, CSS and JS, no framework, no build step, nothing paid.
- **Keep the brand:** the current look (colours, fonts, logo, tone). New pages must look like they belong to the same site.
- **Never invent facts.** No testimonials, client logos, student numbers, prices, partnerships, accreditations or "aligned with the Ministry" claims.
  - If a section needs something that doesn't exist yet, leave it out, or put an HTML comment `<!-- TODO: ... -->` that is never visible on the page.
  - Founder credentials: use only what the current site already says.
  - Ministry wording: "designed with the priorities of Oman's Ministry of Education AI framework in mind (responsible AI, digital literacy, teacher training)" is the strongest claim allowed.
- **Child privacy:** no photos of students. The FAQ must say Orynx never publishes images of students without written consent from parents and the school.
- **Arabic:** native Modern Standard Arabic, not a word-for-word translation of the English.
  - Use `dir="rtl" lang="ar"` and CSS logical properties (`margin-inline-start` and similar).
  - Use a good Arabic web font, such as IBM Plex Sans Arabic or Noto Kufi Arabic, either hosted in the repo or from Google Fonts, and say which.
  - Product names stay in Latin script, and digits stay Western.
  - The founder will review every Arabic text, so mark anything you're unsure of.
- **Mobile first,** accessible (contrast, alt text, keyboard navigation) and fast (compressed images, `loading="lazy"`, no heavy libraries).
- **Don't break existing pages, links or the booking and WhatsApp buttons.**
- **Don't push** until the founder has previewed locally with `python3 -m http.server`. GitHub Pages deploys from `main`.

## 4. What to build

### 4.1 Education page: `/education.html` and `/ar/education.html`

**Audience:** private school leaders, STEM coordinators, university labs, CSR sponsors.

**Sections:**
1. **Hero:** one sentence on hands-on robotics and AI education in Arabic and English, built on real robots. Main button: **Book a demo lesson** (`احجزوا حصة تجريبية`). Second button: WhatsApp.
2. **Why now:** a short neutral paragraph saying that schools in Oman and the Gulf are adding AI to education. No statistics on the page; the content engine handles sourced facts.
3. **Programs**, as cards:
   - Workshops and after-school robotics clubs
   - Teacher training (professional development)
   - Competition and Olympiad coaching
   - Lab kits: LeRobot-based robot arms (SO-101) plus an Arabic-speaking desktop robot, marked "coming soon"
   - A bilingual curriculum (Arabic and English)
4. **How it works:** free demo lesson → one-term pilot → full program.
5. **Why Orynx:** real robotics engineering experience, with founder credentials exactly as on the current site; Arabic-first; based in Muscat; uses the same open-source tools (Hugging Face LeRobot) as research labs.
6. **FAQ:**
   - Age groups
   - Language of teaching (Arabic and/or English)
   - What equipment the school needs
   - Safety
   - Privacy and photo consent
   - Pricing: on request after the demo lesson
7. **Final call to action:**
   - The existing Google Calendar booking link
   - A WhatsApp link with a pre-filled message in the page's language. Arabic: «مرحباً، أود حجز حصة تجريبية في الروبوتات والذكاء الاصطناعي لمدرستنا.» English: "Hello, I'd like to book a robotics & AI demo lesson for our school."
   - Email

### 4.2 Arabic homepage: `/ar/index.html`
- Lead with **education**, then a short summary of the industrial and R&D work, with links to the English sections for technical detail.
- Don't translate all the industrial engineering detail. Arabic visitors are mostly parents and schools.

### 4.3 Insights section
- **Index pages:** `/insights/index.html` and `/ar/insights/index.html`, listing articles newest first, built from a simple JSON file (`/insights/index.json` and `/ar/insights/index.json`) that the content engine updates.
- **Article templates:** `/templates/article.en.html` and `/templates/article.ar.html`, each containing:
  - `<title>` and meta description
  - A canonical link
  - hreflang links to the other language's version, plus `x-default`
  - Open Graph and Twitter tags (`og:image` = the card)
  - `article:published_time`
  - JSON-LD `Article`
  - A breadcrumb
  - A placeholder for the body
  - Sources
  - A fixed footer: a 2–3 sentence "About Orynx Robotics" block plus a **Book a demo lesson** button linking to the Education page in the same language
- **The contract:** write `docs/CONTENT_CONTRACT.md` describing exactly what the content engine must produce:
  - Paths and slug rules
  - Template placeholders
  - Required meta fields
  - Image sizes and paths
  - How to update `index.json` and `sitemap.xml`
  - Validation rules: required tags, internal links resolve, the hreflang pair exists
- Include **one sample article** in both languages (clearly a sample, `noindex`), so the templates can be checked visually. Remove it before launch.

### 4.4 Link-in-bio page: `/links.html`
A simple mobile page in both languages for the Instagram and TikTok bio link, with:
- The latest article (read from `insights/index.json`)
- The Education page
- Book a demo lesson
- WhatsApp
- LinkedIn

### 4.5 Navigation, SEO and fixes
- **Menu:** add **Education** and **Insights** to the top menu, plus a language switcher (EN / عربي) that links to the same page in the other language.
- **Broken anchors:** fix `#showcase` and `#architecture`, either by pointing them at the right sections or removing them.
- **`sitemap.xml`** with hreflang alternates, plus a `robots.txt` that references it.
- **Unique titles and meta descriptions** for every page.
- **Open Graph images** for every page.
- **JSON-LD:** `Organization` on the home pages, with the name, the address and phone number from the current footer, the logo, and the LinkedIn and Instagram links. Use `EducationalOrganization` or `Service` markup on the Education page, whichever is correct.
- **`privacy.html`:** if you add anything that collects data, such as analytics, update the privacy policy. Propose it first; don't add it yet.

### 4.6 Optional, propose but don't build yet
- A printable bilingual Education one-pager (an HTML page with print CSS, saved as a PDF from the browser) for emailing to schools.
- Free, privacy-friendly analytics to count clicks on "Book a demo lesson" and WhatsApp. Compare the options and their privacy-policy impact.

## 5. Build order (stop after step 0)
0. **Audit:** how the repo is structured, how the CSS and JS are organised, the assets, how GitHub Pages is configured, and what to reuse. Propose the file layout and the navigation, and list your questions. **Stop for approval.**
1. Shared layout pieces: header and navigation with the language switcher, footer, Arabic font and right-to-left styles, and the anchor fixes.
2. The Education page in English, then Arabic.
3. The Arabic homepage.
4. The Insights index pages, the article templates, `CONTENT_CONTRACT.md` and the sample article.
5. `links.html`.
6. SEO: sitemap, robots.txt, meta tags, Open Graph, JSON-LD.
7. Final check: every link resolves, both languages are paired, HTML validates, Lighthouse scores on mobile, and screenshots of the key pages at mobile and desktop width.

**After each step:**
- Commit, but don't push.
- Write a report of 5 lines or fewer.
- List the Arabic text added for the founder to review.
- Give the local preview command.
