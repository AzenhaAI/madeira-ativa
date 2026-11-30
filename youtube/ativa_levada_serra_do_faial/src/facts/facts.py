#!/usr/bin/env python3
"""Slow walk "with facts": the slow-TV segments + side-column fact cards (icons), brand mark, GPS altitude, closure block with QR.
Cards are rendered as transparent PNGs from HTML (Playwright), then overlaid with ffmpeg. Subtitles in en/pt/de/ru carry the card texts."""
import base64, io, json, os, subprocess, sys
import qrcode
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.dirname(H); SP = os.path.dirname(L)
sys.path.insert(0, f"{SP}/apprec")
OUT = f"{H}/out"; os.makedirs(OUT, exist_ok=True); SEG = f"{L}/slow"
SPEED, XF, END, FW, FH = 0.6, 1.2, 20.0, 1920, 1080
URL = "https://azenha.ai/ativa/?utm_source=youtube&utm_medium=video&utm_campaign=slowwalk"
plan = [w for w in json.load(open(f"{L}/slow_plan.json")) if not (w["src"] == "09_IMG_3596.MOV" and w["t0"] < 20)]
ALT = {"01_IMG_3588.MOV": 858, "05_IMG_3592.MOV": 831, "06_IMG_3593.MOV": 836, "07_IMG_3594.MOV": 844, "10_IMG_3597.MOV": 829,
       "15_IMG_3602.MOV": 881, "21_IMG_3608.MOV": 836, "24_IMG_3611.MOV": 826}  # GPS altitude stored in the clip, m
durs = [w["dur"] / SPEED for w in plan]; offs = [0.0]
for d in durs[:-1]: offs.append(offs[-1] + d - XF)
T_foot = offs[-1] + durs[-1]; T = T_foot - XF + END; END0 = T_foot - XF
ci = next(i for i, w in enumerate(plan) if w["src"] == "10_IMG_3597.MOV"); C0 = offs[ci]
CARDS = json.load(open(f"{H}/cards.json"))


def b64(p): return base64.b64encode(open(p, "rb").read()).decode()
def icon(n, color="#ffd229", size=44):
    s = open(f"{H}/icons/{n}.svg").read(); s = s[s.index("<svg"):]
    return s.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"').replace("currentColor", color)
def qr_uri():
    q = qrcode.QRCode(border=2, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(URL); q.make()
    im = q.make_image(fill_color="#16382A", back_color="#f5f2ea"); b = io.BytesIO(); im.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


FD = "/usr/share/fonts/opentype/inter/"
CSS = f"""
@font-face{{font-family:I;font-weight:400;src:url(file://{FD}Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:500;src:url(file://{FD}Inter-Medium.otf)}}
@font-face{{font-family:I;font-weight:700;src:url(file://{FD}Inter-Bold.otf)}}
@font-face{{font-family:D;font-weight:900;src:url(file://{FD}InterDisplay-Black.otf)}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1920px;height:1080px;background:transparent;font-family:I;color:#f5f2ea}}
.col{{position:absolute;width:556px;top:0;height:1080px;display:flex;flex-direction:column;justify-content:center}}
.left{{left:50px}} .right{{left:1314px}}
.card{{background:rgba(10,26,18,.56);border-radius:26px;padding:34px 36px 36px;border:1px solid rgba(245,242,234,.10)}}
.ic{{width:76px;height:76px;border-radius:50%;border:2px solid #ffd229;display:flex;align-items:center;justify-content:center;margin-bottom:22px}}
.k{{font-weight:700;font-size:22px;letter-spacing:.14em;color:#ffd229;text-transform:uppercase;margin-bottom:10px}}
.h{{font-family:D;font-weight:900;font-size:50px;line-height:1.06;margin-bottom:16px}}
.b{{font-weight:500;font-size:31px;line-height:1.34;color:#eef0e6}}
.pill{{display:inline-block;background:#d64545;color:#fff;font-weight:700;font-size:26px;letter-spacing:.14em;padding:8px 20px;border-radius:999px;margin-bottom:18px}}
.qr{{width:300px;height:300px;border-radius:18px;display:block;margin:0 0 20px}}
.u{{font-weight:700;font-size:34px;color:#ffd229}}
.brand{{position:absolute;left:54px;top:992px;display:flex;align-items:center;gap:14px;opacity:.78}}
.brand img{{width:46px;height:46px;border-radius:11px}} .brand span{{font-family:D;font-weight:900;font-size:30px}} .brand i{{font-style:normal;color:#ffd229}}
.track{{position:absolute;left:1340px;top:70px;width:500px;height:4px;background:rgba(245,242,234,.35);border-radius:2px}}
.flag{{position:absolute;top:36px;font-weight:700;font-size:18px;letter-spacing:.1em;color:#f5f2ea;opacity:.85;transform:translateX(-50%);text-transform:uppercase}}
.tick{{position:absolute;top:60px;width:3px;height:24px;background:#d64545}}
.alt{{position:absolute;left:1340px;top:104px;font-weight:700;font-size:20px;letter-spacing:.12em;color:#ffd229;text-transform:uppercase}}
.alt b{{display:block;text-transform:none;font-family:D;font-weight:900;font-size:46px;letter-spacing:0;color:#f5f2ea;margin-top:2px}}
"""
def page(body): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"
def card(c):
    side = c.get("side", "left"); inner = ""
    if c.get("pill"): inner += f'<div class="pill">{c["pill"]}</div><br>'
    if c.get("icon"): inner += f'<div class="ic">{icon(c["icon"])}</div>'
    if c.get("qr"): inner += f'<img class="qr" src="{qr_uri()}">'
    if c.get("k"): inner += f'<div class="k">{c["k"]}</div>'
    if c.get("h"): inner += f'<div class="h">{c["h"]}</div>'
    if c.get("b"): inner += f'<div class="b">{c["b"]}</div>'
    if c.get("u"): inner += f'<div class="u">{c["u"]}</div>'
    return page(f'<div class="col {side}"><div class="card">{inner}</div></div>')


pages = {}
for i, c in enumerate(CARDS): pages[f"card_{i:02d}"] = card(c)
fx = 1340 + 500 * (C0 + 4) / END0
pages["brand"] = page(f'<div class="brand"><img src="data:image/png;base64,{b64(SP + "/icons/ativa.png")}"><span>Madeira <i>Ativa</i></span></div>'
                      f'<div class="track"></div><div class="tick" style="left:{fx:.0f}px"></div><div class="flag" style="left:{fx:.0f}px">closed bridge</div>')
pages["dot"] = page('<div style="position:absolute;left:0;top:0;width:18px;height:18px;border-radius:50%;background:#ffd229;box-shadow:0 0 0 4px rgba(10,26,18,.5)"></div>')
for a in sorted(set(ALT.values())): pages[f"alt_{a}"] = page(f'<div class="alt">GPS altitude<b>{a} m</b></div>')
json.dump(pages, open(f"{OUT}/pages.json", "w"))
subprocess.run(["node", f"{H}/render.js", f"{OUT}/pages.json", OUT], check=True)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{OUT}/dot.png", "-vf", "crop=26:26:0:0", f"{OUT}/dot_s.png"], check=True)

# end card with QR
from PIL import Image, ImageDraw, ImageFont
ec = Image.open(f"{SEG}/endcard.png").convert("RGB"); q = Image.open(io.BytesIO(base64.b64decode(qr_uri().split(",")[1]))).convert("RGB").resize((330, 330), Image.LANCZOS)
ec.paste(q, (1380, 330)); d = ImageDraw.Draw(ec); d.text((1545, 700), "Scan to open", font=ImageFont.truetype(FD + "Inter-SemiBold.otf", 34), fill=(245, 242, 234), anchor="mm")
ec.save(f"{OUT}/endcard_qr.png")

if "--preview" in sys.argv: sys.exit()

# ---- ffmpeg: xfade chain + overlays
inp, fc = [], []
for i in range(len(plan)): inp += ["-i", f"{SEG}/seg_{i:02d}.mp4"]
n = len(plan); inp += ["-loop", "1", "-t", str(END), "-i", f"{OUT}/endcard_qr.png"]
prev = "[0:v]"
for k in range(1, n): fc.append(f"{prev}[{k}:v]xfade=transition=fade:duration={XF}:offset={offs[k]:.3f}[x{k}]"); prev = f"[x{k}]"
idx = n + 1
def add(png, a, b, x="0", y="0", fade=0.8):
    global idx, prev
    inp.extend(["-loop", "1", "-framerate", "30", "-t", f"{b - a:.3f}", "-i", png])
    fc.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d={fade}:alpha=1,fade=t=out:st={b - a - fade:.3f}:d={fade}:alpha=1,setpts=PTS+{a:.3f}/TB[o{idx}]")
    fc.append(f"{prev}[o{idx}]overlay=x={x}:y={y}:eof_action=pass:enable='between(t,{a:.3f},{b:.3f})'[v{idx}]"); prev = f"[v{idx}]"; idx += 1
add(f"{OUT}/brand.png", 0.5, END0 + 0.4)
add(f"{OUT}/dot_s.png", 0.5, END0 + 0.4, x=f"1340-9+500*t/{END0:.3f}", y="63")
for i, w in enumerate(plan):
    if w["src"] in ALT: add(f"{OUT}/alt_{ALT[w['src']]}.png", offs[i] + XF, offs[i] + durs[i] - 0.2, fade=0.6)
subs = []
for i, c in enumerate(CARDS):
    a = C0 + c["rel"] if "rel" in c else c["t"]; b = a + c["d"]; add(f"{OUT}/card_{i:02d}.png", a, b)
    if c.get("srt"): subs.append((a, b, i))
# end card last
fc.append(f"[{n}:v]fps=30,format=yuv420p,setsar=1,settb=1/15360[c];{prev}[c]xfade=transition=fade:duration={XF}:offset={END0:.3f},fade=t=out:st={T - 1.5:.2f}:d=1.5[v]")
M = f"{L}/music"; inp += ["-i", f"{M}/calm_game.mp3", "-i", f"{M}/cottagecore.mp3"]
fc.append(f"[{idx}:a]aresample=48000[m1];[{idx + 1}:a]silenceremove=start_periods=1:start_threshold=-50dB,aresample=48000[m2];"
          f"[m1][m2]acrossfade=d=5:c1=tri:c2=tri,atrim=0:{T:.3f},afade=t=in:d=2,afade=t=out:st={T - 6:.2f}:d=6,loudnorm=I=-16:TP=-1.5:LRA=7,aformat=channel_layouts=stereo[a]")
name = "ativa_levada_serra_slow_walk_facts_1920x1080"
open(f"{OUT}/fc.txt", "w").write(";\n".join(fc))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inp, "-filter_complex_script", f"{OUT}/fc.txt", "-map", "[v]", "-map", "[a]", "-t", f"{T:.3f}",
                "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", f"{OUT}/{name}_master.mp4"], check=True)

# subtitles: the card texts, 4 languages
def ts(x): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
import textwrap
for lg in ["en", "pt", "de", "ru"]:
    with open(f"{OUT}/{name}.{lg}.srt", "w") as f:
        k = 0
        for a, b, i in subs:
            ls = textwrap.wrap(CARDS[i]["srt"][lg], 42); parts = [ls[j:j + 2] for j in range(0, len(ls), 2)]; tot = sum(len(" ".join(x)) for x in parts); t0 = a
            for x in parts:
                k += 1; t1 = t0 + (b - a) * len(" ".join(x)) / tot; f.write(f"{k}\n{ts(t0)} --> {ts(t1 - 0.05)}\n" + "\n".join(x) + "\n\n"); t0 = t1
ch = [(0, "Slow walk on the Levada da Serra do Faial")] + [((C0 + c["rel"]) if "rel" in c else c["t"], c["ch"]) for c in CARDS if c.get("ch")] + [(END0, "Madeira Ativa")]
open(f"{OUT}/{name}_chapters.txt", "w").write("\n".join(f"{int(t // 60)}:{int(t % 60):02d} {s}" for t, s in ch) + "\n")
print("done", f"{T:.1f}s closure at {C0:.1f}")
