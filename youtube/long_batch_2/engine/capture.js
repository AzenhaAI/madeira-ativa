// capture.js shots <page> <dir> <t,t,..>  |  capture.js video <page> <out.mp4> <from> <to>
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const fs = require('fs');
(async () => {
  const [mode, page, out, a, b] = process.argv.slice(2);
  const br = await chromium.launch({ args: ['--force-color-profile=srgb', '--font-render-hinting=none'] });
  const pg = await br.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const errs = []; pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => m.type() === 'error' && errs.push(m.text()));
  await pg.goto('file://' + page); await pg.evaluate(() => document.fonts.ready);
  if (errs.length) { console.error('PAGE ERRORS', errs.slice(0, 5)); process.exit(1); }
  const cdp = await pg.context().newCDPSession(pg);
  const shot = async q => Buffer.from((await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: q, optimizeForSpeed: true })).data, 'base64');
  if (mode === 'shots') {
    for (const t of a.split(',').map(Number)) { await pg.evaluate(t => seek(t), t); fs.writeFileSync(`${out}/${String(Math.round(t * 1000)).padStart(8, '0')}.jpg`, await shot(90)); }
  } else {
    const N0 = +a, N1 = +b, fps = 30;
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', '30', '-i', '-', '-vf', 'scale=in_range=full:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'veryfast', '-crf', '18', '-g', '60', '-threads', '1', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-video_track_timescale', '30000', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    let last = null, taken = 0;
    for (let n = N0; n < N1; n++) {
      const dirty = await pg.evaluate(t => seek(t), n / fps);
      if (dirty || !last) { last = await shot(94); taken++; }
      if (!ff.stdin.write(last)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); const code = await new Promise(r => ff.on('close', r));
    console.log(`segment ${N0}-${N1}: ${taken} drawn of ${N1 - N0}`); if (code) process.exit(1);
  }
  if (errs.length) { console.error('PAGE ERRORS', errs.slice(0, 5)); process.exit(1); }
  await br.close();
})().catch(e => { console.error(e); process.exit(1); });
