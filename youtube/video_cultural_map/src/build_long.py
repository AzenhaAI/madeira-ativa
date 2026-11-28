#!/usr/bin/env python3
"""Long YouTube video (16:9): 'The Cultural Map of the World, Explained'.
Voice: Piper LibriTTS-R speaker 14 (CC BY 4.0), one wav per sentence (synth.py).
Visuals: programmatic chart from WVS wave 7 data + frame-by-frame recordings of azenha.ai pages.
Bottom-right corner (x>1600, y>860) is kept free of text for the channel watermark.
Usage: build_long.py [--reuse-rec]
"""
import json, math, os, subprocess, sys, wave

L = os.path.dirname(os.path.abspath(__file__))
REUSE = "--reuse-rec" in sys.argv
OUTDIR = f"{L}/out"; os.makedirs(OUTDIR, exist_ok=True)
sys.argv = [sys.argv[0], "/home/user/madeira-ativa", OUTDIR, "none"]
exec(open(f"{L}/build_helpers.py").read().split("# ---------------------------------------------------------------- Madeira Ativa")[0])
W, H = 1920, 1080
BG, INK, MUTED, GRID, AMB = "#0F1720", "#E6EDF3", "#9FB0C2", "#1E2A36", "#ffb000"
COL = {"Europe": "#60a5fa", "Asia": "#34d399", "Africa": "#fb923c", "Americas": "#facc15"}

# ---------------------------------------------------------------- data
B = f"{L}/src/bulldozer/src/data/surveys"
sec = {o["iso"]: o["value"] for o in json.load(open(f"{B}/wvs-secular.json"))["data"] if o.get("iso")}
PTS = {o["entity"]: (o["group"], o["value"], sec[o["iso"]]) for o in json.load(open(f"{B}/wvs-emancipative.json"))["data"] if o.get("iso") in sec}
assert len(PTS) == 63, len(PTS)
for n in ["Czech Republic", "South Korea", "Mongolia", "Egypt", "Jordan", "Ethiopia", "Germany", "Netherlands", "UK", "Pakistan", "Libya", "USA", "Japan", "Russia", "China", "Brazil"]:
    assert n in PTS, n

# ---------------------------------------------------------------- timeline from the voice
sc = json.load(open(f"{L}/script.json"))
CH = sc["chapters"]; END = sc.get("end_screen_secs", 20)
LEAD, TAIL = 1.0, 2.2
lines, cues, chap = [], {}, []
for ci, ch in enumerate(CH):
    durs = []
    for si in range(len(ch["sentences"])):
        w = wave.open(f"{L}/vo/c{ci}_s{si:02d}.wav"); durs.append(w.getnframes() / w.getframerate())
    planned = (CH[ci + 1]["start"] - ch["start"]) if ci + 1 < len(CH) else 30
    start = max(ch["start"], chap[-1][1] if chap else 0)
    gap = (planned - LEAD - TAIL - sum(durs)) / max(1, len(durs) - 1)
    gap = min(2.2, max(0.6, gap))
    t = start + LEAD
    for si, ((text, cue), d) in enumerate(zip(ch["sentences"], durs)):
        lines.append((t, t + d, text, f"{L}/vo/c{ci}_s{si:02d}.wav"))
        if cue:
            cues[(ci, cue)] = t - start
        t += d + gap
    end = max(start + planned, t - gap + TAIL)
    chap.append((start, end))
TOTAL = chap[-1][1] + END
print("chapters:", [(round(a, 1), round(b, 1)) for a, b in chap], "total", round(TOTAL, 1))
C = lambda ci, k, default=0.0: cues.get((ci, k), default)

# ---------------------------------------------------------------- screen recordings
REC = f"{L}/recframes"


def rec_plan():
    s1, s5 = chap[1], chap[5]
    a1 = [{"t": 6.0, "scroll": 330, "dur": 4.0},
          {"t": 12.0, "move": 'svg circle[data-l="Russia"]', "dur": 2.0},
          {"t": 22.0, "move": 'svg circle[data-l="Brazil"]', "dur": 2.0},
          {"t": max(24.0, C(1, "story") - 0.8), "scroll": 0, "dur": 1.6},
          {"t": C(1, "hover") - 1.2, "scroll": 330, "dur": 1.2},
          {"t": C(1, "hover"), "move": 'svg circle[data-l="Germany"]', "dur": 1.2},
          {"t": C(1, "hover") + 3.2, "move": 'svg circle[data-l="Japan"]', "dur": 1.0},
          {"t": C(1, "hover") + 6.4, "move": 'svg circle[data-l="Egypt"]', "dur": 1.4},
          {"t": C(1, "hover") + 9.6, "move": 'svg circle[data-l="Czech Republic"]', "dur": 1.4}]
    a5 = [{"t": 2.0, "move": [1177, 536], "dur": 1.5}, {"t": 5.0, "move": [898, 501], "dur": 1.5},
          {"t": 8.0, "move": [660, 560], "dur": 1.5},
          {"t": C(5, "legend"), "move": [1376, 680], "dur": 1.2},
          {"t": C(5, "grid"), "move": [1345, 712], "dur": 0.8}, {"t": C(5, "grid") + 2.6, "move": [1409, 648], "dur": 0.8},
          {"t": C(5, "copy"), "move": [493, 927], "dur": 1.0}, {"t": C(5, "copy") + 2.4, "move": [593, 927], "dur": 0.6}]
    a1 = sorted(a1, key=lambda a: a["t"])
    return {"fps": FPS, "scenes": [
        {"url": "https://azenha.ai/bulldozer/stories/cultural-map", "dur": s1[1] - s1[0], "startY": 0, "actions": a1},
        {"url": "https://azenha.ai/bulldozer/explore/?bx=wvs-secular&by=wvs-emancipative#bivariate", "dur": s5[1] - s5[0], "startY": 0, "actions": a5}]}


if not REUSE:
    os.makedirs(REC, exist_ok=True)
    for f in os.listdir(REC):
        os.remove(f"{REC}/{f}")
    json.dump(rec_plan(), open(f"{L}/rec_plan.json", "w"))
    subprocess.run(["node", f"{L}/rec_desktop.js", f"{L}/rec_plan.json", REC], check=True)
RECF = sorted(f for f in os.listdir(REC) if f.endswith(".jpg"))
CURSOR = json.load(open(f"{REC}/cursor.json"))
N1 = int(round((chap[1][1] - chap[1][0]) * FPS))

CUR = Image.new("RGBA", (40, 56), (0, 0, 0, 0))
ImageDraw.Draw(CUR).polygon([(2, 2), (2, 44), (13, 33), (21, 52), (28, 49), (20, 31), (35, 31)], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))


def rec_frame(idx, label):
    idx = min(idx, len(RECF) - 1)
    fr = Image.open(f"{REC}/{RECF[idx]}").convert("RGBA")
    x, y = CURSOR[idx]
    fr.alpha_composite(CUR, (int(x) - 2, int(y) - 2))
    return fr


# ---------------------------------------------------------------- chart
PL, PR, PT, PB = 230, 1590, 175, 845          # plot rect; right edge leaves the watermark corner free
FULL = (0.2, 0.72, 0.14, 0.62)
fonts = {}


def F(name, size):
    k = (name, size)
    if k not in fonts:
        fonts[k] = font(name, size)
    return fonts[k]


def lerpv(a, b, e):
    return tuple(a[i] + (b[i] - a[i]) * e for i in range(4))


def chart(view=FULL, show_axes=1.0, xaxis=1.0, yaxis=1.0, dots=1.0, dim=0.0, hl=None, labels=None, legend=1.0,
          title=None, sub=None, ticks=1.0, extra=None):
    """hl: {name: alpha}; labels: {name: (text, alpha, (dx,dy), colour)}"""
    fr = Image.new("RGBA", (W, H), rgba(BG)); base, d = layer((W, H))
    x0, x1, y0, y1 = view
    X = lambda v: PL + (PR - PL) * (v - x0) / (x1 - x0)
    Y = lambda v: PB - (PB - PT) * (v - y0) / (y1 - y0)
    step = 0.1 if (x1 - x0) > 0.25 else 0.05 if (x1 - x0) > 0.12 else 0.02
    if ticks > 0:
        v = math.ceil(x0 / step) * step
        while v <= x1 + 1e-9:
            if PL <= X(v) <= PR:
                d.line([X(v), PT, X(v), PB], fill=rgba(GRID, 255 * ticks * xaxis), width=2)
                text_c(d, (X(v), PB + 26), f"{v:.2f}".rstrip("0").rstrip(".") if step < 0.1 else f"{v:.1f}", F("Inter-Medium", 26), rgba("#7A8CA0", 255 * ticks * xaxis))
            v += step
        v = math.ceil(y0 / step) * step
        while v <= y1 + 1e-9:
            if PT <= Y(v) <= PB:
                d.line([PL, Y(v), PR, Y(v)], fill=rgba(GRID, 255 * ticks * yaxis), width=2)
                d.text((PL - 18, Y(v)), f"{v:.2f}".rstrip("0").rstrip(".") if step < 0.1 else f"{v:.1f}", font=F("Inter-Medium", 26), fill=rgba("#7A8CA0", 255 * ticks * yaxis), anchor="rm")
            v += step
    if xaxis > 0:
        text_c(d, ((PL + PR) / 2, PB + 82), "Survival  →  Self-expression values", F("InterDisplay-Bold", 34), rgba("#C9D4DF", 255 * xaxis))
    if yaxis > 0:
        tl = Image.new("RGBA", (760, 60), (0, 0, 0, 0))
        ImageDraw.Draw(tl).text((380, 30), "Traditional  →  Secular values", font=F("InterDisplay-Bold", 34), fill=rgba("#C9D4DF", 255 * yaxis), anchor="mm")
        tl = tl.rotate(90, expand=1); base.alpha_composite(tl, (60, int((PT + PB) / 2 - 380)))
    if title:
        d.text((PL, 62), title, font=F("Inter-ExtraBold", 54), fill=rgba(INK), anchor="ls" if False else "la")
    if sub:
        d.text((PL, 128), sub, font=F("InterDisplay-Medium", 28), fill=rgba(MUTED))
    if legend > 0:
        lx = PR - 560
        for i, (g, c) in enumerate(COL.items()):
            d.ellipse([lx + i * 145, 140, lx + i * 145 + 20, 160], fill=rgba(c, 255 * legend))
            d.text((lx + i * 145 + 28, 150), g, font=F("InterDisplay-Medium", 26), fill=rgba("#C9D4DF", 255 * legend), anchor="lm")
    fr.alpha_composite(base); d = ImageDraw.Draw(fr)
    if extra:
        extra(fr, d, X, Y)
    ov, od = layer((W, H))
    items = sorted(PTS.items(), key=lambda kv: kv[1][1])
    n = len(items)
    for k, (nm, (g, x, y)) in enumerate(items):
        a = dots if dots >= 1 else clamp(dots * n - k)
        if a <= 0 or not (x0 - 0.02 <= x <= x1 + 0.02 and y0 - 0.02 <= y <= y1 + 0.02):
            continue
        h = (hl or {}).get(nm, 0)
        al = a * (1 - dim * (1 - h))
        r = 10 + 6 * h
        cx, cy = X(x), Y(y)
        if not (PL - 20 <= cx <= PR + 20 and PT - 20 <= cy <= PB + 20):
            continue
        if h > 0:
            rr = r + 10 + 4 * h
            od.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=rgba(AMB, 220 * h * a), width=4)
        od.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba(COL[g], 255 * max(0.18, al)), outline=rgba(BG, 255), width=2)
    fr.alpha_composite(ov)
    d = ImageDraw.Draw(fr)
    for nm, (txt, a, off, colr) in (labels or {}).items():
        if a <= 0:
            continue
        g, x, y = PTS[nm]
        px, py = X(x) + off[0], Y(y) + off[1]
        f_ = F("InterDisplay-Bold", 32)
        tw = d.textlength(txt, font=f_)
        anchor = "lm"
        if off[0] < 0:
            px -= tw
        ov, od = layer((W, H))
        od.rounded_rectangle([px - 12, py - 26, px + tw + 12, py + 26], radius=12, fill=rgba(BG, 200 * a))
        od.text((px, py), txt, font=f_, fill=rgba(colr or INK, 255 * a), anchor=anchor)
        fr.alpha_composite(ov)
    return fr


def source_line(fr, a=1.0):
    ImageDraw.Draw(fr).text((PL, H - 40), "Source: World Values Survey wave 7 (2017–2022), Welzel's SACSECVAL & RESEMAVAL indices",
                            font=F("InterDisplay-Medium", 22), fill=rgba("#6B7C8F", 255 * a), anchor="ls")


def chapter_chip(fr, ci, t):
    if ci == 0 or t > 5.5:
        return
    a = prog(t, 0.0, 0.4) * (1 - prog(t, 4.8, 0.6))
    d = ImageDraw.Draw(fr)
    txt = f"{ci}  ·  {CH[ci]['title']}"
    f_ = F("Inter-ExtraBold", 34)
    tw = d.textlength(txt, font=f_)
    ov, od = layer((W, H))
    od.rounded_rectangle([60, 40, 60 + tw + 50, 104], radius=32, fill=rgba(AMB, 245 * a))
    od.text((85, 72), txt, font=f_, fill=rgba("#1a1300", 255 * a), anchor="lm")
    fr.alpha_composite(ov)


def lab(name, txt, t, t0, off=(22, -30), col=None):
    return name, (txt, prog(t, t0, 0.4), off, col)


def fmt(v):
    return f"{v:.3f}"


# ---------------------------------------------------------------- chapter visuals
def ch0(t):
    if t < C(0, "map") - 0.2:
        fr = Image.new("RGBA", (W, H), rgba(BG)); ov_, d = layer((W, H))
        a = prog(t, 0.2, 0.6)
        text_c(d, (W / 2, 430), "The Cultural Map", F("Inter-ExtraBold", 120), rgba(INK, 255 * a))
        text_c(d, (W / 2, 560), "of the World", F("Inter-ExtraBold", 120), rgba(AMB, 255 * a))
        b = prog(t, 1.2, 0.6)
        text_c(d, (W / 2, 690), "63 countries  ·  two questions", F("InterDisplay-Medium", 44), rgba(MUTED, 255 * b))
        fr.alpha_composite(ov_)
        return fr
    u = t - C(0, "map")
    hl, labels = {}, {}
    if t >= C(0, "three"):
        v = t - C(0, "three")
        for k, (nm, off) in enumerate([("Germany", (-28, -34)), ("Egypt", (24, -30)), ("Czech Republic", (24, -30))]):
            hl[nm] = prog(v, 0.4 * k, 0.4); labels.update([lab(nm, nm, v, 0.4 * k, off)])
    fr = chart(dots=clamp(u / 4.0), dim=0.5 * prog(t, C(0, "three"), 0.5), hl=hl, labels=labels,
               title="The cultural map of the world", sub="63 countries · World Values Survey wave 7 (2017–2022)")
    source_line(fr)
    return fr


def ch1(t):
    return rec_frame(int(t * FPS), "")


def ch2(t):
    xa = prog(t, C(2, "x"), 0.6); ya = prog(t, C(2, "y"), 0.6)
    dots = clamp((t - C(2, "dots")) / 3.0) if t >= C(2, "dots") else 0
    leg = prog(t, C(2, "legend"), 0.5)

    def extra(fr, d, X, Y):
        ov, od = layer((W, H))
        a = prog(t, C(2, "survival"), 0.5) * (1 - prog(t, C(2, "selfexp"), 0.4))
        b = prog(t, C(2, "selfexp"), 0.5) * (1 - prog(t, C(2, "xrange"), 0.4))
        if a > 0:
            od.rectangle([PL, PT, (PL + PR) / 2, PB], fill=rgba("#fb923c", 26 * a))
            text_c(od, ((PL + (PL + PR) / 2) / 2, PT + 120), "SURVIVAL", F("Inter-ExtraBold", 64), rgba("#fb923c", 230 * a))
            text_c(od, ((PL + (PL + PR) / 2) / 2, PT + 200), "security first", F("InterDisplay-Medium", 40), rgba(INK, 220 * a))
        if b > 0:
            od.rectangle([(PL + PR) / 2, PT, PR, PB], fill=rgba("#60a5fa", 26 * b))
            text_c(od, (((PL + PR) / 2 + PR) / 2, PT + 120), "SELF-EXPRESSION", F("Inter-ExtraBold", 64), rgba("#60a5fa", 230 * b))
            text_c(od, (((PL + PR) / 2 + PR) / 2, PT + 200), "choice first", F("InterDisplay-Medium", 40), rgba(INK, 220 * b))
        c = prog(t, C(2, "xrange"), 0.5) * (1 - prog(t, C(2, "y"), 0.4))
        if c > 0:
            xa_, xb_ = X(0.237), X(0.676); yy = PB - 60
            od.line([xa_, yy, xb_, yy], fill=rgba(AMB, 255 * c), width=6)
            for xx in (xa_, xb_):
                od.line([xx, yy - 18, xx, yy + 18], fill=rgba(AMB, 255 * c), width=6)
            text_c(od, (xa_, yy - 44), "≈ 0.24", F("InterDisplay-Bold", 34), rgba(AMB, 255 * c))
            text_c(od, (xb_, yy - 44), "≈ 0.68", F("InterDisplay-Bold", 34), rgba(AMB, 255 * c))
            text_c(od, ((xa_ + xb_) / 2, yy - 44), "every country lands in between", F("InterDisplay-Medium", 32), rgba(INK, 230 * c))
        e = prog(t, C(2, "trad"), 0.5) * (1 - prog(t, C(2, "dots"), 0.4))
        f_ = prog(t, C(2, "secular"), 0.5) * (1 - prog(t, C(2, "dots"), 0.4))
        if e > 0:
            od.rectangle([PL, (PT + PB) / 2, PR, PB], fill=rgba("#fb923c", 22 * e))
            text_c(od, ((PL + PR) / 2, PB - 120), "TRADITIONAL  ·  religion, family, authority", F("Inter-ExtraBold", 46), rgba("#fb923c", 235 * e))
        if f_ > 0:
            od.rectangle([PL, PT, PR, (PT + PB) / 2], fill=rgba("#60a5fa", 22 * f_))
            text_c(od, ((PL + PR) / 2, PT + 110), "SECULAR  ·  they matter less", F("Inter-ExtraBold", 46), rgba("#60a5fa", 235 * f_))
        g = prog(t, C(2, "yrange"), 0.5) * (1 - prog(t, C(2, "dots"), 0.4))
        if g > 0:
            ya_, yb_ = Y(0.174), Y(0.574); xx = PL + 70
            od.line([xx, ya_, xx, yb_], fill=rgba(AMB, 255 * g), width=6)
            for yy in (ya_, yb_):
                od.line([xx - 18, yy, xx + 18, yy], fill=rgba(AMB, 255 * g), width=6)
            od.text((xx + 30, ya_), "≈ 0.17", font=F("InterDisplay-Bold", 34), fill=rgba(AMB, 255 * g), anchor="lm")
            od.text((xx + 30, yb_), "≈ 0.57", font=F("InterDisplay-Bold", 34), fill=rgba(AMB, 255 * g), anchor="lm")
        fr.alpha_composite(ov)

    fr = chart(xaxis=xa, yaxis=ya, ticks=1.0, dots=dots, legend=leg, extra=extra,
               title="How to read the two axes", sub="Each index runs from 0 to 1 · one dot per country")
    return fr


def ch3(t):
    hl, labels = {}, {}
    Y_ = INK
    steps = [("cze", [("Czech Republic", "Czech Republic  " + fmt(PTS["Czech Republic"][2]), (24, -32))]),
             ("kor", [("South Korea", "South Korea  " + fmt(PTS["South Korea"][2]), (-28, -32)), ("Mongolia", "Mongolia  " + fmt(PTS["Mongolia"][2]), (-28, 30))]),
             ("egy_t", [("Egypt", "Egypt  " + fmt(PTS["Egypt"][2]), (24, 36))]),
             ("jor", [("Jordan", "Jordan  " + fmt(PTS["Jordan"][2]), (10, -40)), ("Ethiopia", "Ethiopia  " + fmt(PTS["Ethiopia"][2]), (26, 4))]),
             ("deu", [("Germany", "Germany  " + fmt(PTS["Germany"][1]), (-28, 34))]),
             ("nld", [("Netherlands", "Netherlands  " + fmt(PTS["Netherlands"][1]), (-28, -32)), ("UK", "UK  " + fmt(PTS["UK"][1]), (-28, 30))]),
             ("egy_s", [("Pakistan", "Pakistan  " + fmt(PTS["Pakistan"][1]), (24, -34)), ("Libya", "Libya  " + fmt(PTS["Libya"][1]), (26, 0))])]
    summary = C(3, "summary")
    if t < summary:
        group_start = {"cze": "cze", "kor": "cze", "egy_t": "egy_t", "jor": "egy_t", "deu": "deu", "nld": "deu", "egy_s": "egy_s"}
        cur = None
        for key, _ in steps:
            if t >= C(3, key):
                cur = group_start[key]
        for key, items in steps:
            if group_start[key] != cur or t < C(3, key):
                continue
            for nm, txt, off in items:
                hl[nm] = prog(t, C(3, key), 0.4); labels.update([lab(nm, txt, t, C(3, key), off, AMB if key == cur else INK)])
        if cur == "egy_s":
            hl["Egypt"] = 1; labels.update([lab("Egypt", "Egypt  " + fmt(PTS["Egypt"][1]), t, C(3, "egy_s"), (24, 34), AMB)])
        titles = {"cze": "Most secular", "egy_t": "Most traditional", "deu": "Most self-expression", "egy_s": "Most survival"}
        ttl = titles.get(cur, "The four extremes")
    else:
        v = t - summary
        for k, (nm, txt, off) in enumerate([("Czech Republic", "Czech Republic: most secular", (24, -32)),
                                            ("Egypt", "Egypt: most traditional AND most survival", (24, -34)),
                                            ("Germany", "Germany: most self-expression", (-28, 36))]):
            hl[nm] = prog(v, 0.5 * k, 0.4); labels.update([lab(nm, txt, v, 0.5 * k, off, AMB)])
        ttl = "Four extremes, three countries"

    def extra(fr, d, X, Y):
        a = prog(t, C(3, "deu_mid"), 0.5); b = prog(t, C(3, "cze_mid"), 0.5)
        ov, od = layer((W, H))
        if a > 0:
            g = PTS["Germany"]; yy = Y(g[2])
            for xx in range(PL, int(X(g[1])), 24):
                od.line([xx, yy, xx + 12, yy], fill=rgba(AMB, 200 * a), width=3)
            od.text((PL + 20, yy - 34), "middle of the vertical axis", font=F("InterDisplay-Medium", 30), fill=rgba(AMB, 230 * a))
        if b > 0:
            c = PTS["Czech Republic"]; xx = X(c[1])
            for yy in range(int(Y(c[2])), PB, 24):
                od.line([xx, yy, xx, yy + 12], fill=rgba(AMB, 200 * b), width=3)
            od.text((xx + 16, PB - 40), "middle of the horizontal axis", font=F("InterDisplay-Medium", 30), fill=rgba(AMB, 230 * b))
        fr.alpha_composite(ov)

    fr = chart(dim=0.75, hl=hl, labels=labels, title=ttl, sub="63 countries · World Values Survey wave 7 (2017–2022)", extra=extra)
    source_line(fr)
    return fr


def ch4(t):
    k_us, k_ru, k_br, k_all = C(4, "usjp"), C(4, "ruch"), C(4, "bra"), C(4, "all")
    V_US, V_RU, V_BR = (0.49, 0.63, 0.33, 0.49), (0.33, 0.47, 0.35, 0.49), (0.33, 0.62, 0.30, 0.50)
    if t < k_us:
        view = FULL
    elif t < k_ru:
        view = lerpv(FULL, V_US, prog(t, k_us, 1.6))
    elif t < k_br:
        view = lerpv(V_US, V_RU, prog(t, k_ru, 1.6))
    elif t < k_all:
        view = lerpv(V_RU, V_BR, prog(t, k_br, 1.6))
    else:
        view = lerpv(V_BR, FULL, prog(t, k_all, 1.8))
    hl, labels = {}, {}
    show = ["USA", "Japan", "Russia", "China", "Brazil"]
    for nm in show:
        hl[nm] = 1.0
    u = t
    if k_us <= t < k_ru + 0.5:
        labels.update([lab("USA", f"USA  {fmt(PTS['USA'][1])} / {fmt(PTS['USA'][2])}", u, C(4, "usjp_x"), (24, 34), AMB),
                       lab("Japan", f"Japan  {fmt(PTS['Japan'][1])} / {fmt(PTS['Japan'][2])}", u, C(4, "usjp_x"), (24, -34), AMB)])
    if k_ru <= t < k_br + 0.5:
        labels.update([lab("Russia", f"Russia  {fmt(PTS['Russia'][1])} / {fmt(PTS['Russia'][2])}", u, C(4, "ruch_x"), (24, -34), AMB),
                       lab("China", f"China  {fmt(PTS['China'][1])} / {fmt(PTS['China'][2])}", u, C(4, "ruch_x"), (24, 34), AMB)])
    if t >= k_br:
        labels.update([lab("Brazil", f"Brazil  {fmt(PTS['Brazil'][1])} / {fmt(PTS['Brazil'][2])}", u, k_br + 0.6, (24, 32), AMB)])
        if t >= k_br + 1.6:
            for nm, off in [("USA", (24, 30)), ("Japan", (24, -30)), ("Russia", (24, -30)), ("China", (-24, 30))]:
                labels.update([lab(nm, nm, u, k_br + 1.6, off)])

    def extra(fr, d, X, Y):
        ov, od = layer((W, H))
        a = prog(t, C(4, "usjp_x"), 0.5) * (1 - prog(t, k_ru, 0.4))
        if a > 0:
            xx = (X(PTS["USA"][1]) + X(PTS["Japan"][1])) / 2
            for yy in range(PT, PB, 24):
                od.line([xx, yy, xx, yy + 12], fill=rgba(AMB, 160 * a), width=3)
            od.text((xx + 14, PT + 30), "same self-expression", font=F("InterDisplay-Medium", 30), fill=rgba(AMB, 230 * a))
        b = prog(t, C(4, "usjp_y"), 0.5) * (1 - prog(t, k_ru, 0.4))
        if b > 0:
            xx = X(PTS["Japan"][1]) - 60
            od.line([xx, Y(PTS["USA"][2]), xx, Y(PTS["Japan"][2])], fill=rgba(INK, 230 * b), width=5)
            od.text((xx - 14, (Y(PTS["USA"][2]) + Y(PTS["Japan"][2])) / 2), "Japan more secular", font=F("InterDisplay-Bold", 30), fill=rgba(INK, 240 * b), anchor="rm")
        fr.alpha_composite(ov)

    ttl = "USA vs Japan" if t < k_ru else "Russia vs China" if t < k_br else "Brazil" if t < k_all else "Neighbours on the map"
    fr = chart(view=view, dim=0.8, hl=hl, labels=labels, title=ttl, sub="labels: self-expression / secular values", extra=extra)
    source_line(fr)
    return fr


def ch5(t):
    return rec_frame(N1 + int(t * FPS), "")


def card(title, big, sub, a, col=AMB, after=None):
    fr = Image.new("RGBA", (W, H), rgba(BG)); ov_, d = layer((W, H))
    text_c(d, (W / 2, 300), title, F("Inter-ExtraBold", 54), rgba(MUTED, 255 * a))
    text_c(d, (W / 2, 520), big, F("Inter-ExtraBold", 150), rgba(col, 255 * a))
    if sub:
        text_c(d, (W / 2, 700), sub, F("InterDisplay-Medium", 48), rgba(INK, 235 * a))
    if after:
        after(d)
    fr.alpha_composite(ov_)
    return fr


def ch6(t):
    k_cov, k_prt, k_avg, k_time = C(6, "cov"), C(6, "prt"), C(6, "avg"), C(6, "time")
    if t < k_cov:
        fr = card("Before you draw big conclusions", "3 limits", "coverage  ·  averages  ·  time", prog(t, 0, 0.5))
    elif t < k_prt:
        u = t - k_cov
        fr = Image.new("RGBA", (W, H), rgba(BG)); ov_, d = layer((W, H))
        text_c(d, (W / 2, 150), "1 · Coverage", F("Inter-ExtraBold", 60), rgba(AMB))
        n_lit = int(63 * clamp(u / 2.5))
        for i in range(195):
            r, c = divmod(i, 15)
            x, y = 470 + c * 66, 250 + r * 50
            on = i < n_lit
            d.rounded_rectangle([x, y, x + 52, y + 38], radius=8, fill=rgba("#60a5fa" if on else "#1E2A36"))
        text_c(d, (W / 2, 960), "63 of ~195 countries are in wave 7", F("InterDisplay-Bold", 48), rgba(INK, 255 * prog(u, 2.5, 0.5)))
        fr.alpha_composite(ov_)
    elif t < k_avg:
        u = t - k_prt
        fr = card("1 · Coverage", "Portugal?", "not in wave 7 — so no dot on this map", prog(u, 0, 0.5),
                  after=lambda d: text_c(d, (W / 2, 820), "Where would it land? Tell us in the comments", F("InterDisplay-Medium", 42), rgba(MUTED, 255 * prog(u, 3.0, 0.5))))
    elif t < k_time:
        u = t - k_avg
        fr = card("2 · Averages", "1 dot = 1 average", "inside every country, people sit in every corner of the map", prog(u, 0, 0.5), col="#34d399")
    else:
        u = t - k_time
        fr = card("3 · Time", "2017–2022", "a snapshot, not a verdict", prog(u, 0, 0.5), col="#60a5fa")
    chapter_chip(fr, 6, t)
    return fr


def ch7(t):
    fr = Image.new("RGBA", (W, H), rgba(BG)); ov0, d = layer((W, H))
    a = prog(t, C(7, "next") - 0.3, 0.6)
    text_c(d, (W / 2, 260), "NEXT VIDEO", F("Inter-ExtraBold", 44), rgba(AMB, 255 * a))
    text_c(d, (W / 2, 380), "Hofstede's cultural dimensions", F("Inter-ExtraBold", 84), rgba(INK, 255 * a))
    text_c(d, (W / 2, 480), "power distance  ·  individualism", F("InterDisplay-Medium", 46), rgba(MUTED, 255 * a))
    fr.alpha_composite(ov0); d = ImageDraw.Draw(fr)
    b = prog(t, C(7, "cta") - 0.3, 0.6)
    f_ = F("Inter-ExtraBold", 56); tw = d.textlength("azenha.ai/bulldozer", font=f_)
    ov, od = layer((W, H))
    od.rounded_rectangle([W / 2 - tw / 2 - 50, 600, W / 2 + tw / 2 + 50, 710], radius=55, fill=rgba(AMB, 255 * b))
    text_c(od, (W / 2, 655), "azenha.ai/bulldozer", f_, rgba("#1a1300", 255 * b))
    fr.alpha_composite(ov)
    store_badges(fr, 760, b, W=W, h=96)
    return fr


def end_screen(t):
    """20 s for YouTube end-screen elements: no text at all."""
    fr = Image.new("RGBA", (W, H), rgba(BG)); ov_, d = layer((W, H))
    for nm, (g, x, y) in PTS.items():   # faint drifting dots as texture
        cx = 200 + (x - 0.2) / 0.52 * 1520 + 6 * math.sin(t * 0.6 + y * 40)
        cy = 980 - (y - 0.14) / 0.48 * 880 + 6 * math.cos(t * 0.5 + x * 40)
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=rgba(COL[g], 60))
    fr.alpha_composite(ov_)
    return fr


VIS = [ch0, ch1, ch2, ch3, ch4, ch5, ch6, ch7]
if os.environ.get("PREVIEW"):   # PREVIEW="t1,t2,..." (global seconds): save frames and stop
    for T in [float(x) for x in os.environ["PREVIEW"].split(",")]:
        ci = max(i for i, (a, b) in enumerate(chap) if a <= T)
        fr = VIS[ci](T - chap[ci][0]) if T < chap[-1][1] else end_screen(T - chap[-1][1])
        chapter_chip(fr, ci, T - chap[ci][0])
        fr.convert("RGB").resize((960, 540)).save(f"{OUTDIR}/pv_{T:06.1f}.jpg", quality=88)
    sys.exit(0)


def frames():
    for ci, (a, b) in enumerate(chap):
        n = int(round((b - a) * FPS))
        for i in range(n):
            t = i / FPS
            fr = VIS[ci](t)
            if ci not in (6,):
                chapter_chip(fr, ci, t)
            if ci == 0 and i == int(16 * FPS):
                fr.convert("RGB").save(f"{OUTDIR}/frame_map.jpg", quality=92)
            yield fr
    for i in range(int(END * FPS)):
        yield end_screen(i / FPS)


name = "bulldozer_cultural_map_1920x1080"
tmp = f"{OUTDIR}/_{name}_video.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp],
                     stdin=subprocess.PIPE)
nf = 0
for fr in frames():
    p.stdin.write(fr.convert("RGB").tobytes()); nf += 1
    if nf % 900 == 0:
        print("frames", nf, f"{nf / FPS:.0f}s", flush=True)
p.stdin.close(); p.wait()

# ---------------------------------------------------------------- audio: every sentence at its time
ins, flt = [], []
for k, (t0, t1, text, wav) in enumerate(lines):
    ins += ["-i", wav]
    flt.append(f"[{k + 1}:a]aresample=48000,adelay={int(t0 * 1000)}|{int(t0 * 1000)}[a{k}]")
mix = "".join(f"[a{k}]" for k in range(len(lines))) + f"amix=inputs={len(lines)}:normalize=0,apad,atrim=0:{TOTAL:.3f},loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,aformat=channel_layouts=stereo[a]"
fl = f"{OUTDIR}/filter.txt"; open(fl, "w").write(";".join(flt) + ";" + mix)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp] + ins + ["-filter_complex_script", fl, "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", f"{OUTDIR}/{name}.mp4"], check=True)
os.remove(tmp)


# ---------------------------------------------------------------- subtitles + chapters
def ts(x):
    h, r = divmod(x, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}".replace(",1000", ",999")


with open(f"{OUTDIR}/{name}.en.srt", "w") as f:
    for k, (t0, t1, text, _) in enumerate(lines, 1):
        f.write(f"{k}\n{ts(t0)} --> {ts(t1 + 0.15)}\n{text}\n\n")
with open(f"{OUTDIR}/chapters.txt", "w") as f:
    for ci, (a, b) in enumerate(chap):
        f.write(f"{int(a // 60)}:{int(a % 60):02d} {CH[ci]['title']}\n")
    f.write(f"\n# total {int(TOTAL // 60)}:{int(TOTAL % 60):02d} (last {END} s: end-screen space, no text)\n")
print(open(f"{OUTDIR}/chapters.txt").read())
