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
