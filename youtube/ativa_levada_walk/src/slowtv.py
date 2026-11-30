#!/usr/bin/env python3
"""Slow-TV walk on the Levada da Serra do Faial: 16:9, vertical footage on a blurred fill, 0.6x interpolated slow motion,
CC0 music, short captions, Madeira Ativa info card at the end."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H); RAW = f"{SP}/icloud/raw"
OUT = f"{H}/slow"; os.makedirs(OUT, exist_ok=True)
SPEED, XF, END, FW, FH = 0.6, 1.2, 20.0, 1920, 1080
GW = 608  # foreground width (9:16 at 1080 high)
FD = "/usr/share/fonts/opentype/inter/"; F = lambda n, s: ImageFont.truetype(FD + n + ".otf", s)
BG, CR, AC = (31, 77, 50), (245, 242, 234), (255, 210, 41)
plan = [w for w in json.load(open(f"{H}/slow_plan.json")) if not (w["src"] == "09_IMG_3596.MOV" and w["t0"] < 20)]


def run(*a): subprocess.run(list(a), check=True)


def seg(i, w):
    o = f"{OUT}/seg_{i:02d}.mp4"
    if os.path.exists(o): return o
    src = f"{RAW}/{w['src']}"; trf = f"{OUT}/seg_{i:02d}.trf"
    base = f"scale={GW}:1080:flags=lanczos"
    run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(w["t0"]), "-t", str(w["dur"]), "-i", src, "-vf", f"{base},vidstabdetect=shakiness=6:accuracy=12:result={trf}", "-f", "null", "-")
    d = w["dur"] / SPEED
    vf = (f"{base},vidstabtransform=input={trf}:smoothing=25:zoom=4:optzoom=0:interpol=bicubic,unsharp=5:5:0.4,"
          f"setpts=PTS/{SPEED},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,trim=duration={d:.3f},setpts=PTS-STARTPTS,"
          f"split[f][b];[b]scale=192:-2,crop=192:108,gblur=sigma=6,scale={FW}:{FH},eq=brightness=-0.12:saturation=0.8[bb];[bb][f]overlay=(W-w)/2:0,format=yuv420p")
    run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(w["t0"]), "-t", str(w["dur"]), "-i", src, "-an", "-filter_complex", vf,
        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-r", "30", o)
    print("seg", i, w["src"], flush=True); return o


def endcard(still):
    p = f"{OUT}/endcard.png"
    im = Image.open(still).convert("RGB").resize((FW, FH)).filter(ImageFilter.GaussianBlur(28))
    im = Image.blend(im, Image.new("RGB", (FW, FH), BG), 0.78); d = ImageDraw.Draw(im)
    ic = Image.open(f"{SP}/icons/ativa.png").convert("RGBA").resize((150, 150), Image.LANCZOS)
    m = Image.new("L", (150, 150), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 149, 149], 34, fill=255)
    ic.putalpha(Image.fromarray((np.asarray(m) * (np.asarray(ic.getchannel("A")) / 255)).astype("uint8"))); im.paste(ic, (160, 170), ic)
    f = F("InterDisplay-Black", 92); d.text((350, 245), "Madeira ", font=f, fill=CR, anchor="lm"); d.text((350 + d.textlength("Madeira ", font=f), 245), "Ativa", font=f, fill=AC, anchor="lm")
    d.text((162, 380), "The island's trails, today. A free app.", font=F("Inter-SemiBold", 44), fill=CR, anchor="ls")
    items = ["44 official trails with today's status", "IPMA weather warnings", "Buses to the trailheads", "Events across the island", "Ships in Funchal and live webcams"]
    y = 480
    for t in items:
        d.ellipse([166, y - 26, 190, y - 2], fill=AC); d.text((214, y), t, font=F("Inter-Medium", 42), fill=CR, anchor="ls"); y += 74
    d.text((162, y + 40), "Filmed on an unclassified levada path. Madeira Ativa tracks the 44 official trails.", font=F("Inter-Regular", 32), fill=(214, 220, 210), anchor="ls")
    bs = [Image.open(f"{SP}/badges/b_appstore.png").convert("RGBA"), Image.open(f"{SP}/badges/b_gplay.png").convert("RGBA")]
    bs = [b.resize((round(b.size[0] * 96 / b.size[1]), 96), Image.LANCZOS) for b in bs]; x = 162
    for b in bs: im.paste(b, (x, 930), b); x += b.size[0] + 26
    d.text((x + 30, 978), "azenha.ai/ativa", font=F("Inter-Bold", 50), fill=AC, anchor="lm")
    im.save(p); return p


def ass(path, T, closed_t):
    def tc(x): h, r = divmod(max(0, x), 3600); m, s = divmod(r, 60); return f"{int(h)}:{int(m):02d}:{s:05.2f}"
    st = ("Style: T,Inter SemiBold,46,&H00EAF2F5,&H0,&H00000000,&H64000000,0,0,0,0,100,100,0.5,0,1,0,2,1,90,90,80,1\n"
          "Style: S,Inter,32,&H00D2DCD6,&H0,&H00000000,&H64000000,0,0,0,0,100,100,0.5,0,1,0,2,1,90,90,40,1\n")
    ev = [(1.5, 9.5, "T", "A levada in the east of Madeira"), (1.5, 9.5, "S", "about 850 m · 29 Nov 2026 · no talking"),
          (closed_t + 1.0, closed_t + 8.0, "S", "PR 10 Levada do Furado starts here. It was officially closed.")]
    with open(path, "w") as f:
        f.write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {FW}\nPlayResY: {FH}\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n{st}\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        for a, b, s, t in ev: f.write(f"Dialogue: 0,{tc(a)},{tc(b)},{s},,0,0,0,,{{\\fad(900,900)}}{t}\n")


segs = [seg(i, w) for i, w in enumerate(plan)]
durs = [w["dur"] / SPEED for w in plan]
# chain crossfades
offs, acc = [], durs[0]
for d in durs[1:]: offs.append(acc - XF); acc += d - XF
T_foot = acc
closed_i = next(i for i, w in enumerate(plan) if w["src"] == "10_IMG_3597.MOV"); closed_t = 0 if closed_i == 0 else offs[closed_i - 1]
last = f"{OUT}/last.png"; run("ffmpeg", "-loglevel", "error", "-y", "-sseof", "-1", "-i", segs[-1], "-frames:v", "1", last)
card = endcard(last); T = T_foot - XF + END
inp = sum([["-i", s] for s in segs], []) + ["-loop", "1", "-t", str(END), "-i", card]
fc, prev = [], "[0:v]"
for k in range(1, len(segs) + 1):
    o = offs[k - 1] if k < len(segs) else T_foot - XF
    lab = f"[x{k}]"; src = f"[{k}:v]" if k < len(segs) else f"[{k}:v]fps=30,format=yuv420p,setsar=1[c];[c]"
    if k < len(segs): fc.append(f"{prev}{src}xfade=transition=fade:duration={XF}:offset={o:.3f}{lab}")
    else: fc.append(f"[{k}:v]fps=30,format=yuv420p,setsar=1,settb=1/15360[c];{prev}[c]xfade=transition=fade:duration={XF}:offset={o:.3f}{lab}")
    prev = lab
ap = f"{OUT}/captions.ass"; ass(ap, T, closed_t)
fc.append(f"{prev}ass={ap}:fontsdir={FD},fade=t=out:st={T-1.5:.2f}:d=1.5[v]")
# music: calm_game then cottagecore, crossfaded, faded out at the end
M = f"{H}/music"; ni = len(segs) + 1
fc.append(f"[{ni}:a]aresample=48000[m1];[{ni+1}:a]silenceremove=start_periods=1:start_threshold=-50dB,aresample=48000[m2];"
          f"[m1][m2]acrossfade=d=5:c1=tri:c2=tri,atrim=0:{T:.3f},afade=t=in:d=2,afade=t=out:st={T-6:.2f}:d=6,loudnorm=I=-16:TP=-1.5:LRA=7,aformat=channel_layouts=stereo[a]")
run("ffmpeg", "-loglevel", "error", "-y", *inp, "-i", f"{M}/calm_game.mp3", "-i", f"{M}/cottagecore.mp3", "-filter_complex", ";".join(fc),
    "-map", "[v]", "-map", "[a]", "-t", f"{T:.3f}", "-c:v", "libx264", "-crf", "20", "-maxrate", "10M", "-bufsize", "20M", "-preset", "medium", "-profile:v", "high",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/ativa_levada_serra_slow_walk_1920x1080.mp4")
print("done", f"{T:.1f}s", "closed at", f"{closed_t:.1f}")
