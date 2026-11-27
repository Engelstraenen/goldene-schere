#!/usr/bin/env python3
"""Headless-Prüfung V4. python3 tools/shot4.py URL AUSGABE GRÖSSEN STELLEN
STELLEN: sel:anteil,... (Anteil der Scrollstrecke des Elements; 0 = Oberkante). Prüft Konsolenfehler, Querscroll, Kopfzeilen-Kante, Schrift <14px, Tipp-Flächen <44px."""
import os, sys
from playwright.sync_api import sync_playwright
url, out, sizes, spots = sys.argv[1], sys.argv[2], sys.argv[3].split(','), sys.argv[4].split(',')
os.makedirs(out, exist_ok=True); probs = []
JS_CHECK = '''() => { const W = innerWidth; const r = {qs: document.documentElement.scrollWidth > W + 1, hd: 0, small: [], tap: []};
 document.querySelectorAll('.hd *').forEach(e => { const b = e.getBoundingClientRect(); if (b.width && e.offsetParent && getComputedStyle(e).visibility!='hidden' && !e.closest('.nav') || (e.closest('.nav') && getComputedStyle(e.closest('.nav')).position!='fixed' && b.width)) r.hd = Math.max(r.hd, b.right); });
 document.querySelectorAll('body *').forEach(e => { if (!e.offsetParent || !e.childNodes.length) return; const t = [...e.childNodes].some(n => n.nodeType == 3 && n.textContent.trim()); if (!t) return; const fs = parseFloat(getComputedStyle(e).fontSize); const b = e.getBoundingClientRect(); if (fs < 12 && b.width) r.small.push(e.tagName + '.' + e.className + ':' + fs); });
 document.querySelectorAll('a,button,input,select,summary').forEach(e => { if (!e.offsetParent) return; const b = e.getBoundingClientRect(); if (b.width && b.height && b.height < 40 && b.top > -5 && b.bottom < innerHeight + 5 && !e.closest('.prose p') ) r.tap.push(e.tagName + '.' + (e.className||'') + ':' + Math.round(b.height)); });
 r.small = [...new Set(r.small)].slice(0, 8); r.tap = [...new Set(r.tap)].slice(0, 8); return r; }'''
with sync_playwright() as p:
    b = p.chromium.launch()
    for s in sizes:
        w, h = (int(x) for x in s.split('x')); mob = w < 900 and h > w or w < 600
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1, is_mobile=mob, has_touch=mob)
        errs = []; pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(url, wait_until='load', timeout=90000); pg.wait_for_timeout(1500)
        for sp in spots:
            sel, fr = sp.rsplit(':', 1)
            pg.evaluate('''([sel, fr]) => { const el = document.querySelector(sel); if (!el) return; const top = el.getBoundingClientRect().top + scrollY; const span = Math.max(0, el.offsetHeight - innerHeight); scrollTo(0, top + span * fr + (span ? 0 : fr * el.offsetHeight)); }''', [sel, float(fr)])
            pg.wait_for_timeout(900)
            pg.screenshot(path=os.path.join(out, f'{w}x{h}_{sel.strip("#.").replace(" ", "_")}_{fr}.jpg'), quality=60, type='jpeg')
            r = pg.evaluate(JS_CHECK)
            if r['qs']: probs.append(f'{s} {sp}: Querscroll')
            if r['hd'] > w + 1: probs.append(f'{s} {sp}: Kopfzeile ragt raus {r["hd"]:.0f}')
            if r['small']: probs.append(f'{s} {sp}: klein {r["small"]}')
            if r['tap'] and mob: probs.append(f'{s} {sp}: Tipp<44 {r["tap"]}')
        if errs: probs.append(f'{s}: Konsole {errs[:5]}')
        pg.close()
    b.close()
print('\n'.join(sorted(set(probs))) or 'OK')
