#!/usr/bin/env python3
"""Vertical (9:16) "facts walk" for TikTok / Reels / Shorts: full-frame slow-motion footage with one fact card per scene.
Usage: vfacts.py seg <i> | vfacts.py build [lang]"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.dirname(H); SP = os.path.dirname(L); RAW = f"{SP}/icloud/raw"
OUT = f"{H}/vout"; os.makedirs(OUT, exist_ok=True)
SPEED, XF, END = 0.6, 0.8, 4.5
SCENES = [("05_IMG_3592.MOV", 4.0, 5.0), ("07_IMG_3594.MOV", 7.6, 5.0), ("09_IMG_3596.MOV", 53.0, 5.0), ("14_IMG_3601.MOV", 101.8, 5.0),
          ("10_IMG_3597.MOV", 8.0, 6.0), ("15_IMG_3602.MOV", 30.0, 5.0), ("21_IMG_3608.MOV", 44.6, 5.0)]
CARDS = json.load(open(f"{H}/vcards.json"))


def run(*a): subprocess.run(list(a), check=True)
def seg(i):
    src, t0, d = SCENES[i]; o = f"{OUT}/seg_{i}.mp4"; trf = f"{OUT}/seg_{i}.trf"
    if os.path.exists(o): return o
    run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(t0), "-t", str(d), "-i", f"{RAW}/{src}", "-vf", f"scale=1080:1920,vidstabdetect=shakiness=6:accuracy=12:result={trf}", "-f", "null", "-")
    vf = (f"scale=1080:1920:flags=lanczos,vidstabtransform=input={trf}:smoothing=25:zoom=4:optzoom=0:interpol=bicubic,unsharp=5:5:0.4,"
          f"setpts=PTS/{SPEED},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,trim=duration={d / SPEED:.3f},setpts=PTS-STARTPTS,format=yuv420p")
    run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(t0), "-t", str(d), "-i", f"{RAW}/{src}", "-an", "-vf", vf, "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-r", "30", o)
    print("seg", i, flush=True); return o


if sys.argv[1] == "seg": seg(int(sys.argv[2])); sys.exit()
lang = sys.argv[2] if len(sys.argv) > 2 else "en"
FD = "/usr/share/fonts/opentype/inter/"
def icon(n, size=52):
    s = open(f"{H}/icons/{n}.svg").read(); s = s[s.index("<svg"):]
    return s.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"').replace("currentColor", "#ffd229")
import base64
CSS = f"""
@font-face{{font-family:I;font-weight:500;src:url(file://{FD}Inter-Medium.otf)}}
@font-face{{font-family:I;font-weight:700;src:url(file://{FD}Inter-Bold.otf)}}
@font-face{{font-family:D;font-weight:900;src:url(file://{FD}InterDisplay-Black.otf)}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;background:transparent;font-family:I;color:#f5f2ea}}
.card{{position:absolute;left:56px;top:250px;width:968px;background:rgba(10,26,18,.60);border-radius:34px;padding:44px 48px 48px;border:1px solid rgba(245,242,234,.12)}}
.row{{display:flex;align-items:center;gap:22px;margin-bottom:22px}}
.ic{{width:92px;height:92px;border-radius:50%;border:3px solid #ffd229;display:flex;align-items:center;justify-content:center;flex:none}}
.k{{font-weight:700;font-size:30px;letter-spacing:.13em;color:#ffd229;text-transform:uppercase}}
.h{{font-family:D;font-weight:900;font-size:78px;line-height:1.05;margin-bottom:20px}}
.b{{font-weight:500;font-size:44px;line-height:1.32;color:#eef0e6}}
.pill{{display:inline-block;background:#d64545;color:#fff;font-weight:700;font-size:36px;letter-spacing:.14em;padding:10px 28px;border-radius:999px}}
.brand{{position:absolute;left:60px;top:150px;display:flex;align-items:center;gap:16px;opacity:.9}}
.brand img{{width:60px;height:60px;border-radius:14px}} .brand span{{font-family:D;font-weight:900;font-size:40px;text-shadow:0 2px 12px rgba(0,0,0,.6)}} .brand i{{font-style:normal;color:#ffd229}}
"""
def page(b): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{b}</body></html>"
pages = {}
for i, c in enumerate(CARDS):
    t = c[lang]; head = f'<div class="pill">{t["pill"]}</div>' if t.get("pill") else f'<div class="ic">{icon(c["icon"])}</div>'
    pages[f"v_{lang}_{i}"] = page(f'<div class="card"><div class="row">{head}<div class="k">{t["k"]}</div></div><div class="h">{t["h"]}</div><div class="b">{t["b"]}</div></div>')
ib = base64.b64encode(open(f"{SP}/icons/ativa.png", "rb").read()).decode()
STOPW = {"en": "STOP", "pt": "STOP", "de": "STOPP", "ru": "СТОП"}[lang]
pages[f"v_stop_{lang}"] = page(f'<div style="position:absolute;left:0;width:1080px;top:900px;text-align:center"><span style="display:inline-block;background:#d64545;color:#fff;font-family:D;font-weight:900;font-size:220px;letter-spacing:.04em;padding:8px 60px 18px;border-radius:44px;box-shadow:0 14px 50px rgba(0,0,0,.45)">{STOPW}</span></div>')
pages["v_brand"] = page(f'<div class="brand"><img src="data:image/png;base64,{ib}"><span>Madeira <i>Ativa</i></span></div>')
json.dump(pages, open(f"{OUT}/pages.json", "w"))
import re
js = open(f"{H}/render.js").read().replace("width: 1920, height: 1080", "width: 1080, height: 1920"); open(f"{OUT}/render_v.js", "w").write(js)
run("node", f"{OUT}/render_v.js", f"{OUT}/pages.json", OUT)
if "--preview" in sys.argv: sys.exit()

segs = [seg(i) for i in range(len(SCENES))]; durs = [d / SPEED for _, _, d in SCENES]; offs = [0.0]
for d in durs[:-1]: offs.append(offs[-1] + d - XF)
END0 = offs[-1] + durs[-1] - XF; T = END0 + END
inp, fc, prev = [], [], "[0:v]"
for s in segs: inp += ["-i", s]
n = len(segs); inp += ["-loop", "1", "-t", str(END), "-i", f"{L}/out/endcard.png"]
for k in range(1, n): fc.append(f"{prev}[{k}:v]xfade=transition=fade:duration={XF}:offset={offs[k]:.3f}[x{k}]"); prev = f"[x{k}]"
idx = n + 1
def add(png, a, b, fade=0.5):
    global idx, prev
    inp.extend(["-loop", "1", "-framerate", "30", "-t", f"{b - a:.3f}", "-i", png])
    fc.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d={fade}:alpha=1,fade=t=out:st={b - a - fade:.3f}:d={fade}:alpha=1,setpts=PTS+{a:.3f}/TB[o{idx}]")
    fc.append(f"{prev}[o{idx}]overlay=eof_action=pass:enable='between(t,{a:.3f},{b:.3f})'[v{idx}]"); prev = f"[v{idx}]"; idx += 1
add(f"{OUT}/v_brand.png", 0.0, END0 + 0.3, fade=0.3)
for i in range(n): add(f"{OUT}/v_{lang}_{i}.png", offs[i] + (0.25 if i == 0 else 0.7), offs[i] + durs[i] - 0.6)
add(f"{OUT}/v_stop_{lang}.png", offs[4] + 0.5, offs[4] + 3.4, fade=0.3)
fc.append(f"[{n}:v]fps=30,format=yuv420p,setsar=1,settb=1/15360[c];{prev}[c]xfade=transition=fade:duration={XF}:offset={END0:.3f}[v]")
inp += ["-i", f"{L}/music/calm_game.mp3"]
fc.append(f"[{idx}:a]atrim=0:{T:.3f},afade=t=in:d=0.6,afade=t=out:st={T - 2.5:.2f}:d=2.5,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,aformat=channel_layouts=stereo[a]")
open(f"{OUT}/fc_{lang}.txt", "w").write(";\n".join(fc)); o = f"{OUT}/levada_serra_facts_walk_{lang}_1080x1920.mp4"
run("ffmpeg", "-loglevel", "error", "-y", *inp, "-filter_complex_script", f"{OUT}/fc_{lang}.txt", "-map", "[v]", "-map", "[a]", "-t", f"{T:.3f}",
    "-c:v", "libx264", "-crf", "21", "-maxrate", "8M", "-bufsize", "16M", "-preset", "medium", "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", o)
print("done", lang, f"{T:.1f}s")
