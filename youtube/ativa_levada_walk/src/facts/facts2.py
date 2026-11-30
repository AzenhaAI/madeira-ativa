#!/usr/bin/env python3
"""Slow walk with stories and infographics (16:9). Left column: story cards. Right column: timeline + one infographic per story.
All facts from Madeira Ativa (history page, PR 10 trail record). Closure block: STOP, status row, why, QR, PR 10 profile."""
import base64, io, json, os, subprocess, sys, textwrap, math
import qrcode
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.dirname(H); SP = os.path.dirname(L)
OUT = f"{H}/out2"; os.makedirs(OUT, exist_ok=True); SEG = f"{L}/slow"
SPEED, XF, END, FW, FH = 0.6, 1.2, 20.0, 1920, 1080
URL = "https://azenha.ai/ativa/?utm_source=youtube&utm_medium=video&utm_campaign=slowwalk"
ORDER = [0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 14, 8, 12, 15, 16, 17]   # closure (8) moved to position 13, fallen trees (12) right after
plan = [w for w in json.load(open(f"{L}/slow_plan.json")) if not (w["src"] == "09_IMG_3596.MOV" and w["t0"] < 20)]
assert plan[8]["src"] == "10_IMG_3597.MOV" and plan[12]["src"] == "15_IMG_3602.MOV"
durs = [plan[i]["dur"] / SPEED for i in ORDER]; offs = [0.0]
for d in durs[:-1]: offs.append(offs[-1] + d - XF)
T_foot = offs[-1] + durs[-1]; END0 = T_foot - XF; T = END0 + END; C0 = offs[ORDER.index(8)]
CARDS = json.load(open(f"{H}/story.json")); PROF = json.load(open(f"{H}/pr10_profile.json"))
CR, YE, GR, BL, RD = "#f5f2ea", "#ffd229", "#8fd3a6", "#8ecff0", "#d64545"


def icon(n, color=YE, size=44):
    s = open(f"{H}/icons/{n}.svg").read(); s = s[s.index("<svg"):]
    return s.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"').replace("currentColor", color)
def icon_g(n, x, y, size, color=CR):
    s = open(f"{H}/icons/{n}.svg").read(); inner = s[s.index(">", s.index("<svg")) + 1: s.rindex("</svg>")]
    return f'<g transform="translate({x},{y}) scale({size / 24})" fill="none" stroke="{color}" stroke-width="{max(1.2, 40 / size):.2f}" stroke-linecap="round" stroke-linejoin="round">{inner}</g>'
def qr_uri():
    q = qrcode.QRCode(border=2, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(URL); q.make()
    im = q.make_image(fill_color="#16382A", back_color="#f5f2ea"); b = io.BytesIO(); im.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
def T_(x, y, s, size=24, fill=CR, w=500, anchor="start", fam="I", ls=0):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}">{s}</text>'
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="484" height="430" viewBox="0 0 484 430">{body}</svg>'


def viz(kind):
    if kind == "forest":
        b = T_(0, 96, "1419", 120, YE, 900, fam="D")
        for i, x in enumerate([10, 120, 230, 340]): b += icon_g("trees", x, 150, 120, GR)
        b += T_(0, 330, "madeira = wood", 40, CR, 700) + T_(0, 380, "one dense laurel forest", 25, "#d9decf")
    elif kind == "terraces":
        pts = [(0, 60)]; x, y = 0, 60
        for i in range(6): x += 78; pts.append((x, y)); y += 46; pts.append((x, y))
        pts.append((484, y))
        b = f'<polyline points="{" ".join(f"{a},{c}" for a, c in pts)}" fill="none" stroke="{CR}" stroke-width="5" stroke-linejoin="round"/>'
        for i in range(6):
            x0 = i * 78; y0 = 60 + i * 46
            for k in range(3): b += f'<path d="M{x0 + 16 + k * 22},{y0 - 3} q-7,-14 0,-22 q7,8 0,22" fill="{GR}"/>'
            b += f'<line x1="{x0 + 78}" y1="{y0}" x2="{x0 + 78}" y2="{y0 + 46}" stroke="{YE}" stroke-width="8"/>'
        b += T_(0, 390, "poios", 44, YE, 900, fam="D") + T_(140, 388, "stone-walled terraces", 26, "#d9decf")
    elif kind == "sugar":
        b = icon_g("droplet", 0, 40, 96, BL) + icon_g("cog", 190, 40, 96, CR)
        b += f'<path d="M398,136 l44,-96 l44,96 z" fill="{CR}"/>'
        for x in (112, 302): b += f'<path d="M{x},88 h56 m-16,-14 l16,14 l-16,14" fill="none" stroke="{YE}" stroke-width="5" stroke-linecap="round"/>'
        b += T_(48, 176, "water", 24, "#d9decf", anchor="middle") + T_(238, 176, "mill", 24, "#d9decf", anchor="middle") + T_(442, 176, "sugar", 24, "#d9decf", anchor="middle")
        b += f'<line x1="0" y1="214" x2="484" y2="214" stroke="rgba(245,242,234,.25)" stroke-width="2"/>'
        b += icon_g("ship", 0, 244, 72, YE) + T_(96, 276, "Funchal", 32, CR, 700) + T_(96, 318, "→ Flanders  ·  → Venice", 28, "#d9decf")
        b += T_(0, 392, "For a while: most of the sugar sold in W. Europe", 22, "#d9decf")
    elif kind == "rain":
        b = f'<path d="M20,330 C110,300 170,120 242,96 C314,120 374,300 464,330 Z" fill="rgba(143,211,166,.18)" stroke="{CR}" stroke-width="4"/>'
        b += icon_g("cloud-rain", 40, 40, 110, BL) + icon_g("sun", 344, 40, 100, YE)
        b += T_(95, 24, "NORTH", 22, BL, 700, anchor="middle", ls=3) + T_(394, 24, "SOUTH", 22, YE, 700, anchor="middle", ls=3)
        b += f'<path d="M120,250 C170,236 200,214 242,210 C290,214 320,236 368,262" fill="none" stroke="{BL}" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 13"/>'
        b += f'<path d="M352,246 l18,17 l-24,5" fill="none" stroke="{BL}" stroke-width="6" stroke-linecap="round"/>'
        for k in range(4): b += f'<line x1="{330 + k * 30}" y1="{300 - k * 2}" x2="{346 + k * 30}" y2="{322 - k * 2}" stroke="{GR}" stroke-width="6" stroke-linecap="round"/>'
        b += T_(242, 196, "levada", 26, BL, 700, anchor="middle") + T_(95, 376, "rain", 26, "#d9decf", anchor="middle") + T_(394, 376, "sun and farms", 26, "#d9decf", anchor="middle")
    elif kind == "levadas":
        b = T_(0, 92, "3,000+", 100, YE, 900, fam="D") + T_(376, 92, "km", 46, CR, 900, fam="D")
        b += T_(0, 138, "of channels, cut by hand", 28, "#d9decf")
        b += f'<path d="M300,170 v250 h184" fill="rgba(245,242,234,.10)" stroke="{CR}" stroke-width="5"/><line x1="300" y1="176" x2="210" y2="176" stroke="{CR}" stroke-width="5"/>'
        b += f'<line x1="226" y1="176" x2="226" y2="300" stroke="{YE}" stroke-width="4"/><rect x="198" y="300" width="56" height="44" rx="8" fill="none" stroke="{YE}" stroke-width="5"/>'
        b += f'<circle cx="226" cy="292" r="11" fill="{CR}"/>' + icon_g("pickaxe", 252, 268, 44, CR)
        b += T_(0, 300, "rocheiros", 34, CR, 700) + T_(0, 338, "in wicker", 25, "#d9decf") + T_(0, 370, "baskets", 25, "#d9decf") + T_(0, 402, "on ropes", 25, "#d9decf")
    elif kind == "wine":
        b = T_(0, 96, "1776", 120, YE, 900, fam="D") + T_(0, 140, "toasts to American independence", 26, "#d9decf")
        b += icon_g("ship", 0, 180, 120, CR) + icon_g("grape", 150, 190, 96, GR)
        b += f'<path d="M270,300 q30,-26 60,0 t60,0 t60,0" fill="none" stroke="{BL}" stroke-width="5" stroke-linecap="round"/>'
        b += T_(0, 356, "Heated and rocked in ships' holds,", 26, CR) + T_(0, 392, "it only got better", 26, CR)
    elif kind == "flowers":
        rows = [("#f08a3c", "Strelitzia", "South Africa"), ("#b79be8", "Jacaranda, orchids", "Brazil"), ("#f2a2b8", "Camellia", "Japan"), ("#8ea8f2", "Agapanthus", "lines the levadas in June")]
        b = ""
        for i, (c, n, o) in enumerate(rows):
            y = 44 + i * 76; b += icon_g("flower-2", 0, y - 34, 52, c) + T_(70, y - 4, n, 31, CR, 700) + T_(70, y + 28, o, 24, "#d9decf")
        b += f'<line x1="0" y1="330" x2="484" y2="330" stroke="rgba(245,242,234,.25)" stroke-width="2"/>'
        b += icon_g("banana", 0, 348, 60, YE) + T_(78, 376, "Bananas", 31, CR, 700) + T_(78, 408, "coastal terraces below 300 m", 24, "#d9decf")
    elif kind == "path":
        b = T_(0, 96, "550", 120, YE, 900, fam="D") + T_(248, 96, "years", 48, CR, 900, fam="D") + T_(0, 140, "of daily maintenance walks", 28, "#d9decf")
        b += f'<path d="M0,300 C120,270 240,330 484,290" fill="none" stroke="{BL}" stroke-width="16" stroke-linecap="round"/>'
        b += f'<path d="M0,340 C120,310 240,370 484,330" fill="none" stroke="{CR}" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/>'
        b += icon_g("footprints", 200, 196, 72, CR) + T_(0, 256, "channel", 24, BL, 700) + T_(0, 396, "the levadeiro's path = your trail", 26, "#d9decf")
    elif kind == "status":
        b = f'<rect x="0" y="30" width="484" height="150" rx="22" fill="rgba(245,242,234,.10)" stroke="rgba(245,242,234,.25)" stroke-width="2"/>'
        b += T_(26, 84, "PR 10", 40, YE, 900, fam="D") + T_(26, 128, "Levada do Furado", 34, CR, 700) + T_(26, 160, "Ribeiro Frio → Portela", 23, "#d9decf")
        b += f'<rect x="318" y="52" width="142" height="48" rx="24" fill="{RD}"/>' + T_(389, 85, "CLOSED", 24, "#fff", 700, anchor="middle", ls=2)
        b += T_(0, 244, "Official trail status", 24, YE, 700, ls=2) + T_(0, 292, "as listed in Madeira Ativa", 30, CR, 700)
        b += T_(0, 344, "Official sign on site, in four languages:", 24, "#d9decf") + T_(0, 382, "Percurso encerrado · Trail closed", 23, CR) + T_(0, 416, "Wanderweg geschlossen · Circuit pédestre fermé", 21, CR)
    elif kind == "why":
        b = ""
        for i, (ic, a, c) in enumerate([("cloud-lightning", "Storms", "closures follow them"), ("mountain", "Landslides", "change without much warning"), ("trees", "Fallen trees", "block the path, as here")]):
            y = 30 + i * 130; b += f'<circle cx="52" cy="{y + 52}" r="50" fill="none" stroke="{YE}" stroke-width="3"/>' + icon_g(ic, 22, y + 22, 60, YE) + T_(130, y + 48, a, 38, CR, 900, fam="D") + T_(130, y + 84, c, 25, "#d9decf")
    elif kind == "profile":
        lo, hi = 600, 900; n = len(PROF); X = lambda i: 60 + i * 414 / (n - 1); Y = lambda v: 290 - (v - lo) * 230 / (hi - lo)
        pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(PROF))
        b = T_(0, 28, "PR 10 elevation profile", 24, YE, 700, ls=2)
        for v in (650, 750, 850):
            b += f'<line x1="60" y1="{Y(v)}" x2="474" y2="{Y(v)}" stroke="rgba(245,242,234,.18)" stroke-width="2"/>' + T_(50, Y(v) + 7, f"{v}", 19, "#d9decf", anchor="end")
        b += f'<polygon points="60,290 {pts} 474,290" fill="rgba(255,210,41,.22)"/><polyline points="{pts}" fill="none" stroke="{YE}" stroke-width="4" stroke-linejoin="round"/>'
        b += f'<line x1="60" y1="290" x2="474" y2="290" stroke="{CR}" stroke-width="2"/>' + T_(60, 318, "Ribeiro Frio", 21, CR, 700) + T_(474, 318, "Portela", 21, CR, 700, anchor="end") + T_(267, 318, "11 km", 21, "#d9decf", anchor="middle")
        for i, (a, c) in enumerate([("11 km", "length"), ("5 h", "walking"), ("7", "tunnels")]):
            x = 20 + i * 160; b += T_(x, 380, a, 48, CR, 900, fam="D") + T_(x, 412, c, 22, "#d9decf")
    return svg(b)


FD = "/usr/share/fonts/opentype/inter/"
CSS = f"""
@font-face{{font-family:I;font-weight:400;src:url(file://{FD}Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:500;src:url(file://{FD}Inter-Medium.otf)}}
@font-face{{font-family:I;font-weight:700;src:url(file://{FD}Inter-Bold.otf)}}
@font-face{{font-family:D;font-weight:900;src:url(file://{FD}InterDisplay-Black.otf)}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1920px;height:1080px;background:transparent;font-family:I;color:#f5f2ea}}
.col{{position:absolute;width:556px;top:60px;height:1020px;display:flex;flex-direction:column;justify-content:center}}
.left{{left:50px}} .right{{left:1314px}}
.card{{background:rgba(10,26,18,.60);border-radius:26px;padding:34px 36px 36px;border:1px solid rgba(245,242,234,.10)}}
.ic{{width:76px;height:76px;border-radius:50%;border:2px solid #ffd229;display:flex;align-items:center;justify-content:center;margin-bottom:22px}}
.k{{font-weight:700;font-size:22px;letter-spacing:.14em;color:#ffd229;text-transform:uppercase;margin-bottom:10px}}
.h{{font-family:D;font-weight:900;font-size:50px;line-height:1.06;margin-bottom:16px}}
.b{{font-weight:500;font-size:30px;line-height:1.34;color:#eef0e6}}
.pill{{display:inline-block;background:#d64545;color:#fff;font-weight:700;font-size:26px;letter-spacing:.14em;padding:8px 20px;border-radius:999px;margin-bottom:18px}}
.qr{{width:300px;height:300px;border-radius:18px;display:block;margin:0 0 20px}} .u{{font-weight:700;font-size:34px;color:#ffd229}}
.brand{{position:absolute;left:54px;top:992px;display:flex;align-items:center;gap:14px;opacity:.8}}
.brand img{{width:46px;height:46px;border-radius:11px}} .brand span{{font-family:D;font-weight:900;font-size:30px}} .brand i{{font-style:normal;color:#ffd229}}
"""
def page(body): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"
YEARS = [1419, 1452, 1461, 1600, 1850, 1900, 2026]
def timeline(active):
    b = '<svg xmlns="http://www.w3.org/2000/svg" width="556" height="110" style="position:absolute;left:1314px;top:44px">'
    b += '<line x1="28" y1="40" x2="528" y2="40" stroke="rgba(245,242,234,.35)" stroke-width="3"/>'
    for i, y in enumerate(YEARS):
        x = 28 + i * 500 / 6; on = y == active
        b += f'<circle cx="{x:.0f}" cy="40" r="{13 if on else 7}" fill="{YE if on else "#f5f2ea"}" opacity="{1 if on else .6}"/>'
        b += T_(f"{x:.0f}", 82, str(y), 24 if on else 19, YE if on else "#d9decf", 700 if on else 500, anchor="middle")
    return b + "</svg>"


pages = {}
for i, c in enumerate(CARDS):
    inner = (f'<div class="pill">{c["pill"]}</div><br>' if c.get("pill") else f'<div class="ic">{icon(c["icon"])}</div>')
    inner += f'<div class="k">{c["k"]}</div><div class="h">{c["h"]}</div><div class="b">{c["b"]}</div>'
    right = ""
    if c.get("viz") == "qr": right = f'<div class="col right"><div class="card"><img class="qr" src="{qr_uri()}"><div class="k">Scan to check</div><div class="u">azenha.ai/ativa</div></div></div>'
    elif c.get("viz"): right = f'<div class="col right"><div class="card">{viz(c["viz"])}</div></div>'
    tl = timeline(c["node"]) if c.get("node") else ""
    pages[f"s_{i:02d}"] = page(f'<div class="col left"><div class="card">{inner}</div></div>{right}{tl}')
pages["brand"] = page(f'<div class="brand"><img src="data:image/png;base64,{base64.b64encode(open(SP + "/icons/ativa.png", "rb").read()).decode()}"><span>Madeira <i>Ativa</i></span></div>')
pages["stop"] = page('<div style="position:absolute;left:656px;width:608px;top:430px;text-align:center"><span style="display:inline-block;background:#d64545;color:#fff;font-family:D;font-weight:900;font-size:150px;letter-spacing:.04em;padding:6px 44px 12px;border-radius:30px;box-shadow:0 10px 40px rgba(0,0,0,.45)">STOP</span></div>')
json.dump(pages, open(f"{OUT}/pages.json", "w"))
subprocess.run(["node", f"{H}/render.js", f"{OUT}/pages.json", OUT], check=True)
if "--preview" in sys.argv: sys.exit()

inp, fc = [], []
for i in ORDER: inp += ["-i", f"{SEG}/seg_{i:02d}.mp4"]
n = len(ORDER); inp += ["-loop", "1", "-t", str(END), "-i", f"{H}/out/endcard_qr.png"]
prev = "[0:v]"
for k in range(1, n): fc.append(f"{prev}[{k}:v]xfade=transition=fade:duration={XF}:offset={offs[k]:.3f}[x{k}]"); prev = f"[x{k}]"
idx = n + 1
def add(png, a, b, fade=0.8):
    global idx, prev
    inp.extend(["-loop", "1", "-framerate", "30", "-t", f"{b - a:.3f}", "-i", png])
    fc.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d={fade}:alpha=1,fade=t=out:st={b - a - fade:.3f}:d={fade}:alpha=1,setpts=PTS+{a:.3f}/TB[o{idx}]")
    fc.append(f"{prev}[o{idx}]overlay=eof_action=pass:enable='between(t,{a:.3f},{b:.3f})'[v{idx}]"); prev = f"[v{idx}]"; idx += 1
add(f"{OUT}/brand.png", 0.5, END0 + 0.4)
add(f"{OUT}/stop.png", C0 + 0.9, C0 + 4.2, fade=0.3)
subs = []
for i, c in enumerate(CARDS):
    a = C0 + c["rel"] if "rel" in c else c["t"]; b = a + c["d"]; add(f"{OUT}/s_{i:02d}.png", a, b); subs.append((a, b, c))
fc.append(f"[{n}:v]fps=30,format=yuv420p,setsar=1,settb=1/15360[c];{prev}[c]xfade=transition=fade:duration={XF}:offset={END0:.3f},fade=t=out:st={T - 1.5:.2f}:d=1.5[v]")
M = f"{L}/music"; inp += ["-i", f"{M}/calm_game.mp3", "-i", f"{M}/cottagecore.mp3"]
fc.append(f"[{idx}:a]aresample=48000[m1];[{idx + 1}:a]silenceremove=start_periods=1:start_threshold=-50dB,aresample=48000[m2];"
          f"[m1][m2]acrossfade=d=5:c1=tri:c2=tri,atrim=0:{T:.3f},afade=t=in:d=2,afade=t=out:st={T - 6:.2f}:d=6,loudnorm=I=-16:TP=-1.5:LRA=7,aformat=channel_layouts=stereo[a]")
name = "ativa_madeira_levada_slow_walk_stories_1920x1080"
open(f"{OUT}/fc.txt", "w").write(";\n".join(fc))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inp, "-filter_complex_script", f"{OUT}/fc.txt", "-map", "[v]", "-map", "[a]", "-t", f"{T:.3f}",
                "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", f"{OUT}/{name}_master.mp4"], check=True)

def ts(x): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
def parts(t):
    k = math.ceil(len(textwrap.wrap(t, 42)) / 2)
    if k == 1: return [t]
    out, cur, target = [], [], len(t) / k
    for x in t.split():
        cur.append(x)
        if len(" ".join(cur)) >= target and len(out) < k - 1: out.append(" ".join(cur)); cur = []
    if cur: out.append(" ".join(cur))
    return out
for lg in ["en", "pt", "de", "ru"]:
    k = 0
    with open(f"{OUT}/{name}.{lg}.srt", "w") as f:
        for a, b, c in subs:
            ps = parts(c["srt"][lg]); tot = sum(map(len, ps)); t0 = a
            for p in ps:
                k += 1; t1 = t0 + (b - a) * len(p) / tot; f.write(f"{k}\n{ts(t0)} --> {ts(t1 - 0.05)}\n" + "\n".join(textwrap.wrap(p, 42)) + "\n\n"); t0 = t1
ch = [(0, "Slow walk beside a Madeira levada")] + [((C0 + c["rel"]) if "rel" in c else c["t"], c["ch"]) for c in CARDS if c.get("ch")] + [(END0, "Madeira Ativa")]
open(f"{OUT}/{name}_chapters.txt", "w").write("\n".join(f"{int(t // 60)}:{int(t % 60):02d} {s}" for t, s in ch) + "\n")
print("done", f"{T:.1f}s closure at {C0:.1f}")
