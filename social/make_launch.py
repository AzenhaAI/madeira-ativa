"""Launch kit: MIUT 'one number' reels + profile avatar/banners.

  python3 make_launch.py miut      -> social/out/miut_*.mp4 + covers
  python3 make_launch.py profile   -> social/out/profile/*.png
Numbers come only from ativa/miut_data.json and ativa/dnf_by_race.json.
"""
import json, os, re, sys
from PIL import Image, ImageDraw
import make_videos as mv
from make_videos import W, H, font, hexc, ctext, ease, back, clamp, overlay, encode, OUT

ROOT = os.path.join(mv.HERE, "..", "ativa")
GREEN, CREAM, YEL = mv.GREEN, mv.CREAM, mv.YEL


def load():
    miut = json.load(open(os.path.join(ROOT, "miut_data.json")))
    dnf = {}
    for r in json.load(open(os.path.join(ROOT, "dnf_by_race.json"))):
        m = re.fullmatch(r"Madeira Island Ultra Trail (\d{4})", r["race"])
        if m and r["distance_bucket"] == "Ultra 100+":
            dnf[int(m.group(1))] = r
    countries = set()
    for x in miut:
        countries |= {n["Label"] for n in x["nationalities"]}
    return miut, dnf, len(countries)


# ---------------------------------------------------------------- MIUT one-number reels
def make_miut(slug, kicker, years, vals, fmtv, label_tpl, punch, final_idx=-1, dur=13.0):
    """Bars grow year by year; the big number always shows the real value of the newest bar,
    then settles on vals[final_idx] (highlighted) before the punchline."""
    final_idx %= len(vals)
    hi_year = years[final_idx]
    T0, T1, TP, TC = 1.0, 6.5, 7.2, 9.4
    bx0, bx1, by0, by1 = 110, 890, 960, 1270
    n = len(vals)
    vmax = max(vals)
    bw = (bx1 - bx0) / n

    base = Image.new("RGB", (W, H), hexc(GREEN)[:3])
    d = ImageDraw.Draw(base, "RGBA")
    for r in range(260, 1500, 70):
        d.ellipse((900 - r, 1750 - r, 900 + r, 1750 + r), outline=hexc("#ffffff", 9), width=2)
    ctext(d, 190, "MIUT IN", font(64, "Bold"), hexc(CREAM, 220))
    ctext(d, 262, "ONE NUMBER", font(150, "Black"), hexc(YEL))
    ctext(d, 450, kicker, font(38, "SemiBold", False), hexc(CREAM, 190))
    d.text((bx0, by1 + 16), str(years[0]), font=font(28, "SemiBold", False), fill=hexc(CREAM, 150))
    lt = str(years[-1])
    d.text((bx1 - d.textlength(lt, font=font(28, "SemiBold", False)), by1 + 16), lt,
           font=font(28, "SemiBold", False), fill=hexc(CREAM, 150))

    def frame(t):
        im = base.copy()
        d = ImageDraw.Draw(im, "RGBA")
        p = ease((t - T0) / (T1 - T0))
        k = p * n  # bars revealed
        for i, v in enumerate(vals):
            g = clamp(k - i)
            if g <= 0:
                continue
            h = (by1 - by0) * v / vmax * ease(g)
            done = t >= T1
            cur = (not done and i == min(int(k), n - 1)) or (done and i == final_idx)
            col = hexc(YEL) if cur else hexc(CREAM, 115)
            d.rounded_rectangle((bx0 + i * bw + 6, by1 - h, bx0 + (i + 1) * bw - 6, by1), 8, fill=col)
        # big number
        idx = final_idx if t >= T1 else min(int(k), n - 1)
        s = fmtv(vals[idx])
        f = mv.fit(d, s, "Black", 240, 900)
        bb = d.textbbox((0, 0), s, font=f)
        d.text((W / 2 - (bb[0] + bb[2]) / 2, 560), s, font=f, fill=hexc(CREAM if t < T1 else YEL))
        ctext(d, 850, label_tpl.format(year=years[idx]), font(44, "Bold", False),
              hexc(CREAM, int(230 * ease((t - 0.6) / 0.4))))
        if t >= TP:
            q = back((t - TP) / 0.45)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ff = mv.fit(ld, punch, "Black", 66, 860)
            tw = ld.textlength(punch, font=ff)
            y = 1355 + int(40 * (1 - clamp(q)))
            ld.rounded_rectangle((W / 2 - tw / 2 - 36, y, W / 2 + tw / 2 + 36, y + ff.size + 44), 40, fill=hexc(YEL))
            ctext(ld, y + 14, punch, ff, hexc(GREEN))
            overlay(im, lay, clamp(q))
        if t >= TC:
            q = ease((t - TC) / 0.5)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            line = "Every edition: " + mv.cta("azenha.ai/ativa")
            ld.rectangle((0, 438, W, 508), fill=hexc(GREEN))
            ctext(ld, 450, line, mv.fit(ld, line, "Bold", 40, 900), hexc(YEL))
            overlay(im, lay, q)
        return im

    # cover = final frame minus nothing secret (number posts have no spoiler)
    frame(dur - 0.1).save(os.path.join(OUT, f"{slug}_cover.png"))
    frame = mv.with_app_end(frame, dur, "ativa")
    dur += mv.END_SEC
    audio = [(T0 + i * (T1 - T0) / n, 500 + 25 * i, 0.07, 0.07) for i in range(n)]
    audio += [(TP, 1046.5, 0.6, 0.25), (TP, 1318.5, 0.6, 0.2)]
    encode(slug, dur, frame, audio)


def miut_reels():
    miut, dnf, n_countries = load()
    yrs = [x["year"] for x in miut]
    reg = [x["total_registered"] for x in miut]
    make_miut("miut_01_growth", "Registered runners", yrs, reg, lambda v: f"{v:,}",
              "runners in {year}", f"{reg[-1] / reg[0]:.0f}× since {yrs[0]}")
    share = [100 * x["female"] / x["total_registered"] for x in miut]
    make_miut("miut_02_women", "Share of women among registered runners", yrs, share, lambda v: f"{v:.0f}%",
              "women in {year}", f"{miut[-1]['female']:,} women in {yrs[-1]}")
    dy = sorted(dnf)
    pct = [dnf[y]["dnf_pct"] for y in dy]
    wi = max(range(len(dy)), key=lambda i: pct[i])
    w = dnf[dy[wi]]
    make_miut("miut_03_dnf", "Did not finish · the 100+ km race", dy, pct, lambda v: f"{v:.0f}%",
              "didn't finish in {year}", f"{w['dnf']} of {w['started']} starters", final_idx=wi)
    seen, cum = set(), []
    for x in miut:
        seen |= {c["Label"] for c in x["nationalities"]}
        cum.append(len(seen))
    assert cum[-1] == n_countries
    make_miut("miut_04_countries", "Countries that have sent runners", yrs, cum, lambda v: f"{v}",
              "countries by {year}", f"{miut[-1]['num_countries']} on the {yrs[-1]} start list")


# ---------------------------------------------------------------- profile kit
APPS = [("Madeira Ativa", "#1f4d32", "#ffd229"), ("PapaGaio", "#0e1a14", "#34d17b"),
        ("BullDozer", "#3a2600", "#ffb000"), ("AlfaCat", "#06302b", "#2dd4bf")]
STUDIO_BG, STUDIO_FG = "#0f1f17", "#f5f2ea"


def wheel(d, cx, cy, r, col, w):
    """Watermill wheel ('azenha' = watermill): rim, hub, 8 spokes, water lines."""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=w)
    d.ellipse((cx - r * .2, cy - r * .2, cx + r * .2, cy + r * .2), fill=col)
    import math
    for k in range(8):
        a = k * math.pi / 4
        d.line((cx + r * .2 * math.cos(a), cy + r * .2 * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a)),
               fill=col, width=max(2, w * 2 // 3))
    for j, dy in enumerate((1.3, 1.55)):
        y = cy + r * dy
        pts = [(cx - r * 1.3 + i * r * 2.6 / 40, y + r * .06 * math.sin(i / 40 * 4 * math.pi)) for i in range(41)]
        d.line(pts, fill=col[:3] + ((col[3] if len(col) > 3 else 255) // (j + 1),), width=w)


def ss_canvas(w, h, bg, scale=2):
    im = Image.new("RGB", (w * scale, h * scale), hexc(bg)[:3])
    return im, ImageDraw.Draw(im, "RGBA"), scale


def avatar():
    im, d, s = ss_canvas(1080, 1080, STUDIO_BG)
    wheel(d, 540 * s, 470 * s, 250 * s, hexc(STUDIO_FG), 22 * s)
    return im.resize((1080, 1080), Image.LANCZOS)


def banner(w, h, safe, tagline=True, chips=True):
    """safe = (x0, y0, x1, y1) region guaranteed visible on every device."""
    im, d, s = ss_canvas(w, h, STUDIO_BG)
    x0, y0, x1, y1 = [v * s for v in safe]
    sh = y1 - y0
    for r in range(int(sh * .3), int(w * s), int(sh * .18)):  # rings echo
        d.ellipse((x1 - r, y1 + sh * .4 - r, x1 + r, y1 + sh * .4 + r), outline=hexc("#ffffff", 10), width=2 * s)
    r = sh * .28
    wheel(d, x0 + r * 1.35, y0 + sh * .40, r, hexc(STUDIO_FG), max(3, int(r * .09)))
    tx = x0 + r * 3.0
    big = font(int(sh * .25), "Black")
    d.text((tx, y0 + sh * .10), "Azenha.AI", font=big, fill=hexc(STUDIO_FG))
    if tagline:
        d.text((tx, y0 + sh * .40), "Data studio · Funchal, Madeira", font=font(int(sh * .10), "Medium", False),
               fill=hexc(STUDIO_FG, 190))
    if chips:
        cf = font(int(sh * .075), "Bold", False)
        cx = tx
        cy = y0 + sh * .62
        for name, bg, fg in APPS:
            tw = d.textlength(name, font=cf)
            pad = sh * .04
            if cx + tw + 2 * pad > x1:
                break
            d.rounded_rectangle((cx, cy, cx + tw + 2 * pad, cy + cf.size + 2 * pad * .8), int(sh * .05),
                                fill=hexc(bg), outline=hexc(fg), width=max(2, s * 2))
            d.text((cx + pad, cy + pad * .6), name, font=cf, fill=hexc(fg))
            cx += tw + 2 * pad + sh * .03
    return im.resize((w, h), Image.LANCZOS)


def profile_kit():
    out = os.path.join(OUT, "profile")
    os.makedirs(out, exist_ok=True)
    avatar().save(os.path.join(out, "avatar_1080.png"))
    # (file, size, safe area)
    specs = [
        ("youtube_banner_2560x1440.png", (2560, 1440), (507, 508, 2053, 931)),   # 1546x423 safe on all devices
        ("x_header_1500x500.png", (1500, 500), (330, 90, 1440, 410)),            # avatar covers bottom-left
        ("linkedin_cover_1128x191.png", (1128, 191), (300, 20, 1100, 175)),      # logo sits bottom-left
        ("facebook_cover_1640x624.png", (1640, 624), (290, 110, 1350, 520)),     # mobile crops the sides
    ]
    for name, (w, h), safe in specs:
        banner(w, h, safe, chips=(h >= 400)).save(os.path.join(out, name))
        print("wrote", name)


if __name__ == "__main__":
    what = sys.argv[1:] or ["miut", "profile"]
    if "profile" in what:
        profile_kit()
    if "miut" in what:
        miut_reels()
