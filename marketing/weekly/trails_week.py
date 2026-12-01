#!/usr/bin/env python3
"""«Trails this week» — a weekly 9:16 short (about 16 s, music only) from Madeira Ativa's live trail status, in EN/PT/DE/RU.
Reads https://azenha.ai/ativa/trails_status.json, saves a snapshot, compares with the previous snapshot and renders:
  1) counts open / partial / closed, 2) what changed since last week (first edition: the list of closed trails), 3) «check before you go».
Needs: python3, Pillow, ffmpeg, node + playwright (Chromium), Inter fonts. Usage: trails_week.py [--date YYYY-MM-DD] [--no-video]"""
import base64, datetime, json, os, subprocess, sys, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); A = f"{H}/assets"; SNAP = f"{H}/snapshots"; OUT = f"{H}/out"; os.makedirs(SNAP, exist_ok=True); os.makedirs(OUT, exist_ok=True)
URL = "https://azenha.ai/ativa/trails_status.json"; FD = "/usr/share/fonts/opentype/inter/"; LANGS = ["en", "pt", "de", "ru"]
today = sys.argv[sys.argv.index("--date") + 1] if "--date" in sys.argv else datetime.date.today().isoformat()
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (Azenha weekly)"}); data = json.load(urllib.request.urlopen(req, timeout=60))
json.dump(data, open(f"{SNAP}/{today}.json", "w"), ensure_ascii=False, indent=1)
prev = sorted(f for f in os.listdir(SNAP) if f.endswith(".json") and f[:-5] < today)
old = json.load(open(f"{SNAP}/{prev[-1]}")) if prev else None
def st(d): return {(t["code"], t["island"]): t["status"] for t in d["trails"]}

now = st(data); changes = []
if old:
    o = st(old)
    for k, v in sorted(now.items()):
        if k in o and o[k] != v: changes.append((k[0], o[k], v))
C = data["counts"]
# The status list omits a few entries (e.g. the PR 21 <-> PR 22 link); fill them from levadas.json so the chips add up to the counts.
try:
    lv = json.load(urllib.request.urlopen(urllib.request.Request("https://azenha.ai/ativa/levadas.json", headers={"User-Agent": "Mozilla/5.0 (Azenha weekly)"}), timeout=60))["levadas"]
    have = {(t["code"], t["island"]) for t in data["trails"]}
    extra = [{"code": t["code"], "island": t["island"], "status": t["status"]} for t in lv if (t["code"], t["island"]) not in have]
except Exception: extra = []
ALL = data["trails"] + extra
def lab(t): return t["code"].replace(" <-> ", "↔").replace("PR 21↔PR 22", "PR 21↔22") + (" · Porto Santo" if t["island"] == "Porto Santo" else "")
def key(t):
    import re as _re; m = _re.findall(r"[\d.]+", t["code"]); return (t["island"] != "Madeira", [float(x) for x in m[0].split(".") if x] if m else [0], t["code"])
closed = [lab(t) for t in sorted((t for t in ALL if t["status"] == "closed"), key=key)]
T = {"en": {"k": "MADEIRA TRAILS THIS WEEK", "o": "open", "p": "partly open", "c": "closed", "of": "of {} official trails", "ch": "Changed since last week", "none": "No changes since last week",
            "cl": "Closed right now", "go": "Status changes after storms and landslides. Check on the day you walk.", "src": "IFCN · source updated {} · Madeira Ativa", "st": {"open": "open", "closed": "closed", "partial": "partly open"}},
     "pt": {"k": "PERCURSOS DA MADEIRA ESTA SEMANA", "o": "abertos", "p": "parcialmente abertos", "c": "fechados", "of": "de {} percursos oficiais", "ch": "Mudou desde a semana passada", "none": "Sem mudanças desde a semana passada",
            "cl": "Fechados neste momento", "go": "O estado muda depois de tempestades e derrocadas. Confirme no dia.", "src": "IFCN · fonte atualizada a {} · Madeira Ativa", "st": {"open": "aberto", "closed": "fechado", "partial": "parcial"}},
     "de": {"k": "MADEIRAS WEGE DIESE WOCHE", "o": "offen", "p": "teilweise offen", "c": "gesperrt", "of": "von {} offiziellen Wegen", "ch": "Geändert seit letzter Woche", "none": "Keine Änderungen seit letzter Woche",
            "cl": "Derzeit gesperrt", "go": "Der Status ändert sich nach Stürmen und Erdrutschen. Prüfe am Tag selbst.", "src": "IFCN · Quelle aktualisiert {} · Madeira Ativa", "st": {"open": "offen", "closed": "gesperrt", "partial": "teilweise"}},
     "ru": {"k": "ТРОПЫ МАДЕЙРЫ НА ЭТОЙ НЕДЕЛЕ", "o": "открыто", "p": "частично", "c": "закрыто", "of": "из {} официальных троп", "ch": "Изменилось за неделю", "none": "За неделю без изменений",
            "cl": "Закрыты сейчас", "go": "Статус меняется после штормов и оползней. Проверяй в день похода.", "src": "IFCN · источник обновлён {} · Madeira Ativa", "st": {"open": "открыта", "closed": "закрыта", "partial": "частично"}}}
def b64(p): return base64.b64encode(open(p, "rb").read()).decode()
CSS = f"""@font-face{{font-family:I;font-weight:500;src:url(file://{FD}Inter-Medium.otf)}} @font-face{{font-family:I;font-weight:700;src:url(file://{FD}Inter-Bold.otf)}} @font-face{{font-family:D;font-weight:900;src:url(file://{FD}InterDisplay-Black.otf)}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;background:transparent;font-family:I;color:#f5f2ea}}
.brand{{position:absolute;left:44px;top:138px;display:flex;align-items:center;gap:16px;background:rgba(8,20,14,.62);padding:10px 22px 10px 12px;border-radius:20px}} .brand img{{width:60px;height:60px;border-radius:14px}} .brand span{{font-family:D;font-weight:900;font-size:40px}} .brand i{{font-style:normal;color:#ffd229}}
.card{{position:absolute;left:56px;width:968px;top:250px;background:rgba(8,20,14,.72);border-radius:34px;padding:44px 48px 48px;border:1px solid rgba(255,255,255,.12)}}
.k{{font-weight:700;font-size:30px;letter-spacing:.12em;color:#ffd229;margin-bottom:8px}} .d{{font-weight:500;font-size:34px;opacity:.85;margin-bottom:26px}}
.row{{display:flex;align-items:baseline;gap:22px;margin:10px 0}} .row b{{font-family:D;font-weight:900;font-size:150px;line-height:1}} .row span{{font-weight:700;font-size:52px}}
.of{{font-weight:500;font-size:36px;opacity:.85;margin-top:14px}} .h{{font-family:D;font-weight:900;font-size:64px;margin-bottom:24px}}
.chips{{display:flex;flex-wrap:wrap;gap:14px}} .chip{{font-weight:700;font-size:40px;padding:10px 22px;border-radius:16px;background:rgba(214,69,69,.9)}}
.ch{{font-weight:700;font-size:42px;margin:12px 0}} .go{{font-weight:700;font-size:46px;line-height:1.3}} .u{{margin-top:30px;font-family:D;font-weight:900;font-size:64px;color:#ffd229}}
.src{{position:absolute;left:56px;top:1520px;font-weight:500;font-size:26px;background:rgba(8,20,14,.7);padding:8px 16px;border-radius:12px}}"""
def page(lg, n):
    t = T[lg]; dt = datetime.date.fromisoformat(today).strftime("%d.%m.%Y")
    head = f'<div class="brand"><img src="data:image/png;base64,{b64(f"{A}/ativa_icon.png")}"><span>Madeira <i>Ativa</i></span></div>'
    if n == 1:
        body = (f'<div class="k">{t["k"]}</div><div class="d">{dt}</div><div class="row"><b style="color:#7be3a3">{C["open"]}</b><span>{t["o"]}</span></div>'
                f'<div class="row"><b style="color:#ffd229">{C["partial"]}</b><span>{t["p"]}</span></div><div class="row"><b style="color:#ff8a80">{C["closed"]}</b><span>{t["c"]}</span></div><div class="of">{t["of"].format(data["total"])}</div>')
    elif n == 2:
        if old and changes: body = f'<div class="h">{t["ch"]}</div>' + "".join(f'<div class="ch">{c} · {t["st"][a]} → {t["st"][b]}</div>' for c, a, b in changes[:10])
        elif old: body = f'<div class="h">{t["none"]}</div><div class="h" style="font-size:44px;margin-top:20px">{t["cl"]}</div><div class="chips">' + "".join(f'<span class="chip">{c}</span>' for c in closed) + "</div>"
        else: body = f'<div class="h">{t["cl"]}</div><div class="chips">' + "".join(f'<span class="chip">{c}</span>' for c in closed) + "</div>"
    else:
        body = f'<div class="go">{t["go"]}</div><div class="u">azenha.ai/ativa</div>'
    return f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{head}<div class="card">{body}</div><div class="src">{t["src"].format(data["source_updated"])}</div></body></html>'
pages = {f"{lg}_{n}": page(lg, n) for lg in LANGS for n in (1, 2, 3)}
json.dump(pages, open(f"{OUT}/pages.json", "w"))
open(f"{OUT}/r.js", "w").write("""const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const pages = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3]; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [k, html] of Object.entries(pages)) { fs.writeFileSync(out + '/_p.html', html); await p.goto('file://' + out + '/_p.html'); await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => Math.round(document.querySelector('.card').getBoundingClientRect().bottom)); if (r > 1500) console.log('OVERFLOW', k, r);
    await p.screenshot({ path: out + '/' + k + '.png', omitBackground: true }); } await b.close(); })();""")
subprocess.run(["node", f"{OUT}/r.js", f"{OUT}/pages.json", OUT], check=True)
summary = {"date": today, "counts": C, "closed": closed, "changes": changes, "previous": prev[-1][:-5] if prev else None, "source_updated": data["source_updated"]}
json.dump(summary, open(f"{OUT}/summary_{today}.json", "w"), indent=1); print(json.dumps(summary))
if "--no-video" in sys.argv: sys.exit()
bg = f"{OUT}/bg.mp4"
if not os.path.exists(bg):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "color=c=0x1f4d32:s=1080x1920:r=30:d=17", "-vf",
                    "geq=r='clip(31+14*sin((X+T*40)/140)*sin((Y-T*30)/180),0,255)':g='clip(77+22*sin((X+T*40)/140)*sin((Y-T*30)/180),0,255)':b='clip(50+16*sin((X+T*40)/140)*sin((Y-T*30)/180),0,255)',format=yuv420p",
                    "-c:v", "libx264", "-crf", "20", bg], check=True)
D = [5.0, 5.5, 4.5]; t0 = [0.2, 5.2, 10.7]; T_ = 15.4
for lg in LANGS:
    o = f"{OUT}/trails_week_{today}_{lg}_1080x1920.mp4"; fc = []; inp = ["-i", bg]
    for i in range(3): inp += ["-loop", "1", "-framerate", "30", "-t", f"{D[i]:.2f}", "-i", f"{OUT}/{lg}_{i + 1}.png"]
    prev_ = "[0:v]"
    for i in range(3):
        fc.append(f"[{i + 1}:v]format=rgba,fade=t=in:st=0:d=0.35:alpha=1,fade=t=out:st={D[i] - 0.35:.2f}:d=0.35:alpha=1,setpts=PTS+{t0[i]:.2f}/TB[o{i}];{prev_}[o{i}]overlay=eof_action=pass:enable='between(t,{t0[i]:.2f},{t0[i] + D[i]:.2f})'[v{i}]"); prev_ = f"[v{i}]"
    fc.append(f"[4:a]atrim=40:{40 + T_:.2f},asetpts=N/SR/TB,afade=t=in:d=0.4,afade=t=out:st={T_ - 1.6:.2f}:d=1.6,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,aformat=channel_layouts=stereo[au]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inp, "-i", f"{A}/calm_game.mp3", "-filter_complex", ";".join(fc), "-map", prev_, "-map", "[au]", "-t", f"{T_:.2f}",
                    "-c:v", "libx264", "-crf", "23", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", o], check=True)
    print(os.path.basename(o), flush=True)
