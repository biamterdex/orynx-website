# Proposals (brief §4.6): not built yet

Both items below are proposals only. Nothing has been added to the site.

## 1. Click analytics for "Book a demo lesson" and WhatsApp

Goal: count clicks on the booking and WhatsApp buttons (per page, per language) without cookies and without
collecting personal data.

| | **GoatCounter** (recommended) | Cloudflare Web Analytics | Self-hosted Umami / Plausible |
|---|---|---|---|
| Cost | Free for non-commercial use, donation suggested; check the current terms for a company site | Free | Free software, but needs a server (breaks "nothing paid") |
| Cookies | None | None | None |
| Personal data | No IP stored; a daily hash for unique visits | IP used for the request, not stored per Cloudflare | You control it |
| Click events | Yes: `data-goatcounter-click` on the buttons, no extra code | Page views only on the free beacon; click events are not supported | Yes |
| Script weight | ~3.5 KB | ~6 KB | ~2 KB |
| Cookie banner needed | No | No | No |

**Recommendation:** GoatCounter. It is the only free hosted option that counts button clicks out of the box.
If the commercial-use terms don't fit, fall back to Cloudflare Web Analytics for page views only.

**How it would be added:** one `<script data-goatcounter="https://orynx.goatcounter.com/count" async src="//gc.zgo.at/count.js">`
line in each page, and `data-goatcounter-click="book-demo-en"` (etc.) on the booking and WhatsApp buttons.
The content templates would get the same line.

**Privacy policy impact:** section 5 of `privacy.html` currently says the site uses no analytics and sends no data
to third parties. Before enabling analytics, replace it with:

> This website counts page views and clicks on the booking and WhatsApp buttons with GoatCounter, a privacy-friendly
> analytics service. It sets no cookies and does not store your IP address or any information that identifies you.
> The counts are used only to see which pages are useful.

## 2. Printable bilingual Education one-pager

A single page, `/education-print.html` (`noindex`), laid out for A4 with `@media print` CSS:

- Front (English) / back (Arabic), or two columns on one side.
- Content reused from the Education page: the hero sentence, the five programs, the three steps, the founder
  line and credentials, the privacy promise, and contacts (phone/WhatsApp, email, website, a QR code to
  `/education.html#book` drawn as inline SVG, no external service).
- No prices, no logos of schools, no statistics (same rules as the site).
- Saved as PDF from the browser (Print → Save as PDF) for emailing to schools.

Estimated effort: half a day, including the founder's review of the Arabic side.
