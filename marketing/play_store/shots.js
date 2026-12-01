const { chromium, devices } = require('playwright'); const fs = require('fs');
const SHOTS = JSON.parse(fs.readFileSync(process.argv[2]));
(async () => { const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 780 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, userAgent: devices['iPhone 13'].userAgent });
  const p = await ctx.newPage();
  for (const s of SHOTS) {
    try { await p.goto(s.url, { waitUntil: 'networkidle', timeout: 45000 }); } catch (e) { console.log('timeout', s.url); }
    await p.waitForTimeout(1500); for (const t of ['Decline', 'Reject', 'Recusar', 'Ablehnen', 'Отклонить']) { const l = p.getByRole('button', { name: t }); if (await l.count()) { await l.first().click().catch(() => {}); break; } }
    await p.waitForTimeout(2500); await p.evaluate(() => { for (const b of document.querySelectorAll('button')) if (/^(Decline|Recusar|Ablehnen|Отклонить)$/.test(b.textContent.trim())) b.click(); }); await p.waitForTimeout(800); if (s.scroll) { await p.evaluate(y => window.scrollTo(0, y), s.scroll); await p.waitForTimeout(1200); }
    await p.screenshot({ path: 'raw/' + s.id + '.png' }); console.log('ok', s.id); }
  await b.close(); })();
