#!/usr/bin/env python3
"""PR 23 Levada da Azenha — slow walk with stories and infographics (16:9).
Left column: story cards. Right column: one infographic per story. Facts: the official PR 23 board and on-trail panels (in the footage),
Madeira Ativa (history page, PR 23 trail record), and the studio's own mills research."""
import base64, io, json, math, os, subprocess, sys, textwrap
import qrcode
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H); LF = f"{SP}/levserra/facts"; RAW = f"{SP}/alb2/raw/IMG_3663.MOV"
OUT = f"{H}/wout"; os.makedirs(OUT, exist_ok=True)
SPEED, XF, END, FW, FH = 0.6, 1.2, 20.0, 1920, 1080
URL = "https://azenha.ai/ativa/?utm_source=youtube&utm_medium=video&utm_campaign=azenhawalk"
CR, YE, GR, BL, RD = "#f5f2ea", "#ffd229", "#8fd3a6", "#8ecff0", "#d64545"
plan = {w["key"]: w for w in json.load(open(f"{H}/plan.json"))}
ORDER = ["intro", "start", "wash", "hills1", "wall", "monstera", "terraces", "hills2", "gardens", "houses", "rock", "overhang", "archsign", "fall", "mill", "stones",
         "rail", "water", "green", "walls", "curve", "capit", "bridge"]
STILL = {"intro": (f"{SP}/alb2/fr/b/020.png", 7.0), "capit": (f"{SP}/alb2/fr/capit.png", 9.0), "archsign": (f"{SP}/alb2/fr/ponte_azenha_full.png", 9.0)}
dur = {k: (STILL[k][1] if k in STILL else plan[k]["dur"] / SPEED) for k in ORDER}
offs, t = {}, 0.0
for k in ORDER: offs[k] = t; t += dur[k] - XF
END0 = t; T = END0 + END
CARDS = json.load(open(f"{H}/story.json"))
PROF = []; H_ = H; _H = H
# reuse helper + viz code from the first slow-walk builder
src = open(f"{LF}/facts2.py").read(); code = src[src.index("def icon("):src.index("FD = ")]
H = LF; exec(code); H = _H
base_viz = viz
POI = ["Stone washhouse", "Well dug into volcanic slag", "Ponte da Azenha, arch bridge", "Ruins of a water mill", "Terrace walls in stone", "Ponte das Capitanias"]
POI_PT = ["Lavadouro de pedra", "Poço escavado na escória vulcânica", "Ponte de pedra em arco romano", "Ruínas do moinho", "Muros de socalcos em pedra", "Ponte de tabuleiro em madeira"]


def viz(kind):
    if kind.startswith("poi"):
        n = int(kind[3:]); b = T_(0, 26, "PR 23 · points of interest", 22, YE, 700, ls=2)
        for i, (a, p) in enumerate(zip(POI, POI_PT)):
            y = 70 + i * 60; on = i + 1 == n
            b += f'<circle cx="24" cy="{y}" r="{22 if on else 17}" fill="{YE if on else "none"}" stroke="{YE if on else "rgba(245,242,234,.5)"}" stroke-width="2.5"/>'
            b += T_(24, y + 8, str(i + 1), 24 if on else 20, "#16382A" if on else CR, 700, anchor="middle")
            b += T_(64, y - 2, a, 27 if on else 23, CR if on else "#c9cfc2", 700 if on else 500) + T_(64, y + 22, p, 17, YE if on else "#9aa397", 500)
        return svg(b)
    if kind == "stats":
        b = T_(0, 26, "PR 23 · Levada da Azenha", 22, YE, 700, ls=2)
        for i, (a, c) in enumerate([("1.3 km", "distance"), ("20 min", "duration")]):
            b += T_(i * 250, 110, a, 70, CR, 900, fam="D") + T_(i * 250, 144, c, 24, "#d9decf")
        for i, (a, c) in enumerate([("271 m", "lowest point"), ("304 m", "highest point")]):
            b += T_(i * 250, 230, a, 56, CR, 900, fam="D") + T_(i * 250, 262, c, 24, "#d9decf")
        b += f'<rect x="0" y="300" width="484" height="110" rx="20" fill="rgba(245,242,234,.10)" stroke="rgba(245,242,234,.25)" stroke-width="2"/>'
        b += T_(24, 346, "Status in Madeira Ativa", 23, "#d9decf") + T_(24, 386, "Azenha → Caminho Velho do Castelo", 22, CR, 700)
        b += f'<rect x="352" y="318" width="110" height="44" rx="22" fill="#2f9e5c"/>' + T_(407, 348, "OPEN", 23, "#fff", 700, anchor="middle", ls=2)
        return svg(b)
    if kind == "wheel":
        b = T_(0, 26, "the mill on this levada", 22, YE, 700, ls=2)
        b += f'<path d="M10,70 L176,318" fill="none" stroke="{BL}" stroke-width="12" stroke-linecap="round"/><path d="M0,58 L22,84" stroke="{CR}" stroke-width="4"/>'
        b += f'<rect x="150" y="120" width="180" height="26" rx="8" fill="{CR}"/><rect x="150" y="152" width="180" height="26" rx="8" fill="none" stroke="{CR}" stroke-width="4"/>'
        b += f'<line x1="240" y1="178" x2="240" y2="330" stroke="{CR}" stroke-width="7"/>'
        b += f'<ellipse cx="240" cy="330" rx="112" ry="26" fill="rgba(255,210,41,.15)" stroke="{YE}" stroke-width="5"/>'
        for k in range(8):
            a = k * math.pi / 4; b += f'<line x1="240" y1="330" x2="{240 + 112 * math.cos(a):.0f}" y2="{330 + 26 * math.sin(a):.0f}" stroke="{YE}" stroke-width="3"/>'
        b += f'<path d="M196,236 a46,12 0 0 0 88,0" fill="none" stroke="{YE}" stroke-width="4"/><path d="M276,228 l9,9 l-13,5" fill="none" stroke="{YE}" stroke-width="4" stroke-linecap="round"/>'
        b += T_(346, 140, "millstones", 24, CR, 700) + T_(346, 250, "shaft", 24, "#d9decf") + T_(40, 400, "horizontal wheel (rodízio)", 26, YE, 700) + T_(0, 210, "water", 24, BL, 700) + T_(0, 238, "jet", 24, BL, 700)
        return svg(b)
    if kind == "tradition":
        b = T_(0, 26, "Madeira's water mills", 22, YE, 700, ls=2)
        b += T_(0, 112, "4–35 m", 84, CR, 900, fam="D") + T_(0, 148, "the water's fall before the wheel", 24, "#d9decf")
        b += f'<line x1="0" y1="178" x2="484" y2="178" stroke="rgba(245,242,234,.25)" stroke-width="2"/>'
        b += icon_g("cog", 0, 200, 64, YE) + T_(82, 228, "Free-jet horizontal wheel", 28, CR, 700) + T_(82, 260, "a precursor of the Pelton turbine", 23, "#d9decf")
        b += T_(0, 340, "21", 64, CR, 900, fam="D") + T_(86, 326, "mills documented", 26, CR, 700) + T_(86, 356, "with the levadas that fed them", 22, "#d9decf")
        b += T_(0, 410, "Source: Arquivo Histórico da Madeira, 2021", 20, "#9aa397")
        return svg(b)
    if kind == "source":
        b = icon_g("book-open", 0, 10, 84, YE) + T_(110, 50, "Elucidário", 38, CR, 900, fam="D") + T_(110, 92, "Madeirense", 38, CR, 900, fam="D")
        b += f'<line x1="0" y1="130" x2="484" y2="130" stroke="rgba(245,242,234,.25)" stroke-width="2"/>'
        b += T_(0, 184, "records the claim:", 25, "#d9decf") + T_(0, 236, "Madeira's first water mill", 33, CR, 700) + T_(0, 278, "stood at Caniço", 33, CR, 700)
        b += icon_g("map-pin", 0, 318, 72, YE) + T_(90, 350, "Azenha", 40, YE, 900, fam="D") + T_(90, 386, "the place still carries the name", 23, "#d9decf")
        return svg(b)
    if kind == "plaque":
        b = f'<rect x="20" y="10" width="444" height="300" rx="18" fill="rgba(245,242,234,.08)" stroke="{YE}" stroke-width="2.5"/>'
        b += T_(242, 70, "PERCURSO CULTURAL", 22, "#d9decf", 700, anchor="middle", ls=4) + T_(242, 140, "Rota da Azenha", 52, YE, 900, anchor="middle", fam="D")
        b += icon_g("landmark", 206, 166, 72, CR) + T_(242, 280, "Veredas do Caniço", 26, CR, 700, anchor="middle")
        b += T_(242, 360, "an initiative of the parish of Caniço", 24, "#d9decf", anchor="middle") + T_(242, 396, "plaque at the start of the trail", 21, "#9aa397", anchor="middle")
        return svg(b)
    if kind == "mill":
        b = T_(0, 26, "How a water mill works", 22, YE, 700, ls=2)
        steps = [("droplet", BL, "water", "shoots down the chute"), ("cog", CR, "horizontal wheel", "the rodízio spins"), ("circle-check", YE, "millstones", "turn on its shaft"), ("wheat", GR, "flour", "")]
        for i, (ic, c, a, d) in enumerate(steps):
            y = 60 + i * 92; b += f'<circle cx="46" cy="{y + 36}" r="40" fill="none" stroke="{c}" stroke-width="3"/>' + icon_g(ic, 22, y + 12, 48, c) + T_(112, y + 34, a, 36, CR, 900, fam="D") + T_(112, y + 64, d, 23, "#d9decf")
            if i < 3: b += f'<path d="M46,{y + 80} v10" stroke="{YE}" stroke-width="4" stroke-linecap="round"/>'
        return svg(b)
    if kind == "studio":
        G = "#C9A227"; b = T_(0, 30, "AZENHA.AI", 26, G, 700, ls=4)
        rows = [("An azenha", [("droplet", "water"), ("cog", "wheel"), ("wheat", "flour")], 70), ("A data studio", [("layers", "data"), ("cog", "analysis"), ("circle-check", "answers")], 250)]
        for title, items, y in rows:
            b += T_(0, y, title, 27, "#EAE3D2", 700)
            for i, (ic, lab) in enumerate(items):
                x = i * 172; b += f'<circle cx="{x + 46}" cy="{y + 62}" r="40" fill="none" stroke="{G}" stroke-width="3"/>' + icon_g(ic, x + 22, y + 38, 48, "#EAE3D2") + T_(x + 46, y + 132, lab, 23, "#EAE3D2", anchor="middle")
                if i < 2: b += f'<path d="M{x + 100},{y + 62} h54 m-14,-12 l14,12 l-14,12" fill="none" stroke="{G}" stroke-width="5" stroke-linecap="round"/>'
        return svg(b)
    if kind == "access":
        b = T_(0, 26, "PR 23 · getting there", 22, YE, 700, ls=2) + icon_g("bus", 0, 50, 80, YE)
        for i, n in enumerate(["110", "113", "155"]):
            b += f'<rect x="{108 + i * 124}" y="58" width="108" height="64" rx="14" fill="none" stroke="{CR}" stroke-width="3"/>' + T_(162 + i * 124, 104, n, 40, CR, 900, anchor="middle", fam="D")
        b += T_(0, 172, "bus lines stopping near the start", 24, "#d9decf")
        b += f'<line x1="0" y1="204" x2="484" y2="204" stroke="rgba(245,242,234,.25)" stroke-width="2"/>'
        for i, (a, c) in enumerate([("No fee", "entry to this trail"), ("69 m", "to parking")]):
            b += T_(i * 250, 290, a, 54, CR, 900, fam="D") + T_(i * 250, 324, c, 23, "#d9decf")
        b += T_(0, 398, "Source: PR 23 record in Madeira Ativa", 21, "#9aa397")
        return svg(b)
    if kind == "capit":
        b = T_(0, 26, "The island's first divisions", 22, YE, 700, ls=2)
        b += f'<rect x="0" y="60" width="226" height="190" rx="18" fill="rgba(143,211,166,.16)" stroke="{CR}" stroke-width="3"/><rect x="258" y="60" width="226" height="190" rx="18" fill="rgba(142,207,240,.16)" stroke="{CR}" stroke-width="3"/>'
        b += T_(113, 150, "Funchal", 40, CR, 900, anchor="middle", fam="D") + T_(113, 186, "captaincy", 23, "#d9decf", anchor="middle") + T_(371, 150, "Machico", 40, CR, 900, anchor="middle", fam="D") + T_(371, 186, "captaincy", 23, "#d9decf", anchor="middle")
        b += f'<path d="M242,40 q-16,40 0,80 t0,80 t0,70" fill="none" stroke="{BL}" stroke-width="8" stroke-linecap="round"/>'
        b += T_(242, 320, "Ribeira do Caniço", 34, BL, 700, anchor="middle") + T_(242, 358, "the stream was the dividing line", 24, "#d9decf", anchor="middle") + T_(242, 404, "Source: panel at the bridge", 21, "#9aa397", anchor="middle")
        return svg(b)
    return base_viz(kind)


FD = "/usr/share/fonts/opentype/inter/"
CSS = f"""
@font-face{{font-family:I;font-weight:400;src:url(file://{FD}Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:500;src:url(file://{FD}Inter-Medium.otf)}}
@font-face{{font-family:I;font-weight:700;src:url(file://{FD}Inter-Bold.otf)}}
@font-face{{font-family:D;font-weight:900;src:url(file://{FD}InterDisplay-Black.otf)}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1920px;height:1080px;background:transparent;font-family:I;color:#f5f2ea}}
.col{{position:absolute;width:556px;top:0;height:1080px;display:flex;flex-direction:column;justify-content:center}}
.left{{left:50px}} .right{{left:1314px}}
.card{{background:rgba(10,26,18,.62);border-radius:26px;padding:34px 36px 36px;border:1px solid rgba(245,242,234,.10)}}
.card.st{{background:rgba(22,56,42,.82);border:1px solid rgba(201,162,39,.45)}} .card.st .k{{color:#C9A227}} .card.st .ic{{border-color:#C9A227}}
.ic{{width:76px;height:76px;border-radius:50%;border:2px solid #ffd229;display:flex;align-items:center;justify-content:center;margin-bottom:22px}}
.k{{font-weight:700;font-size:22px;letter-spacing:.14em;color:#ffd229;text-transform:uppercase;margin-bottom:10px}}
.h{{font-family:D;font-weight:900;font-size:50px;line-height:1.06;margin-bottom:16px}}
.b{{font-weight:500;font-size:30px;line-height:1.34;color:#eef0e6}}
.qr{{width:300px;height:300px;border-radius:18px;display:block;margin:0 0 20px}} .u{{font-weight:700;font-size:34px;color:#ffd229}}
.brand{{position:absolute;left:54px;top:992px;display:flex;align-items:center;gap:14px;opacity:.8}}
.brand img{{width:46px;height:46px;border-radius:11px}} .brand span{{font-family:D;font-weight:900;font-size:30px}} .brand i{{font-style:normal;color:#ffd229}}
.tag{{position:absolute;left:1340px;top:54px;font-weight:700;font-size:22px;letter-spacing:.14em;color:#f5f2ea;opacity:.85;text-transform:uppercase}} .tag b{{color:#ffd229}}
"""
def page(body): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"
pages = {}
for i, c in enumerate(CARDS):
    st = " st" if c.get("studio") else ""
    inner = f'<div class="ic">{icon(c["icon"], "#C9A227" if st else YE)}</div><div class="k">{c["k"]}</div><div class="h">{c["h"]}</div><div class="b">{c["b"]}</div>'
    right = ""
    if c.get("viz") == "qr": right = f'<div class="col right"><div class="card"><img class="qr" src="{qr_uri()}"><div class="k">Scan to check</div><div class="u">azenha.ai/ativa</div></div></div>'
    elif c.get("viz"): right = f'<div class="col right"><div class="card{st}">{viz(c["viz"])}</div></div>'
    pages[f"s_{i:02d}"] = page(f'<div class="col left"><div class="card{st}">{inner}</div></div>{right}')
ib = base64.b64encode(open(SP + "/icons/ativa.png", "rb").read()).decode()
pages["brand"] = page(f'<div class="brand"><img src="data:image/png;base64,{ib}"><span>Madeira <i>Ativa</i></span></div><div class="tag"><b>PR 23</b> · Levada da Azenha · Caniço</div>')
json.dump(pages, open(f"{OUT}/pages.json", "w"))
subprocess.run(["node", f"{LF}/render.js", f"{OUT}/pages.json", OUT], check=True)

# end card: Madeira Ativa + QR + studio line
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
def endcard():
    F = lambda n, s: ImageFont.truetype(FD + n + ".otf", s)
    bg = Image.open(STILL["intro"][0]).convert("RGB").resize((FW, int(FW * 1920 / 1080))).crop((0, 900, FW, 900 + FH)).filter(ImageFilter.GaussianBlur(30))
    im = Image.blend(bg, Image.new("RGB", (FW, FH), (31, 77, 50)), 0.8); d = ImageDraw.Draw(im)
    ic = Image.open(f"{SP}/icons/ativa.png").convert("RGBA").resize((150, 150), Image.LANCZOS); m = Image.new("L", (150, 150), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 149, 149], 34, fill=255)
    ic.putalpha(Image.fromarray((np.asarray(m) * (np.asarray(ic.getchannel("A")) / 255)).astype("uint8"))); im.paste(ic, (160, 150), ic)
    f = F("InterDisplay-Black", 92); d.text((350, 225), "Madeira ", font=f, fill=(245, 242, 234), anchor="lm"); d.text((350 + d.textlength("Madeira ", font=f), 225), "Ativa", font=f, fill=(255, 210, 41), anchor="lm")
    d.text((162, 350), "The island's trails, today. A free app.", font=F("Inter-SemiBold", 44), fill=(245, 242, 234), anchor="ls")
    y = 446
    for t in ["44 official trails with today's status", "IPMA weather warnings", "Buses to the trailheads", "Events across the island", "Ships in Funchal and live webcams"]:
        d.ellipse([166, y - 26, 190, y - 2], fill=(255, 210, 41)); d.text((214, y), t, font=F("Inter-Medium", 42), fill=(245, 242, 234), anchor="ls"); y += 72
    d.text((162, y + 34), "A film by Azenha.AI, the studio named after this levada.", font=F("Inter-Regular", 32), fill=(214, 220, 210), anchor="ls")
    x = 162
    for bn in ("b_appstore", "b_gplay"):
        b = Image.open(f"{SP}/badges/{bn}.png").convert("RGBA"); b = b.resize((round(b.size[0] * 96 / b.size[1]), 96), Image.LANCZOS); im.paste(b, (x, 930), b); x += b.size[0] + 26
    d.text((x + 30, 978), "azenha.ai/ativa", font=F("Inter-Bold", 50), fill=(255, 210, 41), anchor="lm")
    q = Image.open(io.BytesIO(base64.b64decode(qr_uri().split(",")[1]))).convert("RGB").resize((330, 330), Image.LANCZOS); im.paste(q, (1380, 300)); d.text((1545, 670), "Scan to open", font=F("Inter-SemiBold", 34), fill=(245, 242, 234), anchor="mm")
    im.save(f"{OUT}/endcard.png"); return f"{OUT}/endcard.png"
EC = endcard()
if "--preview" in sys.argv: sys.exit()

# still scenes (photo push-in on blurred fill)
def still(k):
    o = f"{OUT}/still_{k}.mp4"; p, d = STILL[k]; n = int(d * 30)
    vf = (f"scale=730:1298,zoompan=z='1+0.07*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s=608x1080:fps=30,split[f][b];"
          f"[b]scale=192:-2,crop=192:108,gblur=sigma=6,scale=1920:1080,eq=brightness=-0.12:saturation=0.8[bb];[bb][f]overlay=(W-w)/2:0,format=yuv420p")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", p, "-t", f"{d:.3f}", "-filter_complex", vf, "-c:v", "libx264", "-crf", "16", "-r", "30", o], check=True); return o
inp, fc = [], []
for k in ORDER: inp += ["-i", still(k) if k in STILL else f"{H}/wide/{k}.mp4"]
n = len(ORDER); inp += ["-loop", "1", "-t", str(END), "-i", EC]
prev = "[0:v]settb=1/15360[b0];[b0]"
for i, k in enumerate(ORDER[1:], 1): fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={offs[k]:.3f}[x{i}]"); prev = f"[x{i}]"
fc[0] = fc[0].replace(f"[1:v]xfade", f"[s1]xfade"); fc.insert(0, "[1:v]settb=1/15360[s1]")
idx = n + 1
def add(png, a, b, fade=0.8):
    global idx, prev
    inp.extend(["-loop", "1", "-framerate", "30", "-t", f"{b - a:.3f}", "-i", png])
    fc.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d={fade}:alpha=1,fade=t=out:st={b - a - fade:.3f}:d={fade}:alpha=1,setpts=PTS+{a:.3f}/TB[o{idx}]")
    fc.append(f"{prev}[o{idx}]overlay=eof_action=pass:enable='between(t,{a:.3f},{b:.3f})'[v{idx}]"); prev = f"[v{idx}]"; idx += 1
add(f"{OUT}/brand.png", 0.5, END0 + 0.4); subs = []
for i, c in enumerate(CARDS):
    k = c["scene"]; a = offs[k] + (0.6 if k == "intro" else 1.4); j = ORDER.index(k) + c.get("span", 1) - 1; b = offs[ORDER[j]] + dur[ORDER[j]] - 1.0
    add(f"{OUT}/s_{i:02d}.png", a, b); subs.append((a, b, c))
fc.append(f"[{n}:v]fps=30,format=yuv420p,setsar=1,settb=1/15360[c];{prev}[c]xfade=transition=fade:duration={XF}:offset={END0:.3f},fade=t=out:st={T - 1.5:.2f}:d=1.5[v]")
M = f"{SP}/levserra/music"; inp += ["-i", f"{M}/cottagecore.mp3", "-i", f"{M}/calm_game.mp3"]
fc.append(f"[{idx}:a]silenceremove=start_periods=1:start_threshold=-50dB,aresample=48000[m1];[{idx + 1}:a]aresample=48000[m2];"
          f"[m1][m2]acrossfade=d=5:c1=tri:c2=tri,atrim=0:{T:.3f},afade=t=in:d=2,afade=t=out:st={T - 6:.2f}:d=6,loudnorm=I=-16:TP=-1.5:LRA=7,aformat=channel_layouts=stereo[a]")
name = "ativa_pr23_levada_da_azenha_slow_walk_1920x1080"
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
ch = [(0 if c["scene"] == "intro" else offs[c["scene"]] + 1.4, c["ch"]) for c in CARDS if c.get("ch")] + [(END0, "Madeira Ativa")]
open(f"{OUT}/{name}_chapters.txt", "w").write("\n".join(f"{int(t // 60)}:{int(t % 60):02d} {s}" for t, s in ch) + "\n")
print("done", f"{T:.1f}s")
