#!/usr/bin/env python3
"""Film -> Bildfolge für Scroll-Scrubbing. python3 tools/seq4.py <video.mp4> <site-ordner> <n-frames> [--mask] [--crop-m 0.5]
Desktop d/ 1920 breit (WebP q72), Handy m/ (Haarscharf: ganzes Bild 1280 breit; sonst Hochkant-Ausschnitt um x 1080 hoch), nachgeschärft.
--mask: Personen-Masken dm/ mm/ (rembg, ~/.venvs/rembg/bin/python)."""
import json, os, subprocess, sys, tempfile, glob
from PIL import Image, ImageFilter
vid, site, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); mask = '--mask' in sys.argv
cm = float(sys.argv[sys.argv.index('--crop-m') + 1]) if '--crop-m' in sys.argv else None
DW = int(sys.argv[sys.argv.index('--dw') + 1]) if '--dw' in sys.argv else 1920  # 4K-Quelle: 2560
MH = 1440 if DW > 1920 else 1080
out = os.path.join(site, 'assets/seq'); [os.makedirs(os.path.join(out, d), exist_ok=True) for d in ('d', 'm', 'dm', 'mm')]
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vid]).decode())
tmp = tempfile.mkdtemp()
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-vf', f'fps={n / dur:.5f}', '-frames:v', str(n), os.path.join(tmp, 'f_%03d.png')])
fs = sorted(glob.glob(os.path.join(tmp, 'f_*.png')))
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); w, h = im.size
    if '--pre' in sys.argv: im = im.filter(ImageFilter.UnsharpMask(3, 110, 2))  # erst in Quellgröße schärfen (HAARSCHARF 27.11.: Laplace 53 -> 127)
    d = im.resize((DW, round(h * DW / w)), Image.LANCZOS) if w != DW else im
    d.filter(ImageFilter.UnsharpMask(1, 50, 2) if '--pre' in sys.argv else ImageFilter.UnsharpMask(1.4, 60, 2)).save(os.path.join(out, 'd', f'f_{i:03d}.webp'), quality=82 if '--pre' in sys.argv else 72, method=4)
    if cm is None: m = im.resize((1600 if DW > 1920 else 1280, round(h * (1600 if DW > 1920 else 1280) / w)), Image.LANCZOS)
    else:
        cw = round(h * .62); x = int(min(max(cm * w - cw / 2, 0), w - cw)); m = im.crop((x, 0, x + cw, h))
        m = m.resize((round(m.width * MH / m.height), MH), Image.LANCZOS)
    m.filter(ImageFilter.UnsharpMask(1, 45, 2) if '--pre' in sys.argv else ImageFilter.UnsharpMask(1.2, 55, 2)).save(os.path.join(out, 'm', f'f_{i:03d}.webp'), quality=80 if '--pre' in sys.argv else 70, method=4)
json.dump({'n': len(fs), 'src': os.path.basename(vid)}, open(os.path.join(out, 'seq.json'), 'w'))
print(len(fs), 'Bilder')
if mask:
    py = os.path.expanduser('~/.venvs/rembg/bin/python'); tool = os.path.join(os.path.dirname(__file__), 'masken.py')
    subprocess.check_call([py, tool, os.path.join(out, 'd'), os.path.join(out, 'dm', 'f_###.webp'), '1280'])
    subprocess.check_call([py, tool, os.path.join(out, 'm'), os.path.join(out, 'mm', 'f_###.webp'), '900'])
