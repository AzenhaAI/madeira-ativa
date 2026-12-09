"""Generate vertical short videos (1080x1920, 30 fps) for Azenha.AI socials.

  python3 make_videos.py levada   -> 6 "Guess the levada" clips (data: ativa/levadas.json)
  python3 make_videos.py papagaio -> 4 PapaGaio PT-PT vs PT-BR word clips
Output: social/out/<slug>.mp4 + <slug>_cover.png
"""
import json, math, os, struct, subprocess, sys, wave
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
TIKTOK = os.environ.get("TIKTOK") == "1"  # TikTok cut: plain URL, no "link in bio"
OUT = os.path.join(HERE, "out", "tiktok") if TIKTOK else os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)


def cta(url, label=None):
    """Bottom CTA line: bare URL for TikTok (bio links need 1k followers), else label + link in bio."""
    return url if TIKTOK else f"{label or url}  ·  link in bio"
FD = "/usr/share/fonts/opentype/inter/"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
_fc = {}


def font(size, w="Bold", display=True):
    key = (size, w, display)
    if key not in _fc:
        _fc[key] = ImageFont.truetype(f"{FD}{'InterDisplay' if display else 'Inter'}-{w}.otf", size)
    return _fc[key]


def hexc(h, a=255):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def back(x):  # ease-out-back, small overshoot
    x = clamp(x)
    c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def prog(t, t0, dur):
    return clamp((t - t0) / dur)


def ctext(d, y, s, f, fill, cx=W // 2):
    w = d.textlength(s, font=f)
    d.text((cx - w / 2, y), s, font=f, fill=fill)


def fit(d, s, w="Black", start=150, maxw=900):
    size = start
    while size > 30 and d.textlength(s, font=font(size, w)) > maxw:
        size -= 4
    return font(size, w)


def overlay(base, layer, alpha):
    if alpha <= 0:
        return
    if alpha < 1:
        a = layer.getchannel("A").point(lambda v: int(v * alpha))
        layer = layer.copy()
        layer.putalpha(a)
    base.paste(layer, (0, 0), layer)


def emoji(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 136), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)


# ---------------------------------------------------------------- audio
def write_audio(path, dur, events):
    """events: list of (time_s, freq_hz, length_s, volume)."""
    sr = 44100
    buf = [0.0] * int(sr * dur)
    for t0, fq, ln, vol in events:
        s0 = int(t0 * sr)
        for i in range(int(ln * sr)):
            if s0 + i >= len(buf):
                break
            tt = i / sr
            env = min(1, tt / 0.005) * math.exp(-tt * 9 / ln)
            buf[s0 + i] += vol * env * (math.sin(2 * math.pi * fq * tt) + 0.3 * math.sin(4 * math.pi * fq * tt))
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(clamp(v, -1, 1) * 32000)) for v in buf))


def encode(slug, dur, frame_fn, audio_events):
    wav = os.path.join(OUT, f"{slug}.wav")
    write_audio(wav, dur, audio_events)
    mp4 = os.path.join(OUT, f"{slug}.mp4")
    p = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "160k", "-shortest",
         "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        p.stdin.write(frame_fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    os.remove(wav)
    print("wrote", mp4)


# ---------------------------------------------------------------- Ativa: guess the levada
GREEN, CREAM, YEL = "#1f4d32", "#f5f2ea", "#ffd229"
# Safe zone measured on a real TikTok post: caption + labels cover everything below y~1490,
# the button column covers x>930 from y~900 down. Keep all content above/left of that.
SAFE_BOTTOM = 1490
CX0, CX1, CY0, CY1 = 110, 890, 540, 1000  # chart box
SS = 2  # supersampling for the chart line

LEVADAS = ["PR 6", "PR 1", "PR 9", "PR 8", "PR 1.2", "PR 1.1"]


def fmt(n):
    return f"{n:,}"


def chart_layers(prof):
    lo, hi = min(prof), max(prof)
    pad = max(20, (hi - lo) * 0.12)
    lo2, hi2 = lo - pad, hi + pad
    n = len(prof)
    pts = [(CX0 + (CX1 - CX0) * i / (n - 1), CY1 - (CY1 - CY0) * (v - lo2) / (hi2 - lo2)) for i, v in enumerate(prof)]
    # smooth via Catmull-Rom for a nicer line
    dense = []
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        for k in range(12):
            t = k / 12
            dense.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                      + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    dense.append(pts[-1])
    big = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    poly = [(x * SS, y * SS) for x, y in dense]
    d.polygon(poly + [(CX1 * SS, CY1 * SS), (CX0 * SS, CY1 * SS)], fill=hexc(YEL, 46))
    d.line(poly, fill=hexc(YEL), width=9 * SS, joint="curve")
    for x, y in (poly[0], poly[-1]):
        r = 4.5 * SS
        d.ellipse((x - r, y - r, x + r, y + r), fill=hexc(YEL))
    line = big.resize((W, H), Image.LANCZOS)
    return line, dense, (lo, hi), (lo2, hi2)


def alt_at(dense, x, lo2, hi2):
    for a, b in zip(dense, dense[1:]):
        if a[0] <= x <= b[0]:
            y = a[1] + (b[1] - a[1]) * ((x - a[0]) / max(b[0] - a[0], 1e-6))
            return y, lo2 + (CY1 - y) / (CY1 - CY0) * (hi2 - lo2)
    y = dense[-1][1]
    return y, lo2 + (CY1 - y) / (CY1 - CY0) * (hi2 - lo2)


def levada_base(idx, n, lo, hi, lo2, hi2):
    im = Image.new("RGB", (W, H), hexc(GREEN)[:3])
    d = ImageDraw.Draw(im, "RGBA")
    # subtle topo rings
    for r in range(260, 1500, 70):
        d.ellipse((900 - r, 1750 - r, 900 + r, 1750 + r), outline=hexc("#ffffff", 9), width=2)
    ctext(d, 190, "GUESS THE", font(64, "Bold"), hexc(CREAM, 220))
    ctext(d, 262, "LEVADA", font(170, "Black"), hexc(YEL))
    ctext(d, 455, f"MADEIRA TRAIL  ·  {idx}/{n}", font(36, "SemiBold", False), hexc(CREAM, 170))
    # chart frame + altitude grid (the hint)
    d.rounded_rectangle((CX0 - 40, CY0 - 50, CX1 + 40, CY1 + 70), 36, fill=hexc("#ffffff", 14))
    for v in (lo, hi):
        y = CY1 - (CY1 - CY0) * (v - lo2) / (hi2 - lo2)
        for x in range(CX0, CX1, 22):
            d.line((x, y, x + 10, y), fill=hexc(CREAM, 70), width=2)
        lab = f"{fmt(v)} m"
        f = font(28, "SemiBold", False)
        tw = d.textlength(lab, font=f)
        lx = W / 2 - tw / 2
        d.rounded_rectangle((lx - 12, y - 22, lx + tw + 12, y + 20), 12, fill=hexc("#0f2a1b", 200))
        d.text((lx, y - 18), lab, font=f, fill=hexc(CREAM, 200))
    d.text((CX0, CY1 + 18), "START", font=font(26, "SemiBold", False), fill=hexc(CREAM, 120))
    d.text((CX1 - d.textlength("? km", font=font(26, "SemiBold", False)), CY1 + 18), "? km",
           font=font(26, "SemiBold", False), fill=hexc(CREAM, 120))
    return im


def make_levada(tr, idx, n, end=False, slug=None):
    prof = tr["profile"]
    line, dense, (lo, hi), (lo2, hi2) = chart_layers(prof)
    base = levada_base(idx, n, lo, hi, lo2, hi2)
    slug = slug or f"levada_{idx:02d}_{tr['code'].replace(' ', '').replace('.', '-').lower()}"
    DRAW0, DRAW1, CD0, REV, DUR = 0.9, 6.9, 7.4, 10.4, 16.0

    # cover (question only, no answer)
    cov = base.copy()
    cov.paste(line, (0, 0), line)
    d = ImageDraw.Draw(cov, "RGBA")
    ctext(d, 1130, "Can you name", font(78, "Black"), hexc(CREAM))
    ctext(d, 1225, "this trail?", font(78, "Black"), hexc(CREAM))
    ctext(d, 1350, "Answer in 3 · 2 · 1", font(44, "SemiBold", False), hexc(YEL))
    cov.convert("RGB").save(os.path.join(OUT, f"{slug}_cover.png"))

    def frame(t):
        im = base.copy()
        # reveal line left->right
        xr = CX0 - 12 + (CX1 - CX0 + 24) * ease((t - DRAW0) / (DRAW1 - DRAW0)) if t >= DRAW0 else 0
        if xr > 0:
            crop = line.crop((0, 0, int(xr), H))
            im.paste(crop, (0, 0), crop)
        d = ImageDraw.Draw(im, "RGBA")
        if DRAW0 <= t < DRAW1 + 0.3:
            x = clamp(xr, CX0, CX1)
            y, alt = alt_at(dense, x, lo2, hi2)
            d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=hexc(CREAM), outline=hexc(YEL), width=6)
            lab = f"{fmt(int(round(alt)))} m"
            f = font(34, "Bold", False)
            tw = d.textlength(lab, font=f)
            lx = clamp(x - tw / 2, CX0 - 20, CX1 + 20 - tw)
            ly = y - 72 if y - 72 > CY0 - 40 else y + 30
            d.rounded_rectangle((lx - 14, ly - 6, lx + tw + 14, ly + 44), 14, fill=hexc("#0f2a1b", 220))
            d.text((lx, ly), lab, font=f, fill=hexc(CREAM))
        if t < REV:
            a = int(255 * ease((t - 0.3) / 0.6))
            ctext(d, 1110, "Which levada is this?", font(64, "Black"), hexc(CREAM, a))
            ctext(d, 1195, "Comment your guess before the reveal", font(36, "Medium", False), hexc(CREAM, int(a * 0.75)))
        if CD0 <= t < REV:
            k = int(t - CD0)
            ph = (t - CD0) - k
            num = str(3 - k)
            s = back(ph / 0.35)
            f = font(int(250 * (0.6 + 0.4 * s)), "Black")
            alpha = int(255 * (1 - clamp((ph - 0.75) / 0.25)))
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            bb = ld.textbbox((0, 0), num, font=f)
            ld.text((W / 2 - (bb[0] + bb[2]) / 2, 1370 - (bb[1] + bb[3]) / 2), num, font=f, fill=hexc(YEL, alpha))
            im.paste(lay, (0, 0), lay)
        if t >= REV:
            p = ease((t - REV) / 0.5)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            y0 = 1105 + int(60 * (1 - p))
            # PR code pill
            code = tr["code"]
            f = font(108, "Black")
            tw = ld.textlength(code, font=f)
            ld.rounded_rectangle((W / 2 - tw / 2 - 44, y0, W / 2 + tw / 2 + 44, y0 + 146), 73, fill=hexc(YEL))
            ctext(ld, y0 + 8, code, f, hexc(GREEN))
            nf = fit(ld, tr["name"], "Black", 84, 800)
            ctext(ld, y0 + 170, tr["name"], nf, hexc(CREAM))
            stats = f"{tr['distance_km']} km   ↑ {fmt(tr['ascent_m'])} m   ↓ {fmt(tr['descent_m'])} m"
            ctext(ld, y0 + 278, stats, font(46, "Bold", False), hexc(CREAM, 230))
            if tr.get("status") == "closed":  # official status from levadas.json
                ctext(ld, y0 + 342, "Closed right now · check before you go", font(34, "Bold", False), hexc("#ff8a7a"))
            else:
                ctext(ld, y0 + 342, f"{fmt(lo)}–{fmt(hi)} m altitude · one way", font(34, "Medium", False), hexc(CREAM, 170))
            overlay(im, lay, p)
            p2 = ease((t - REV - 1.6) / 0.5)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            # CTA replaces the subtitle under the title (the bottom belongs to the app UI)
            cta_line = "Play the game: " + cta("azenha.ai/ativa")
            ld.rectangle((0, 440, W, 510), fill=hexc(GREEN))
            ctext(ld, 452, cta_line, fit(ld, cta_line, "Bold", 40, 900), hexc(YEL))
            overlay(im, lay, p2)
            d = ImageDraw.Draw(im, "RGBA")
            # flash
            if t - REV < 0.25:
                fl = Image.new("RGBA", (W, H), hexc(CREAM, int(120 * (1 - (t - REV) / 0.25))))
                im.paste(fl, (0, 0), fl)
        return im

    audio = [(CD0 + k, 880, 0.18, 0.35) for k in range(3)]
    audio += [(REV, 1046.5, 0.6, 0.25), (REV, 1318.5, 0.6, 0.2), (REV, 1568, 0.7, 0.18)]
    audio += [(DRAW0 + i * 0.5, 440 + 30 * i, 0.06, 0.06) for i in range(12)]
    if end:  # official app endcard (rule 2026-12-09): last 2.5 s
        frame = with_app_end(frame, DUR, "ativa")
        DUR += END_SEC
    encode(slug, DUR, frame, audio)
    return slug


# ---------------------------------------------------------------- PapaGaio: PT vs BR
DARK, PG, RED = "#0e1a14", "#34d17b", "#c8102e"
WORDS = [
    ("train", "comboio", "trem"),
    ("bus", "autocarro", "ônibus"),
    ("mobile phone", "telemóvel", "celular"),
    ("breakfast", "pequeno-almoço", "café da manhã"),
]


def make_papagaio(i, en, pt, br):
    slug = f"papagaio_{i:02d}_{en.replace(' ', '-')}"
    DUR = 13.0
    T_EN, T_PT, T_BR, T_Q, T_CTA = 0.9, 3.2, 5.4, 8.0, 10.0
    fpt, fbr = emoji("🇵🇹", 76), emoji("🇧🇷", 76)

    base = Image.new("RGB", (W, H), hexc(DARK)[:3])
    d = ImageDraw.Draw(base, "RGBA")
    for k in range(0, H, 6):  # soft glow
        a = int(28 * max(0, 1 - abs(k - 760) / 900))
        d.line((0, k, W, k), fill=hexc(PG, a), width=6)
    ctext(d, 190, "PapaGaio", font(46, "Bold"), hexc(PG))
    ctext(d, 250, "PORTUGAL  vs  BRAZIL", font(36, "SemiBold", False), hexc("#ffffff", 150))

    def card(im, y, flag, country, word, accent, p, highlight):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        dx = int(140 * (1 - p))
        x0, x1 = 90 + dx, 920 + dx
        ld.rounded_rectangle((x0, y, x1, y + 270), 40, fill=hexc("#ffffff", 16 if not highlight else 24),
                             outline=hexc(accent), width=5)
        lay.alpha_composite(flag, (x0 + 50, y + 32))
        ld.text((x0 + 50 + flag.width + 24, y + 40), country, font=font(40, "Bold", False), fill=hexc("#ffffff", 200))
        f = fit(ld, word, "Black", 116, 740)
        ld.text((x0 + 50, y + 118), word, font=f, fill=hexc("#ffffff"))
        overlay(im, lay, p)

    def frame(t):
        im = base.copy()
        d = ImageDraw.Draw(im, "RGBA")
        # hook
        a = ease((t - 0.1) / 0.5)
        ctext(d, 350, "Same thing. Two words.", font(60, "Black"), hexc("#ffffff", int(255 * a)))
        if t >= T_EN:
            p = back((t - T_EN) / 0.45)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ctext(ld, 455, "in English:", font(40, "Medium", False), hexc("#ffffff", 160))
            f = fit(ld, en.upper(), "Black", int(150 * (0.7 + 0.3 * p)), 900)
            ctext(ld, 505, en.upper(), f, hexc(PG))
            overlay(im, lay, clamp(p))
        if t >= T_PT:
            card(im, 730, fpt, "PORTUGAL", pt, RED, ease((t - T_PT) / 0.5), True)
        if t >= T_BR:
            card(im, 1030, fbr, "BRAZIL", br, PG, ease((t - T_BR) / 0.5), False)
        if t >= T_Q:
            p = ease((t - T_Q) / 0.5)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ctext(ld, 1335, "Which one do you say?", font(62, "Black"), hexc("#ffffff"))
            overlay(im, lay, p)
        if t >= T_CTA:
            p = ease((t - T_CTA) / 0.5)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            line = "Learn European Portuguese · " + cta("azenha.ai/papagaio", "PapaGaio")
            ctext(ld, 1432, line, fit(ld, line, "Bold", 38, 900), hexc(PG))
            overlay(im, lay, p)
        return im

    cov = frame(DUR - 0.1)
    frame = with_app_end(frame, DUR, "papagaio")
    DUR += END_SEC
    cov.convert("RGB").save(os.path.join(OUT, f"{slug}_cover.png"))
    audio = [(T_EN, 660, 0.25, 0.3), (T_PT, 784, 0.3, 0.3), (T_BR, 988, 0.3, 0.3), (T_Q, 1175, 0.4, 0.2)]
    encode(slug, DUR, frame, audio)
    return slug


# ---------------------------------------------------------------- end card (apps + socials)
ICON_DIR = os.path.join(HERE, "assets", "icons")
END_APPS = [("ativa", "Madeira Ativa"), ("papagaio", "PapaGaio"), ("bulldozer", "BullDozer"), ("alfacat", "AlfaCat")]
END_SOCIAL = [("tiktok", "@azenha.ai"), ("instagram", "@azenha.ai"), ("facebook", "@azenha.ai")]


def _rounded(im, size, radius):
    im = im.convert("RGBA").resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size * 4 - 1, size * 4 - 1), radius * 4, fill=255)
    im.putalpha(m.resize((size, size), Image.LANCZOS))
    return im


def _glyph(kind, size, col):
    """Simple generic glyphs (note / camera / play) drawn 4x and downsampled."""
    s = size * 4
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    w = s // 11
    if kind == "instagram":
        d.rounded_rectangle((w, w, s - w, s - w), s // 4, outline=col, width=w)
        r = s * .22
        d.ellipse((s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r), outline=col, width=w)
        d.ellipse((s * .70, s * .22, s * .80, s * .32), fill=col)
    elif kind == "facebook":  # generic "f" in a rounded square
        d.rounded_rectangle((w // 2, w // 2, s - w // 2, s - w // 2), s // 4, fill=col)
        f = font(int(s * .78), "Black")
        bb = d.textbbox((0, 0), "f", font=f)
        d.text((s * .58 - (bb[0] + bb[2]) / 2, s * .60 - (bb[1] + bb[3]) / 2), "f", font=f, fill=(0, 0, 0, 0))
    elif kind == "youtube":
        d.rounded_rectangle((0, s * .18, s, s * .82), s // 5, fill=col)
        d.polygon([(s * .40, s * .34), (s * .40, s * .66), (s * .68, s * .5)], fill=(0, 0, 0, 0))
    else:  # tiktok-ish music note
        d.ellipse((s * .12, s * .58, s * .50, s * .92), fill=col)
        d.rectangle((s * .40, s * .08, s * .50, s * .76), fill=col)
        d.pieslice((s * .40, s * .08 - s * .30, s * .92, s * .40), 90, 180, fill=col)
        d.rectangle((s * .50, s * .08, s * .66, s * .14), fill=col)
    return im.resize((size, size), Image.LANCZOS)


_END_CACHE = {}


def end_card(bg, fg, accent):
    key = (bg, fg, accent)
    if key in _END_CACHE:
        return _END_CACHE[key]
    im = Image.new("RGB", (W, H), hexc(bg)[:3])
    d = ImageDraw.Draw(im, "RGBA")
    ctext(d, 330, "Azenha.AI", font(130, "Black"), hexc(fg))
    ctext(d, 490, "Data studio · Madeira", font(42, "Medium", False), hexc(fg, 190))
    ctext(d, 640, "OUR APPS", font(34, "Bold", False), hexc(accent))
    sz, gap = 190, 40
    x0 = (W - (4 * sz + 3 * gap)) / 2
    for i, (key_, name) in enumerate(END_APPS):
        ic = _rounded(Image.open(os.path.join(ICON_DIR, key_ + ".png")), sz, 44)
        x = int(x0 + i * (sz + gap))
        d.rounded_rectangle((x - 4, 706, x + sz + 4, 714 + sz), 48, outline=hexc(fg, 90), width=3)
        im.paste(ic, (x, 710), ic)
        f = font(30, "SemiBold", False)
        ctext(d, 920, name, f, hexc(fg, 220), cx=x + sz / 2)
    ctext(d, 1080, "FOLLOW", font(34, "Bold", False), hexc(accent))
    gs, colw = 96, 270
    for i, (kind, handle) in enumerate(END_SOCIAL):
        cx = W / 2 + (i - (len(END_SOCIAL) - 1) / 2) * colw
        g = _glyph(kind, gs, hexc(fg))
        im.paste(g, (int(cx - gs / 2), 1150), g)
        ctext(d, 1270, handle, font(36, "Bold", False), hexc(fg), cx=cx)
    ctext(d, 1420, "azenha.ai", font(64, "Black"), hexc(accent))
    _END_CACHE[key] = im
    return im


END_SEC = 2.5
ENDCARD_DIR = os.path.join(HERE, "assets", "endcards")
_APP_END = {}


def app_endcard(app):
    """Official per-app endcard (badges, QR to azenha.ai/qr/<app>), used exactly as supplied."""
    if app not in _APP_END:
        im = Image.open(os.path.join(ENDCARD_DIR, f"{app}-endcard-9x16.png")).convert("RGB")
        assert im.size == (W, H), im.size
        _APP_END[app] = im
    return _APP_END[app]


def with_app_end(frame_fn, t_end, app, fade=0.35):
    def f(t):
        if t < t_end:
            return frame_fn(t)
        a = clamp((t - t_end) / fade)
        card = app_endcard(app)
        return card if a >= 1 else Image.blend(frame_fn(t_end - 1e-3).convert("RGB"), card, a)
    return f


def with_end(frame_fn, t_end, bg, fg, accent, fade=0.4):
    """Wrap a frame function: after t_end crossfade into the end card."""
    def f(t):
        if t < t_end:
            return frame_fn(t)
        card = end_card(bg, fg, accent)
        a = clamp((t - t_end) / fade)
        if a >= 1:
            return card
        return Image.blend(frame_fn(min(t, t_end)).convert("RGB"), card, a)
    return f


def with_intro(intro_mp4, main_mp4, out_mp4, cut=3.5, fade=0.5):
    """Prepend the first `cut` seconds of a filmed/generated intro, crossfading into the main clip."""
    off = cut - fade
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", intro_mp4, "-i", main_mp4, "-filter_complex",
                    f"[0:v]trim=0:{cut},setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[v0];"
                    f"[1:v]fps={FPS},format=yuv420p[v1];"
                    f"[v0][v1]xfade=transition=fade:duration={fade}:offset={off}[v];"
                    f"[0:a]atrim=0:{cut},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo[a0];"
                    f"[1:a]aresample=44100,aformat=channel_layouts=stereo[a1];"
                    f"[a0][a1]acrossfade=d={fade}[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out_mp4],
                   check=True)
    print("wrote", out_mp4)


if __name__ == "__main__":
    what = sys.argv[1:] or ["levada", "papagaio"]
    if "levada" in what:
        data = {x["code"]: x for x in json.load(open(os.path.join(HERE, "..", "ativa", "levadas.json")))["levadas"]
                if x["island"] == "Madeira"}
        for k, code in enumerate(LEVADAS, 1):
            make_levada(data[code], k, len(LEVADAS), end=True)
    if "papagaio" in what:
        for k, (en, pt, br) in enumerate(WORDS, 1):
            make_papagaio(k, en, pt, br)
