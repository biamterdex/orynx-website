"""Branded 1200x630 card images: Open Graph images and article cards.

Usage, from the repo root (needs Pillow built with libraqm, and the fonts in tools/fonts/, see tools/README.md):
  python3 tools/make_card.py '[["assets/og/education-en.jpg", "en", "EDUCATION", "Title", "Optional subtitle"]]'
Each job: [output path, "en" or "ar", small tag line, title, optional subtitle].
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(S)
W, H = 1200, 630
BG, INK, TERRA, GOLD, SUB = (250, 247, 242), (28, 30, 36), (184, 74, 34), (194, 142, 43), (92, 88, 80)

def emblem(size):
    src = Image.open(os.path.join(REPO, 'assets/logo-banner.jpeg')).convert('RGB')
    em = src.crop((360, 118, 840, 598)); marker = em.copy()
    for p in [(0,0),(479,0),(0,479),(479,479),(240,0),(240,479),(0,240),(479,240)]:
        ImageDraw.floodfill(marker, p, (255,0,255), thresh=28)
    mask = Image.new('L', em.size, 255); mp, mm = marker.load(), mask.load()
    for y in range(em.size[1]):
        for x in range(em.size[0]):
            if mp[x, y] == (255,0,255): mm[x, y] = 0
    em.putalpha(mask.filter(ImageFilter.GaussianBlur(1.2)))
    em = em.crop((10, 6, 471, 475))
    return em.resize((size, size), Image.LANCZOS)

def font(lang, bold, size):
    if lang == 'ar':
        return ImageFont.truetype(os.path.join(S, 'fonts', 'IBMPlexSansArabic-%s.ttf' % ('Bold' if bold else 'Regular')), size, layout_engine=ImageFont.Layout.RAQM)
    f = ImageFont.truetype(os.path.join(S, 'fonts', 'Inter'), size, layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_axes([24, 800 if bold else 500])
    except Exception: pass
    return f

def wrap(draw, text, f, maxw, direction):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=f, direction=direction) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

_EM = None
def make(out, lang, tag, title, sub=None):
    global _EM
    if _EM is None: _EM = emblem(300)
    ar = lang == 'ar'; d_ = 'rtl' if ar else 'ltr'
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    for x in range(0, W, 50): d.line([(x, 0), (x, H)], fill=(243, 233, 224))
    for y in range(0, H, 50): d.line([(0, y), (W, y)], fill=(243, 233, 224))
    # gradient bar
    for x in range(W):
        t = x / W; c = tuple(int(GOLD[i] * (1 - t) + TERRA[i] * t) for i in range(3))
        d.line([(x, H - 14), (x, H)], fill=c)
    ex = 70 if ar else W - 70 - 300
    im.paste(_EM, (ex, 150), _EM)
    tx0, tx1 = (430, W - 80) if ar else (80, W - 420)
    maxw = tx1 - tx0
    anchor_x = tx1 if ar else tx0
    an = 'ra' if ar else 'la'
    y = 90
    ft = font(lang, True, 30 if ar else 24)
    d.text((anchor_x, y), tag, font=ft, fill=TERRA, anchor=an, direction=d_); y += 70
    size = 64
    while True:
        fh = font(lang, True, size); lines = wrap(d, title, fh, maxw, d_)
        if len(lines) <= 4 or size <= 40: break
        size -= 4
    lh = int(size * (1.45 if ar else 1.18))
    for ln in lines:
        d.text((anchor_x, y), ln, font=fh, fill=INK, anchor=an, direction=d_); y += lh
    if sub:
        y += 14; fs = font(lang, False, 28 if ar else 26)
        for ln in wrap(d, sub, fs, maxw, d_)[:2]:
            d.text((anchor_x, y), ln, font=fs, fill=SUB, anchor=an, direction=d_); y += int(fs.size * 1.5)
    fb = font('en', True, 26)
    d.text((anchor_x if not ar else tx1, H - 70), 'orynxrobotics.com', font=fb, fill=SUB, anchor='ls' if not ar else 'rs')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, 'JPEG', quality=84, optimize=True, progressive=True)
    print(out, os.path.getsize(out) // 1024, 'KB')

if __name__ == '__main__':
    import json
    for job in json.loads(sys.argv[1]):
        make(os.path.join(REPO, job[0]), *job[1:])
