#!/usr/bin/env python3
"""Long app video (16:9) from a filled scene script + the recordings made by rec_app.js.
Voice: Kokoro TTS (Apache-2.0), one wav per sentence. Burned-in subtitles + SRT. Cursor, click rings and
punch-in zooms are drawn in post from the recorder's logs. App audio (PapaGaio mp3s) is mixed at its play time.
Usage: app_build.py <final.json> <recdir> <outname> [--voice af_heart] [--preview S03,S07] [--audio-only]
"""
import base64, json, math, os, re, subprocess, sys, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

H_ = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H_)
sys.path.insert(0, f"{SP}/tts"); from ktts import synth
SCRIPT, REC, NAME = sys.argv[1:4]
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
VOICE = arg("--voice", "af_heart"); PREVIEW = arg("--preview"); SPEED = float(arg("--speed", "1.12")); NOSUBS = "--nosubs" in sys.argv
SC = json.load(open(SCRIPT)); APP = SC["app"]
OUT = f"{H_}/out_{APP.lower()}"; os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1920, 1080, 30
FD = "/usr/share/fonts/opentype/inter/"
F = lambda n, s: ImageFont.truetype(FD + n + ".otf", s)
BG = SC["brand"]["bg"]; ACC = SC["brand"]["primary"]; INK = "#f4f1ea"
ACC2 = SC["brand"].get("accent", ACC)
ICON = Image.open(f"{SP}/icons/{APP.lower()}.png").convert("RGBA")
PRON = {"MIUT": "M I U T", "PapaGaio": "Papa-guy-oo", "Papagaio": "Papa-guy-oo", "BullDozer": "Bulldozer", "Madeira": "Ma-deer-a", "Madeiran": "Ma-deer-an", "papagaio": "papa-guy-oo", "AlfaCat": "Alfa Cat",
        "azenha dot A I": "a-zenya dot AI", "Azenha dot A I": "a-zenya dot AI", "Azenha": "a-zenya", "azenha": "a-zenya", "A I": "A. I.", "NVDA": "N V D A", "P/E": "P E", "pt-PT": "European Portuguese"}


def rgba(h, a=255):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (int(max(0, min(255, a))),)


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def sm(x): x = clamp(x); return x * x * (3 - 2 * x)
def prog(t, s, d): return sm((t - s) / d)


# ---------------------------------------------------------------- voice + timeline
VO = f"{OUT}/vo_{VOICE}_{SPEED}"; os.makedirs(VO, exist_ok=True)
LEAD, GAP, TAIL = 0.3, 0.15, 0.45
SPEEDCAP = {"B17": 5.0, "P14": 4.0}
import soundfile as sf


def trimmed(p):
    """Strip leading/trailing silence (keep 40 ms) so sentence gaps are ours, not the TTS's."""
    q = p[:-4] + "_t.wav"
    if os.path.exists(q) and os.path.getmtime(q) >= os.path.getmtime(p): return q, sf.info(q).duration
    a, sr = sf.read(p); thr = 10 ** (-45 / 20); idx = np.where(np.abs(a) > thr)[0]
    if len(idx): a = a[max(0, idx[0] - int(0.04 * sr)): idx[-1] + int(0.04 * sr)]
    sf.write(q, a, sr); return q, len(a) / sr


APPAUD = f"{OUT}/appaudio"; os.makedirs(APPAUD, exist_ok=True)


def appclip(sid, n, e):
    fn = f"{APPAUD}/{sid}_{n}.bin"
    if not os.path.exists(fn):
        if e.get("data"): open(fn, "wb").write(base64.b64decode(e["data"].split(",", 1)[1]))
        else: open(fn, "wb").write(urllib.request.urlopen(urllib.request.Request(e["src"], headers={"User-Agent": "Mozilla/5.0", "Referer": "https://azenha.ai/papagaio/"})).read())
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fn], capture_output=True, text=True).stdout.strip() or 0)
    return fn, d


_WM = None


def align(q, sents):
    """Sentence start/end inside a paragraph clip, from whisper word timestamps (cached)."""
    global _WM
    cj = q + ".align.json"
    if os.path.exists(cj) and os.path.getmtime(cj) >= os.path.getmtime(q):
        words = json.load(open(cj))
    else:
        if _WM is None:
            from faster_whisper import WhisperModel
            _WM = WhisperModel("small", compute_type="int8")
        a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", q, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
        segs, _ = _WM.transcribe(np.frombuffer(a, np.float32), language="en", word_timestamps=True)
        words = [(w.start, w.end, w.word) for sg in segs for w in sg.words]
        json.dump(words, open(cj, "w"))
    if not words: return None
    # map script sentence boundaries (by character fraction) onto whisper words (by character fraction)
    wl = [len(w[2].strip()) + 1 for w in words]; wc = np.cumsum([0] + wl) / sum(wl)
    sl = [len(x) + 1 for x in sents]; sc = np.cumsum([0] + sl) / sum(sl)
    idx = [int(np.argmin(np.abs(wc[:-1] - f))) for f in sc[:-1]]
    out = []
    for k, i0 in enumerate(idx):
        i1 = idx[k + 1] - 1 if k + 1 < len(idx) else len(words) - 1
        i1 = max(i0, i1); out.append((words[i0][0], words[i1][1], sents[k]))
    return out


t = 0.0; LINES = []; CLIPS = []
for i, s in enumerate(SC["scenes"]):
    rj = f"{REC}/{s['id']}/rec.json"
    s["rec"] = json.load(open(rj)) if os.path.exists(rj) else None
    s["app"] = []
    for n, e in enumerate((s["rec"] or {}).get("audio", [])):
        try: fn, d = appclip(s["id"], n, e); s["app"].append((e["t"], d, fn))
        except Exception as ex: print("app audio fail", s["id"], ex)
    if not s["app"] and s["vo"]:
        # one TTS call per scene: intonation carries across sentences
        p = f"{VO}/{s['id']}_para.wav"; synth(" ".join(s["vo"]), p, VOICE, SPEED, PRON); q, d = trimmed(p)
        s["segs"] = [(0.0, d, q)]
        al = align(q, s["vo"])
        if al: s["sent"] = al
        else:
            n_ = [len(x) for x in s["vo"]]; tot = sum(n_); acc = 0; s["sent"] = []
            for x, k in zip(s["vo"], n_):
                s["sent"].append((d * acc / tot, d * (acc + k) / tot, x)); acc += k
        vo = d
    else:
        segs, acc = [], 0.0
        for j, text in enumerate(s["vo"]):
            p = f"{VO}/{s['id']}_{j}.wav"; synth(text, p, VOICE, SPEED, PRON); q, d = trimmed(p); segs.append((d, q, text))
        vo = sum(d for d, _, _ in segs) + GAP * max(0, len(segs) - 1)
    need = LEAD + vo + TAIL
    if s["rec"]:
        L = s["rec"]["len"]; sp = clamp(L / need, 1.0, SPEEDCAP.get(s["id"], 1.6)) if L > need else 1.0
    else:
        L, sp = 0, 1.0
    s["speed"] = sp
    if s["app"]:
        # schedule sentences around the app's own audio (in scene time), never talking over it
        blocks = [(a / sp - 0.1, a / sp + d + 0.25) for a, d, _ in s["app"]]
        tt, s["segs"], s["sent"] = LEAD, [], []
        for d, q, text in segs:
            moved = True
            while moved:
                moved = False
                for b0, b1 in blocks:
                    if tt < b1 and tt + d > b0: tt = b1; moved = True
            s["segs"].append((tt, d, q)); s["sent"].append((tt, tt + d, text)); tt += d + GAP
        need = max(need, tt - GAP + TAIL, max(b1 for _, b1 in blocks) + 0.3)
        off = 0.0
    else:
        off = LEAD
    s["hold"] = (0, 0)
    if s.get("freeze") and s["rec"]:
        cl = [e for e in s["rec"]["events"] if e["kind"] == "click"]
        tc = cl[s["freeze"]["click"]]["t"] - 0.05
        send = off + s["sent"][s["freeze"]["until_sentence"]][1] + 0.15
        h = max(0.0, send - tc / sp); s["hold"] = (tc, h)
    dur = max(need, L / sp + s["hold"][1]) if s["rec"] else max(need, 4.5 if s["type"] != "end" else 9.0)
    s["t0"], s["dur"] = t, dur
    for st, d, q in s["segs"]: CLIPS.append((t + off + st, q))
    for a_, b_, text in s["sent"]: LINES.append((t + off + a_, t + off + b_, text, None, s["id"]))
    t += dur
TOTAL = t
print(APP, VOICE, "total %.1fs" % TOTAL, [(s["id"], round(s["dur"], 1), round(s["speed"], 2)) for s in SC["scenes"]])

# ---------------------------------------------------------------- overlays
CUR = Image.new("RGBA", (44, 60), (0, 0, 0, 0)); _d = ImageDraw.Draw(CUR)
_pts = [(3, 3), (3, 46), (14, 35), (22, 54), (30, 50), (22, 32), (38, 32)]
_d.polygon([(x + 2, y + 2) for x, y in _pts], fill=(0, 0, 0, 90)); _d.polygon(_pts, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        c = (cur + " " + w_).strip()
        if d.textlength(c, font=f) <= maxw: cur = c
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines


SUBF = F("Inter-SemiBold", 42)
_dd = ImageDraw.Draw(Image.new("RGB", (8, 8)))
def display(t):
    t = re.sub(r"azenha dot A I slash (\w+)", r"azenha.ai/\1", t, flags=re.I)
    t = re.sub(r"azenha dot A I", "azenha.ai", t, flags=re.I)
    t = re.sub(r"(\d) percent", r"\1%", t)
    t = re.sub(r"\bA M D\b", "AMD", t); t = re.sub(r"\bR S I\b", "RSI", t); t = re.sub(r"\bM A C D\b", "MACD", t); t = re.sub(r"\bS and P five hundred\b", "S&P 500", t)
    return re.sub(r"\bA I\b", "AI", t)


from subs import make_cues, srt
TOP = [(s["t0"], s["t0"] + s["dur"]) for s in SC["scenes"] if s.get("subtop")]
CUES = make_cues([(a_, b_, display(x)) for a_, b_, x, _, _ in LINES], TOP)


def subtitles(fr, T):
    cue = next((c for c in CUES if c[0] <= T < c[1]), None)
    if not cue: return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    lines = cue[2]; lh = 54; y0 = H - 58 - lh * 2 + (2 - len(lines)) * lh
    for k, l in enumerate(lines):
        w_ = d.textlength(l, font=SUBF); x = (W - w_) / 2 - 40
        d.rounded_rectangle([x - 18, y0 + k * lh - 4, x + w_ + 18, y0 + k * lh + lh - 2], 10, fill=(0, 0, 0, 200))
        d.text((x, y0 + k * lh + lh / 2 - 3), l, font=SUBF, fill=(255, 255, 255, 255), anchor="lm")
    fr.alpha_composite(ov)


def chip_title(fr, s, lt):
    a = prog(lt, 0.15, 0.4) * (1 - prog(lt, 3.6, 0.5))
    if a <= 0 or s["type"] in ("end",): return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    chip, title = s.get("chip") or "", s.get("title") or ""
    x, y = 56 - 24 * (1 - a), 70
    if chip:
        f = F("Inter-SemiBold", 28); w_ = d.textlength(chip, font=f)
        d.rounded_rectangle([x, y, x + w_ + 56, y + 50], 25, fill=rgba(BG, 235 * a))
        d.ellipse([x + 18, y + 18, x + 32, y + 32], fill=rgba(ACC, 255 * a))
        d.text((x + 42, y + 25), chip, font=f, fill=rgba(INK, 255 * a), anchor="lm"); y += 62
    if title and s["type"] == "rec":
        f = F("InterDisplay-Bold", 50); w_ = d.textlength(title, font=f)
        d.rounded_rectangle([x, y, x + w_ + 44, y + 76], 16, fill=rgba(BG, 235 * a))
        d.text((x + 22, y + 38), title, font=f, fill=rgba(ACC, 255 * a), anchor="lm")
    fr.alpha_composite(ov)


def disclaimer(fr, T):
    if APP != "AlfaCat": return
    txt = SC.get("vars", {}).get("DISCLAIMER", "Not investment advice")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = F("Inter-SemiBold", 24)
    w_ = d.textlength(txt, font=f)
    d.rounded_rectangle([W - w_ - 80, 22, W - 40, 62], 20, fill=(0, 0, 0, 170)); d.text((W - 60, 42), txt, font=f, fill=rgba(INK, 235), anchor="rm")
    fr.alpha_composite(ov)


# ---------------------------------------------------------------- recorded scene
_img = {}


def recframe(s, rt):
    r = s["rec"]; fr = r["frames"]
    if not fr: return Image.new("RGBA", (W, H), rgba(BG))
    lo, hi = 0, len(fr) - 1
    while lo < hi:
        m = (lo + hi + 1) // 2
        if fr[m]["t"] <= rt: lo = m
        else: hi = m - 1
    key = (s["id"], lo)
    if key not in _img:
        if len(_img) > 6: _img.clear()
        im = Image.open(f"{REC}/{s['id']}/{fr[lo]['f']}").convert("RGBA")
        if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
        _img[key] = im
    return _img[key].copy()


def cursor_at(r, rt):
    c = r["cursor"]
    if not c: return None
    lo = 0
    for k in range(len(c)):
        if c[k]["t"] <= rt: lo = k
        else: break
    return c[lo]["x"] * r["dsf"], c[lo]["y"] * r["dsf"]


def base_zoom(s):
    if "bz" in s: return s["bz"]
    r = s["rec"]; xs = []
    for fr_ in r["frames"][:: max(1, len(r["frames"]) // 5)][:6]:
        a = np.asarray(Image.open(f"{REC}/{s['id']}/{fr_['f']}").convert("L").resize((480, 270))).astype(int)
        band = a[30:250]; bgv = np.median(a[:, :8])
        cols = np.where((np.abs(band - bgv) > 18).mean(0) > 0.02)[0]
        if len(cols): xs.append((cols.min() * 4, cols.max() * 4))
    if not xs: s["bz"] = (1.0, W / 2); return s["bz"]
    x0 = np.median([a for a, b in xs]); x1 = np.median([b for a, b in xs])
    z = clamp(W * 0.94 / max(1, x1 - x0), 1.0, s.get("maxzoom", 1.3))
    s["bz"] = (z, (x0 + x1) / 2); return s["bz"]


def zoom_state(s, rt):
    """(z, cx, cy) punch-in: ease in 0.6 s, hold 2.6 s, ease out 0.6 s around each zoom marker."""
    r = s["rec"]; best = (1.0, W / 2, H / 2)
    for e in r["events"]:
        if e["kind"] != "zoom" or not e.get("box"): continue
        b = e["box"]; k = r["dsf"]
        bw, bh = b["width"] * k, b["height"] * k
        zt = clamp(min(W * 0.62 / max(bw, 1), H * 0.5 / max(bh, 1)), 1.0, 1.7)
        u = prog(rt, e["t"], 0.6) * (1 - prog(rt, e["t"] + 3.2, 0.6))
        if u > 0:
            z = 1 + (zt - 1) * u; cx = W / 2 + ((b["x"] + b["width"] / 2) * k - W / 2) * u; cy = H / 2 + ((b["y"] + b["height"] / 2) * k - H / 2) * u
            if z > best[0]: best = (z, cx, cy)
    return best


def rec_scene(s, lt):
    r = s["rec"]; tc, h = s.get("hold", (0, 0))
    rt = lt * s["speed"]
    if h > 0 and rt > tc: rt = tc if lt * s["speed"] < tc + h * s["speed"] else rt - h * s["speed"]
    rt = min(rt, r["len"])
    fr = recframe(s, rt)
    pos = cursor_at(r, rt)
    if pos and rt < r["len"] - 0.05:
        for e in r["events"]:
            if e["kind"] == "click" and 0 <= rt - e["t"] < 0.5:
                u = (rt - e["t"]) / 0.5; rr = 14 + 40 * u; x, y = e["x"] * r["dsf"], e["y"] * r["dsf"]
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).ellipse([x - rr, y - rr, x + rr, y + rr], outline=rgba(ACC, 230 * (1 - u)), width=5); fr.alpha_composite(ov)
        fr.alpha_composite(CUR, (int(pos[0]) - 3, int(pos[1]) - 3))
    z, cx, cy = zoom_state(s, rt)
    zb, cxb = base_zoom(s)
    if z <= 1.001: z, cx, cy = zb, cxb, H / 2
    else: z = max(z, zb)
    if z > 1.001:
        cw, ch = W / z, H / z; x0 = clamp(cx - cw / 2, 0, W - cw); y0 = clamp(cy - ch / 2, 0, H - ch)
        fr = fr.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    # B17: fast-forward badge while sped up
    if s["speed"] > 1.6:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rounded_rectangle([W - 240, H - 250, W - 60, H - 180], 18, fill=rgba(BG, 220)); d.text((W - 150, H - 215), f"▶▶ x{s['speed']:.0f}", font=F("Inter-Bold", 36), fill=rgba(ACC), anchor="mm")
        fr.alpha_composite(ov)
    return fr


# ---------------------------------------------------------------- graphic scenes
_badges = None


def badges(fr, y, a, h=96):
    global _badges
    if _badges is None:
        ims = [Image.open(f"{SP}/badges/b_appstore.png").convert("RGBA"), Image.open(f"{SP}/badges/b_gplay.png").convert("RGBA")]
        _badges = [im.resize((round(im.size[0] * h / im.size[1]), h), Image.LANCZOS) for im in ims]
    tot = sum(b.size[0] for b in _badges) + 30; x = (W - tot) // 2
    for b in _badges:
        bb = b.copy(); bb.putalpha(bb.getchannel("A").point(lambda v: int(v * a))); fr.alpha_composite(bb, (x, int(y)));
        x += b.size[0] + 30


def icon(size, a=1.0):
    ic = ICON.resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size - 1, size - 1], int(size * 0.22), fill=int(255 * a))
    ic.putalpha(Image.fromarray((np.asarray(m) * (np.asarray(ic.getchannel("A")) / 255)).astype("uint8"))); return ic


def gfx_scene(s, lt):
    fr = Image.new("RGBA", (W, H), rgba(BG)); d = ImageDraw.Draw(fr)
    # soft brand glow
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([W * 0.55, -300, W * 1.3, 700], fill=rgba(ACC, 40)); fr.alpha_composite(g.filter(ImageFilter.GaussianBlur(120)))
    d = ImageDraw.Draw(fr)
    a = prog(lt, 0.1, 0.6)
    tiles = s.get("tiles") or []
    title = s.get("title") or ""
    if s["type"] == "end":
        fr.alpha_composite(icon(210, a), (W // 2 - 105, 110))
        f = F("InterDisplay-Black", 118); d.text((W / 2, 440), APP, font=f, fill=rgba(INK, 255 * a), anchor="mm")
        sub = title.split(". ", 1)[1] if ". " in title else ""
        d.text((W / 2, 535), sub, font=F("Inter-Medium", 44), fill=rgba(INK, 220 * prog(lt, 0.5, 0.6)), anchor="mm")
        badges(fr, 600, prog(lt, 0.8, 0.6))
        d.text((W / 2, 765), "azenha.ai/" + APP.lower(), font=F("Inter-Bold", 48), fill=rgba(ACC, 255 * prog(lt, 1.1, 0.6)), anchor="mm")
        d.text((W / 2, 830), "by Azenha.AI · Funchal, Madeira", font=F("Inter-Medium", 30), fill=rgba(INK, 170 * prog(lt, 1.3, 0.6)), anchor="mm")
        return fr
    fr.alpha_composite(icon(150, a), (120, 130))
    d.text((300, 175), s.get("chip") or "", font=F("Inter-SemiBold", 34), fill=rgba(ACC, 255 * a), anchor="lm")
    d.text((300, 232), APP, font=F("Inter-Medium", 30), fill=rgba(INK, 180 * a), anchor="lm")
    lines = wrap(d, title, F("InterDisplay-Black", 112), 1600)
    for k, l in enumerate(lines):
        b = prog(lt, 0.3 + k * 0.2, 0.6)
        d.text((120, 420 + k * 124), l, font=F("InterDisplay-Black", 112), fill=rgba(INK, 255 * b), anchor="ls")
    y = 420 + len(lines) * 124 + 40
    if tiles:
        tw = (W - 240 - 40 * (len(tiles) - 1)) / len(tiles)
        for k, (h1, h2) in enumerate(tiles):
            b = prog(lt, 0.9 + k * 0.45, 0.6); x = 120 + k * (tw + 40)
            d.rounded_rectangle([x, y + 30 * (1 - b), x + tw, y + 230 + 30 * (1 - b)], 26, fill=rgba("#000000", 90 * b), outline=rgba(ACC, 200 * b), width=3)
            d.text((x + 34, y + 80 + 30 * (1 - b)), h1, font=F("InterDisplay-Black", 64), fill=rgba(ACC, 255 * b), anchor="lm")
            for m, l in enumerate(wrap(d, h2, F("Inter-Medium", 32), tw - 68)[:3]):
                d.text((x + 34, y + 150 + m * 40 + 30 * (1 - b)), l, font=F("Inter-Medium", 32), fill=rgba(INK, 230 * b), anchor="lm")
    return fr


def render(s, lt):
    fr = rec_scene(s, lt) if s["rec"] else gfx_scene(s, lt)
    chip_title(fr, s, lt)
    return fr


def frame_at(T):
    sc = SC["scenes"]
    k = max(j for j, s in enumerate(sc) if s["t0"] <= T + 1e-6); s = sc[k]; lt = T - s["t0"]
    fr = render(s, lt)
    XF = 0.35
    if k > 0 and lt < XF:
        p = sc[k - 1]; u = sm(lt / XF)
        fr = Image.blend(render(p, p["dur"] + lt).convert("RGB"), fr.convert("RGB"), u).convert("RGBA")
    if not NOSUBS: subtitles(fr, T)
    disclaimer(fr, T)
    return fr


if PREVIEW:
    for sid in PREVIEW.split(","):
        s = next(x for x in SC["scenes"] if x["id"] == sid)
        for f_ in (0.2, 0.55, 0.9):
            frame_at(s["t0"] + s["dur"] * f_).convert("RGB").save(f"{OUT}/prev_{sid}_{int(f_ * 100)}.jpg", quality=85)
    sys.exit()

# ---------------------------------------------------------------- audio: VO + app audio + room tone
SR = 48000
mix = np.zeros(int((TOTAL + 1) * SR), dtype=np.float32)


def load(path):
    a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(a, dtype=np.float32)


fx = np.zeros_like(mix)
for t0, p in CLIPS:
    a = load(p); i0 = int(t0 * SR); mix[i0:i0 + len(a)] += a[:len(mix) - i0]
for s in SC["scenes"]:
    for a0, d, fn in s.get("app", []):
        a = load(fn) * 0.9; i0 = int((s["t0"] + a0 / s["speed"]) * SR); seg = slice(i0, min(len(mix), i0 + len(a)))
        mix[seg] *= 0.2; fx[seg] += a[:seg.stop - seg.start]
        print("  app audio", s["id"], round(s["t0"] + a0 / s["speed"], 1), round(d, 1), "s")
rng = np.random.default_rng(3); room = np.cumsum(rng.normal(0, 1, len(mix))).astype(np.float32)
cs = np.concatenate([[0], np.cumsum(room)]); k = 4800; ma = (cs[k:] - cs[:-k]) / k
room = room[k // 2:k // 2 + len(ma)] - ma; room = np.pad(room, (0, len(mix) - len(room)))
fx += room / (np.abs(room).max() + 1e-9) * 0.004
duck = np.ones_like(mix)
for s in SC["scenes"]:
    for e in (s["rec"] or {}).get("audio", []):
        pass
np.save(f"{OUT}/{NAME}_fx.npy", fx[:int(TOTAL * SR)])
mix += fx
wav = f"{OUT}/{NAME}_mix.wav"
with wave.open(wav, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix[:int(TOTAL * SR)], -1, 1) * 32767).astype(np.int16).tobytes())
if "--audio-only" in sys.argv: print(wav); sys.exit()

# ---------------------------------------------------------------- video
vpath = f"{OUT}/{NAME}_v.mp4"
pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high", vpath], stdin=subprocess.PIPE)
N = int(round(TOTAL * FPS))
for i in range(N):
    pr.stdin.write(frame_at(i / FPS).convert("RGB").tobytes())
    if i % 600 == 0: print(f"  {i / FPS:6.1f}/{TOTAL:.1f}s", flush=True)
pr.stdin.close(); pr.wait()
final = f"{OUT}/{NAME}.mp4"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vpath, "-i", wav, "-filter_complex",
                "[1:a]highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", final], check=True)
os.remove(vpath)


def ts(x):
    h, r = divmod(x, 3600); m, s_ = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s_):02d},{int((s_ - int(s_)) * 1000):03d}"


srt(CUES, f"{OUT}/{NAME}.en.srt")
ch, last = [], -99
for s in SC["scenes"]:
    if s["t0"] - last >= 10 or not ch:
        ch.append((s["t0"], s.get("title") or s.get("chip") or SC["title"])); last = s["t0"]
with open(f"{OUT}/{NAME}_chapters.txt", "w") as f:
    for a, n in ch:
        m, sec = divmod(int(a), 60); f.write(f"{m}:{sec:02d} {n}\n")
json.dump({"top": TOP, "total": TOTAL, "lines": [{"t0": a, "t1": b, "text": t_, "scene": sid, "k": k} for k, (a, b, t_, _, sid) in enumerate(LINES)], "cues": [{"t0": a, "t1": b, "lines": c} for a, b, c in CUES]}, open(f"{OUT}/{NAME}_lines.json", "w"), ensure_ascii=False, indent=0)
print(final)
