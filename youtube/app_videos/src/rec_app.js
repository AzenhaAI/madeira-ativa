// Screen recorder for the app videos. Runs a scene script (apps_concepts/<app>.json) in Chromium and records
// every "rec" scene with the CDP screencast (frames + timestamps), the cursor path, clicks, zoom/overlay markers,
// app audio playback (mp3/blob) and a text dump for the placeholders.
// Usage: node rec_app.js <app.json> <outdir> [SceneId,SceneId...] [--mobile]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [, , SCRIPT, OUT, ONLY] = process.argv;
const MOBILE = process.argv.includes('--mobile');
const S = JSON.parse(fs.readFileSync(SCRIPT, 'utf8'));
const HAS_RETURN = S.scenes.some(sc => (sc.actions || []).some(a => a.do === 'return'));
let SCENES_DONE = 0;
const want = ONLY && !ONLY.startsWith('--') ? new Set(ONLY.split(',')) : null;
const VW = MOBILE ? 432 : 1440, VH = MOBILE ? 768 : 810, DSF = MOBILE ? 2.5 : 4 / 3;
const sleep = ms => new Promise(r => setTimeout(r, ms));
fs.mkdirSync(OUT, { recursive: true });

(async () => {
  const browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const ctx = await browser.newContext({ viewport: { width: VW, height: VH }, deviceScaleFactor: DSF, colorScheme: process.env.SCHEME || 'dark',
    locale: 'en-GB', timezoneId: 'Atlantic/Madeira', isMobile: MOBILE, hasTouch: MOBILE });
  await ctx.addInitScript(() => {
    window.__au = [];
    const pl = HTMLMediaElement.prototype.play;
    HTMLMediaElement.prototype.play = function () {
      const src = this.currentSrc || this.src || '';
      if (src && !src.startsWith('data:audio/wav;base64,UklGRiYAAAB')) {
        const rec = { t: performance.timeOrigin + performance.now(), src };
        window.__au.push(rec);
        if (src.startsWith('blob:')) fetch(src).then(r => r.blob()).then(b => new Promise(res => { const fr = new FileReader(); fr.onload = () => res(fr.result); fr.readAsDataURL(b); })).then(d => { rec.data = d; }).catch(() => {});
      }
      return pl.call(this);
    };
  });
  const NETAUD = [];
  ctx.on('response', async r => { try { if (!recOn || !/\/api\/tts/.test(r.url())) return; const t = (Date.now() - t0) / 1000; const body = await r.body(); NETAUD.push({ t, src: r.url(), data: 'data:audio/mpeg;base64,' + body.toString('base64') }); } catch (e) {} });
  const pages = [await ctx.newPage()];
  let page = pages[0], cdp = null, frames = [], dir = null, recOn = false, t0 = 0;
  let mouse = { x: VW / 2, y: VH / 2 }, cur = [], ev = [];
  const now = () => (Date.now() - t0) / 1000;

  async function startCast() {
    cdp = await ctx.newCDPSession(page);
    cdp.on('Page.screencastFrame', async f => {
      try { await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }); } catch (e) {}
      if (!recOn) return;
      const n = frames.length, fn = `f_${String(n).padStart(5, '0')}.jpg`;
      fs.writeFileSync(path.join(dir, fn), Buffer.from(f.data, 'base64'));
      frames.push({ t: now(), f: fn });
    });
    await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 88, maxWidth: Math.round(VW * DSF), maxHeight: Math.round(VH * DSF), everyNthFrame: 1 });
  }
  async function stopCast() { try { await cdp.send('Page.stopScreencast'); await cdp.detach(); } catch (e) {} cdp = null; }
  async function switchTo(p) { await stopCast(); page = p; await page.bringToFront(); await startCast(); }

  async function moveTo(x, y, ms = 650) {
    const sx = mouse.x, sy = mouse.y, n = Math.max(2, Math.round(ms / 16));
    for (let i = 1; i <= n; i++) {
      const u = i / n, e = u * u * (3 - 2 * u);
      mouse = { x: sx + (x - sx) * e, y: sy + (y - sy) * e };
      await page.mouse.move(mouse.x, mouse.y); cur.push({ t: now(), x: mouse.x, y: mouse.y });
      await sleep(16);
    }
  }
  async function box(sel) {
    const l = page.locator(sel).first();
    await l.waitFor({ state: 'visible', timeout: 8000 });
    await l.evaluate(el => { const r = el.getBoundingClientRect(); if (r.top < 90 || r.bottom > innerHeight - 110) el.scrollIntoView({ block: 'center', behavior: 'smooth' }); }).catch(() => {});
    let b = await l.boundingBox();
    for (let i = 0; i < 15; i++) { await sleep(120); const b2 = await l.boundingBox(); if (b && b2 && Math.abs(b2.y - b.y) < 0.5 && Math.abs(b2.x - b.x) < 0.5) { b = b2; break; } b = b2; }
    if (!b) throw new Error('no box ' + sel);
    return { l, b };
  }
  async function smoothScroll(target) {
    await page.evaluate(async (tg) => {
      const y0 = window.scrollY, y1 = Math.max(0, Math.min(tg, document.documentElement.scrollHeight - innerHeight)), T = 900, s = performance.now();
      await new Promise(res => { const st = () => { const u = Math.min(1, (performance.now() - s) / T), e = u * u * (3 - 2 * u); window.scrollTo(0, y0 + (y1 - y0) * e); u < 1 ? requestAnimationFrame(st) : res(); }; st(); });
    }, target);
    await sleep(150);
  }
  async function click(a) {
    const { l, b } = await box(a.sel);
    const fx = a.at ? a.at[0] : 0.5, fy = a.at ? a.at[1] : 0.5;
    const x = b.x + b.width * fx, y = b.y + b.height * fy;
    await moveTo(x, y);
    ev.push({ t: now(), kind: 'click', x, y });
    await page.mouse.down(); await sleep(60); await page.mouse.up();
  }
  const LOOPS = {
    // BullDozer quiz: play the remaining rounds quickly (sped up in post)
    bulldozer: async (a) => { for (let i = 0; i < (a.times || 7); i++) { if (await page.locator('#q-next').isVisible().catch(() => false)) { await click({ sel: '#q-next' }).catch(() => {}); await sleep(900); } await click({ sel: '.q-opt' }).catch(() => {}); await sleep(1400); } },
    papagaio: async (a) => { if (!a.times) return;
      for (let i = 0; i < a.times; i++) {
        const opts = page.locator('main button:not([id]):not(:has-text("Again")):not(:has-text("Hard")):not(:has-text("Good")):not(:has-text("Easy"))');
        const n = await opts.count().catch(() => 0);
        if (n) await click({ sel: `main button:not([id]):not(:has-text("Again")):not(:has-text("Hard")):not(:has-text("Good")):not(:has-text("Easy")) >> nth=${i % Math.max(1, n)}` }).catch(() => {});
        await sleep(700); await click({ sel: 'main button:has-text("Good")' }).catch(() => {}); await sleep(700);
      } },
  };

  const VARS = {};
  const sub = v => typeof v === 'string' ? v.replace(/\{([A-Z0-9_]+)\}/g, (m, k) => VARS[k] ?? m) : v;
  const ISO = {};
  if (S.app === 'BullDozer') {
    const p = await ctx.newPage(); await p.goto('https://azenha.ai/bulldozer/geo/', { waitUntil: 'networkidle' });
    for (const [v, t] of await p.evaluate(() => [...document.querySelector('#country-sel').options].map(o => [o.value, o.text]))) ISO[t.replace(/^\S+\s/, '').trim()] = v;
    await p.close();
  }
  const AFTER = {
    BullDozer: { B03: t => { const m = t.match(/It was\s+\S+\s+(.+?)\.\s*Full profile/); if (m) { VARS.R1_COUNTRY = m[1]; VARS.R1_ISO3 = ISO[m[1]] || ''; } } },
  };
  async function run(a0) {
    const a = Object.fromEntries(Object.entries(a0).map(([k, v]) => [k, sub(v)]));
    switch (a.do) {
      case 'goto':
        if (HAS_RETURN && page === pages[0] && SCENES_DONE > 0) { if (!pages[1]) pages.push(await ctx.newPage()); await switchTo(pages[1]); }
        await page.goto(a.url, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForLoadState('networkidle', { timeout: 12000 }).catch(() => {}); await sleep(600);
        for (const s of ['button:has-text("Decline")']) { const l = page.locator(s).first(); if (await l.isVisible().catch(() => false)) { await l.click({ timeout: 2000 }).catch(() => {}); await sleep(300); } }
        break;
      case 'continue': break;
      case 'newtab': { const p = await ctx.newPage(); pages.push(p); await switchTo(p); if (a.url) await run({ do: 'goto', url: a.url }); break; }
      case 'return': await switchTo(pages[0]); break;
      case 'dismiss': for (const s of a.sels || []) { const l = page.locator(s).first(); if (await l.isVisible().catch(() => false)) { await l.click({ timeout: 2000 }).catch(() => {}); await sleep(300); } } break;
      case 'css': await page.addStyleTag({ content: a.css }).catch(e => console.log('css', e.message)); break;
      case 'wait': await sleep(a.ms || 1000); break;
      case 'click': await click(a); await sleep(400); break;
      case 'hover': { const { b } = await box(a.sel); await moveTo(b.x + b.width / 2, b.y + b.height / 2, 800); await sleep(500); break; }
      case 'type': { await click({ sel: a.sel }); await page.keyboard.type(a.text, { delay: a.delayMs || 50 }); break; }
      case 'paste': case 'fill': { await click({ sel: a.sel }); await page.locator(a.sel).first().fill(a.text ?? String(a.value)); break; }
      case 'press': await page.keyboard.press(a.key); await sleep(500); break;
      case 'select': { const { b } = await box(a.sel); await moveTo(b.x + b.width / 2, b.y + b.height / 2); await page.locator(a.sel).first().selectOption(String(a.value)); await sleep(600); break; }
      case 'setRange': { const { b } = await box(a.sel); await moveTo(b.x + b.width / 2, b.y + b.height / 2);
        await page.locator(a.sel).first().evaluate((el, v) => { el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); }, a.value); await sleep(600); break; }
      case 'scroll': {
        if (a.to === 'top') await smoothScroll(0);
        else if (a.to) { const l = page.locator(a.to).first(); await l.waitFor({ timeout: 8000 }); const y = await l.evaluate(el => el.getBoundingClientRect().top + window.scrollY); await smoothScroll(y - 140); }
        else await smoothScroll((await page.evaluate(() => window.scrollY)) + (a.by || 400));
        break; }
      case 'drag': { const { b } = await box(a.sel); const p0 = [b.x + b.width * a.from[0], b.y + b.height * a.from[1]], p1 = [b.x + b.width * a.to[0], b.y + b.height * a.to[1]];
        await moveTo(...p0); await page.mouse.down(); const n = Math.round((a.ms || 1500) / 16);
        for (let i = 1; i <= n; i++) { const u = i / n; mouse = { x: p0[0] + (p1[0] - p0[0]) * u, y: p0[1] + (p1[1] - p0[1]) * u }; await page.mouse.move(mouse.x, mouse.y); cur.push({ t: now(), ...mouse }); await sleep(16); }
        await page.mouse.up(); break; }
      case 'sweep': { const { b } = await box(a.sel); await moveTo(b.x + 8, b.y + b.height / 2);
        await page.locator(a.sel).first().evaluate(async (el, ms) => { const lo = +el.min, hi = +el.max, T = ms, s = performance.now();
          await new Promise(res => { const st = () => { const u = Math.min(1, (performance.now() - s) / T); el.value = Math.round(lo + (hi - lo) * u); el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); u < 1 ? setTimeout(st, 40) : res(); }; st(); }); }, a.ms || 12000);
        break; }
      case 'blurSection': await page.evaluate((re) => { const rx = new RegExp(re, 'i');
          for (const h of document.querySelectorAll('h2,h3')) if (rx.test(h.textContent)) { const sec = h.closest('section') || h.parentElement; for (const c of sec.children) if (c !== h && !c.contains(h)) c.style.filter = 'blur(9px)'; } }, a.match); break;
      case 'zoom': { try { const l = page.locator(a.sel).first(); await l.waitFor({ timeout: 6000 }); const b = await l.boundingBox(); ev.push({ t: now(), kind: 'zoom', box: b }); } catch (e) { ev.push({ t: now(), kind: 'zoom', box: null }); } break; }
      case 'overlay': ev.push({ t: now(), kind: 'overlay', note: a.note }); break;
      case 'loop': await LOOPS[S.app.toLowerCase()]?.(a); break;
      case 'optional': try { await run(a.action); } catch (e) { console.log('  optional failed', e.message.split('\n')[0]); } break;
      default: console.log('  unknown action', a.do);
    }
  }

  for (const sc of S.scenes) {
    if (sc.type !== 'rec' && !(sc.type === 'photo' && (sc.actions || []).length)) continue;
    if (want && !want.has(sc.id)) continue;
    dir = path.join(OUT, sc.id); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    frames = []; cur = []; ev = []; NETAUD.length = 0; const errs = [];
    if (!cdp) await startCast();
    await page.evaluate(() => { window.__au = []; }).catch(() => {});
    const acts = sc.actions || [];
    // pre-roll: run the first goto + dismiss before recording starts, so every shot opens on a loaded page
    let k = 0;
    while (k < acts.length && ['goto', 'dismiss', 'css', 'continue', 'return', 'newtab'].includes(acts[k].do)) { try { await run(acts[k]); } catch (e) { errs.push(`${acts[k].do}: ${e.message.split('\n')[0]}`); } k++; }
    await sleep(400);
    t0 = Date.now(); recOn = true; cur = []; ev = [];
    cur.push({ t: 0, x: mouse.x, y: mouse.y });
    await page.mouse.move(mouse.x + 1, mouse.y); // force one paint
    await sleep(500);
    for (; k < acts.length; k++) {
      const a = acts[k];
      try { await run(a); } catch (e) { errs.push(`${a.do} ${a.sel || a.to || ''}: ${e.message.split('\n')[0]}`); console.log(`  ${sc.id} FAIL ${a.do} ${a.sel || a.to || ''}`); }
    }
    const hold = Math.max(1500, (sc.dur || 15) * 1000 - (Date.now() - t0));
    await sleep(Math.min(hold, 12000));
    recOn = false;
    const au = await page.evaluate(() => window.__au).catch(() => []);
    const tOrigin = t0;
    const audio = (au || []).filter(r => !r.src.startsWith('blob:')).map(r => ({ t: (r.t - tOrigin) / 1000, src: r.src, data: r.data })).concat(NETAUD.splice(0).map(x => ({ ...x, t: x.t + 0.2 })));
    const text = await page.evaluate(() => document.body.innerText).catch(() => '');
    fs.writeFileSync(path.join(dir, 'text.txt'), text);
    AFTER[S.app]?.[sc.id]?.(text);
    fs.writeFileSync(path.join(OUT, 'vars.json'), JSON.stringify(VARS, null, 1));
    await page.screenshot({ path: path.join(dir, 'end.png') }).catch(() => {});
    fs.writeFileSync(path.join(dir, 'rec.json'), JSON.stringify({ id: sc.id, dsf: DSF, vw: VW, vh: VH, len: now(), frames, cursor: cur, events: ev, audio, errors: errs, url: page.url() }, null, 0));
    SCENES_DONE++;
    console.log(`${sc.id}: ${frames.length} frames, ${now().toFixed(1)} s, ${errs.length} errors, ${audio.length} audio`);
  }
  await browser.close();
})();
