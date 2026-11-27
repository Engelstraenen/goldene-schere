// HAARSCHARF sjinn-Warteschlange V3 (26.11.2026). Laden: input#wzjs + file_upload + (0,eval)(await asjs.files[0].text())
// Jobs ohne Referenz: SQ.run([{id, p}]) — max SQ.max eigene Aufträge gleichzeitig, prüft Unlimited · On + 0 credits vor jedem Klick.
window.SQ = window.SQ || {};
SQ.max = SQ.max || 3;
SQ.log = SQ.log || [];
SQ.sleep = ms => new Promise(r => setTimeout(r, ms));
if (!window.ASobs) { window.ASlim = 0; window.ASobs = new MutationObserver(ms => { for (const m of ms) for (const n of m.addedNodes) { if ((n.textContent || '').includes('maximum limit')) window.ASlim++; } }); ASobs.observe(document.body, { childList: true, subtree: true }); }
SQ.ta = () => [...document.querySelectorAll('textarea')].find(e => e.offsetParent);
SQ.setP = t => { const ta = SQ.ta(); const set = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set; set.call(ta, ''); ta.dispatchEvent(new Event('input', { bubbles: true })); set.call(ta, t); ta.dispatchEvent(new Event('input', { bubbles: true })); return ta.value.length; };
SQ.ok = () => document.body.innerText.includes('Unlimited · On') && /(^|\n)\s*0 credits/.test(document.body.innerText);
SQ.done = (pre = 'HS4-') => [...document.querySelectorAll('img')].filter(i => (i.alt || '').startsWith(pre)).map(i => [i.alt.split(' ')[0].replace(/[.:]$/, ''), i.src]);
SQ.mine = () => SQ.log.filter(l => l.st === 'sent' && !SQ.done().some(d => d[0] === l.id)).length;
SQ.submit = async (id, p) => {
  if (!SQ.ok()) return 'NOT-UNLIMITED';
  SQ.setP(p); await SQ.sleep(800);
  if (!SQ.ok()) return 'NOT-UNLIMITED';
  const l0 = window.ASlim; const g = [...document.querySelectorAll('button')].find(b => b.offsetParent && /^Generate/.test(b.innerText.trim()));
  if (!g || g.disabled) return 'NO-BUTTON';
  g.click(); await SQ.sleep(15000);
  return window.ASlim > l0 ? 'LIMIT' : 'SENT';
};
SQ.run = async (jobs) => {
  const run = Date.now(); SQ.runId = run;
  for (const j of jobs) {
    if (SQ.done().some(d => d[0] === j.id) || SQ.log.some(l => l.id === j.id && l.st === 'sent')) continue;
    while (SQ.runId === run) {
      if (SQ.mine() >= SQ.max) { await SQ.sleep(60000); continue; }
      const r = await SQ.submit(j.id, j.p);
      SQ.last = new Date().toLocaleTimeString() + ' ' + j.id + ' ' + r;
      if (r === 'SENT') { SQ.log.push({ id: j.id, st: 'sent', t: Date.now() }); break; }
      if (r === 'NOT-UNLIMITED' || r === 'NO-BUTTON') { SQ.stopped = r; return r; }
      await SQ.sleep(60000);
    }
    if (SQ.runId !== run) return 'replaced';
  }
  return 'all sent';
};
'SQ geladen';

// Format/Auflösung je Auftrag setzen (HAARSCHARF 27.11.2026). SQ.set('16:9','4K') -> true wenn Leiste danach stimmt.
SQ.bar = () => [...document.querySelectorAll('button[aria-haspopup=dialog]')].filter(b => b.offsetParent);
SQ.esc = () => { const ev = { key: 'Escape', code: 'Escape', keyCode: 27, bubbles: true }; document.activeElement && document.activeElement.dispatchEvent(new KeyboardEvent('keydown', ev)); document.dispatchEvent(new KeyboardEvent('keydown', ev)); };
SQ.pick = async (idx, txt) => {
  const b = SQ.bar()[idx]; if (!b) return false;
  if (b.innerText.trim() === txt) return true;
  b.click(); await SQ.sleep(900);
  const top = b.getBoundingClientRect().top;
  const leaf = [...document.querySelectorAll('*')].find(e => e.offsetParent && e.children.length == 0 && e.textContent.trim() === txt && e.getBoundingClientRect().top < top - 15);
  if (leaf) { let c = leaf; for (let k = 0; k < 5 && c && c.tagName != 'BUTTON'; k++) c = c.parentElement; (c || leaf).click(); await SQ.sleep(700); }
  SQ.esc(); await SQ.sleep(500);
  return SQ.bar()[idx].innerText.trim() === txt;
};
SQ.set = async (ar, res) => (await SQ.pick(1, ar)) && (await SQ.pick(2, res)) && SQ.ok();
SQ.run2 = async (jobs) => {
  const run = Date.now(); SQ.runId = run;
  for (const j of jobs) {
    if (SQ.done().some(d => d[0] === j.id) || SQ.log.some(l => l.id === j.id && l.st === 'sent')) continue;
    while (SQ.runId === run) {
      if (SQ.mine() >= SQ.max) { await SQ.sleep(60000); continue; }
      if (!(await SQ.set(j.ar || '16:9', j.res || '2K'))) { SQ.stopped = 'SET-FAIL ' + j.id; return SQ.stopped; }
      const r = await SQ.submit(j.id, j.p);
      SQ.last = new Date().toLocaleTimeString() + ' ' + j.id + ' ' + r;
      if (r === 'SENT') { SQ.log.push({ id: j.id, st: 'sent', t: Date.now() }); break; }
      if (r === 'NOT-UNLIMITED' || r === 'NO-BUTTON') { SQ.stopped = r; return r; }
      await SQ.sleep(60000);
    }
    if (SQ.runId !== run) return 'replaced';
  }
  return 'all sent';
};
'set geladen';

window.HSL=[{"id": "HS4-F-L7", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L7. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young man about 26 with a textured quiff: medium length on top brushed up and back with volume and natural texture, short tapered sides, clean neckline. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}, {"id": "HS4-F-L8", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L8. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young man about 27 with long straight dark blond hair to his shoulders tucked behind one ear, healthy ends, natural middle part, light stubble. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}, {"id": "HS4-F-L9", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L9. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young woman about 25 with a short textured pixie cut, longer soft side-swept fringe, tapered neck, dark brown hair. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}, {"id": "HS4-F-L10", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L10. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young woman about 27 with a shoulder-length curly shag: defined natural curls, layered with face-framing curtain fringe, dark brown curly hair. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}, {"id": "HS4-F-L11", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L11. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young woman about 24 with a collarbone-length wavy lob (long bob) with soft undone beach waves, light honey blonde hair. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}, {"id": "HS4-F-L12", "ar": "2:3", "res": "2K", "ref": null, "p": "HS4-F-L12. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. No text, no letters, no logos, no watermark. Studio portrait, head and shoulders, three-quarter view, seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, 85mm lens, relaxed natural expression, plain black top. A young Black woman about 26 with long natural voluminous curls past her shoulders, shaped curl cut with rounded layers, healthy defined coils. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. Every door has exactly ONE handle. "}];
"jobs "+HSL.length;
