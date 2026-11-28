const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1.2 });
  await p.goto('https://azenha.ai/ativa/events.html', { waitUntil: 'networkidle', timeout: 60000 });
  await p.waitForTimeout(2500);
  for (const lab of ['Year', 'Trail']) { const el = p.getByText(lab, { exact: true }).first(); await el.click().catch(e => console.log('no', lab)); await p.waitForTimeout(1500); }
  await p.evaluate(() => { for (const el of document.querySelectorAll('*')) { const s = getComputedStyle(el); if ((s.position === 'fixed' || s.position === 'sticky') && el.getBoundingClientRect().height < 300) el.style.display = 'none'; } });
  await p.screenshot({ path: 'shots/events_trail.png', fullPage: true });
  console.log(await p.evaluate(() => document.body.innerText.slice(0, 1500)));
  await b.close();
})();
