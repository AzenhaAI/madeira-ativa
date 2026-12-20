#!/usr/bin/env python3
"""Finish a character clip: word-timed two-colour captions + end card (name, QR code, store badges).
Usage: finish.py <raw.mp4> <out.mp4> <utm_campaign> [KEY,WORDS,TO,HIGHLIGHT]
Needs: ffmpeg, Pillow, qrcode, faster-whisper, soundfile, Inter fonts."""
import os, sys, subprocess, re
from PIL import Image, ImageDraw, ImageFont
import qrcode, soundfile as sf
from faster_whisper import WhisperModel

H = os.path.dirname(os.path.abspath(__file__)); A = f"{H}/../weekly/assets"; FD = "/usr/share/fonts/opentype/inter/"
F = lambda n, s: ImageFont.truetype(FD + n + ".otf", s)
raw, out, camp = sys.argv[1:4]; KEYS = {k.lower() for k in (sys.argv[4].split(",") if len(sys.argv) > 4 else [])}
W, Hh = 1080, 1920; BG = (31, 77, 50); INK = (245, 242, 234); ACC = (255, 210, 41)
T = os.path.splitext(out)[0] + "_tmp"; os.makedirs(T, exist_ok=True)
URL = f"https://azenha.ai/ativa/?utm_source=video&utm_medium=qr&utm_campaign={camp}"

# ---- words
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-ar", "16000", "-ac", "1", f"{T}/a.wav"], check=True)
a, _ = sf.read(f"{T}/a.wav", dtype="float32")
words = [w for s in WhisperModel("small.en", compute_type="int8").transcribe(a, word_timestamps=True)[0] for w in s.words]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", raw], capture_output=True, text=True).stdout)
# ---- caption chunks: up to 3 words, break at punctuation
chunks, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) == 3 or re.search(r"[.?!,:]$", w.word.strip()): chunks.append(cur); cur = []
if cur: chunks.append(cur)
caps = []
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
chip = Image.new("RGBA", (430, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(chip); d.rounded_rectangle([0, 0, 429, 95], 26, fill=(16, 40, 28, 215))
ic = Image.open(f"{A}/ativa_icon.png").convert("RGBA").resize((64, 64), Image.LANCZOS); chip.alpha_composite(ic, (16, 16))
f = F("Inter-Bold", 38); d.text((96, 48), "Madeira ", font=f, fill=INK, anchor="lm"); d.text((96 + d.textlength("Madeira ", font=f), 48), "Ativa", font=f, fill=ACC, anchor="lm"); chip.save(f"{T}/chip.png")
# ---- end card: icon, name, tagline, QR, store badges, url
ec = Image.new("RGB", (W, Hh), BG); d = ImageDraw.Draw(ec)
ic = Image.open(f"{A}/ativa_icon.png").convert("RGBA").resize((220, 220), Image.LANCZOS); m = Image.new("L", (220, 220), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 219, 219], 48, fill=255); ec.paste(ic, (430, 250), m)
f = F("InterDisplay-Black", 112); n1, n2 = "Madeira ", "Ativa"; x = (W - d.textlength(n1 + n2, font=f)) / 2
d.text((x, 570), n1, font=f, fill=INK, anchor="lm"); d.text((x + d.textlength(n1, font=f), 570), n2, font=f, fill=ACC, anchor="lm")
d.text((540, 672), "Every official trail. Live status.", font=F("Inter-SemiBold", 44), fill=INK, anchor="mm")
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=2); qr.add_data(URL); qr.make(fit=True)
q = qr.make_image(fill_color=(22, 56, 42), back_color=(245, 242, 234)).convert("RGB").resize((460, 460), Image.NEAREST)
d.rounded_rectangle([290, 770, 790, 1270], 36, fill=INK); ec.paste(q, (310, 790))
d.text((540, 1318), "Scan to open", font=F("Inter-SemiBold", 38), fill=ACC, anchor="mm")
bs = [Image.open(f"{A}/{b}.png").convert("RGBA") for b in ("b_appstore", "b_gplay")]; bh = 110; bs = [b.resize((int(b.width * bh / b.height), bh), Image.LANCZOS) for b in bs]
x = (W - sum(b.width for b in bs) - 30) // 2
for b in bs: ec.paste(b, (x, 1400), b); x += b.width + 30
d.text((540, 1590), "azenha.ai/ativa", font=F("Inter-Bold", 52), fill=ACC, anchor="mm"); ec.save(f"{T}/end.png")
# ---- compose
END = 3.5; XF = 0.4; inp = ["-i", raw, "-loop", "1", "-framerate", "30", "-t", f"{END + XF:.2f}", "-i", f"{T}/end.png", "-i", f"{T}/chip.png"]
for p, _, _ in caps: inp += ["-i", p]
fc = [f"[0:v]fps=30,scale={W}:{Hh}:flags=lanczos,setsar=1[b0]", "[b0][2:v]overlay=40:70[b1]"]; prev = "[b1]"
for i, (_, t0, t1) in enumerate(caps):
    fc.append(f"{prev}[{i + 3}:v]overlay=0:1290:enable='between(t,{t0:.2f},{t1:.2f})'[k{i}]"); prev = f"[k{i}]"
fc.append(f"[1:v]fps=30,format=yuv420p,setsar=1[e];{prev}format=yuv420p[m];[m][e]xfade=transition=fade:duration={XF}:offset={dur - XF:.2f}[v]")
fc.append(f"[0:a]afade=t=out:st={dur - 0.3:.2f}:d=0.3,apad=pad_dur={END:.2f},loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[au]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-t", f"{dur + END:.2f}",
                "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print("OK", out, URL)
