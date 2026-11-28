// Frame-by-frame desktop recording (1920x1080) with a scripted mouse.
// node rec_desktop.js plan.json outdir     plan: {fps, scenes:[{url, dur, actions:[...]}]}
// actions: {t, scroll: y, dur} | {t, move: selector | [x,y], dur} (mouse glides, page hovers) | {t, click: selector}
const { chromium } = require('playwright');
const fs = require('fs');
const [planPath, outDir] = process.argv.slice(2);
const plan = JSON.parse(fs.readFileSync(planPath, 'utf8'));
const ease = u => u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, colorScheme: 'dark', locale: 'en-GB' });
  const cursor = [];
  let frame = 0, mx = 1500, my = 700;
  for (const sc of plan.scenes) {
    await p.goto(sc.url, { waitUntil: 'networkidle', timeout: 90000 }).catch(() => {});
    await p.waitForTimeout(2500);
    await p.evaluate(() => {   // drop cookie / install banners
      for (const el of document.querySelectorAll('body *')) {
        const cs = getComputedStyle(el); if (cs.position !== 'fixed') continue;
        const t = el.innerText || ''; if (/Install|cookie|Analytics|Get the app/i.test(t) && t.length < 400 && !el.closest('nav,header')) el.remove();
      }
    }).catch(() => {});
    if (sc.startY !== undefined) await p.evaluate(y => window.scrollTo(0, y), sc.startY);
    const n = Math.round(sc.dur * plan.fps), done = new Set();
    let scroll = null, move = null;
    for (let i = 0; i < n; i++) {
      const t = i / plan.fps;
      for (let k = 0; k < sc.actions.length; k++) {
        const a = sc.actions[k]; if (done.has(k) || t < a.t) continue; done.add(k);
        if (a.scroll !== undefined) scroll = { from: await p.evaluate(() => scrollY), to: a.scroll, t0: t, dur: a.dur || 1.5 };
        if (a.move !== undefined) {
          let tx, ty;
          if (Array.isArray(a.move)) [tx, ty] = a.move;
          else { const bx = await p.locator(a.move).first().boundingBox().catch(() => null); if (bx) { tx = bx.x + bx.width / 2; ty = bx.y + bx.height / 2; } }
          if (tx !== undefined) move = { fx: mx, fy: my, tx, ty, t0: t, dur: a.dur || 1.0 };
        }
        if (a.click) await p.locator(a.click).first().click({ timeout: 3000 }).catch(e => console.log('click failed', a.click));
      }
      if (scroll) { const u = Math.min(1, (t - scroll.t0) / scroll.dur); await p.evaluate(y => scrollTo(0, y), scroll.from + (scroll.to - scroll.from) * ease(u)); if (u >= 1) scroll = null; }
      if (move) { const u = Math.min(1, (t - move.t0) / move.dur), e = ease(u); mx = move.fx + (move.tx - move.fx) * e; my = move.fy + (move.ty - move.fy) * e; await p.mouse.move(mx, my); if (u >= 1) move = null; }
      await p.screenshot({ path: `${outDir}/f${String(frame).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 90 });
      cursor.push([Math.round(mx), Math.round(my)]); frame++;
    }
    console.log('scene', sc.url.slice(0, 60), n);
  }
  fs.writeFileSync(`${outDir}/cursor.json`, JSON.stringify(cursor));
  await b.close();
})();
