#!/usr/bin/env python3
"""Abnahme V4: je Storyboard-Panel Storyboard | Laptop (1600x900) | Handy (390x844 @2x).
python3 tools/abnahme4.py haarscharf|barber  -> abnahme/<site>/N-storyboard.jpg, N-desktop.jpg, N-handy.jpg"""
import os, sys
from PIL import Image
from playwright.sync_api import sync_playwright
site = sys.argv[1]
CFG = {
 'haarscharf': ('konzepte/v4/roh/SB2.png', 'http://localhost:4440/', ['.spin:0', '.spin:.26', '.spin:.5', '.spin:.74', '#looks:0', '#farbe:0', '#termin:.1', '#team:0', '.spin:0']),
 'barber': ('konzepte/v4/roh/SB1.png', 'http://localhost:4441/', ['.hero:0', '#wand:0', '#hoehe:0', '.filmsec:.1', '.filmsec:.9', '#bart:0', '#termin:0', '#karriere:0', '.hero:0']),
}[site]
out = os.path.join('abnahme', site); os.makedirs(out, exist_ok=True)
sb = Image.open(CFG[0]).convert('RGB'); W, H = sb.size
for i in range(9):
    r, c = divmod(i, 3); sb.crop((int(c * W / 3), int(r * H / 3), int((c + 1) * W / 3), int((r + 1) * H / 3))).save(f'{out}/{i + 1}-storyboard.jpg', quality=86)
with sync_playwright() as p:
    b = p.chromium.launch()
    for tag, w, h, mob in (('desktop', 1600, 900, False), ('handy', 390, 844, True)):
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
        pg.goto(CFG[1], wait_until='load'); pg.wait_for_timeout(3500)
        for i, sp in enumerate(CFG[2]):
            sel, fr = sp.rsplit(':', 1)
            pg.evaluate('''([sel, fr]) => { const el = document.querySelector(sel); const top = el.getBoundingClientRect().top + scrollY; const span = Math.max(0, el.offsetHeight - innerHeight); scrollTo(0, top + (span ? span * fr : fr * el.offsetHeight)); }''', [sel, float(fr)])
            pg.wait_for_timeout(1600)
            pg.screenshot(path=f'{out}/{i + 1}-{tag}.jpg', type='jpeg', quality=72)
        pg.close()
    b.close()
print('ok', out)
