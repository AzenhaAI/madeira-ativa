#!/usr/bin/env python3
"""Draft animatics for the Azenha.AI pilot. Programmatic graphics only (Pillow -> ffmpeg).
Slots marked as placeholders are where the generated Wan clips go later.
Usage: build.py <repo_root> <out_dir> [ativa|studio|papagaio ...]
"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

REPO, OUT = sys.argv[1], sys.argv[2]
WHICH = sys.argv[3:] or ["ativa", "studio", "papagaio"]
FPS = 30
FD = "/usr/share/fonts/opentype/inter/"


def font(name, size):
    return ImageFont.truetype(FD + name + ".otf", size)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def prog(t, start, dur):
    return ease((t - start) / dur)


def rgba(hexc, a=255):
    hexc = hexc.lstrip("#")
    return tuple(int(hexc[i:i + 2], 16) for i in (0, 2, 4)) + (int(a),)


def text_c(d, xy, s, f, fill, anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def layer(size):
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def fade(im, a):
    if a >= 0.999:
        return im
    al = im.getchannel("A").point(lambda v: int(v * clamp(a)))
    im.putalpha(al)
    return im


def wheel(size, angle, ring="#EAE3D2", hub="#C9A227", stroke=0.053, ss=2):
    """Azenha wheel from azenha.ai/favicon.svg: ring r=22.7, 3 diameters, hub r=4 (of 64)."""
    S = size * ss
    im, d = layer((S, S))
    c = S / 2
    r = S * 22.7 / 64
    w = max(2, int(S * stroke))
    d.ellipse([c - r, c - r, c + r, c + r], outline=rgba(ring), width=w)
    for k in range(3):
        a = math.radians(angle + 90 + 60 * k)
        dx, dy = r * math.cos(a), r * math.sin(a)
        d.line([c - dx, c - dy, c + dx, c + dy], fill=rgba(ring), width=w)
        for sx in (1, -1):  # round caps
            d.ellipse([c + sx * dx - w / 2, c + sx * dy - w / 2, c + sx * dx + w / 2, c + sx * dy + w / 2], fill=rgba(ring))
    hr = S * 4 / 64
    d.ellipse([c - hr, c - hr, c + hr, c + hr], fill=rgba(hub))
    return im.resize((size, size), Image.LANCZOS)


def draft_tag(d, W, H, label):
    f = font("Inter-SemiBold", 26)
    d.text((W - 24, H - 20), label, font=f, fill=(255, 255, 255, 110), anchor="rs")


def encode(name, W, H, frames):
    path = f"{OUT}/{name}.mp4"
    p = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", path], stdin=subprocess.PIPE)
    n = 0
    for fr in frames:
        p.stdin.write(fr.convert("RGB").tobytes())
        n += 1
    p.stdin.close()
    p.wait()
    print(path, f"{n / FPS:.1f}s")



_BADGES = None


def store_badges(fr, y, a, W=1080, h=110, gap=32):
    """Official App Store + Google Play badges, centred, top edge at y, opacity a."""
    global _BADGES
    if _BADGES is None:
        ims = [Image.open("/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/scratchpad/badges/b_appstore.png").convert("RGBA"), Image.open("/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/scratchpad/badges/b_gplay.png").convert("RGBA")]
        _BADGES = [im.resize((round(im.size[0] * h / im.size[1]), h), Image.LANCZOS) for im in ims]
    if a <= 0:
        return
    tot = sum(b.size[0] for b in _BADGES) + gap
    x = (W - tot) // 2
    for b in _BADGES:
        fr.alpha_composite(fade(b.copy(), a), (x, int(y + 20 * (1 - a))))
        x += b.size[0] + gap


# ---------------------------------------------------------------- Madeira Ativa (9:16)
def ativa():
    W, H = 1080, 1920
    G, CR, Y = "#1f4d32", "#f5f2ea", "#ffd229"
    lev = next(l for l in json.load(open(f"{REPO}/ativa/levadas.json"))["levadas"] if l["code"] == os.environ.get("LEV", "PR 6"))
    prof, brk, off = lev["profile"], lev["profile_breaks"], lev["official"]
    PHOTO = os.environ.get("PHOTO", f"{REPO}/ativa/history/levada-25fontes-modern.jpg")
    photo = Image.open(PHOTO).convert("RGB")
    if "PHOTO" in os.environ:  # own photo: 9:16 window starting at CROPX
        ph = photo.size[1]; pw = ph * 9 // 16; x0 = int(os.environ.get("CROPX", (photo.size[0] - pw) // 2))
        crop = photo.crop((x0, 0, x0 + pw, ph))
    else:
        crop = photo.crop((640, 0, 1180, 960))  # 9:16 window on path + channel
    crop.resize((720, 1280), Image.LANCZOS).save(f"{OUT}/ativa_start_frame_720x1280.png")
    big = crop.resize((int(W * 1.1), int(H * 1.1)), Image.LANCZOS)

    # chart geometry
    X0, X1, Y0, Y1 = 110, 970, 760, 1240
    lo, hi = min(prof), max(prof)
    pts = [(X0 + (X1 - X0) * i / (len(prof) - 1), Y1 - (Y1 - Y0) * (e - lo) / (hi - lo)) for i, e in enumerate(prof)]
    stats = [(f"{lev['distance_km']} km", "one way"), (off["duration"], "official time"),
             (off["difficulty"], "difficulty"),
             (f"{lev['exposure']['tunnels']} tunnels", "on the way") if lev.get("exposure", {}).get("tunnels") else (f"−{lev['descent_m']} m", "descent")]

    HOOKCLIP = os.environ.get("HOOKCLIP")
    HOOKSEC = float(os.environ.get("HOOKSEC", "3.0"))

    def _clip(path):
        pr = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-t", str(HOOKSEC), "-vf",
                               f"scale={W}:{H}:flags=lanczos,fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                              stdout=subprocess.PIPE)
        last = None
        while True:
            b = pr.stdout.read(W * H * 3)
            if len(b) == W * H * 3:
                last = Image.frombytes("RGB", (W, H), b)
            yield last.convert("RGBA")
    hook_src = _clip(HOOKCLIP) if HOOKCLIP else None

    def hook(t):
        z = 1.0 + 0.09 * t / 3.0
        w, h = int(W * z), int(H * z)
        if HOOKCLIP:
            fr = next(hook_src)
        else:
            fr = big.resize((w, h), Image.BILINEAR).crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H)).convert("RGBA")
        ov, d = layer((W, H))
        for y in range(0, 620, 4):
            d.rectangle([0, y, W, y + 4], fill=(0, 0, 0, int(150 * (1 - y / 620))))
        a = prog(t, 0.2, 0.5)
        f1 = font("Inter-Black", 118)
        text_c(d, (W / 2, 250 - 30 * (1 - a)), "Guess the", f1, rgba(CR, 255 * a))
        text_c(d, (W / 2, 385 - 30 * (1 - a)), "levada", f1, rgba(Y, 255 * a))
        if "PHOTO" not in os.environ:
            d.text((24, H - 20), "Photo: CC BY-SA 3.0", font=font("Inter-Medium", 24), fill=(255, 255, 255, 150), anchor="ls")
        return Image.alpha_composite(fr, ov)

    def chart(t, reveal):
        fr = Image.new("RGBA", (W, H), rgba(G))
        d = ImageDraw.Draw(fr)
        text_c(d, (W / 2, 330), "ELEVATION PROFILE", font("Inter-Bold", 40), rgba(Y))
        text_c(d, (W / 2, 420), "Which trail is this?" if not reveal else "", font("Inter-Black", 84), rgba(CR))
        # grid
        for k in range(4):
            y = Y0 + (Y1 - Y0) * k / 3
            d.line([X0, y, X1, y], fill=rgba(CR, 40), width=2)
        p = prog(t, 0.3, 2.6)
        n = p * (len(pts) - 1)
        shown = pts[: int(n) + 1]
        if int(n) < len(pts) - 1:
            a, b = pts[int(n)], pts[int(n) + 1]
            fr_ = n - int(n)
            shown = shown + [(a[0] + (b[0] - a[0]) * fr_, a[1] + (b[1] - a[1]) * fr_)]
        if len(shown) > 1:
            fill, fd = layer((W, H))
            fd.polygon(shown + [(shown[-1][0], Y1 + 40), (X0, Y1 + 40)], fill=rgba(Y, 46))
            fr.alpha_composite(fill)
            d = ImageDraw.Draw(fr)
            d.line(shown, fill=rgba(Y), width=10, joint="curve")
            hx, hy = shown[-1]
            d.ellipse([hx - 16, hy - 16, hx + 16, hy + 16], fill=rgba(CR))
        fs = font("Inter-SemiBold", 34)
        a0 = prog(t, 0.3, 0.4)
        d.text((X0, pts[0][1] - 34), f"{prof[0]} m", font=fs, fill=rgba(CR, 255 * a0), anchor="ls")
        a1 = prog(t, 2.9, 0.4)
        d.text((X1, pts[-1][1] - 34), f"{prof[-1]} m", font=fs, fill=rgba(CR, 255 * a1), anchor="rs")
        # stat tiles 2x2
        for i, (v, lab) in enumerate(stats):
            a = prog(t, 1.0 + 0.45 * i, 0.4)
            cx = W / 2 + (-235 if i % 2 == 0 else 235)
            cy = 1420 + (i // 2) * 170 + 20 * (1 - a)
            text_c(d, (cx, cy), v, font("Inter-Black", 76), rgba(CR, 255 * a))
            text_c(d, (cx, cy + 62), lab, font("Inter-Medium", 32), rgba(CR, 170 * a))
        if reveal:
            a = prog(t, 0.0, 0.5)
            ov, od = layer((W, H))
            od.rounded_rectangle([70, 478, W - 70, 660], radius=36, fill=rgba(Y, 255 * a))
            text_c(od, (W / 2, 532), lev["code"], font("Inter-Bold", 44), rgba(G, 255 * a))
            text_c(od, (W / 2, 604), lev["name"], font("Inter-Black", next(f_ for f_ in range(70, 38, -2) if od.textlength(lev["name"], font=font("Inter-Black", f_)) <= W - 200)), rgba(G, 255 * a))
            fr.alpha_composite(ov)
        return fr

    def end(t):
        fr = Image.new("RGBA", (W, H), rgba(G))
        d = ImageDraw.Draw(fr)
        a = prog(t, 0.1, 0.5)
        text_c(d, (W / 2, 800), "Madeira Ativa", font("Inter-Black", 120), rgba(CR, 255 * a))
        text_c(d, (W / 2, 930), "Every official trail. Real elevation.", font("Inter-Medium", 46), rgba(CR, 200 * a))
        a2 = prog(t, 0.6, 0.5)
        ov, od = layer((W, H))
        od.rounded_rectangle([240, 1060, W - 240, 1180], radius=60, fill=rgba(Y, 255 * a2))
        text_c(od, (W / 2, 1120), "azenha.ai/ativa", font("Inter-Bold", 56), rgba(G, 255 * a2))
        fr.alpha_composite(ov)
        if os.environ.get("BADGES"):
            store_badges(fr, 1260, prog(t, 1.0, 0.5))
        return fr

    st = json.load(open(f"{REPO}/ativa/trails_status.json"))

    def status(t):
        """Shown only for trails that are not open: official IFCN status from trails_status.json."""
        import datetime as _dt
        RED = "#e5484d"
        fr = Image.new("RGBA", (W, H), rgba(G))
        d = ImageDraw.Draw(fr)
        a = prog(t, 0.0, 0.4)
        text_c(d, (W / 2, 560), "TRAIL STATUS", font("Inter-Bold", 44), rgba(Y, 255 * a))
        b = prog(t, 0.25, 0.4)
        ov, od = layer((W, H))
        lab = {"closed": "CLOSED", "partial": "PARTLY CLOSED"}.get(lev["status"], lev["status"].upper())
        od.rounded_rectangle([170, 640, W - 170, 820], radius=40, fill=rgba(RED, 255 * b))
        text_c(od, (W / 2, 730), lab, font("Inter-Black", 104 if len(lab) < 8 else 72), rgba(CR, 255 * b))
        fr.alpha_composite(ov)
        d = ImageDraw.Draw(fr)
        text_c(d, (W / 2, 900), f"{lev['code']} · {lev['name']}", font("Inter-Bold", 46), rgba(CR, 255 * b))
        c = prog(t, 0.9, 0.4)
        n = st["counts"]
        text_c(d, (W / 2, 1080), f"{n['closed']} of {st['total']} official trails", font("Inter-Black", 64), rgba(CR, 255 * c))
        text_c(d, (W / 2, 1160), "are closed right now.", font("Inter-Black", 64), rgba(CR, 255 * c))
        upd = _dt.date.fromisoformat(st["source_updated"])
        text_c(d, (W / 2, 1250), f"Official status (IFCN), {upd.day} {upd:%b %Y}", font("Inter-Medium", 38), rgba(CR, 170 * c))
        e = prog(t, 1.6, 0.4)
        text_c(d, (W / 2, 1420), "Check before you go.", font("Inter-Black", 76), rgba(Y, 255 * e))
        return fr

    segs = [(HOOKSEC, hook), (5.5, lambda t: chart(t, False)), (2.5, lambda t: chart(t + 9, True))]
    if lev["status"] != "open":
        segs.append((3.4, status))
    segs.append((3.2 if os.environ.get("BADGES") else 2.5, end))
    thumb_at = {1: 4.5}

    def frames():
        for si, (dur, fn) in enumerate(segs):
            for i in range(int(dur * FPS)):
                fr = fn(i / FPS)
                d = ImageDraw.Draw(fr)
                if not os.environ.get("FINAL"):
                    draft_tag(d, W, H, "DRAFT · hook = still, Wan clip goes here" if si == 0 else "DRAFT")
                if si == 0 and i == int(os.environ.get("COVER", 45)):
                    fr.convert("RGB").save(f"{OUT}/ativa_guess_cover.jpg", quality=92)
                yield fr
    encode(os.environ.get("OUTNAME", "ativa_guess_PR6_draft_1080x1920"), W, H, frames())


# ---------------------------------------------------------------- Studio intro (16:9)
def studio():
    W, H = 1920, 1080
    BG, CR, GO = "#16382A", "#EAE3D2", "#C9A227"
    DUR = 6.0

    def frame(t):
        fr = Image.new("RGBA", (W, H), rgba(BG))
        m = prog(t, 2.6, 1.0)  # move from centre-in-water to logo lockup
        size = int(760 - 400 * m)
        cx = W / 2 - 330 * m
        cy = 620 - 80 * m
        ang = t * 70 * (1 - 0.8 * m) + 40 * m
        wl = wheel(size, ang)
        fr.alpha_composite(wl, (int(cx - size / 2), int(cy - size / 2)))
        # water: layered sine bands, fade out as logo resolves
        wa = 1 - prog(t, 2.4, 0.9)
        if wa > 0.01:
            ov, d = layer((W, H))
            for k, (base, amp, spd, al) in enumerate([(700, 16, 1.6, 255), (760, 22, -1.1, 235), (840, 28, 0.8, 255)]):
                pts = [(x, base + amp * math.sin(x / 150 + t * spd * 2 + k)) for x in range(0, W + 20, 20)]
                d.polygon(pts + [(W, H), (0, H)], fill=rgba("#0f2a1f" if k != 1 else "#123024", al * wa))
                d.line(pts, fill=rgba(CR, 70 * wa), width=3)
            fr.alpha_composite(ov)
        ta = prog(t, 3.3, 0.7)
        if ta > 0:
            ov, d = layer((W, H))
            f = font("InterDisplay-Black", 190)
            x = W / 2 - 110
            d.text((x + 40 * (1 - ta), 540), "Azenha", font=f, fill=rgba(CR, 255 * ta), anchor="lm")
            wA = d.textlength("Azenha", font=f)
            d.text((x + 40 * (1 - ta) + wA, 540), ".AI", font=f, fill=rgba(GO, 255 * ta), anchor="lm")
            sa = prog(t, 4.0, 0.6)
            d.text((x + 6, 690), "Analytics studio · Funchal, Madeira", font=font("Inter-Medium", 46), fill=rgba(CR, 190 * sa), anchor="lm")
            fr.alpha_composite(ov)
        d = ImageDraw.Draw(fr)
        draft_tag(d, W, H, "DRAFT · 0–2.5 s = slot for generated waterwheel clip" if t < 2.5 else "DRAFT")
        if abs(t - 5.0) < 1e-6:
            fr.convert("RGB").save(f"{OUT}/studio_intro_cover.jpg", quality=92)
        return fr

    encode("studio_intro_draft_1920x1080", W, H, (frame(i / FPS) for i in range(int(DUR * FPS))))


# ---------------------------------------------------------------- PapaGaio (9:16)
def papagaio():
    W, H = 1080, 1920
    BG, GR, RD, CR = "#0e1a14", "#34d17b", "#c8102e", "#f2f5f3"

    def slot(t):
        fr = Image.new("RGBA", (W, H), rgba(BG))
        d = ImageDraw.Draw(fr)
        a = prog(t, 0.2, 0.5)
        text_c(d, (W / 2, 250), "How do you say", font("Inter-Bold", 70), rgba(CR, 255 * a))
        text_c(d, (W / 2, 370), "TRAIN", font("Inter-Black", 150), rgba(GR, 255 * a))
        text_c(d, (W / 2, 490), "in Portugal?", font("Inter-Bold", 70), rgba(CR, 255 * a))
        d.rounded_rectangle([140, 640, W - 140, 1640], radius=48, outline=rgba(GR, 120), width=4)
        text_c(d, (W / 2, 1110), "PARROT CLIP", font("Inter-Black", 64), rgba(GR, 150))
        text_c(d, (W / 2, 1180), "Wan image-to-video slot", font("Inter-Medium", 36), rgba(CR, 130))
        return fr

    def word(t, wrong):
        fr = Image.new("RGBA", (W, H), rgba(BG))
        d = ImageDraw.Draw(fr)
        a = prog(t, 0.0, 0.4)
        lab, w, col = ("IN BRAZIL", "trem", CR) if wrong else ("IN PORTUGAL", "comboio", GR)
        text_c(d, (W / 2, 720), lab, font("Inter-Bold", 54), rgba(RD if wrong else GR, 255 * a))
        f = font("InterDisplay-Black", 250 if wrong else 230)
        y = 920 + 30 * (1 - a)
        text_c(d, (W / 2, y), w, f, rgba(col, 255 * a))
        if wrong:
            s = prog(t, 0.9, 0.4)
            tw = d.textlength(w, font=f)
            if s > 0:
                x0 = W / 2 - tw / 2 - 30
                d.line([x0, y + 14, x0 + (tw + 60) * s, y + 14], fill=rgba(RD), width=22)
            n = prog(t, 1.4, 0.4)
            text_c(d, (W / 2, 1180), "Not here.", font("Inter-Bold", 70), rgba(CR, 255 * n))
        else:
            n = prog(t, 0.7, 0.4)
            text_c(d, (W / 2, 1180), "That's European Portuguese.", font("Inter-Bold", 60), rgba(CR, 255 * n))
            for i, (pt, br) in enumerate([("autocarro", "ônibus"), ("telemóvel", "celular")]):
                b = prog(t, 1.3 + 0.4 * i, 0.4)
                yy = 1400 + i * 110
                d.text((W / 2 - 30, yy), pt, font=font("Inter-Black", 64), fill=rgba(GR, 255 * b), anchor="rm")
                d.text((W / 2 + 30, yy), br, font=font("Inter-Medium", 64), fill=rgba(CR, 130 * b), anchor="lm")
                tw = d.textlength(br, font=font("Inter-Medium", 64))
                d.line([W / 2 + 24, yy + 4, W / 2 + 36 + tw, yy + 4], fill=rgba(RD, 255 * b), width=6)
        return fr

    def end(t):
        fr = Image.new("RGBA", (W, H), rgba(BG))
        d = ImageDraw.Draw(fr)
        a = prog(t, 0.1, 0.5)
        f = font("InterDisplay-Black", 170)
        w1 = d.textlength("Papa", font=f); w2 = d.textlength("Gaio", font=f)
        x = W / 2 - (w1 + w2) / 2
        d.text((x, 820), "Papa", font=f, fill=rgba(CR, 255 * a), anchor="lm")
        d.text((x + w1, 820), "Gaio", font=f, fill=rgba(GR, 255 * a), anchor="lm")
        text_c(d, (W / 2, 970), "Portuguese the way Portugal speaks it", font("Inter-Medium", 44), rgba(CR, 200 * a))
        a2 = prog(t, 0.6, 0.5)
        ov, od = layer((W, H))
        od.rounded_rectangle([200, 1090, W - 200, 1210], radius=60, fill=rgba(GR, 255 * a2))
        text_c(od, (W / 2, 1150), "azenha.ai/papagaio", font("Inter-Bold", 54), rgba(BG, 255 * a2))
        fr.alpha_composite(ov)
        return fr

    segs = [(3.0, slot), (2.3, lambda t: word(t, True)), (3.2, lambda t: word(t, False)), (2.5, end)]

    def frames():
        for si, (dur, fn) in enumerate(segs):
            for i in range(int(dur * FPS)):
                fr = fn(i / FPS)
                draft_tag(ImageDraw.Draw(fr), W, H, "DRAFT")
                if si == 2 and i == 80:
                    fr.convert("RGB").save(f"{OUT}/papagaio_comboio_cover.jpg", quality=92)
                yield fr
    encode("papagaio_comboio_draft_1080x1920", W, H, frames())


for w in WHICH:
    {"ativa": ativa, "studio": studio, "papagaio": papagaio}[w]()
