// Dreamina-Bild nacheinander (HAARSCHARF 27.11.2026): DI.run(jobs) – je Auftrag warten bis fertig, nie mit Preis klicken
window.DI = window.DI || {}; DI.log = DI.log || [];
DI.sleep = ms => new Promise(r => setTimeout(r, ms));
DI.pm = () => [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent && e.editor);
DI.sw = () => [...document.querySelectorAll('button[role=switch][aria-label=Unlimited]')].find(e => e.offsetParent);
DI.btn = () => [...document.querySelectorAll('button.lv-btn-primary.lv-btn-shape-circle')].filter(b => b.offsetParent).pop();
DI.main = () => [...document.querySelectorAll('*')].filter(e => e.children.length == 0 && e.offsetParent && e.getBoundingClientRect().left > 400 && /Generating|Waiting in queue|High demand/.test(e.textContent)).length;
DI.price = () => { const s = DI.sw(); if (!s) return 'x'; let c = s; for (let k = 0; k < 4; k++) c = c.parentElement; const m = (c.parentElement.innerText || '').match(/Unlimited\s*\n?\s*(\d+)/); return m ? +m[1] : 'x'; };
DI.rej = 0; if (!window.DIobs) { window.DIobs = new MutationObserver(ms => { for (const m of ms) for (const n of m.addedNodes) if (/up to 1 generation/.test(n.textContent || '')) DI.rej++; }); DIobs.observe(document.body, { childList: true, subtree: true }); }
DI.imgs = id => [...document.querySelectorAll('img')].filter(i => (i.alt || '').startsWith(id + '.') || (i.alt || '').startsWith(id + ' '));
DI.one = async j => {
  if (DI.main()) return 'BUSY';
  DI.pm().editor.commands.setContent(j.p); await DI.sleep(800);
  const s = DI.sw(); if (s.getAttribute('aria-checked') !== 'true') { s.click(); await DI.sleep(800); }
  if (DI.sw().getAttribute('aria-checked') !== 'true') return 'NO-UNLIMITED';
  const b = DI.btn(); if (!b || b.disabled) return 'NO-BUTTON';
  const r0 = DI.rej; b.click(); await DI.sleep(40000);
  if (DI.rej > r0) return 'REJECTED';
  return DI.main() ? 'SENT' : 'UNCLEAR';
};
DI.run = async jobs => {
  const run = Date.now(); DI.runId = run;
  for (const j of jobs) {
    if (DI.log.some(l => l.id === j.id && l.st === 'SENT')) continue;
    let tries = 0;
    while (DI.runId === run) {
      while (DI.main() && DI.runId === run) await DI.sleep(20000);
      const r = await DI.one(j); DI.last = new Date().toLocaleTimeString() + ' ' + j.id + ' ' + r;
      if (r === 'SENT' || r === 'UNCLEAR') { DI.log.push({ id: j.id, st: 'SENT' }); break; }
      if (r === 'NO-UNLIMITED' || r === 'NO-BUTTON') { DI.stopped = r; return r; }
      if (++tries > 6) { DI.stopped = 'GAVE-UP ' + j.id; return DI.stopped; }
      await DI.sleep(180000);
    }
    if (DI.runId !== run) return 'replaced';
    await DI.sleep(15000); while (DI.main() && DI.runId === run) await DI.sleep(20000);
  }
  return 'all done';
};
window.DJ = [{"id": "HS4-F-L9", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L9. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young woman about 25 with a short textured pixie cut, longer soft side-swept fringe, tapered neck, dark brown hair. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}, {"id": "HS4-F-L10", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L10. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young woman about 27 with a shoulder-length curly shag: defined natural curls, layered with face-framing curtain fringe, dark brown curly hair. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}, {"id": "HS4-F-L11", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L11. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young woman about 24 with a collarbone-length wavy lob (long bob) with soft undone beach waves, light honey blonde hair. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}, {"id": "HS4-F-L12", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L12. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young Black woman about 26 with long natural voluminous curls past her shoulders, shaped curl cut with rounded layers, healthy defined coils. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}];
'DI geladen ' + DJ.length;