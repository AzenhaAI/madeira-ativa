const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const pages = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3]; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [k, html] of Object.entries(pages)) { fs.writeFileSync(out + '/_p.html', html); await p.goto('file://' + out + '/_p.html'); await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => Math.round(document.querySelector('.card').getBoundingClientRect().bottom)); if (r > 1500) console.log('OVERFLOW', k, r);
    await p.screenshot({ path: out + '/' + k + '.png', omitBackground: true }); } await b.close(); })();