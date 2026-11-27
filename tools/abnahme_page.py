#!/usr/bin/env python3
"""Abnahme-Seite (Artifact) für beide Seiten: python3 tools/abnahme_page.py  -> abnahme/index.html + Liste der Bilder.
Notizen je Panel in abnahme/notes.json: {"haarscharf": ["...", ...9], "barber": [...]}"""
import json, os
NOTES = json.load(open('abnahme/notes.json'))
SITES = [('haarscharf', 'HAARSCHARF · Friseur', 'Storyboard 2 „Eine Umdrehung“', 'https://engelstraenen.github.io/haarscharf-site/', 'https://github.com/Engelstraenen/haarscharf-site'),
         ('barber', 'KANTE · Barbershop', 'Storyboard 1 „Wisch drüber“ (auf Barber umgebaut)', 'https://engelstraenen.github.io/barbershop-site/', 'https://github.com/Engelstraenen/barbershop-site')]
STATUS = json.load(open('abnahme/status.json'))
h = ['''<title>Haarscharf Abnahme</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75,800&family=Inter:wght@400;600&display=swap">
<style>
/* Layout: je Seite ein Block, je Storyboard-Panel ein Band Storyboard | Laptop | Handy; antippen = Vollbild */
:root { --bg: #e9e6e0; --panel: #f6f4f0; --fg: #171615; --mut: #5f5b55; --line: #cfcac2; --acc: #c8102e; --on-acc: #fff;
  --f-d: "Archivo", "Arial Narrow", sans-serif; --f-b: "Inter", system-ui, sans-serif; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg: #151514; --panel: #1f1e1d; --fg: #f1efeb; --mut: #a8a39b; --line: #34322f; --acc: #ff4d63; --on-acc: #151514; color-scheme: dark } }
:root[data-theme="dark"] { --bg: #151514; --panel: #1f1e1d; --fg: #f1efeb; --mut: #a8a39b; --line: #34322f; --acc: #ff4d63; --on-acc: #151514; color-scheme: dark }
* { box-sizing: border-box }
body { background: var(--bg); color: var(--fg); font: 16px/1.55 var(--f-b); margin: 0 }
.wrap { max-width: 1500px; margin: 0 auto; padding-block: 28px 64px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); display: grid; gap: 36px }
h1, h2 { font-family: var(--f-d); font-weight: 800; font-stretch: 75%; text-transform: uppercase; margin: 0; line-height: .95; text-wrap: balance }
h1 { font-size: clamp(36px, 6vw, 72px) } h2 { font-size: clamp(28px, 3.4vw, 46px) }
.top { display: grid; gap: 14px } .top p { margin: 0; color: var(--mut); max-width: 70ch }
.site { display: grid; gap: 18px; padding-top: 26px; border-top: 3px solid var(--fg) }
.links { display: flex; flex-wrap: wrap; gap: 10px; align-items: center }
.btn { display: inline-flex; align-items: center; min-height: 46px; padding: 0 18px; background: var(--acc); color: var(--on-acc); font-weight: 600; text-decoration: none; border-radius: 999px }
.btn.ghost { background: transparent; color: var(--fg); box-shadow: inset 0 0 0 1.5px var(--line) }
.pills { display: flex; flex-wrap: wrap; gap: 8px } .pill { background: var(--panel); border: 1px solid var(--line); padding: 6px 12px; border-radius: 999px; font-size: 14px }
.pill b { color: var(--acc) }
.ch { display: grid; gap: 10px; padding-top: 18px; border-top: 1px solid var(--line) }
.ch-h { display: flex; gap: 12px; align-items: baseline } .ch-h .n { font-family: var(--f-d); font-weight: 800; font-stretch: 75%; font-size: 34px; color: var(--acc); line-height: 1 }
.grid { display: grid; grid-template-columns: 1fr 1fr .32fr; gap: 12px; align-items: start }
figure { margin: 0; display: grid; gap: 6px; min-width: 0 } figure img { width: 100%; height: auto; display: block; border: 1px solid var(--line); cursor: zoom-in; background: #000 }
figcaption { font-size: 12px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: var(--mut) }
.note { background: var(--panel); border-left: 3px solid var(--acc); padding: 10px 14px; max-width: 90ch; font-size: 15px }
code { font-size: 13px; word-break: break-all; color: var(--mut) }
textarea { width: 100%; min-height: 96px; font: 13px/1.4 ui-monospace, monospace; background: var(--panel); color: var(--fg); border: 1px solid var(--line); padding: 10px }
@media (max-width: 760px) { .grid { grid-template-columns: 1fr 1fr } .grid figure:first-child { grid-column: 1 / -1 } }
.lb { position: fixed; inset: 0; background: rgba(0, 0, 0, .9); display: grid; place-items: center; z-index: 20; padding: 16px } .lb img { max-width: 100%; max-height: 100%; }
button.x { position: fixed; top: max(12px, env(safe-area-inset-top, 0px)); right: max(12px, env(safe-area-inset-right, 0px)); min-height: 44px; padding: 0 16px; border-radius: 999px; border: 0; background: #fff; color: #000; font-weight: 600 }
</style>
<div class="wrap"><header class="top"><h1>Abnahme: HAARSCHARF</h1>
<p>Je Storyboard-Panel: links das bestätigte Storyboard, daneben die gebaute Seite auf dem Laptop (1600×900) und dem Handy (390×844). Bild antippen = Vollbild. Darunter je Panel eine Zeile, was abweicht.</p></header>''']
for key, name, sb, live, repo in [x for x in SITES if x[0] in STATUS]:
    st = STATUS[key]
    h.append(f'<section class="site"><h2>{name}</h2><p style="margin:0;color:var(--mut)">{sb}</p><div class="links"><a class="btn" href="{live}">Live-Seite öffnen</a><a class="btn ghost" href="{repo}">GitHub-Repo</a></div>')
    h.append('<div class="pills">' + ''.join(f'<span class="pill">{k}: <b>{v}</b></span>' for k, v in st.items()) + '</div>')
    for i in range(9):
        h.append(f'<div class="ch"><div class="ch-h"><span class="n">{i + 1:02d}</span></div><div class="grid">'
                 f'<figure><img src="{key}/{i + 1}-storyboard.jpg" alt="Storyboard Panel {i + 1}" loading="lazy"><figcaption>Storyboard</figcaption></figure>'
                 f'<figure><img src="{key}/{i + 1}-desktop.jpg" alt="Laptop {i + 1}" loading="lazy"><figcaption>Laptop</figcaption></figure>'
                 f'<figure><img src="{key}/{i + 1}-handy.jpg" alt="Handy {i + 1}" loading="lazy"><figcaption>Handy</figcaption></figure></div>'
                 f'<div class="note">{NOTES[key][i]}</div></div>')
    h.append(f'<p style="margin:0;font-weight:600">Einbetten (iframe):</p><textarea id="emb-{key}" readonly>&lt;iframe src="{live}" style="width:100%;height:100vh;border:0" loading="lazy" title="{name}"&gt;&lt;/iframe&gt;</textarea></section>')
h.append('''</div><script>
document.addEventListener('click', e => { const i = e.target.closest('figure img'); if (!i) return; const d = document.createElement('div'); d.className = 'lb'; d.innerHTML = '<img alt=""><button class="x">Schließen</button>'; d.querySelector('img').src = i.src; d.addEventListener('click', () => d.remove()); document.body.appendChild(d); });
addEventListener('keydown', e => { if (e.key === 'Escape') document.querySelectorAll('.lb').forEach(d => d.remove()); });
</script>''')
open('abnahme/index.html', 'w').write('\n'.join(h)); print('ok')
