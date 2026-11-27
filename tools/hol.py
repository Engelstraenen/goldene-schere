#!/usr/bin/env python3
"""Fertige sjinn-Bilder holen: python3 tools/hol.py ID=URL ... -> assets-roh/v4/ID.png (überspringt vorhandene)"""
import os, subprocess, sys
from PIL import Image
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets-roh', 'v4'); os.makedirs(D, exist_ok=True)
for a in sys.argv[1:]:
    i, u = a.split('=', 1); p = os.path.join(D, i + '.png')
    if os.path.exists(p) and os.path.getsize(p) > 10000: continue
    subprocess.check_call(['curl', '-sSfL', '-A', 'Mozilla/5.0', '-o', p, u])
    print(i, Image.open(p).size, os.path.getsize(p) // 1024, 'KB')
