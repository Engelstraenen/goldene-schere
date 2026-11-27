#!/usr/bin/env python3
"""Web-Fassungen V4: nachschärfen (UnsharpMask) + WebP. python3 tools/web4.py  (baut alle aus assets-roh/v4 nach MAP, cached)
Desktop: max 2560 (4K-Bilder: 3840) breit, Handy: -m (FULL: Hochkant-Ausschnitt um Fokus x, 1400 hoch; sonst 1200 breit)."""
import json, os
from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW = os.path.join(R, 'assets-roh', 'v4')
# id: (site, key, full_focus_or_None)
MAP = {
 'HS4-F-HERO': ('haarscharf', 'hero', None), 'HS4-F-TEAM': ('haarscharf', 'team', None), 'HS4-F-CHAIR': ('haarscharf', 'chair', .3),
 'HS4-F-BERATUNG': ('haarscharf', 'beratung', .5), 'HS4-F-FARBE': ('haarscharf', 'farbe-prozess', .5), 'HS4-F-AUSBILDUNG': ('haarscharf', 'ausbildung', .5),
 'HS4-F-SALON': ('haarscharf', 'salon', .5), 'HS4-F-COLOR': ('haarscharf', 'color-kupfer', None),
 **{f'HS4-F-L{i}': ('haarscharf', f'look{i}', None) for i in range(1, 13)},
 **{f'HS4-F-C{i}': ('haarscharf', k, None) for i, k in enumerate(['color-asch', 'color-honig', 'color-espresso', 'color-rose'], 1)},
 'HS5-K-BEFORE': ('barber', 'vorher', .5), 'HS5-K-AFTER': ('barber', 'nachher', .5), 'HS5-K-LOW': ('barber', 'fade-low', .5), 'HS5-K-HIGH': ('barber', 'fade-high', .5),
 'HS5-K-BUZZ': ('barber', 'buzz-bart', .5), 'HS5-K-BART0': ('barber', 'bart-vorher', .5), 'HS5-K-BART1': ('barber', 'bart-nachher', .5), 'HS5-K-WALL': ('barber', 'spiegelwand', None),
 'HS5-K-BERATUNG': ('barber', 'beratung', .5), 'HS5-K-CLIP': ('barber', 'clipper', .55), 'HS5-K-CLOSE': ('barber', 'feierabend', .5), 'HS5-K-AKADEMIE': ('barber', 'akademie', .5),
}
CACHE = os.path.join(RAW, '.cache.json'); cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
for jid, (site, key, foc) in MAP.items():
    src = os.path.join(RAW, jid + '.png')
    if not os.path.exists(src): continue
    out = os.path.join(R, 'sites', site, 'assets', 'img'); sig = f'{os.path.getmtime(src)}|{foc}|3'
    if cache.get(jid) == sig and os.path.exists(os.path.join(out, key + '.webp')): continue
    im = Image.open(src).convert('RGB'); w, h = im.size
    mw = 3840 if w > 3000 else 2560
    d = im if w <= mw else im.resize((mw, round(h * mw / w)), Image.LANCZOS)
    d = d.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
    d.save(os.path.join(out, key + '.webp'), quality=82, method=5)
    if foc is not None:
        cw = round(h * .62); x = int(min(max(foc * w - cw / 2, 0), w - cw)); m = im.crop((x, 0, x + cw, h))
        if m.height > 1400: m = m.resize((round(m.width * 1400 / m.height), 1400), Image.LANCZOS)
    else:
        mw2 = 1800 if w > 3000 else 1200
        m = im if w <= mw2 else im.resize((mw2, round(h * mw2 / w)), Image.LANCZOS)
    m.filter(ImageFilter.UnsharpMask(radius=1.4, percent=65, threshold=2)).save(os.path.join(out, key + '-m.webp'), quality=80, method=5)
    cache[jid] = sig; print(jid, '->', site, key, d.size, m.size)
json.dump(cache, open(CACHE, 'w'))
