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


SQ.byT = t => [...document.querySelectorAll('button[aria-haspopup=dialog]')].find(b => b.offsetParent && b.title === t);
SQ.pick = async (idx, txt) => {
  const T = idx === 1 ? 'Aspect ratio' : 'Resolution'; const b = SQ.byT(T); if (!b) return false;
  if (b.innerText.trim() === txt) return true;
  b.click(); await SQ.sleep(900);
  const top = b.getBoundingClientRect().top;
  const leaf = [...document.querySelectorAll('*')].find(e => e.offsetParent && e.children.length == 0 && e.textContent.trim() === txt && e.getBoundingClientRect().top < top - 15);
  if (leaf) { let c = leaf; for (let k = 0; k < 5 && c && c.tagName != 'BUTTON'; k++) c = c.parentElement; (c || leaf).click(); await SQ.sleep(700); }
  SQ.esc(); await SQ.sleep(500);
  return SQ.byT(T).innerText.trim() === txt;
};
if (!window.HSW) { const src = 'onmessage=e=>setTimeout(()=>postMessage(e.data.id),e.data.ms)'; window.HSW = new Worker(URL.createObjectURL(new Blob([src], { type: 'text/javascript' }))); window.HSWc = {}; HSW.onmessage = e => { const f = HSWc[e.data]; delete HSWc[e.data]; f && f(); }; }
{ let n = 0; SQ.sleep = ms => new Promise(r => { const id = Date.now() + '_' + (n++) + Math.random(); HSWc[id] = r; HSW.postMessage({ id, ms }); }); }
SQ.seen = SQ.seen || {}; SQ._d0 = (pre = 'HS5-') => [...document.querySelectorAll('img')].filter(i => (i.alt || '').startsWith(pre)).map(i => [i.alt.split(' ')[0].replace(/[.:]$/, ''), i.src]);
SQ.done = (pre = 'HS5-') => { SQ._d0(pre).forEach(d => SQ.seen[d[0]] = d[1]); return Object.entries(SQ.seen).filter(([k]) => k.startsWith(pre)); };
SQ.log = []; SQ.max = 3;

window.HSK=[{"id": "HS5-K-BEFORE", "ar": "16:9", "res": "4K", "ref": null, "p": "HS5-K-BEFORE. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial quality, NOT CGI, no plastic or waxy skin. No text, no letters, no logos, no watermark. View straight into a large backlit barbershop mirror: the reflection shows a young man about 24 (olive skin, dark brown eyes, short stubble, black barber cape) sitting in the barber chair, facing the camera, head and shoulders centred, with LONG, MESSY, GROWN-OUT dark curly hair covering his ears and forehead, slightly bored expression. a modern dark barbershop with deep aubergine-tinted walls (#24121f), black leather barber chairs, warm low light, large backlit mirrors with softly rounded corners and a thin cool mint LED light edge (#9fe3c6), the mirror frame and its mint light edge visible around the reflection, behind him in the reflection the dim shop. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up. Every door has exactly ONE handle. "}, {"id": "HS5-K-BART0", "ar": "16:9", "res": "2K", "ref": null, "p": "HS5-K-BART0. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial quality, NOT CGI, no plastic or waxy skin. No text, no letters, no logos, no watermark. View straight into a backlit barbershop mirror: the reflection shows a man about 32 with short dark hair and an UNTIDY, overgrown, uneven full beard with scraggly cheek line and neck hair, black cape, front view centred. a modern dark barbershop with deep aubergine-tinted walls (#24121f), black leather barber chairs, warm low light, large backlit mirrors with softly rounded corners and a thin cool mint LED light edge (#9fe3c6), NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up. Every door has exactly ONE handle. "}, {"id": "HS5-K-WALL", "ar": "16:9", "res": "2K", "ref": null, "p": "HS5-K-WALL. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial quality, NOT CGI, no plastic or waxy skin. No text, no letters, no logos, no watermark. Front view of a wall of four tall backlit barbershop mirrors in a row, each with softly rounded corners and a thin mint LED edge; in each mirror the reflection of a different young male barber (about 24, 28, 31, 36; one with a full beard, one with a skin fade and thin chain, one with curly hair, one with a shaved head and glasses), each standing relaxed behind an empty black barber chair, black t-shirts. a modern dark barbershop with deep aubergine-tinted walls (#24121f), black leather barber chairs, warm low light, large backlit mirrors with softly rounded corners and a thin cool mint LED light edge (#9fe3c6), NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up. Every door has exactly ONE handle. "}, {"id": "HS5-K-BERATUNG", "ar": "16:9", "res": "2K", "ref": null, "p": "HS5-K-BERATUNG. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial quality, NOT CGI, no plastic or waxy skin. No text, no letters, no logos, no watermark. In the backlit mirror: a young male barber in a black t-shirt stands behind a seated client (a young man about 24 (olive skin, dark brown eyes, short stubble, black barber cape) with long grown-out curly hair), both look into the mirror, the barber's flat hand rests on the side of the client's head showing where the fade will start, consultation before the cut. a modern dark barbershop with deep aubergine-tinted walls (#24121f), black leather barber chairs, warm low light, large backlit mirrors with softly rounded corners and a thin cool mint LED light edge (#9fe3c6), NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up. Every door has exactly ONE handle. "}, {"id": "HS5-K-CLIP", "ar": "16:9", "res": "2K", "ref": null, "p": "HS5-K-CLIP. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial quality, NOT CGI, no plastic or waxy skin. No text, no letters, no logos, no watermark. Close over-the-shoulder macro reflected in the mirror: a barber's tattooed hand blends a skin fade on the side of a client's head with a cordless clipper and guard, fine dark hair clippings falling onto the black cape, the thin mint light edge of the mirror in frame. a modern dark barbershop with deep aubergine-tinted walls (#24121f), black leather barber chairs, warm low light, large backlit mirrors with softly rounded corners and a thin cool mint LED light edge (#9fe3c6), NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up. Every door has exactly ONE handle. "}, {"id": "HS5-K-CLOSE", "ar": "16:9", "res": "2K", "ref": null, "p": "HS5-K-CLOSE. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial quality, NOT CGI, no plastic or waxy skin. No text, no letters, no logos, no watermark. Closing time in the barbershop: one empty black barber chair in front of a lit backlit mirror with mint edge, in the reflection in the background the team of four young male barbers laughing together, relaxed end of day. a modern dark barbershop with deep aubergine-tinted walls (#24121f), black leather barber chairs, warm low light, large backlit mirrors with softly rounded corners and a thin cool mint LED light edge (#9fe3c6), NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up. Every door has exactly ONE handle. "}, {"id": "HS5-K-AKADEMIE", "ar": "16:9", "res": "2K", "ref": null, "p": "HS5-K-AKADEMIE. Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, true-to-life colours, editorial quality, NOT CGI, no plastic or waxy skin. No text, no letters, no logos, no watermark. Evening class in the same dark aubergine barbershop: two young apprentices (one woman, one man, about 19) practise fades with cordless clippers on mannequin training heads at the mirror counter, a master barber with a shaved head and glasses watches and points, warm light, mint mirror edges. NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up. Every door has exactly ONE handle. "}];
"jobs "+HSK.length;