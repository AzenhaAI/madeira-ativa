#!/usr/bin/env python3
"""Static cuts from the PR 23 story cards: Pinterest pins (1000x1500), Instagram/Facebook carousel slides (1080x1350), LinkedIn PDF carousel."""
import base64, io, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); src = open(f"{HERE}/az_wide.py").read(); __file__ = f"{HERE}/az_wide.py"
exec(src[:src.index('\nFD = "/usr')])
OUTP = f"{HERE}/static"; os.makedirs(OUTP + "/frames", exist_ok=True); FD = "/usr/share/fonts/opentype/inter/"
FRAME_T = {"intro": None, "capit": None, "archsign": None}
def frame(scene):
    p = f"{OUTP}/frames/{scene}.jpg"
    if not os.path.exists(p):
        if scene in STILL: subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", STILL[scene][0], "-q:v", "3", p], check=True)
        else:
            w = plan[scene]; subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(w["t0"] + w["dur"] / 2), "-i", RAW, "-frames:v", "1", "-q:v", "3", p], check=True)
    return "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()
def css(W, Hh, ph, vs=0.78):
    return f"""
@font-face{{font-family:I;font-weight:400;src:url(file://{FD}Inter-Regular.otf)}} @font-face{{font-family:I;font-weight:500;src:url(file://{FD}Inter-Medium.otf)}}
@font-face{{font-family:I;font-weight:700;src:url(file://{FD}Inter-Bold.otf)}} @font-face{{font-family:D;font-weight:900;src:url(file://{FD}InterDisplay-Black.otf)}}
*{{margin:0;box-sizing:border-box}} html,body{{width:{W}px;height:{Hh}px;background:#16261d;font-family:I;color:#f5f2ea;overflow:hidden}}
.ph{{width:{W}px;height:{ph}px;background-size:cover;background-position:center 55%}}
.tag{{position:absolute;left:44px;top:36px;background:#d64545;color:#fff;font-family:D;font-weight:900;font-size:38px;padding:6px 20px 9px;border-radius:12px}}
.tx{{padding:34px 48px 0}} .k{{font-weight:700;font-size:24px;letter-spacing:.14em;color:#ffd229;text-transform:uppercase;margin-bottom:10px}}
.h{{font-family:D;font-weight:900;font-size:58px;line-height:1.05;margin-bottom:14px}} .b{{font-weight:500;font-size:30px;line-height:1.34;color:#e6eadf}}
.vz{{position:absolute;left:48px;bottom:96px;width:{W - 96}px;background:rgba(245,242,234,.07);border:1px solid rgba(245,242,234,.14);border-radius:24px;padding:26px 30px;display:flex;justify-content:center}}
.vz svg{{width:{int((W - 156) * vs)}px;height:auto}}
.ft{{position:absolute;left:48px;right:48px;bottom:30px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:25px}} .ft i{{font-style:normal;color:#ffd229}}
.st .k,.st .ft i{{color:#C9A227}}
"""
def page(c, W, Hh, ph, n=None, vs=0.78):
    st = " st" if c.get("studio") else ""; v = "" if c.get("viz") in (None, "qr") else f'<div class="vz">{viz(c["viz"])}</div>'
    if not v: ph = Hh - 420
    num = f"{n[0]}/{n[1]}" if n else "azenha.ai/ativa"
    return (f'<!doctype html><html><head><meta charset=utf-8><style>{css(W, Hh, ph, vs)}</style></head><body class="{st.strip()}"><div class="ph" style="background-image:url({frame(c["scene"])})"></div>'
            f'<div class="tag">PR 23</div><div class="tx"><div class="k">{c["k"]}</div><div class="h">{c["h"]}</div><div class="b">{c["b"].replace("<br>", " ")}</div></div>{v}'
            f'<div class="ft"><span>Madeira <i>Ativa</i> · Levada da Azenha</span><span>{num}</span></div></body></html>')
PINS = [c for c in CARDS if c.get("viz") and c["viz"] != "qr"]
CAR = [c for c in CARDS if c["scene"] in ("intro", "start", "wash", "wall", "rail", "archsign", "fall", "stones", "capit", "water")]
pages = {}
for c in PINS: pages[f"pin_{c['scene']}"] = page(c, 1000, 1500, 430, None, 0.72)
for i, c in enumerate(CAR): pages[f"car_{i + 1:02d}_{c['scene']}"] = page(c, 1080, 1350, 330, (i + 1, len(CAR)), 0.66)
json.dump(pages, open(f"{OUTP}/pages.json", "w"))
open(f"{OUTP}/r.js", "w").write("""const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const pages = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3]; const b = await chromium.launch();
  for (const [k, html] of Object.entries(pages)) { const pin = k.startsWith('pin'); const p = await b.newPage({ viewport: pin ? { width: 1000, height: 1500 } : { width: 1080, height: 1350 } });
    const f = out + '/_' + k + '.html'; fs.writeFileSync(f, html); await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready);
    const ov = await p.evaluate(() => { const t = document.querySelector('.tx').getBoundingClientRect(); const v = document.querySelector('.vz'); return v ? Math.round(v.getBoundingClientRect().top - t.bottom) : 999; });
    if (ov < 8) console.log('OVERLAP', k, ov); await p.screenshot({ path: out + '/' + k + '.png' }); fs.unlinkSync(f); await p.close(); }
  await b.close(); })();""")
subprocess.run(["node", f"{OUTP}/r.js", f"{OUTP}/pages.json", OUTP], check=True)
from PIL import Image
ims = [Image.open(f"{OUTP}/{k}.png").convert("RGB") for k in sorted(pages) if k.startswith("car_")]
ims[0].save(f"{OUTP}/pr23_levada_da_azenha_carousel_linkedin.pdf", save_all=True, append_images=ims[1:], resolution=144)
print(len(PINS), "pins,", len(CAR), "slides")
