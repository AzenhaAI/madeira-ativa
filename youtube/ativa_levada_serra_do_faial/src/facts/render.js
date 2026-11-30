const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const pages = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const [k, html] of Object.entries(pages)) {
    const f = out + '/_' + k + '.html'; fs.writeFileSync(f, html); await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: out + '/' + k + '.png', omitBackground: true });
  }
  await b.close();
})();
