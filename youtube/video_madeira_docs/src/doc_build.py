#!/usr/bin/env python3
"""Documentary-style 16:9 videos from a scene script (levadas / mills / sport).
Every scene is one shot (15-30 s): a real photo or archival print with a slow push-in, a programmatic
diagram, a map from the trail data, a chart from the race data, or a scroll through a Madeira Ativa page.
Voice: Piper LibriTTS-R speaker 14 (CC BY 4.0), one wav per sentence.
Usage: doc_build.py <script.json> [--preview i,j] [--only-audio]
"""
import json, math, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
SCRIPT = sys.argv[1]
PREVIEW = None
if "--preview" in sys.argv:
    PREVIEW = [int(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")]
SC = json.load(open(SCRIPT))
NAME = SC["name"]
OUTDIR = f"{D}/out"; os.makedirs(OUTDIR, exist_ok=True)
sys.argv = [sys.argv[0], "/home/user/madeira-ativa", OUTDIR, "none"]
exec(open(f"{D}/../video/build.py").read().split("# ---------------------------------------------------------------- Madeira Ativa")[0])
W, H = 1920, 1080
REPO = "/home/user/madeira-ativa/ativa"
PATHS = {"A": REPO, "U": f"{D}/../../images", "D": f"{D}/shots"}

if SC["brand"] == "ativa":
    BG, INK, ACC, DEEP = "#1f4d32", "#f5f2ea", "#ffd229", "#143322"
else:
    BG, INK, ACC, DEEP = "#16382A", "#EAE3D2", "#C9A227", "#0e261c"
WATER, WATER2, ROCK, ROCK2 = "#5fb3d9", "#9fd6ef", "#6f6658", "#8a8070"
XF = 0.7          # crossfade between shots
LEAD, GAP, TAIL = 0.7, 0.5, 1.3
MIN_SHOT = float(os.environ.get("MIN_SHOT", 10))


def P(p):
    k, rest = p.split(":", 1)
    return os.path.join(PATHS[k], rest)


def F(n, s):
    return font(n, s)


def sm(x):
    x = clamp(x)
    return x * x * x * (x * (6 * x - 15) + 10)


# ---------------------------------------------------------------- voice
TTS = f"{D}/../tts/voices/en_US-libritts_r-medium.onnx"
PRON = {"levadas": "levahdas", "levada": "levahda", "Levada": "Levahda", "levadeiro": "levadayro", "Funchal": "Foon shahl",
        "MIUT": "em eye you tee", "poios": "poyos", "azenha": "ahzenya", "Azenha": "Ahzenya", "Cani\u00e7o": "Kaneeso", "Ativa": "Ateeva"}
# respellings checked with a speech-to-text pass; hyphenated respellings break this voice, so none are used
TTS_KEEP = set(SC.get("pron_keep", list(PRON)))


def say(t):
    for k in sorted(PRON, key=len, reverse=True):
        if k in TTS_KEEP:
            t = re.sub(r"(?<!\w)" + re.escape(k) + r"(?!\w)", PRON[k], t)
    t = re.sub(r"\bPR (\d)", r"P R \1", t)
    return t


sys.path.insert(0, f"{D}/../tts"); from ktts import synth
KVOICE = SC.get("voice", "bf_emma"); KSPEED = float(os.environ.get("KSPEED", SC.get("speed", 1.08)))
KPRON = {"MIUT": "M I U T", "rocheiros": "roh-SHAY-rohs", "rocheiro": "roh-SHAY-roh", "Azenha dot A I": "a-zenya dot AI", "azenha": "a-zenya", "Azenha": "a-zenya",
         "PapaGaio": "Papa-guy-oo", "PR 23": "P R 23", "PR 9": "P R 9", "PR 10": "P R 10"}
VO = f"{D}/vo/{NAME}_{KVOICE}_{KSPEED}"; os.makedirs(VO, exist_ok=True)
for i, s in enumerate(SC["scenes"]):
    s["wavs"] = []
    for j, text in enumerate(s["vo"]):
        p = f"{VO}/s{i:02d}_{j}.wav"; synth(text, p, KVOICE, KSPEED, KPRON)
        w = wave.open(p); s["wavs"].append((p, w.getnframes() / w.getframerate()))

# ---------------------------------------------------------------- timeline
t = 0.0; LINES = []
for s in SC["scenes"]:
    vo = sum(d for _, d in s["wavs"]) + GAP * (len(s["wavs"]) - 1)
    dur = max(MIN_SHOT if s["type"] not in ("end_ativa", "end_studio") else 10.0, LEAD + vo + TAIL)
    s["t0"], s["dur"] = t, dur
    tt = t + LEAD
    for (p, d), text in zip(s["wavs"], s["vo"]):
        LINES.append((tt, tt + d, text, p)); tt += d + GAP
    t += dur
TOTAL = t
print(NAME, "total %.1fs" % TOTAL, [round(s["dur"], 1) for s in SC["scenes"]])

# ---------------------------------------------------------------- common overlays
def chip(fr, s, lt):
    """Top-left chapter chip, first 5 s of the shot."""
    txt = s.get("chip")
    if not txt:
        return
    a = prog(lt, 0.2, 0.5) * (1 - prog(lt, 2.6, 0.6))
    if a <= 0:
        return
    ov, d = layer((W, H)); f = F("Inter-SemiBold", 34)
    w = d.textlength(txt, font=f)
    x = 70 - 30 * (1 - a)
    d.rounded_rectangle([x, 60, x + w + 64, 122], 31, fill=rgba(DEEP, 215 * a))
    d.ellipse([x + 22, 84, x + 36, 98], fill=rgba(ACC, 255 * a))
    d.text((x + 46, 91), txt, font=f, fill=rgba(INK, 255 * a), anchor="lm")
    fr.alpha_composite(ov)


def tag(fr, s, lt):
    """Big activity tag lower-left (sport video)."""
    txt = s.get("tag")
    if not txt:
        return
    a = prog(lt, 0.8, 0.7) * (1 - prog(lt, s["dur"] - 1.2, 0.8))
    if a <= 0:
        return
    ov, d = layer((W, H)); f = F("InterDisplay-Black", 96)
    if s["type"] == "photo":
        xy, anc = (76, 900), "ls"
    elif s["type"] == "shot":
        xy, anc = (1320, 560), "ls"
    else:
        xy, anc = (1840, 170), "rs"
    d.text((xy[0] + 2, xy[1] + 4), txt, font=f, fill=(0, 0, 0, int(120 * a)), anchor=anc)
    d.text(xy, txt, font=f, fill=rgba(ACC, 255 * a), anchor=anc)
    fr.alpha_composite(ov)


def credit(fr, s, lt):
    txt = s.get("credit")
    if not txt:
        return
    a = prog(lt, 0.6, 0.8)
    ov, d = layer((W, H)); f = F("Inter-Medium", 28)
    w = d.textlength(txt, font=f)
    d.rounded_rectangle([56, H - 66, 56 + w + 28, H - 28], 8, fill=(0, 0, 0, int(120 * a)))
    d.text((70, H - 47), txt, font=f, fill=rgba(INK, 225 * a), anchor="lm")
    fr.alpha_composite(ov)


def title_card(fr, s, lt):
    tt = s.get("title")
    if not tt:
        return
    a = prog(lt, 0.4, 0.9) * (1 - prog(lt, s["dur"] - 2.2, 1.0))
    if a <= 0:
        return
    ov, d = layer((W, H))
    grad = Image.new("L", (1, H)); grad.putdata([int(max(0, (y - 520) / 560) ** 1.3 * 200) for y in range(H)])
    sh = Image.new("RGBA", (W, H), rgba("#000000")); sh.putalpha(grad.resize((W, H)).point(lambda v: int(v * a)))
    fr.alpha_composite(sh)
    y = 840 + 20 * (1 - a)
    d.text((80, y - 92), tt[0], font=F("Inter-Bold", 34), fill=rgba(ACC, 255 * a), anchor="ls")
    d.text((76, y + 18), tt[1], font=F("InterDisplay-Black", 104), fill=rgba(INK, 255 * a), anchor="ls")
    fr.alpha_composite(ov)


# ---------------------------------------------------------------- photo shot
_cache = {}


def prep_photo(s):
    if id(s) in _cache:
        return _cache[id(s)]
    im = Image.open(P(s["img"])).convert("RGB")
    if s.get("crop"):
        im = im.crop(tuple(s["crop"]))
    if s.get("crop_bottom"):
        im = im.crop((0, 0, im.size[0], im.size[1] - s["crop_bottom"]))
    bg = im.copy(); r = max(W / bg.size[0], H / bg.size[1])
    bg = bg.resize((int(bg.size[0] * r) + 2, int(bg.size[1] * r) + 2), Image.BILINEAR).crop((0, 0, W, H))
    bg = bg.filter(ImageFilter.GaussianBlur(38))
    bg = Image.blend(bg, Image.new("RGB", (W, H), BG), 0.45).convert("RGBA")
    ar = im.size[0] / im.size[1]
    cover = s.get("fit") != "contain" and im.size[0] >= 1400 and 1.3 < ar < 2.0
    if cover:
        r = max(W / im.size[0], H / im.size[1]) * 1.12
    else:
        r = min(1640 / im.size[0], 830 / im.size[1]) * 1.08
    big = im.resize((int(im.size[0] * r), int(im.size[1] * r)), Image.LANCZOS)
    _cache[id(s)] = (bg, big, cover)
    return _cache[id(s)]


def photo(s, lt):
    bg, big, cover = prep_photo(s)
    k = sm(lt / (s["dur"] + XF))
    z = 1 / 1.08 + (1 - 1 / 1.08) * k  # 0.926 -> 1.0 of the oversized image = slow push-in
    dx = (s.get("pan", 0.5) - 0.5) * 2
    if cover:
        cw, ch = W / z / 1.0, H / z / 1.0
        bw, bh = big.size
        cw, ch = min(cw, bw), min(ch, bh)
        cx = bw / 2 + dx * (bw - cw) / 2 * (k - 0.5)
        cy = bh / 2
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        return big.resize((W, H), Image.BILINEAR, box=box).convert("RGBA")
    fr = bg.copy()
    sw, shh = int(big.size[0] * z), int(big.size[1] * z)
    fg = big.resize((sw, shh), Image.BILINEAR)
    x, y = (W - sw) // 2, (H - shh) // 2 + 36
    shadow = Image.new("RGBA", (sw + 80, shh + 80), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([40, 48, sw + 40, shh + 48], fill=(0, 0, 0, 150))
    fr.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(22)), (x - 40, y - 40))
    fr.paste(fg, (x, y))
    return fr


def pair(s, lt):
    key = ("pair", id(s))
    if key not in _cache:
        ims = []
        for p in s["imgs"]:
            im = Image.open(P(p)).convert("RGB"); r = 860 / im.size[1]
            ims.append(im.resize((int(im.size[0] * r), 860), Image.LANCZOS))
        _cache[key] = ims
    ims = _cache[key]
    fr = Image.new("RGBA", (W, H), rgba(DEEP)); ov, d = layer((W, H))
    tot = sum(i.size[0] for i in ims) + 60
    x = (W - tot) // 2
    for n, im in enumerate(ims):
        a = prog(lt, 0.2 + n * 1.2, 0.9)
        z = 0.94 + 0.06 * sm(lt / s["dur"])
        sw, sh_ = int(im.size[0] * z), int(im.size[1] * z)
        cw, ch = im.size[0], im.size[1]
        crop = im.resize((sw, sh_), Image.BILINEAR) if z != 1 else im
        fr.paste(fade(im.resize((cw, ch)).convert("RGBA"), a), (x, 60 + int(30 * (1 - a))), fade(im.resize((cw, ch)).convert("RGBA"), a))
        lab = s["labels"][n]; f = F("Inter-SemiBold", 30); tw = d.textlength(lab, font=f)
        d.rounded_rectangle([x + 18, 60 + ch - 74, x + 18 + tw + 36, 60 + ch - 22], 10, fill=(0, 0, 0, int(150 * a)))
        d.text((x + 36, 60 + ch - 48), lab, font=f, fill=rgba(INK, 255 * a), anchor="lm")
        x += cw + 60
    fr.alpha_composite(ov)
    return fr


# ---------------------------------------------------------------- page scroll
def shot(s, lt):
    key = ("shot", id(s))
    if key not in _cache:
        im = Image.open(P(s["img"])).convert("RGB")
        a = np.asarray(im.crop((0, 0, im.size[0], min(2000, im.size[1])))).astype(int)
        cols = np.where((np.abs(a - a[5, 5]).sum(2) > 30).any(0))[0]
        x0, x1 = max(0, cols.min() - 40), min(im.size[0], cols.max() + 40)
        h = min(im.size[1], s.get("maxh", 4200))
        im = im.crop((x0, 0, x1, h))
        r = 1000 / im.size[0]
        im = im.resize((1000, int(im.size[1] * r)), Image.LANCZOS)
        _cache[key] = im
    im = _cache[key]
    fr = Image.new("RGBA", (W, H), rgba(BG))
    d = ImageDraw.Draw(fr)
    # browser window
    bx, by, bw, bh = 150, 110, 1080, 940
    sh = Image.new("RGBA", (bw + 120, bh + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([60, 70, bw + 60, bh + 70], 22, fill=(0, 0, 0, 140))
    fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)), (bx - 60, by - 60))
    d.rounded_rectangle([bx, by, bx + bw, by + bh], 20, fill=rgba("#fbfaf6"))
    d.rounded_rectangle([bx, by, bx + bw, by + 56], 20, fill=rgba("#e9e5da")); d.rectangle([bx, by + 36, bx + bw, by + 56], fill=rgba("#e9e5da"))
    for n, c in enumerate(["#e46a5e", "#e9b949", "#62b862"]):
        d.ellipse([bx + 22 + n * 28, by + 20, bx + 38 + n * 28, by + 36], fill=rgba(c))
    d.rounded_rectangle([bx + 130, by + 12, bx + bw - 30, by + 44], 16, fill=rgba("#fbfaf6"))
    d.text((bx + 150, by + 28), "azenha.ai/ativa", font=F("Inter-Medium", 22), fill=rgba("#555555"), anchor="lm")
    view_h = bh - 56 - 10
    maxs = max(0, im.size[1] - view_h)
    k = sm((lt - 1.5) / max(1, s["dur"] - 3.5))
    y0 = int(maxs * min(1.0, k) * s.get("scroll", 0.85))
    fr.paste(im.crop((0, y0, 1000, y0 + view_h)), (bx + 40, by + 60))
    return fr


# ---------------------------------------------------------------- map
ISL = json.load(open(f"{REPO}/island.json"))
LL = {"funchal": (32.6496, -16.9086), "arieiro": (32.7356, -16.9289), "airport": (32.6942, -16.7781), "portomoniz": (32.8670, -17.1667),
      "santana": (32.8019, -16.8817), "calheta": (32.7214, -17.1767), "machico": (32.7175, -16.7667), "pontadosol": (32.6811, -17.1000),
      "saovicente": (32.7975, -17.0436), "ribeirabrava": (32.6731, -17.0636), "picoruivo": (32.7589, -16.9428), "camaradelobos": (32.6486, -16.9776)}
A_ = np.array([[LL[k][1], LL[k][0], 1] for k in LL]); bx_ = np.array([ISL["pts"][k][0] for k in LL]); by_ = np.array([ISL["pts"][k][1] for k in LL])
CX, CY = np.linalg.lstsq(A_, bx_, rcond=None)[0], np.linalg.lstsq(A_, by_, rcond=None)[0]
MS, MX0, MY0 = 1.42, (W - 1000 * 1.42) / 2 + 60, 330


def proj(lat, lon):
    return (MX0 + MS * (CX[0] * lon + CX[1] * lat + CX[2]), MY0 + MS * (CY[0] * lon + CY[1] * lat + CY[2]))


PINS = {"canico": ("Caniço · Azenha", 32.6475, -16.8520), "saojorge": ("São Jorge · Achadinha", 32.8236, -16.9050)}
GEO = {t["code"]: t for t in json.load(open(f"{REPO}/trails_geo.json"))["trails"]}
LEV = {t["code"]: t for t in json.load(open(f"{REPO}/levadas.json"))["levadas"]}


def island_poly():
    pts = [tuple(map(float, p.split())) for p in re.findall(r"[ML]\s*([\d.]+\s+[\d.]+)", ISL["path"])]
    return [(MX0 + MS * x, MY0 + MS * y) for x, y in pts]


ISLAND = island_poly()


def map_base(a=1.0):
    fr = Image.new("RGBA", (W, H), rgba(DEEP)); d = ImageDraw.Draw(fr)
    for r in range(0, 2400, 46):  # sea rings
        pass
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x + 10, y + 18) for x, y in ISLAND], fill=(0, 0, 0, 120))
    fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(fr)
    d.polygon(ISLAND, fill=rgba(BG), outline=rgba(INK, 120))
    return fr


def trail_lines(codes, k, col, width=5):
    ov, d = layer((W, H))
    for c in codes:
        g = GEO.get(c)
        if not g:
            continue
        for line in g["lines"]:
            pts = [proj(la, lo) for la, lo in line]
            n = max(2, int(len(pts) * clamp(k)))
            if len(pts[:n]) > 1:
                d.line(pts[:n], fill=col, width=width, joint="curve")
    return ov


def mapshot(s, lt):
    fr = map_base(); ov, d = layer((W, H)); dur = s["dur"]
    if s.get("all") or s.get("pins") is None:
        madeira = [c for c, x in LEV.items() if x["island"] == "Madeira"]
        lev = [c for c in madeira if "Levada" in LEV[c]["name"]]
        other = [c for c in madeira if c not in lev]
        if s.get("all"):
            fr.alpha_composite(trail_lines(other, prog(lt, 1.0, 5.0), rgba(INK, 230), 5))
            fr.alpha_composite(trail_lines(lev, prog(lt, 2.0, 5.0), rgba(WATER, 255), 6))
            a = prog(lt, 3.0, 0.8)
            d.text((90, 200), "44", font=F("InterDisplay-Black", 150), fill=rgba(ACC, 255 * a), anchor="ls")
            d.text((96, 246), "official PR walking routes", font=F("Inter-SemiBold", 34), fill=rgba(INK, 255 * a), anchor="ls")
            d.text((96, 290), "225 km  ·  40 on Madeira, 4 on Porto Santo", font=F("Inter-Medium", 28), fill=rgba(INK, 200 * a), anchor="ls")
            b = prog(lt, 7.5, 0.8)
            d.line([(96, 1010), (150, 1010)], fill=rgba(WATER, 255 * b), width=8)
            d.text((166, 1010), "levada routes", font=F("Inter-SemiBold", 30), fill=rgba(INK, 255 * b), anchor="lm")
            d.line([(436, 1010), (490, 1010)], fill=rgba(INK, 230 * b), width=6)
            d.text((506, 1010), "other routes", font=F("Inter-SemiBold", 30), fill=rgba(INK, 255 * b), anchor="lm")
            d.text((96, 1052), "Routes © OpenStreetMap contributors · the 4 Porto Santo routes are not drawn", font=F("Inter-Medium", 22), fill=rgba(INK, 170 * b), anchor="lm")
        else:  # levada scale scene: network idea first, then the 16 levada PRs
            fr.alpha_composite(trail_lines(lev, prog(lt, 1.0, max(3.0, dur * 0.55)), rgba(WATER, 255), 7))
            a = prog(lt, 3.0, 0.8)
            d.text((90, 200), "3,000+ km", font=F("InterDisplay-Black", 130), fill=rgba(ACC, 255 * a), anchor="ls")
            d.text((96, 248), "of levada channels on the island", font=F("Inter-SemiBold", 34), fill=rgba(INK, 255 * a), anchor="ls")
            b = prog(lt, dur * 0.55, 0.8)
            d.text((96, 990), "16 of the 44 official PR routes follow a levada", font=F("Inter-Bold", 40), fill=rgba(INK, 255 * b), anchor="ls")
            d.text((96, 1036), "86 km · 15 on Madeira (shown), 1 on Porto Santo · Routes © OpenStreetMap contributors", font=F("Inter-Medium", 28), fill=rgba(INK, 200 * b), anchor="ls")
    else:
        if s.get("trail"):
            fr.alpha_composite(trail_lines([s["trail"]], prog(lt, 2.5, 2.0), rgba(WATER, 255), 9))
        for n, key in enumerate(s["pins"]):
            name, la, lo = PINS[key]; x, y = proj(la, lo)
            a = prog(lt, 0.8 + n, 0.7)
            pulse = (lt * 0.8) % 1.0
            d.ellipse([x - 16 - 40 * pulse, y - 16 - 40 * pulse, x + 16 + 40 * pulse, y + 16 + 40 * pulse], outline=rgba(ACC, 200 * a * (1 - pulse)), width=4)
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=rgba(ACC, 255 * a), outline=rgba(DEEP, 255 * a), width=4)
            f = F("Inter-Bold", 40); tw = d.textlength(name, font=f)
            lx, ly = (x - tw / 2, y - 80) if y > 300 else (x - tw / 2, y + 40)
            d.rounded_rectangle([lx - 22, ly - 8, lx + tw + 22, ly + 52], 14, fill=rgba(DEEP, 235 * a))
            d.text((lx, ly + 22), name, font=f, fill=rgba(INK, 255 * a), anchor="lm")
        if s.get("trail"):
            b = prog(lt, 4.5, 0.8); tr = LEV[s["trail"]]
            d.text((96, 220), f"{tr['code']} · {tr['name']}", font=F("Inter-Bold", 40), fill=rgba(INK, 255 * b), anchor="ls")
            d.text((96, 268), f"{tr['distance_km']} km · from {tr['from']}", font=F("Inter-Medium", 28), fill=rgba(INK, 200 * b), anchor="ls")
        x, y = proj(*LL["funchal"]); a = prog(lt, 0.3, 0.6)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=rgba(INK, 220 * a))
        d.text((x - 16, y + 6), "Funchal", font=F("Inter-SemiBold", 28), fill=rgba(INK, 220 * a), anchor="ra")
    fr.alpha_composite(ov)
    return fr


# ---------------------------------------------------------------- diagrams
def label(d, xy, txt, a, size=34, col=None, anchor="lm", bold="Inter-SemiBold", pill=False):
    if a <= 0:
        return
    if pill:
        x0, y0, x1, y1 = d.textbbox(xy, txt, font=F(bold, size), anchor=anchor)
        d.rounded_rectangle([x0 - 16, y0 - 12, x1 + 16, y1 + 12], 12, fill=rgba(DEEP, 225 * a))
    d.text(xy, txt, font=F(bold, size), fill=rgba(col or INK, 255 * a), anchor=anchor)


def mountain(x0, x1, base, peak_x, peak_y, n=160, rough=1.0, seed=3):
    rng = np.random.default_rng(seed); pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        u = (x - peak_x) / ((peak_x - x0) if x < peak_x else (x1 - peak_x))
        y = base - (base - peak_y) * (1 - abs(u) ** 1.25)
        y += rough * (14 * math.sin(i * 0.9) + 9 * math.sin(i * 2.3 + 1) + rng.normal(0, 3))
        pts.append((x, y))
    return pts


def rain(s, lt):
    fr = Image.new("RGBA", (W, H), rgba("#183a28")); ov, d = layer((W, H))
    sea = 860
    # sky gradient: grey north, warm south
    for x in range(0, W, 8):
        u = x / W
        c = tuple(int(a + (b - a) * u) for a, b in zip((60, 72, 80), (236, 196, 120)))
        d.rectangle([x, 0, x + 8, sea], fill=c + (70,))
    d.rectangle([0, sea, W, H], fill=rgba("#2b5f7c"))
    mt = mountain(260, 1660, sea, 900, 330)
    d.polygon(mt + [(1660, sea), (260, sea)], fill=rgba(BG))
    # terraces on the south slope
    for i in range(7):
        y = sea - 40 - i * 52; x0 = 1250 + i * -32
        d.line([(x0, y), (x0 + 220 - i * 18, y)], fill=rgba("#8fbf5a", 200), width=8)
    # clouds + rain on the north
    for i in range(4):
        cx = 300 + i * 150 + 25 * math.sin(lt * 0.6 + i); cy = 240 + 30 * (i % 2)
        for dx, dy, r in [(-60, 10, 60), (0, -10, 80), (70, 10, 62)]:
            d.ellipse([cx + dx - r, cy + dy - r * 0.7, cx + dx + r, cy + dy + r * 0.7], fill=(220, 226, 232, 235))
    a = prog(lt, 1.0, 1.0)
    for i in range(70):
        x = 220 + (i * 37) % 620; y0 = 290 + ((i * 53 + lt * 520) % 380)
        d.line([(x, y0), (x - 8, y0 + 30)], fill=rgba(WATER2, 200 * a), width=3)
    # sun
    sx, sy = 1420, 300
    d.ellipse([sx - 70, sy - 70, sx + 70, sy + 70], fill=rgba(ACC))
    for k in range(12):
        an = k * math.pi / 6 + lt * 0.2
        d.line([(sx + 95 * math.cos(an), sy + 95 * math.sin(an)), (sx + 125 * math.cos(an), sy + 125 * math.sin(an))], fill=rgba(ACC), width=6)
    q = prog(lt, 2.9, 0.7)
    label(d, (240, 120), "NORTH", q, 44, ACC, bold="Inter-Black"); label(d, (240, 166), "rain", q, 34)
    label(d, (1680, 120), "SOUTH", q, 44, ACC, anchor="rm", bold="Inter-Black"); label(d, (1680, 166), "sun & farms", q, 34, anchor="rm")
    # the levada carrying water around/through the mountain
    k = prog(lt, s["dur"] * 0.55, s["dur"] * 0.3)
    path = [(560, 600), (760, 640), (900, 655), (1060, 640), (1250, 700)]
    n = int(k * 100)
    if n > 1:
        pts = []
        for i in range(n + 1):
            u = i / 100 * (len(path) - 1); j = min(int(u), len(path) - 2); f = u - j
            pts.append((path[j][0] + (path[j + 1][0] - path[j][0]) * f, path[j][1] + (path[j + 1][1] - path[j][1]) * f))
        d.line(pts, fill=rgba(WATER), width=12, joint="curve")
        for i in range(0, n, 6):
            q = (i + lt * 30) % max(1, n); j = int(q)
            if j < len(pts):
                x, y = pts[j]; d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=rgba("#ffffff", 220))
    label(d, (930, 720), "levada", k, 40, WATER2, anchor="mm", bold="Inter-Bold")
    fr.alpha_composite(ov)
    return fr


def cliff(s, lt):
    fr = Image.new("RGBA", (W, H), rgba("#9cc3d6")); ov, d = layer((W, H)); dur = s["dur"]
    # distant sea and sky
    d.rectangle([0, 760, W, H], fill=rgba("#3f7d9c"))
    # cliff face: right side rock wall
    rng = np.random.default_rng(7)
    edge = [(980 + 40 * math.sin(y / 90) + rng.normal(0, 6), y) for y in range(0, H + 20, 20)]
    d.polygon(edge + [(W, H), (W, 0)], fill=rgba(ROCK))
    for i in range(40):  # strata
        y = 30 + i * 27
        d.line([(1000 + 30 * math.sin(i), y), (W, y + 8 * math.sin(i * 1.7))], fill=rgba(ROCK2, 120), width=3)
    d.polygon([(980, 0), (W, 0), (W, 70), (1040, 60)], fill=rgba("#4f7a3a"))  # vegetation on top
    # the channel being cut: a ledge at y=520 growing to the left from the rock
    k = prog(lt, 2.0, dur * 0.55)
    ly = 520
    cut_x = 1500 - 470 * k
    d.rectangle([cut_x, ly, 1500, ly + 46], fill=rgba("#4b443b"))
    d.rectangle([cut_x, ly + 46, 1500, ly + 58], fill=rgba("#3a342d"))
    w = prog(lt, dur * 0.7, 2.0)
    if w > 0:
        d.rectangle([cut_x, ly + 14, cut_x + (1500 - cut_x) * w, ly + 40], fill=rgba(WATER))
    # path beside the channel
    d.rectangle([cut_x, ly + 58, 1500, ly + 70], fill=rgba("#a39a88"))
    # rope and basket at the cut front
    bxp = cut_x - 10; byp = ly - 40 + 6 * math.sin(lt * 1.6)
    d.line([(bxp + 60, 0), (bxp + 60, byp)], fill=rgba("#d8c8a0"), width=5)
    d.line([(bxp + 60, byp), (bxp + 10, byp + 40)], fill=rgba("#d8c8a0"), width=4)
    d.line([(bxp + 60, byp), (bxp + 110, byp + 40)], fill=rgba("#d8c8a0"), width=4)
    d.chord([bxp, byp + 10, bxp + 120, byp + 120], 0, 180, fill=rgba("#c49a54"), outline=rgba("#8a6a30"), width=4)
    for i in range(6):
        d.line([(bxp + 10 + i * 20, byp + 62), (bxp + 18 + i * 20, byp + 112)], fill=rgba("#8a6a30", 200), width=3)
    # worker: head + torso + arm with pick hitting the rock
    hx, hy = bxp + 60, byp + 22
    d.ellipse([hx - 18, hy - 46, hx + 18, hy - 10], fill=rgba("#e8c39e"))
    d.rectangle([hx - 20, hy - 10, hx + 20, hy + 40], fill=rgba("#f1eee6"))
    sw = math.sin(lt * 5.0)
    ax, ay = hx + 20 + 40 * (0.6 + 0.4 * sw), hy - 30 + 40 * sw
    d.line([(hx + 15, hy), (ax, ay)], fill=rgba("#e8c39e"), width=10)
    d.line([(ax, ay - 30), (ax + 30 + 10 * sw, ay + 10)], fill=rgba("#555555"), width=8)
    if sw > 0.85:
        for i in range(5):
            d.line([(cut_x + 2, ly + 10), (cut_x - 20 - i * 6, ly - 10 + i * 9)], fill=rgba("#e8e0cc", 200), width=3)
    a1, a2, a3 = prog(lt, 2.9, 0.8), prog(lt, 4.5, 0.8), prog(lt, dur * 0.7, 0.8)
    d.line([(600, 330), (bxp - 4, byp + 50)], fill=rgba(DEEP, 230 * a1), width=4)
    label(d, (130, 330), "rocheiro in a wicker basket", a1, 40, bold="Inter-Bold", pill=True)
    lx = cut_x + (1500 - cut_x) * 0.6
    d.line([(690, 640), (lx, ly + 50)], fill=rgba(DEEP, 230 * a2), width=4)
    label(d, (130, 640), "ledge cut by hand into the rock", a2, 36, pill=True)
    d.line([(800, 760), (lx + 40, ly + 30)], fill=rgba(DEEP, 230 * a3), width=4)
    label(d, (130, 760), "water channel + the levadeiro's path", a3, 36, WATER2, pill=True)
    fr.alpha_composite(ov)
    return fr


def contour(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(DEEP)); ov, d = layer((W, H)); dur = s["dur"]
    cx, cy = 720, 600
    for i in range(9, 0, -1):  # contour rings, irregular
        r = 70 + i * 52
        pts = [(cx + r * 1.45 * math.cos(a) * (1 + 0.08 * math.sin(3 * a + i)), cy + r * 0.82 * math.sin(a) * (1 + 0.07 * math.cos(2 * a + i)))
               for a in np.linspace(0, 2 * math.pi, 180)]
        g = int(40 + i * 9)
        d.polygon(pts, fill=(31 + 9 - i, 77 + g // 3, 50 + 9 - i, 255), outline=rgba(INK, 70))
    # levada along ring 6 (left part), then tunnel across a ridge, then on to the fields (right)
    r = 70 + 6 * 52
    ring = [(cx + r * 1.45 * math.cos(a) * (1 + 0.08 * math.sin(3 * a + 6)), cy + r * 0.82 * math.sin(a) * (1 + 0.07 * math.cos(2 * a + 6)))
            for a in np.linspace(math.pi * 1.05, math.pi * 1.85, 120)]
    k = prog(lt, 1.5, dur * 0.45)
    n = int(len(ring) * k)
    if n > 1:
        d.line(ring[:n], fill=rgba(WATER), width=12, joint="curve")
    k2 = prog(lt, dur * 0.6, 2.5)
    t0 = ring[-1]; t1 = (t0[0] + 330, t0[1] + 210)
    if k2 > 0:
        steps = 14
        for i in range(int(steps * k2)):
            u0, u1 = i / steps, (i + 0.55) / steps
            d.line([(t0[0] + (t1[0] - t0[0]) * u0, t0[1] + (t1[1] - t0[1]) * u0), (t0[0] + (t1[0] - t0[0]) * u1, t0[1] + (t1[1] - t0[1]) * u1)], fill=rgba(WATER2), width=10)
    k3 = prog(lt, dur * 0.6 + 2.5, 1.5)
    if k3 > 0:
        d.line([t1, (t1[0] + 260 * k3, t1[1] + 40 * k3)], fill=rgba(WATER), width=12)
        for i in range(5):
            y = t1[1] + 70 + i * 34
            d.line([(t1[0] + 60, y), (t1[0] + 300, y)], fill=rgba("#8fbf5a", 220 * k3), width=10)
    label(d, (1180, 200), "follows the contour line", prog(lt, 2.9, 0.8), 40, WATER2, bold="Inter-Bold", pill=True)
    label(d, (1180, 260), "drops only gently, so the water keeps moving", prog(lt, 3.4, 0.8), 30, pill=True)
    label(d, (t0[0] + 150, t0[1] + 150), "tunnel through the ridge", k2, 34, anchor="lm", pill=True)
    label(d, (t1[0] + 150, t1[1] + 270), "fields", k3, 34, anchor="mm", pill=True)
    fr.alpha_composite(ov)
    return fr


def millhouse(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=rgba("#8d8577"), outline=rgba("#5b544a"), width=4)
    for i in range(1, 8):
        d.line([(x, y + i * h / 8), (x + w, y + i * h / 8)], fill=rgba("#7a7265"), width=2)
    d.polygon([(x - 30, y), (x + w / 2, y - h * 0.45), (x + w + 30, y)], fill=rgba("#b5533c"), outline=rgba("#7f3524"))


def feed(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(DEEP)); ov, d = layer((W, H)); dur = s["dur"]
    hill = [(0, 380), (520, 420), (820, 520), (1100, 800), (1300, 860), (W, 880), (W, H), (0, H)]
    d.polygon(hill, fill=rgba(BG))
    # levada on the slope
    k = prog(lt, 0.8, 3.0)
    lv = [(0, 372), (300 * k + 0.01, 380 + 20 * k)] if k < 1 else [(0, 372), (300, 400), (560, 410)]
    d.line(lv, fill=rgba(WATER), width=14)
    # tank + chute down to the mill
    k2 = prog(lt, 3.5, 1.5)
    d.rectangle([560, 380, 660, 440], fill=rgba("#7a7265"), outline=rgba("#5b544a"), width=3)
    if k2 > 0:
        d.rectangle([566, min(436, 440 - 50 * k2), 654, 436], fill=rgba(WATER))
        x0, y0, x1, y1 = 640, 440, 1010, 818
        d.line([(x0, y0), (x0 + (x1 - x0) * k2, y0 + (y1 - y0) * k2)], fill=rgba("#6b5a44"), width=34)
        d.line([(x0, y0 - 6), (x0 + (x1 - x0) * k2, y0 - 6 + (y1 - y0) * k2)], fill=rgba(WATER), width=14)
        for i in range(12):
            u = ((i / 12) + lt * 0.9) % 1.0 * k2
            x, y = x0 + (x1 - x0) * u, y0 - 6 + (y1 - y0) * u
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 255, 255, 220))
    millhouse(d, 980, 640, 300, 200)
    d.rectangle([1020, 800, 1100, 850], fill=rgba("#2b2620"))
    for i in range(8):  # outflow
        y = 850 + (i * 9 + lt * 60) % 40
        d.line([(1100 + i * 8, y), (1140 + i * 10, y + 12)], fill=rgba(WATER2, 180), width=4)
    label(d, (120, 300), "levada", prog(lt, 2.9, 0.8), 40, WATER2, bold="Inter-Bold")
    label(d, (690, 400), "tank", prog(lt, 3.5, 0.8), 34)
    label(d, (700, 640), "steep chute", prog(lt, 4.5, 0.8), 34, anchor="rm")
    label(d, (1130, 505), "mill house", prog(lt, 5.5, 0.8), 34, anchor="mm")
    fr.alpha_composite(ov)
    return fr


def rodizio_wheel(d, cx, cy, rx, ry, ang, blades=16, col="#a07a48"):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=rgba("#5c4528"), width=6)
    back, front = [], []
    for k in range(blades):
        a = ang + 2 * math.pi * k / blades
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        (front if math.sin(a) > 0 else back).append((a, x, y))
    for a, x, y in back + front:
        dx = 26 * -math.sin(a); dy = 8 * math.cos(a)
        d.polygon([(x - dx * 0.2, y - 30), (x + dx, y - 30 + dy), (x + dx, y + 18 + dy), (x - dx * 0.2, y + 18)], fill=rgba(col if math.sin(a) > 0 else "#7a5c34"), outline=rgba("#4a3820"))
        d.line([(cx, cy), (x, y)], fill=rgba("#6b5234"), width=6)
    d.ellipse([cx - 22, cy - 9, cx + 22, cy + 9], fill=rgba("#3c2e1b"))


def rodizio(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(DEEP)); ov, d = layer((W, H)); dur = s["dur"]
    head = s.get("head")
    # building section: upper floor (stones), lower chamber (wheel)
    x0, x1 = 880, 1600
    d.rectangle([x0, 230, x1, 900], fill=rgba("#2a3b31"), outline=rgba(INK, 90), width=3)
    d.rectangle([x0, 520, x1, 548], fill=rgba("#6b5a44"))  # floor
    d.polygon([(x0 - 40, 230), ((x0 + x1) / 2, 110), (x1 + 40, 230)], fill=rgba("#b5533c"))
    cx = 1240
    # millstones
    d.rectangle([cx - 170, 440, cx + 170, 478], fill=rgba("#9a948a"), outline=rgba("#5b5650"), width=3)
    d.rectangle([cx - 170, 480, cx + 170, 518], fill=rgba("#87817a"), outline=rgba("#5b5650"), width=3)
    sp = 1.0 + 1.6 * prog(lt, 1.0, 3.0)
    ang = lt * sp * 2.2
    for k in range(6):  # rotation marks on runner stone
        u = (ang / (2 * math.pi) + k / 6) % 1.0
        x = cx - 160 + 320 * u
        d.line([(x, 444), (x, 474)], fill=rgba("#6c675f"), width=3)
    # hopper
    d.polygon([(cx - 90, 300), (cx + 90, 300), (cx + 18, 420), (cx - 18, 420)], fill=rgba("#a07a48"), outline=rgba("#5c4528"))
    # shaft
    d.rectangle([cx - 9, 462, cx + 9, 760], fill=rgba("#6b5234"))
    # wheel
    rodizio_wheel(d, cx, 770, 230, 70, -ang)
    # rotation arrow along the front of the wheel (front blades move right, pushed by the jet)
    arc = [(cx + 275 * math.cos(a), 770 + 105 * math.sin(a)) for a in np.linspace(0.78 * math.pi, 0.22 * math.pi, 30)]
    d.line(arc, fill=rgba(ACC), width=6)
    ex, ey = arc[-1]; d.polygon([(ex + 22, ey - 14), (ex - 10, ey - 22), (ex - 2, ey + 12)], fill=rgba(ACC))
    # chute + jet: hits the front blades side-on, off the axle
    jx0, jy0, jx1, jy1 = 300, 330 if head else 560, cx - 110, 832
    d.line([(jx0, jy0), (jx1, jy1)], fill=rgba("#6b5a44"), width=40)
    d.line([(jx0, jy0 - 7), (jx1, jy1 - 7)], fill=rgba(WATER), width=16)
    for i in range(14):
        u = ((i / 14) + lt * 1.2) % 1.0
        x, y = jx0 + (jx1 - jx0) * u, jy0 - 7 + (jy1 - jy0) * u
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 255, 255, 220))
    for i in range(10):  # splash
        a = -0.6 + i * 0.12; r = 30 + (lt * 90 + i * 13) % 50
        d.line([(jx1 + 10, jy1), (jx1 + 10 + r * math.cos(a), jy1 + r * math.sin(a))], fill=rgba(WATER2, 170), width=4)
    for i in range(10):  # tailwater
        y = 860 + (i * 7 + lt * 40) % 36
        d.line([(x0 + 40 + i * 70, y), (x0 + 90 + i * 70, y + 4)], fill=rgba(WATER2, 140), width=4)
    if not head:
        label(d, (120, 170), "RODÍZIO", prog(lt, 2.9, 0.8), 64, ACC, bold="InterDisplay-Black")
        label(d, (120, 230), "horizontal wheel under the mill house", prog(lt, 3.2, 0.8), 34)
        label(d, (cx + 260, 780), "wheel", prog(lt, 2.0, 0.8), 34)
        label(d, (300, 800), "water jet from the chute", prog(lt, 4.0, 0.8), 32, WATER2)
        label(d, (cx + 30, 640), "vertical shaft", prog(lt, dur * 0.6, 0.8), 32)
        label(d, (cx + 200, 460), "millstones", prog(lt, dur * 0.65, 0.8), 32)
        label(d, (cx + 110, 320), "hopper", prog(lt, dur * 0.7, 0.8), 32)
    else:
        a = prog(lt, 1.0, 0.8)
        d.line([(230, jy0), (230, jy1)], fill=rgba(ACC, 255 * a), width=5)
        for yy in (jy0, jy1):
            d.line([(210, yy), (250, yy)], fill=rgba(ACC, 255 * a), width=5)
        label(d, (120, 905), "head: 4–35 m", prog(lt, s["dur"] * 0.5, 0.8), 44, ACC, bold="Inter-Bold")
        label(d, (120, 955), "water drop, depending on the site", prog(lt, s["dur"] * 0.5, 0.8), 30)
        label(d, (120, 170), "free-jet wheel", prog(lt, 2.9, 0.8), 60, ACC, bold="InterDisplay-Black")
        label(d, (120, 230), "a precursor of the Pelton turbine", prog(lt, 3.3, 0.8), 32)
        label(d, (120, 276), "2021 study, Arquivo Histórico da Madeira journal", prog(lt, 3.5, 0.8), 28)
    fr.alpha_composite(ov)
    return fr


def versus(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(DEEP)); ov, d = layer((W, H)); dur = s["dur"]
    d.line([(W / 2, 170), (W / 2, 950)], fill=rgba(INK, 60), width=2)
    # left: azenha, vertical wheel in a stream
    a = prog(lt, 2.0, 0.8)
    cx, cy, r = 520, 560, 220
    ang = lt * 0.9
    d.rectangle([140, cy + 150, 900, cy + 260], fill=rgba("#2b5f7c", 255 * a))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=rgba("#a07a48", 255 * a), width=14)
    d.ellipse([cx - r * 0.25, cy - r * 0.25, cx + r * 0.25, cy + r * 0.25], outline=rgba("#a07a48", 255 * a), width=10)
    for k in range(16):
        an = ang + 2 * math.pi * k / 16
        x, y = cx + r * math.cos(an), cy + r * math.sin(an)
        d.line([(cx + 0.25 * r * math.cos(an), cy + 0.25 * r * math.sin(an)), (x, y)], fill=rgba("#a07a48", 255 * a), width=7)
        d.line([(x, y), (cx + (r + 46) * math.cos(an), cy + (r + 46) * math.sin(an))], fill=rgba("#c49a54", 255 * a), width=22)
    for i in range(14):
        x = 150 + ((i * 60 + lt * 120) % 740)
        d.line([(x, cy + 190 + (i % 3) * 20), (x + 30, cy + 190 + (i % 3) * 20)], fill=rgba(WATER2, 200 * a), width=4)
    label(d, (520, 220), "AZENHA", a, 64, ACC, anchor="mm", bold="InterDisplay-Black")
    label(d, (520, 900), "vertical wheel, turned by a stream", a, 32, anchor="mm")
    # right: rodizio
    b = prog(lt, dur * 0.35, 0.8)
    rodizio_wheel(d, 1400, 640, 260, 80, -lt * 2.4) if b > 0 else None
    if b > 0:
        d.rectangle([1392, 380, 1408, 640], fill=rgba("#6b5234", 255 * b))
        d.rectangle([1260, 340, 1540, 380], fill=rgba("#9a948a", 255 * b))
        d.line([(1060, 560), (1280, 712)], fill=rgba(WATER, 255 * b), width=16)
    label(d, (1400, 220), "MOINHO DE RODÍZIO", b, 56, ACC, anchor="mm", bold="InterDisplay-Black")
    label(d, (1400, 900), "horizontal wheel, fed by a chute · Madeira", b, 32, anchor="mm")
    c = prog(lt, dur * 0.72, 0.8)
    label(d, (W / 2, 130), "azenha  ←  Arabic as-sāniya, “the water-lifting wheel”", c, 34, INK, anchor="mm")
    fr.alpha_composite(ov)
    return fr


def status(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(BG)); ov, d = layer((W, H))
    a = prog(lt, 0.3, 0.8)
    label(d, (W / 2, 250), "BEFORE YOU GO", prog(lt, 2.9, 0.8), 40, ACC, anchor="mm", bold="Inter-Black")
    items = [("1", "Check the trail status", "Paths close after storms and rockfalls"),
             ("2", "Book the classified trails", "Fee & booking system since 1 January 2026 · IFCN")]
    for n, (num, h1, h2) in enumerate(items):
        b = prog(lt, 1.5 + n * (s["dur"] * 0.35), 0.8)
        y = 430 + n * 230
        d.rounded_rectangle([360, y - 80, 1560, y + 100], 26, fill=rgba(DEEP, 235 * b))
        d.ellipse([400, y - 44, 480, y + 36], fill=rgba(ACC, 255 * b))
        label(d, (440, y - 4), num, b, 44, DEEP, anchor="mm", bold="Inter-Black")
        label(d, (530, y - 22), h1, b, 50, bold="Inter-Bold")
        label(d, (530, y + 40), h2, b, 32)
    fr.alpha_composite(ov)
    return fr


MIUT = json.load(open(f"{REPO}/miut_data.json"))


def miut(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(DEEP)); ov, d = layer((W, H)); dur = s["dur"]
    yrs = list(range(2008, 2027)); by = {m["year"]: m for m in MIUT}
    x0, x1, yb, ytop = 200, 1540, 820, 330
    mx = max(m["total_finishers"] for m in MIUT)
    bw = (x1 - x0) / len(yrs)
    for g in (1000, 2000):
        y = yb - (yb - ytop) * g / mx
        d.line([(x0, y), (x1, y)], fill=rgba(INK, 40), width=2)
        d.text((x0 - 16, y), f"{g:,}", font=F("Inter-Medium", 26), fill=rgba(INK, 140), anchor="rm")
    for i, yv in enumerate(yrs):
        x = x0 + i * bw
        k = prog(lt, 1.0 + i * 0.22, 0.8)
        m = by.get(yv)
        if m:
            h = (yb - ytop) * m["total_finishers"] / mx * k
            col = ACC if yv in (2008, 2026) else INK
            d.rounded_rectangle([x + 10, yb - h, x + bw - 10, yb], 6, fill=rgba(col, 230 if col == ACC else 150))
            if yv in (2008, 2026) and k > 0.95:
                d.text((x + bw / 2, yb - h - 18), f"{m['total_finishers']:,}", font=F("Inter-Bold", 34), fill=rgba(ACC), anchor="ms")
                d.text((x + bw / 2, yb - h - 58), f"{m['num_countries']} countries", font=F("Inter-Medium", 26), fill=rgba(INK, 210), anchor="ms")
        else:
            d.text((x + bw / 2, yb - 20), "–", font=F("Inter-Medium", 26), fill=rgba(INK, 120 * k), anchor="ms")
        if yv % 2 == 0 or yv == 2026:
            d.text((x + bw / 2, yb + 34), str(yv), font=F("Inter-Medium", 24), fill=rgba(INK, 170), anchor="ms")
    label(d, (200, 190), "MIUT finishers per edition", prog(lt, 2.9, 0.8), 54, bold="Inter-Bold")
    label(d, (200, 244), "Madeira Island Ultra Trail, all courses · no race in 2010 and 2020", prog(lt, 3.1, 0.8), 28)
    label(d, (200, 930), "Source: race results compiled by Madeira Ativa", 1, 24, INK)
    fr.alpha_composite(ov)
    return fr


ELEV = [r for r in json.load(open(f"{REPO}/elevation.json"))["races"] if r["name"] == "MIUT Legend"][0]


def profile(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(DEEP)); ov, d = layer((W, H)); dur = s["dur"]
    pr = ELEV["profile"]; dmax = pr[-1][0]; emax = 2000
    x0, x1, yb, yt = 200, 1540, 800, 340
    X = lambda km: x0 + (x1 - x0) * km / dmax
    Y = lambda e: yb - (yb - yt) * e / emax
    for e in (500, 1000, 1500):
        d.line([(x0, Y(e)), (x1, Y(e))], fill=rgba(INK, 40), width=2)
        d.text((x0 - 16, Y(e)), f"{e} m", font=F("Inter-Medium", 26), fill=rgba(INK, 140), anchor="rm")
    for km in (0, 20, 40, 60, 80, 100):
        d.text((X(km), yb + 36), f"{km} km", font=F("Inter-Medium", 24), fill=rgba(INK, 160), anchor="ms")
    k = prog(lt, 1.0, dur * 0.6)
    pts = [(X(a), Y(b)) for a, b in pr if a <= dmax * k + 0.01]
    if len(pts) > 1:
        d.polygon(pts + [(pts[-1][0], yb), (pts[0][0], yb)], fill=rgba(ACC, 70))
        d.line(pts, fill=rgba(ACC), width=5, joint="curve")
        x, y = pts[-1]; d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=rgba(INK))
    label(d, (200, 190), "MIUT Legend · elevation profile", prog(lt, 2.9, 0.8), 54, bold="Inter-Bold")
    label(d, (200, 244), f"{ELEV['distance_km']} km · +{ELEV['elevation_gain']:,} m climbing · high point {ELEV['max_elevation']:,} m", prog(lt, 3.1, 0.8), 30)
    label(d, (200, 930), "Source: course data compiled by Madeira Ativa", 1, 24, INK)
    fr.alpha_composite(ov)
    return fr


APPICON = Image.open(f"{REPO}/icon-512.png").convert("RGBA")


def end_ativa(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(BG)); ov, d = layer((W, H))
    a = prog(lt, 0.2, 0.8)
    ic = APPICON.resize((220, 220), Image.LANCZOS)
    m = Image.new("L", (220, 220), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 219, 219], 48, fill=255)
    ic.putalpha(Image.fromarray((np.asarray(m) * (np.asarray(ic.getchannel("A")) / 255)).astype("uint8")))
    fr.alpha_composite(fade(ic, a), (W // 2 - 110, 190 + int(20 * (1 - a))))
    f = F("InterDisplay-Black", 120); w1 = d.textlength("Madeira ", font=f); w2 = d.textlength("Ativa", font=f)
    x = W / 2 - (w1 + w2) / 2
    d.text((x, 540), "Madeira ", font=f, fill=rgba(INK, 255 * a), anchor="lm")
    d.text((x + w1, 540), "Ativa", font=f, fill=rgba(ACC, 255 * a), anchor="lm")
    text_c(d, (W / 2, 640), "Trails · status · races · events", F("Inter-Medium", 44), rgba(INK, 230 * prog(lt, 0.6, 0.8)))
    text_c(d, (W / 2, 900), "azenha.ai/ativa", F("Inter-Bold", 44), rgba(ACC, 255 * prog(lt, 1.2, 0.8)))
    fr.alpha_composite(ov)
    store_badges(fr, 720, prog(lt, 1.0, 0.8), W=W, h=104)
    text_c(ImageDraw.Draw(fr), (W / 2, 1010), "by Azenha.AI · Funchal, Madeira", F("Inter-Medium", 28), rgba(INK, 170 * prog(lt, 1.4, 0.8)))
    return fr


def end_studio(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(BG)); ov, d = layer((W, H))
    a = prog(lt, 0.2, 0.8)
    fr.alpha_composite(fade(wheel(300, 20 + lt * 40), a), (W // 2 - 150, 170))
    f = F("InterDisplay-Black", 170)
    w1, w2 = d.textlength("Azenha", font=f), d.textlength(".AI", font=f)
    x = W / 2 - (w1 + w2) / 2; b = prog(lt, 0.5, 0.8)
    d.text((x, 640), "Azenha", font=f, fill=rgba(INK, 255 * b), anchor="lm")
    d.text((x + w1, 640), ".AI", font=f, fill=rgba(ACC, 255 * b), anchor="lm")
    text_c(d, (W / 2, 770), "Apps & AI analytics · Funchal, Madeira", F("Inter-Medium", 50), rgba(INK, 220 * prog(lt, 1.0, 0.8)))
    text_c(d, (W / 2, 900), "azenha.ai", F("Inter-Bold", 48), rgba(ACC, 255 * prog(lt, 1.6, 0.8)))
    fr.alpha_composite(ov)
    return fr


VIS = {"photo": photo, "pair": pair, "shot": shot, "map": mapshot, "rain": rain, "cliff": cliff, "contour": contour,
       "feed": feed, "rodizio": rodizio, "versus": versus, "status": status, "miut": miut, "profile": profile,
       "end_ativa": end_ativa, "end_studio": end_studio}


def render(s, lt):
    fr = VIS[s["type"]](s, lt)
    title_card(fr, s, lt); chip(fr, s, lt); tag(fr, s, lt); credit(fr, s, lt)
    return fr


def frames():
    sc = SC["scenes"]; n = int(round(TOTAL * FPS))
    for i in range(n):
        t = i / FPS
        k = max(j for j, s in enumerate(sc) if s["t0"] <= t + 1e-6)
        s = sc[k]; lt = t - s["t0"]
        fr = render(s, lt)
        if k > 0 and lt < XF:
            u = sm(lt / XF); prev = sc[k - 1]
            fr = Image.blend(render(prev, prev["dur"] + lt).convert("RGB"), fr.convert("RGB"), u).convert("RGBA")
        if i == 0 or (t > TOTAL - 0.5):
            pass
        yield fr
        if i % 300 == 0:
            print(f"  {t:6.1f}/{TOTAL:.1f}s", flush=True)


if PREVIEW is not None:
    for k in PREVIEW:
        s = SC["scenes"][k]
        for f_ in (0.15, 0.5, 0.9):
            render(s, s["dur"] * f_).convert("RGB").save(f"{OUTDIR}/prev_{NAME}_{k:02d}_{int(f_ * 100)}.jpg", quality=85)
    sys.exit()

# ---------------------------------------------------------------- audio, video, subtitles
SR = 24000
mix = np.zeros(int((TOTAL + 1) * SR), dtype=np.float32)
for t0, t1, text, p in LINES:
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    i0 = int(t0 * SR); mix[i0:i0 + len(a)] += a
rng = np.random.default_rng(1)
room = np.cumsum(rng.normal(0, 1, len(mix))).astype(np.float32); cs = np.concatenate([[0], np.cumsum(room)]); k = 2205; ma = (cs[k:] - cs[:-k]) / k; room = room[k // 2:k // 2 + len(ma)] - ma; room = np.pad(room, (0, len(mix) - len(room)))
mix += room / (np.abs(room).max() + 1e-9) * 0.0045  # very low room tone instead of digital silence
wav = f"{OUTDIR}/{NAME}_vo.wav"
with wave.open(wav, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix[:int(TOTAL * SR)], -1, 1) * 32767).astype(np.int16).tobytes())

base = SC["out"]
encode(base + "_v", W, H, frames())
final = f"{OUTDIR}/{base}.mp4"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{OUTDIR}/{base}_v.mp4", "-i", wav, "-filter_complex",
                "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", final], check=True)
os.remove(f"{OUTDIR}/{base}_v.mp4")


def ts(x):
    h, r = divmod(x, 3600); m, s_ = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s_):02d},{int((s_ - int(s_)) * 1000):03d}"


with open(f"{OUTDIR}/{base}.en.srt", "w") as f:
    for n, (t0, t1, text, _) in enumerate(LINES, 1):
        f.write(f"{n}\n{ts(t0)} --> {ts(t1 + 0.2)}\n{text}\n\n")
with open(f"{OUTDIR}/{base}_chapters.txt", "w") as f:
    for s in SC["scenes"]:
        name = s.get("chip") or (s.get("title") or ["", SC["title"]])[1] if s["type"] not in ("end_ativa", "end_studio") else "End"
        m, sec = divmod(int(s["t0"]), 60)
        f.write(f"{m}:{sec:02d} {name}\n")
print(final)
