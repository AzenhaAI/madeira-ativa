#!/usr/bin/env python3
"""Micro-shorts (one fact, ~11 s) and true/false quests (~12 s) from the PR 23 vertical slow-motion segments. EN/PT/DE/RU, music only.
Usage: cuts.py [--preview]"""
import base64, json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H); OUT = f"{H}/cuts"; os.makedirs(OUT, exist_ok=True)
D = json.load(open(f"{H}/cuts.json")); LANGS = ["en", "pt", "de", "ru"]; FD = "/usr/share/fonts/opentype/inter/"; END = 2.6; XF = 0.6
def icon(n, size=52):
    s = open(f"{H}/icons/{n}.svg").read(); s = s[s.index("<svg"):]
    return s.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"').replace("currentColor", "#ffd229")
CSS = f"""
@font-face{{font-family:I;font-weight:500;src:url(file://{FD}Inter-Medium.otf)}} @font-face{{font-family:I;font-weight:700;src:url(file://{FD}Inter-Bold.otf)}}
@font-face{{font-family:D;font-weight:900;src:url(file://{FD}InterDisplay-Black.otf)}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;background:transparent;font-family:I;color:#f5f2ea}}
.card{{position:absolute;left:56px;top:250px;width:968px;background:rgba(10,26,18,.64);border-radius:34px;padding:44px 48px 48px;border:1px solid rgba(245,242,234,.12)}}
.card.st{{background:rgba(22,56,42,.88);border:1px solid rgba(201,162,39,.5)}} .card.st .k{{color:#C9A227}}
.row{{display:flex;align-items:center;gap:22px;margin-bottom:22px}} .ic{{width:92px;height:92px;border-radius:50%;border:3px solid #ffd229;display:flex;align-items:center;justify-content:center;flex:none}}
.k{{font-weight:700;font-size:30px;letter-spacing:.13em;color:#ffd229;text-transform:uppercase}}
.h{{font-family:D;font-weight:900;font-size:74px;line-height:1.06}} .b{{font-weight:500;font-size:46px;line-height:1.32;color:#eef0e6;margin-top:22px}}
.pill{{display:inline-block;color:#fff;font-family:D;font-weight:900;font-size:64px;letter-spacing:.06em;padding:8px 36px 12px;border-radius:22px}}
.brand{{position:absolute;left:60px;top:150px;display:flex;align-items:center;gap:16px;opacity:.9}}
.brand img{{width:60px;height:60px;border-radius:14px}} .brand span{{font-family:D;font-weight:900;font-size:40px;text-shadow:0 2px 12px rgba(0,0,0,.6)}} .brand i{{font-style:normal;color:#ffd229}}
.bar{{position:absolute;left:56px;top:1560px;width:968px;height:14px;border-radius:7px;background:rgba(245,242,234,.3)}}
"""
def page(b): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{b}</body></html>"
pages = {}; jobs = []
for lg in LANGS:
    ui = D["ui"][lg]
    for f in D["facts"]:
        q, a = f[lg]; st = " st" if f.get("studio") else ""
        pages[f"{f['id']}_{lg}_q"] = page(f'<div class="card{st}"><div class="row"><div class="ic">{icon(f["icon"])}</div><div class="k">{ui["q"]}</div></div><div class="h">{q}</div></div>')
        pages[f"{f['id']}_{lg}_a"] = page(f'<div class="card{st}"><div class="row"><div class="ic">{icon(f["icon"])}</div><div class="k">{ui["q"]}</div></div><div class="h">{q}</div><div class="b">{a}</div></div>')
        jobs.append((f["id"], lg, f["seg"], 2.6, "endstudio" if f.get("studio") else "endcard", f"fact_{f['id']}_{lg}_1080x1920.mp4"))
    for t in D["tf"]:
        s, a = t[lg]; col = "#2f9e5c" if t["ans"] else "#d64545"; word = ui["true"] if t["ans"] else ui["false"]
        pages[f"{t['id']}_{lg}_q"] = page(f'<div class="card"><div class="row"><div class="k" style="font-size:38px">{ui["tf"]}</div></div><div class="h">{s}</div></div>')
        pages[f"{t['id']}_{lg}_a"] = page(f'<div class="card"><div class="row"><span class="pill" style="background:{col}">{word}</span></div><div class="h" style="font-size:60px">{s}</div><div class="b">{a}</div></div>')
        jobs.append((t["id"], lg, t["seg"], 4.2, "endcard", f"quest_{t['id']}_{lg}_1080x1920.mp4"))
ib = base64.b64encode(open(f"{SP}/icons/ativa.png", "rb").read()).decode()
pages["brand"] = page(f'<div class="brand"><img src="data:image/png;base64,{ib}"><span>Madeira <i>Ativa</i></span></div>')
json.dump(pages, open(f"{OUT}/pages.json", "w"))
js = open(f"{SP}/levserra/facts/render.js").read().replace("width: 1920, height: 1080", "width: 1080, height: 1920"); open(f"{OUT}/render_v.js", "w").write(js)
subprocess.run(["node", f"{OUT}/render_v.js", f"{OUT}/pages.json", OUT], check=True)
if "--preview" in sys.argv: sys.exit()
for cid, lg, seg, tq, end, name in jobs:
    o = f"{OUT}/{name}"
    if os.path.exists(o): continue
    sp = f"{H}/tall/{seg}.mp4"; sd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sp], capture_output=True, text=True).stdout)
    E0 = sd - XF; T = E0 + END; isq = cid.startswith("tf_")
    fc = [f"[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st={E0 - 0.3:.2f}:d=0.3:alpha=1[br];[0:v][br]overlay=eof_action=pass[v0]",
          f"[3:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st={tq - 0.3:.2f}:d=0.3:alpha=1,setpts=PTS+0.3/TB[q];[v0][q]overlay=eof_action=pass:enable='between(t,0.3,{tq + 0.3:.2f})'[v1]",
          f"[4:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st={E0 - tq - 0.8:.2f}:d=0.3:alpha=1,setpts=PTS+{tq + 0.3:.2f}/TB[a];[v1][a]overlay=eof_action=pass:enable='between(t,{tq + 0.3:.2f},{E0 - 0.2:.2f})'[v2]"]
    last = "[v2]"
    if isq:  # countdown bar while the question is up
        fc.append(f"[v2]drawbox=x=56:y=1560:w=968:h=14:color=white@0.3:t=fill:enable='between(t,0.3,{tq + 0.3:.2f})',drawbox=x=56:y=1560:w='968*(1-(t-0.3)/{tq:.2f})':h=14:color=0xffd229:t=fill:enable='between(t,0.3,{tq + 0.3:.2f})'[v3]"); last = "[v3]"
    fc.append(f"[1:v]fps=30,format=yuv420p,setsar=1,settb=1/15360[c];{last}settb=1/15360[m];[m][c]xfade=transition=fade:duration={XF}:offset={E0:.3f}[v]")
    fc.append(f"[5:a]atrim=8:{8 + T:.3f},asetpts=N/SR/TB,afade=t=in:d=0.4,afade=t=out:st={T - 1.6:.2f}:d=1.6,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,aformat=channel_layouts=stereo[au]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", sp, "-loop", "1", "-t", str(END), "-i", f"{H}/out/{end}.png",
                    "-loop", "1", "-framerate", "30", "-t", f"{E0:.2f}", "-i", f"{OUT}/brand.png", "-loop", "1", "-framerate", "30", "-t", f"{tq:.2f}", "-i", f"{OUT}/{cid}_{lg}_q.png",
                    "-loop", "1", "-framerate", "30", "-t", f"{E0 - tq - 0.5:.2f}", "-i", f"{OUT}/{cid}_{lg}_a.png", "-i", f"{H}/music/calm_game.mp3",
                    "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-t", f"{T:.3f}", "-c:v", "libx264", "-crf", "23", "-maxrate", "6M", "-bufsize", "12M", "-preset", "medium",
                    "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", o], check=True)
    print(name, f"{T:.1f}s", flush=True)
print("CUTSDONE")
