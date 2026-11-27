#!/usr/bin/env python3
"""Personen-Masken (rembg) als Alpha-WebP. ~/.venvs/rembg/bin/python tools/masken.py <eingang.png|ordner> <ausgang-muster> [breite]
Ordner: alle *.webp/*.png sortiert, Muster mit ### (Nummer). Datei: Muster = Zieldatei."""
import glob, os, sys
from PIL import Image
from rembg import remove, new_session
src, out = sys.argv[1], sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 0
ses = new_session('u2net_human_seg')
files = sorted(glob.glob(os.path.join(src, '*.webp')) + glob.glob(os.path.join(src, '*.png'))) if os.path.isdir(src) else [src]
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB')
    if W and im.width > W: im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    a = remove(im, session=ses, only_mask=True).convert('L')
    m = Image.new('LA', a.size, 255); m.putalpha(a)
    dst = out.replace('###', f'{i:03d}') if '###' in out else out
    m.save(dst, 'WEBP', quality=70, method=5) if dst.endswith('.webp') else m.save(dst)
    print(os.path.basename(dst), a.size)
