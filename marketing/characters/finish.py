#!/usr/bin/env python3
"""Finish a character clip: word-timed two-colour captions + end card (name, QR code, store badges).
Usage: finish.py <brand> <raw.mp4> <out.mp4> <utm_campaign> [KEY,WORDS,TO,HIGHLIGHT]
Brands: ativa, alfacat, papagaio, bulldozer, lunario.
Needs: ffmpeg, Pillow, qrcode, faster-whisper, soundfile, Inter fonts."""
import os, sys, subprocess, re
from PIL import Image, ImageDraw, ImageFont
import qrcode, soundfile as sf
from faster_whisper import WhisperModel

H = os.path.dirname(os.path.abspath(__file__)); A = f"{H}/assets"; FD = "/usr/share/fonts/opentype/inter/"
F = lambda n, s: ImageFont.truetype(FD + n + ".otf", s)
brand, raw, out, camp = sys.argv[1:5]; KEYS = {k.lower() for k in (sys.argv[5].split(",") if len(sys.argv) > 5 else [])}
B = {"ativa": ((31, 77, 50), (245, 242, 234), (255, 210, 41), ("Madeira ", "Ativa"), "Every official trail. Live status.", "ativa", ("b_appstore", "b_gplay"), ""),
     "alfacat": ((11, 31, 29), (234, 250, 247), (45, 212, 191), ("Alfa", "Cat"), "Markets without the noise", "alfacat", ("b_appstore", "b_gplay"), "Not investment advice"),
     "papagaio": ((14, 26, 20), (242, 245, 240), (52, 209, 123), ("Papa", "Gaio"), "Portuguese, the Portugal way", "papagaio", ("b_appstore", "b_gplay"), ""),
     "bulldozer": ((26, 19, 0), (255, 246, 224), (255, 176, 0), ("BullDozer", " Stats"), "The world in numbers, sourced", "bulldozer", ("b_appstore", "b_gplay"), ""),
     "lunario": ((11, 20, 38), (232, 228, 216), (201, 162, 74), ("Lunario", " Duo"), "Star atlas & birth chart, offline", "lunario", ("b_appstore",), "")}
BG, INK, ACC, NAME, TAG, SLUG, BADGES, FOOT = B[brand]; W, Hh = 1080, 1920
TAG = os.environ.get("TAGLINE", TAG)  # end-card tagline override
STUDIO = os.environ.get("STUDIO", "")  # any value: add the "Azenha.AI · Made in Madeira" strip to the end card
CARD = os.environ.get("CARD", "")  # path of a ready end card (e.g. the official one) used instead of the drawn one
EXTRA = os.environ.get("EXTRA", "")  # silent on-screen captions: "TEXT@start-end;TEXT@start-end"
NOTE = os.environ.get("NOTE", "")  # second on-screen line under the disclaimer, e.g. data date and source
T = os.path.splitext(out)[0] + "_tmp"; os.makedirs(T, exist_ok=True)
URL = f"https://azenha.ai/{SLUG}/?utm_source=video&utm_medium=qr&utm_campaign={camp}"

# ---- words
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-ar", "16000", "-ac", "1", f"{T}/a.wav"], check=True)
a, _ = sf.read(f"{T}/a.wav", dtype="float32")
words = [w for s in WhisperModel("small.en", compute_type="int8").transcribe(a, word_timestamps=True)[0] for w in s.words]
if os.environ.get("NOCAPS"): words = []  # clips without speech: no captions
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", raw], capture_output=True, text=True).stdout)
# ---- optional exact script: SCRIPT="..." replaces the recognised words, keeping their timing
SCRIPT = os.environ.get("SCRIPT", "")
if SCRIPT:
    class Wd:
        def __init__(s, word, start, end): s.word, s.start, s.end = word, start, end
    toks = SCRIPT.split()
    if len(toks) == len(words): words = [Wd(t, w.start, w.end) for t, w in zip(toks, words)]
    else:  # counts differ: spread the script over the spoken span by word length
        t0 = 0.1 if len(toks) > len(words) else words[0].start; t1 = words[-1].end; tot = sum(len(t) + 1 for t in toks); acc = 0; nw = []
        for t in toks:
            a0 = t0 + (t1 - t0) * acc / tot; acc += len(t) + 1; nw.append(Wd(t, a0, t0 + (t1 - t0) * acc / tot))
        words = nw
    print("script words", len(toks), "recognised", "same" if len(toks) == len(nw if 'nw' in dir() else words) else "")
# ---- caption chunks: up to 3 words, break at punctuation
chunks, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) == 3 or re.search(r"[.?!,:]$", w.word.strip()): chunks.append(cur); cur = []
if cur: chunks.append(cur)
for e in filter(None, EXTRA.split(";")):
    txt, sp_ = e.rsplit("@", 1); a0, a1 = map(float, sp_.split("-")); n = txt.split()
    chunks.append([type("W", (), dict(word=t, start=a0, end=a1 - 0.5))() for t in n])
chunks.sort(key=lambda c: c[0].start); caps = []
for i, ch in enumerate(chunks):
    t0 = max(0, ch[0].start - 0.05); t1 = min(dur, (chunks[i + 1][0].start - 0.05) if i + 1 < len(chunks) else ch[-1].end + 0.5)
    im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F("InterDisplay-Black", 92)
    toks = [w.word.strip().upper() for w in ch]; sp = d.textlength(" ", font=f)
    tw = sum(d.textlength(t, font=f) for t in toks) + sp * (len(toks) - 1)
    while tw > W - 120: f = F("InterDisplay-Black", f.size - 6); sp = d.textlength(" ", font=f); tw = sum(d.textlength(t, font=f) for t in toks) + sp * (len(toks) - 1)
    x = (W - tw) / 2
    for t in toks:
        col = ACC if re.sub(r"\W", "", t).lower() in KEYS else (255, 255, 255)
        d.text((x, 130), t, font=f, fill=col, anchor="lm", stroke_width=10, stroke_fill=(0, 0, 0)); x += d.textlength(t, font=f) + sp
    p = f"{T}/c{i:02d}.png"; im.save(p); caps.append((p, t0, t1))
    print(f"{t0:.2f}-{t1:.2f}", " ".join(toks))
# ---- brand chip (top-left, whole clip)
f = F("Inter-Bold", 38); cw = int(96 + ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(NAME[0] + NAME[1], font=f) + 28)
chip = Image.new("RGBA", (cw, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(chip); d.rounded_rectangle([0, 0, cw - 1, 95], 26, fill=(*[int(c * 0.55) for c in BG], 225))
ic = Image.open(f"{A}/{brand}_icon.png").convert("RGBA").resize((64, 64), Image.LANCZOS); m0 = Image.new("L", (64, 64), 0); ImageDraw.Draw(m0).rounded_rectangle([0, 0, 63, 63], 14, fill=255); chip.paste(ic, (16, 16), m0)
d.text((96, 48), NAME[0], font=f, fill=INK, anchor="lm"); d.text((96 + d.textlength(NAME[0], font=f), 48), NAME[1], font=f, fill=ACC, anchor="lm"); EP = os.environ.get("EP", "")
if EP:  # series plaque under the brand chip, e.g. EP="How the levadas were made · 4/6"
    f2 = F("Inter-SemiBold", 32); w2 = int(d.textlength(EP, font=f2) + 44); big = Image.new("RGBA", (max(cw, w2), 96 + 14 + 60), (0, 0, 0, 0)); big.alpha_composite(chip, (0, 0))
    d2 = ImageDraw.Draw(big); d2.rounded_rectangle([0, 110, w2 - 1, 169], 18, fill=(0, 0, 0, 170)); d2.text((22, 140), EP, font=f2, fill=(255, 255, 255), anchor="lm"); chip = big
chip.save(f"{T}/chip.png")
# ---- end card: icon, name, tagline, QR, store badges, url
ec = Image.new("RGB", (W, Hh), BG); d = ImageDraw.Draw(ec)
ic = Image.open(f"{A}/{brand}_icon.png").convert("RGBA").resize((220, 220), Image.LANCZOS); m = Image.new("L", (220, 220), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 219, 219], 48, fill=255); ec.paste(ic, (430, 250), m)
f = F("InterDisplay-Black", 112); n1, n2 = NAME; x = (W - d.textlength(n1 + n2, font=f)) / 2
d.text((x, 570), n1, font=f, fill=INK, anchor="lm"); d.text((x + d.textlength(n1, font=f), 570), n2, font=f, fill=ACC, anchor="lm")
ft = F("Inter-SemiBold", 44)
while d.textlength(TAG, font=ft) > W - 120: ft = F("Inter-SemiBold", ft.size - 1)
d.text((540, 672), TAG, font=ft, fill=INK, anchor="mm")
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=2); qr.add_data(URL); qr.make(fit=True)
q = qr.make_image(fill_color=tuple(int(c * 0.7) for c in BG), back_color=(245, 242, 234)).convert("RGB").resize((460, 460), Image.NEAREST)
d.rounded_rectangle([290, 770, 790, 1270], 36, fill=(245, 242, 234)); ec.paste(q, (310, 790))
d.text((540, 1318), "Scan to open", font=F("Inter-SemiBold", 38), fill=ACC, anchor="mm")
bs = [Image.open(f"{A}/{b}.png").convert("RGBA") for b in BADGES]; bh = 110; bs = [b.resize((int(b.width * bh / b.height), bh), Image.LANCZOS) for b in bs]
x = (W - sum(b.width for b in bs) - 30 * (len(bs) - 1)) // 2
for b in bs: ec.paste(b, (x, 1400), b); x += b.width + 30
d.text((540, 1590), f"azenha.ai/{SLUG}", font=F("Inter-Bold", 52), fill=ACC, anchor="mm")
if FOOT: d.text((540, 1680), FOOT, font=F("Inter-SemiBold", 38), fill=INK, anchor="mm")
if STUDIO:
    d.line([(140, 1722), (940, 1722)], fill=tuple(min(255, c + 40) for c in BG), width=2)
    lg = Image.open(f"{A}/studio_icon.png").convert("RGBA").resize((88, 88), Image.LANCZOS); f1 = F("Inter-Bold", 42); f2 = F("Inter-SemiBold", 36)
    tw = max(d.textlength("Azenha.AI", font=f1), d.textlength("Made in Madeira", font=f2)); x0 = (W - (88 + 26 + tw)) / 2
    ec.paste(lg, (int(x0), 1754), lg); d.text((x0 + 114, 1776), "Azenha", font=f1, fill=INK, anchor="lm"); d.text((x0 + 114 + d.textlength("Azenha", font=f1), 1776), ".AI", font=f1, fill=(201, 162, 39), anchor="lm")
    d.text((x0 + 114, 1824), "Made in Madeira", font=f2, fill=(214, 222, 212), anchor="lm")
if CARD: ec = Image.open(CARD).convert("RGB").resize((W, Hh), Image.LANCZOS)
ec.save(f"{T}/end.png")
# ---- compose
END = 3.5; XF = 0.4; inp = ["-i", raw, "-loop", "1", "-framerate", "30", "-t", f"{END + XF:.2f}", "-i", f"{T}/end.png", "-i", f"{T}/chip.png"]
if FOOT or NOTE:
    fo = Image.new("RGBA", (W, 110), (0, 0, 0, 0)); df = ImageDraw.Draw(fo)
    if FOOT: df.text((540, 30), FOOT, font=F("Inter-SemiBold", 34), fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    if NOTE:
        fn = F("Inter-Medium", 26)
        while df.textlength(NOTE, font=fn) > W - 80: fn = F("Inter-Medium", fn.size - 1)
        df.text((540, 80 if FOOT else 40), NOTE, font=fn, fill=(235, 235, 235), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    fo.save(f"{T}/foot.png")
for p, _, _ in caps: inp += ["-i", p]
fc = [f"[0:v]fps=30,scale={W}:{Hh}:flags=lanczos,setsar=1[b0]", "[b0][2:v]overlay=40:70[b1]"]; prev = "[b1]"
for i, (_, t0, t1) in enumerate(caps):
    fc.append(f"{prev}[{i + 3}:v]overlay=0:1290:enable='between(t,{t0:.2f},{t1:.2f})'[k{i}]"); prev = f"[k{i}]"
if FOOT or NOTE:
    inp += ["-i", f"{T}/foot.png"]; fc.append(f"{prev}[{len(caps) + 3}:v]overlay=0:1560[kf]"); prev = "[kf]"
fc.append(f"[1:v]fps=30,format=yuv420p,setsar=1[e];{prev}format=yuv420p[m];[m][e]xfade=transition=fade:duration={XF}:offset={dur - XF:.2f}[v]")
fc.append(f"[0:a]afade=t=out:st={dur - 0.3:.2f}:d=0.3,apad=pad_dur={END:.2f},loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[au]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-t", f"{dur + END:.2f}",
                "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print("OK", out, URL)
