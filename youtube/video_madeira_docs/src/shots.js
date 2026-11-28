const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1.2 });
  for (const [n, u] of [['miut', 'https://azenha.ai/ativa/series/miut'], ['orient', 'https://azenha.ai/ativa/orienteering.html'], ['events', 'https://azenha.ai/ativa/events.html'], ['levadas', 'https://azenha.ai/ativa/levada.html']]) {
    await p.goto(u, { waitUntil: 'networkidle', timeout: 60000 }).catch(e => console.log('goto', n, e.message));
    await p.waitForTimeout(3500);
    await p.evaluate(() => { for (const el of document.querySelectorAll('*')) { const s = getComputedStyle(el); if ((s.position === 'fixed' || s.position === 'sticky') && el.getBoundingClientRect().height < 300) el.style.display = 'none'; } });
    await p.screenshot({ path: `shots/${n}.png`, fullPage: true });
    console.log(n, await p.title());
  }
  await b.close();
})();
