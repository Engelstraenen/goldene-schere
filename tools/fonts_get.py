#!/usr/bin/env python3
"""Google-Fonts lokal: python3 tools/fonts_get.py <site-ordner> "<css2-query>"  -> assets/fonts/*.woff2 + assets/css/fonts.css (nur latin, latin-ext)"""
import os, re, sys, urllib.request
site, q = sys.argv[1], sys.argv[2]
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
css = urllib.request.urlopen(urllib.request.Request('https://fonts.googleapis.com/css2?' + q + '&display=swap', headers={'User-Agent': UA})).read().decode()
out, seen = [], {}
for subset, block in re.findall(r'/\* ([a-z-]+) \*/\s*(@font-face \{.*?\})', css, re.S):
    if subset not in ('latin', 'latin-ext'): continue
    fam = re.search(r"font-family: '([^']+)'", block).group(1)
    url = re.search(r'url\((https://[^)]+\.woff2)\)', block).group(1)
    if url not in seen:
        seen[url] = f"{fam.lower().replace(' ', '-')}-{subset}-{len(seen)}.woff2"
        urllib.request.urlretrieve(url, os.path.join(site, 'assets/fonts', seen[url]))
    out.append(block.replace(url, '../fonts/' + seen[url]))
open(os.path.join(site, 'assets/css/fonts.css'), 'w').write('\n'.join(out) + '\n')
print(len(out), 'faces', list(seen.values()))
