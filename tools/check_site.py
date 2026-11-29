#!/usr/bin/env python3
"""Static checks for orynxrobotics.com. Standard library only.

Usage (from the repo root):   python3 tools/check_site.py
Exit code 0 = all good, 1 = errors found. Warnings never fail the run.

Checks:
  * every internal href/src resolves to a file (and #anchors to an id on that page)
  * hreflang alternates point to existing pages that link back (pairs)
  * every page: <title>, meta description, canonical, og:image; titles/descriptions unique
  * JSON-LD blocks parse
  * articles (/insights/<slug>.html, /ar/insights/<slug>.html): all required tags,
    Article JSON-LD, breadcrumb, no leftover {{PLACEHOLDERS}}, card image exists
  * insights/index.json + ar/insights/index.json: schema, files exist, EN/AR pairs
  * sitemap.xml: every <loc> and xhtml:link resolves; every indexable page is listed
"""
import json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import xml.etree.ElementTree as ET

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = "https://orynxrobotics.com"
SKIP_DIRS = {".git", "templates", "node_modules", "docs", "tools"}
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
errors, warnings = [], []
def err(m): errors.append(m)
def warn(m): warnings.append(m)

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.meta, self.linkrels, self.jsonld = [], set(), {}, [], []
        self.title, self._in_title, self._in_ld, self._buf = None, False, False, ""
        self.html_attrs, self.has_breadcrumb = {}, False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a: self.ids.add(a["id"])
        if tag == "html": self.html_attrs = a
        if tag == "title": self._in_title, self._buf = True, ""
        if tag == "meta":
            k = a.get("name") or a.get("property")
            if k: self.meta[k] = a.get("content", "")
        if tag == "link": self.linkrels.append(a)
        if tag == "script" and a.get("type") == "application/ld+json": self._in_ld, self._buf = True, ""
        if tag == "nav" and "breadcrumb" in (a.get("class") or ""): self.has_breadcrumb = True
        for attr in ("href", "src"):
            if attr in a and tag not in ("link",) or (tag == "link" and attr == "href" and a.get("rel") in ("stylesheet", "icon", "manifest", "apple-touch-icon", "preload")):
                if attr in a: self.links.append((tag, a[attr]))
        if tag == "source" and "srcset" in a: self.links.append((tag, a["srcset"].split()[0]))
    def handle_endtag(self, tag):
        if tag == "title" and self._in_title: self.title, self._in_title = self._buf.strip(), False
        if tag == "script" and self._in_ld: self.jsonld.append(self._buf); self._in_ld = False
    def handle_data(self, d):
        if self._in_title or self._in_ld: self._buf += d

def site_path(fs_path):
    rel = "/" + os.path.relpath(fs_path, ROOT).replace(os.sep, "/")
    return rel[: -len("index.html")] if rel.endswith("/index.html") else rel

def resolve(url_path):
    """site path -> filesystem path or None"""
    p = unquote(url_path)
    fp = os.path.join(ROOT, p.lstrip("/"))
    if p.endswith("/") or os.path.isdir(fp): fp = os.path.join(fp, "index.html")
    return fp if os.path.isfile(fp) else None

pages = {}
for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
    for f in files:
        if f.endswith(".html"):
            fp = os.path.join(d, f); p = Page()
            p.feed(open(fp, encoding="utf-8").read()); pages[site_path(fp)] = (fp, p)

def is_article(sp): return re.match(r"^/(ar/)?insights/[^/]+\.html$", sp) is not None
def indexable(p): return "noindex" not in p.meta.get("robots", "")

titles, descs = {}, {}
for sp, (fp, p) in sorted(pages.items()):
    raw = open(fp, encoding="utf-8").read()
    if "{{" in raw and re.search(r"\{\{[A-Z_]+\}\}", raw): err(f"{sp}: leftover template placeholder")
    if not p.title: err(f"{sp}: missing <title>")
    if not p.meta.get("description"): err(f"{sp}: missing meta description")
    canon = [l.get("href") for l in p.linkrels if l.get("rel") == "canonical"]
    if not canon: err(f"{sp}: missing canonical")
    if not p.meta.get("og:image"): err(f"{sp}: missing og:image")
    else:
        u = urlparse(p.meta["og:image"])
        if u.netloc.endswith("orynxrobotics.com") and not resolve(u.path): err(f"{sp}: og:image not found: {u.path}")
    if indexable(p):
        titles.setdefault(p.title, []).append(sp); descs.setdefault(p.meta.get("description"), []).append(sp)
    for blk in p.jsonld:
        try: json.loads(blk)
        except Exception as e: err(f"{sp}: JSON-LD does not parse ({e})")
    # internal links
    for tag, url in p.links:
        if url.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:")) or url == "":
            continue
        u = urlparse(url)
        if not u.path:  # same-page anchor
            if u.fragment and u.fragment not in p.ids: err(f"{sp}: anchor #{u.fragment} not found on page")
            continue
        target = u.path if u.path.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(sp), u.path))
        tf = resolve(target)
        if not tf: err(f"{sp}: broken link {url}"); continue
        if u.fragment and tf.endswith(".html"):
            tsp = site_path(tf)
            if tsp in pages and u.fragment not in pages[tsp][1].ids: err(f"{sp}: anchor {url} not found")
    # hreflang pairs
    alts = {l.get("hreflang"): l.get("href") for l in p.linkrels if l.get("rel") == "alternate" and l.get("hreflang")}
    if alts:
        for need in ("en", "ar", "x-default"):
            if need not in alts: err(f"{sp}: hreflang {need} missing")
        me = SITE + sp
        lang = p.html_attrs.get("lang")
        if alts.get(lang) != me: err(f"{sp}: hreflang {lang} should point to itself ({me})")
        for hl, href in alts.items():
            tp = urlparse(href).path
            if not resolve(tp): err(f"{sp}: hreflang {hl} target missing: {href}"); continue
            tsp = site_path(resolve(tp))
            back = {l.get("hreflang"): l.get("href") for l in pages[tsp][1].linkrels if l.get("rel") == "alternate"}
            if hl in ("en", "ar") and back.get(lang) != me: err(f"{sp}: {tsp} does not link back with hreflang {lang}")
    if p.html_attrs.get("lang") == "ar" and p.html_attrs.get("dir") != "rtl": err(f"{sp}: Arabic page without dir=rtl")
    # articles
    if is_article(sp) and not sp.endswith("/index.html"):
        slug = os.path.basename(sp)[:-5]
        if not SLUG_RE.match(slug): err(f"{sp}: slug does not match {SLUG_RE.pattern}")
        for m in ("og:title", "og:description", "og:url", "og:type", "twitter:card", "twitter:image", "article:published_time", "robots"):
            if not p.meta.get(m): err(f"{sp}: missing meta {m}")
        if p.meta.get("og:type") != "article": err(f"{sp}: og:type must be article")
        if not p.has_breadcrumb: err(f"{sp}: missing breadcrumb nav")
        types = []
        for blk in p.jsonld:
            try: types.append(json.loads(blk).get("@type"))
            except Exception: pass
        if "Article" not in types: err(f"{sp}: missing Article JSON-LD")
        if "BreadcrumbList" not in types: err(f"{sp}: missing BreadcrumbList JSON-LD")
        if not alts: err(f"{sp}: article without hreflang pair")

for t, sps in titles.items():
    if len(sps) > 1: err(f"duplicate <title> on {', '.join(sps)}")
for d_, sps in descs.items():
    if len(sps) > 1: err(f"duplicate meta description on {', '.join(sps)}")

# index.json
idx = {}
for lang, base in (("en", "/insights/"), ("ar", "/ar/insights/")):
    fp = os.path.join(ROOT, base.lstrip("/"), "index.json")
    try: data = json.load(open(fp, encoding="utf-8"))
    except Exception as e: err(f"{base}index.json: does not parse ({e})"); continue
    if data.get("language") != lang: err(f"{base}index.json: language must be {lang}")
    arts = data.get("articles")
    if not isinstance(arts, list): err(f"{base}index.json: articles must be a list"); continue
    seen = set(); prev = None
    for a in arts:
        s = a.get("slug", "")
        for k in ("slug", "title", "description", "published", "modified", "path", "image", "image_alt"):
            if not a.get(k): err(f"{base}index.json [{s}]: missing {k}")
        if s in seen: err(f"{base}index.json: duplicate slug {s}")
        seen.add(s)
        if a.get("path") != f"{base}{s}.html": err(f"{base}index.json [{s}]: path must be {base}{s}.html")
        if not resolve(a.get("path", "/x")): err(f"{base}index.json [{s}]: page missing")
        if not resolve(a.get("image", "/x")): err(f"{base}index.json [{s}]: image missing {a.get('image')}")
        if prev and a.get("published", "") > prev: err(f"{base}index.json: not sorted newest first at {s}")
        prev = a.get("published", "")
        if a.get("sample"): warn(f"{base}index.json: sample article {s} still listed (remove before launch)")
    idx[lang] = seen
if "en" in idx and "ar" in idx:
    for s in idx["en"] ^ idx["ar"]: err(f"index.json: {s} is listed in only one language")

# sitemap
try:
    tree = ET.parse(os.path.join(ROOT, "sitemap.xml"))
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    locs = set()
    for url in tree.getroot().findall("s:url", ns):
        loc = url.findtext("s:loc", namespaces=ns); locs.add(loc)
        if not resolve(urlparse(loc).path): err(f"sitemap: {loc} does not exist")
        for x in url.findall("x:link", ns):
            if not resolve(urlparse(x.get("href")).path): err(f"sitemap: alternate {x.get('href')} does not exist")
    for sp, (fp, p) in pages.items():
        if indexable(p) and SITE + sp not in locs and sp not in ("/404.html",):
            err(f"sitemap: indexable page {sp} not listed")
        if not indexable(p) and SITE + sp in locs: err(f"sitemap: noindex page {sp} is listed")
except Exception as e:
    err(f"sitemap.xml: {e}")

for w in warnings: print("WARN ", w)
for e in errors: print("ERROR", e)
print(f"\n{len(pages)} pages checked: {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
