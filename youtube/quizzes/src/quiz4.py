#!/usr/bin/env python3
"""Multiple-choice quiz shorts (9:16, ~13 s, music only) in EN/PT/DE/RU. Every fact is read from the apps' data files at build time.
Formats: PapaGaio Madeiran loanwords; Ativa longer trail / highest trail / shortest walk / how many trails; Madeira vs Portugal (Eurostat); MIUT then and now.
Usage: quiz2.py [--preview] [--only <id>]"""
import base64, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H); OUT = f"{H}/out"; os.makedirs(OUT, exist_ok=True)
A = "/home/user/madeira-ativa/ativa"; FD = "/usr/share/fonts/opentype/inter/"; LANGS = ["en", "pt", "de", "ru"]
TALL = f"{SP}/azenha/tall"; LEV = f"{SP}/levserra/clips"; MUS = f"{SP}/levserra/music"
TQ, TA, END = 6.4, 4.6, 2.6

# Lunario Duo: facts from its own landing page (azenha.ai/lunario, read 1.12.2026).
LQ = {"k": ("LUNARIO DUO SKY QUIZ", "QUIZ DO CÉU · LUNARIO DUO", "HIMMELSQUIZ · LUNARIO DUO", "КВИЗ О НЕБЕ · LUNARIO DUO"), "f": ("SKY FACT", "FACTO DO CÉU", "HIMMELSFAKT", "ФАКТ О НЕБЕ")}
SRC_L = "Lunario Duo · azenha.ai/lunario"
EP = [
 {"id": "lunario_clock_lisbon_1993", "brand": "lunario", "bg": None,
  **{lg: {"kick": LQ["k"][j], "q": ["Born in Lisbon in July 1993. What were the clocks set to?", "Nasceu em Lisboa em julho de 1993. Que hora marcavam os relógios?", "Geboren in Lissabon im Juli 1993. Welche Zeit zeigten die Uhren?", "Рождён в Лиссабоне в июле 1993-го. По какому времени шли часы?"][j],
          "opts": ["UTC+0", "UTC+1", "UTC+2"], "ok": 2, "why": ["Portugal kept Central European time from 1992 to 1996.", "Portugal seguiu a hora da Europa Central de 1992 a 1996.", "Portugal hatte von 1992 bis 1996 mitteleuropäische Zeit.", "С 1992 по 1996 год Португалия жила по центральноевропейскому времени."][j], "src": SRC_L} for j, lg in enumerate(LANGS)}},
 {"id": "lunario_clock_funchal_1993", "brand": "lunario", "bg": None,
  **{lg: {"kick": LQ["k"][j], "q": ["Same month, July 1993, but in Funchal. The clocks?", "O mesmo mês, julho de 1993, mas no Funchal. Os relógios?", "Gleicher Monat, Juli 1993, aber in Funchal. Die Uhren?", "Тот же июль 1993-го, но в Фуншале. Часы?"][j],
          "opts": ["UTC+1", "UTC+2", "UTC+3"], "ok": 0, "why": ["UTC+1: Madeira did not follow the mainland. An hour wrong moves the ascendant by roughly a whole sign.", "UTC+1: a Madeira não acompanhou o continente. Uma hora de erro move o ascendente quase um signo inteiro.", "UTC+1: Madeira folgte dem Festland nicht. Eine Stunde Fehler verschiebt den Aszendenten um fast ein Zeichen.", "UTC+1: Мадейра не перешла вслед за континентом. Ошибка на час сдвигает асцендент почти на целый знак."][j], "src": SRC_L} for j, lg in enumerate(LANGS)}},
 {"id": "lunario_clock_lisbon_1900", "brand": "lunario", "bg": None,
  **{lg: {"kick": LQ["k"][j], "q": ["Lisbon, 1900. What time zone were the clocks on?", "Lisboa, 1900. Em que fuso estavam os relógios?", "Lissabon, 1900. Welche Zeitzone hatten die Uhren?", "Лиссабон, 1900 год. В каком часовом поясе шли часы?"][j],
          "opts": ["UTC+0", "UTC−0:36:45", "UTC+1"], "ok": 1, "why": ["No standard time yet: clocks kept the town's own Sun.", "Ainda não havia hora legal: os relógios seguiam o Sol da cidade.", "Noch keine Normalzeit: Die Uhren folgten der Sonne der Stadt.", "Единого времени ещё не было: часы шли по солнцу своего города."][j], "src": SRC_L} for j, lg in enumerate(LANGS)}},
 {"id": "lunario_two_zodiacs", "brand": "lunario", "bg": None,
  **{lg: {"kick": LQ["k"][j], "q": ["How far apart have the Western and the Indian zodiac drifted?", "Quanto se afastaram o zodíaco ocidental e o indiano?", "Wie weit sind westlicher und indischer Tierkreis auseinandergedriftet?", "Насколько разошлись западный и индийский зодиаки?"][j],
          "opts": ["About 2°", "About 24°", "About 90°"] if lg == "en" else (["Cerca de 2°", "Cerca de 24°", "Cerca de 90°"] if lg == "pt" else (["Etwa 2°", "Etwa 24°", "Etwa 90°"] if lg == "de" else ["Около 2°", "Около 24°", "Около 90°"])),
          "ok": 1, "why": ["Tropical and sidereal signs: about 24° apart. Lunario Duo shows both side by side.", "Signos tropicais e siderais: cerca de 24° de diferença. O Lunario Duo mostra os dois lado a lado.", "Tropische und siderische Zeichen: etwa 24° auseinander. Lunario Duo zeigt beide nebeneinander.", "Тропические и сидерические знаки: около 24°. Lunario Duo показывает оба рядом."][j], "src": SRC_L} for j, lg in enumerate(LANGS)}},
 {"id": "lunario_four_minutes", "brand": "lunario", "bg": None,
  **{lg: {"kick": LQ["k"][j], "q": ["A birth time is 4 minutes off. How far does the ascendant move?", "A hora de nascimento tem 4 minutos de erro. Quanto se move o ascendente?", "Die Geburtszeit ist 4 Minuten falsch. Wie weit wandert der Aszendent?", "Время рождения ошибочно на 4 минуты. Насколько сдвинется асцендент?"][j],
          "opts": ["Not at all", "About one degree", "A whole sign"] if lg == "en" else (["Nada", "Cerca de um grau", "Um signo inteiro"] if lg == "pt" else (["Gar nicht", "Etwa ein Grad", "Ein ganzes Zeichen"] if lg == "de" else ["Никак", "Примерно на градус", "На целый знак"])),
          "ok": 1, "why": ["About a whole degree. Without a birth time, Lunario Duo leaves the houses out rather than guess.", "Cerca de um grau inteiro. Sem hora de nascimento, o Lunario Duo não mostra as casas em vez de adivinhar.", "Etwa ein ganzes Grad. Ohne Geburtszeit lässt Lunario Duo die Häuser weg, statt zu raten.", "Примерно на градус. Без времени рождения Lunario Duo не показывает дома, а не угадывает."][j], "src": SRC_L} for j, lg in enumerate(LANGS)}},
 {"id": "lunario_almanac", "brand": "lunario", "bg": None,
  **{lg: {"kick": LQ["k"][j], "q": ["The Lunário Perpétuo told Portuguese households when to sow. For how long?", "O Lunário Perpétuo dizia às famílias portuguesas quando semear. Durante quanto tempo?", "Das Lunário Perpétuo sagte portugiesischen Haushalten, wann man sät. Wie lange?", "«Lunário Perpétuo» подсказывал португальским семьям, когда сеять. Сколько времени?"][j],
          "opts": ["About ten years", "About a century", "Three centuries"] if lg == "en" else (["Cerca de dez anos", "Cerca de um século", "Três séculos"] if lg == "pt" else (["Etwa zehn Jahre", "Etwa ein Jahrhundert", "Drei Jahrhunderte"] if lg == "de" else ["Около десяти лет", "Около века", "Три века"])),
          "ok": 2, "why": ["For three centuries: when the Moon turned, when to sow, what the sky had in store. Lunario Duo is named after it.", "Durante três séculos: quando a Lua mudava, quando semear, o que o céu reservava. O Lunario Duo tem o seu nome.", "Drei Jahrhunderte lang: wann der Mond wechselte, wann man sät. Lunario Duo ist danach benannt.", "Три века: когда меняется Луна, когда сеять, что сулит небо. Lunario Duo назван в его честь."][j], "src": SRC_L} for j, lg in enumerate(LANGS)}},
 {"id": "lunario_stars", "brand": "lunario", "bg": None, "card": 1,
  **{lg: {"kick": LQ["f"][j], "q": "15,598" if lg == "en" else ("15.598" if lg == "de" else "15 598"), "opts": [], "ok": 0,
          "why": ["stars down to magnitude 7, with 89 constellations drawn star by star", "estrelas até à magnitude 7, com 89 constelações desenhadas estrela a estrela", "Sterne bis Größenklasse 7, 89 Sternbilder Stern für Stern gezeichnet", "звёзд до 7-й величины и 89 созвездий, прорисованных звезда за звездой"][j],
          "note": ["Hold the phone up and the screen matches the sky. Fully offline.", "Aponte o telemóvel ao céu e o ecrã acompanha-o. Sem internet.", "Halte das Handy hoch, und der Bildschirm zeigt den Himmel. Ganz offline.", "Подними телефон — и экран совпадёт с небом. Без интернета."][j], "src": SRC_L} for j, lg in enumerate(LANGS)}},
 {"id": "lunario_polaris", "brand": "lunario", "bg": None, "card": 1,
  **{lg: {"kick": LQ["f"][j], "q": "Polaris", "opts": [], "ok": 0,
          "why": ["Find your latitude the way a pilot did in 1500", "Encontre a sua latitude como um piloto em 1500", "Finde deine Breite wie ein Lotse um 1500", "Определи широту так, как это делал штурман в 1500 году"][j],
          "note": ["Take the sight, and Lunario Duo tells you how many nautical miles you missed by.", "Faça a medição, e o Lunario Duo diz quantas milhas náuticas falhou.", "Mach die Messung, und Lunario Duo sagt dir, um wie viele Seemeilen du daneben lagst.", "Сделай замер — и Lunario Duo скажет, на сколько морских миль ты ошибся."][j], "src": SRC_L} for j, lg in enumerate(LANGS)}},
]

# ---------------------------------------------------------------- overlays
BR = {"ativa": {"bg": "#1f4d32", "ac": "#ffd229", "tx": "#f5f2ea", "icon": "ativa", "name": ("Madeira ", "Ativa"), "url": "azenha.ai/ativa"},
      "papagaio": {"bg": "#0e1a14", "ac": "#34d17b", "tx": "#f2f5f0", "icon": "papagaio", "name": ("Papa", "Gaio"), "url": "azenha.ai/papagaio", "t1": "European Portuguese as Portugal speaks it", "t2": "1,782 Madeiran words · free, no ads", "rgb": (14, 26, 20)},
      "bulldozer": {"bg": "#1a1300", "ac": "#ffb000", "tx": "#fff6e0", "icon": "bulldozer", "name": ("Bull", "Dozer"), "url": "azenha.ai/bulldozer", "t1": "The world in numbers, sourced", "t2": "Every country ranked · free, no ads", "rgb": (26, 19, 0)},
      "lunario": {"bg": "#0b1426", "ac": "#c9a24a", "tx": "#e8e4d8", "icon": "lunario", "name": ("Lunario", " Duo"), "url": "azenha.ai/lunario", "t1": "The sky above you, and the sky you were born under", "t2": "Star atlas & birth chart · fully offline", "rgb": (11, 20, 38)},
      "alfacat": {"bg": "#0b1f1d", "ac": "#2dd4bf", "tx": "#eafaf7", "icon": "alfacat", "name": ("Alfa", "Cat"), "url": "azenha.ai/alfacat", "t1": "Market data with claws, not opinions", "t2": "Not investment advice · free, no ads", "rgb": (11, 31, 29)}}
def b64(p): return base64.b64encode(open(p, "rb").read()).decode()
def css(b):
    return f"""@font-face{{font-family:I;font-weight:500;src:url(file://{FD}Inter-Medium.otf)}} @font-face{{font-family:I;font-weight:700;src:url(file://{FD}Inter-Bold.otf)}}
@font-face{{font-family:D;font-weight:900;src:url(file://{FD}InterDisplay-Black.otf)}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;background:transparent;font-family:I;color:{b['tx']}}}
.wrap{{position:absolute;left:56px;width:968px;top:250px}}
.card{{background:rgba(8,20,14,.72);border-radius:34px;padding:40px 46px 44px;border:1px solid rgba(255,255,255,.12)}}
.k{{font-weight:700;font-size:30px;letter-spacing:.13em;color:{b['ac']};text-transform:uppercase;margin-bottom:16px}}
.q{{font-family:D;font-weight:900;font-size:66px;line-height:1.08}}
.opt{{margin-top:22px;display:flex;align-items:center;gap:22px;background:rgba(8,20,14,.72);border:2px solid rgba(255,255,255,.18);border-radius:26px;padding:24px 30px}}
.opt b{{flex:none;width:70px;height:70px;border-radius:50%;border:3px solid {b['ac']};display:flex;align-items:center;justify-content:center;font-family:D;font-size:38px;color:{b['ac']}}}
.opt span{{font-weight:700;font-size:44px;line-height:1.2}}
.opt.ok{{background:rgba(47,158,92,.92);border-color:#7be3a3}} .opt.ok b{{border-color:#fff;color:#fff;background:rgba(255,255,255,.15)}}
.opt.no{{opacity:.42}} .q small{{display:block;font-family:I;font-weight:700;font-size:40px;line-height:1.3;margin-top:18px;color:{b["ac"]}}}
.w{{font-family:D;font-weight:900;font-size:150px;line-height:1;color:{b["ac"]};margin:6px 0 22px}} .m{{font-weight:700;font-size:52px;line-height:1.25}} .note{{margin-top:26px;font-weight:500;font-size:38px;line-height:1.3;opacity:.9;border-top:2px solid rgba(255,255,255,.2);padding-top:22px}}
.why{{margin-top:26px;background:{b['bg']};border-radius:26px;padding:26px 32px;font-weight:700;font-size:40px;line-height:1.3;border:2px solid {b['ac']}}}
.src{{position:absolute;left:56px;top:1520px;font-weight:500;font-size:26px;background:rgba(8,20,14,.7);padding:8px 16px;border-radius:12px}}
.brand{{position:absolute;left:44px;top:138px;display:flex;align-items:center;gap:16px;background:rgba(8,20,14,.62);padding:10px 22px 10px 12px;border-radius:20px}}
.brand img{{width:60px;height:60px;border-radius:14px}} .brand span{{font-family:D;font-weight:900;font-size:40px;text-shadow:0 2px 12px rgba(0,0,0,.6)}} .brand i{{font-style:normal;color:{b['ac']}}}
"""
def page(ep, lg, state):
    b = BR[ep["brand"]]; e = ep[lg]; L = "ABC"
    opts = "".join(f'<div class="opt{(" ok" if i == e["ok"] else " no") if state == "a" else ""}"><b>{L[i]}</b><span>{o}</span></div>' for i, o in enumerate(e["opts"]))
    why = f'<div class="why">{e["why"]}</div>' if state == "a" else ""
    if ep.get("card"):
        note = f'<div class="note">{e["note"]}</div>' if e.get("note") else ""
        return (f'<!doctype html><html><head><meta charset=utf-8><style>{css(b)}</style></head><body>'
                f'<div class="brand"><img src="data:image/png;base64,{b64(f"{SP}/icons/{b["icon"]}.png")}"><span>{b["name"][0]}<i>{b["name"][1]}</i></span></div>'
                f'<div class="wrap"><div class="card"><div class="k">{e["kick"]}</div><div class="w">{e["q"]}</div><div class="m">{e["why"]}</div>{note}</div></div><div class="src">{e["src"]}</div></body></html>')
    return (f'<!doctype html><html><head><meta charset=utf-8><style>{css(b)}</style></head><body>'
            f'<div class="brand"><img src="data:image/png;base64,{b64(f"{SP}/icons/{b["icon"]}.png")}"><span>{b["name"][0]}<i>{b["name"][1]}</i></span></div>'
            f'<div class="wrap"><div class="card"><div class="k">{e["kick"]}</div><div class="q">{e["q"]}</div></div>{opts}{why}</div><div class="src">{e["src"]}</div></body></html>')

only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
pages = {f"{ep['id']}_{lg}_{s}": page(ep, lg, s) for ep in EP for lg in LANGS for s in "qa" if not only or ep["id"].startswith(only)}
json.dump(pages, open(f"{OUT}/pages.json", "w")); json.dump(EP, open(f"{OUT}/episodes.json", "w"), ensure_ascii=False, indent=1)
open(f"{OUT}/r.js", "w").write("""const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const pages = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3]; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); let bad = 0;
  for (const [k, html] of Object.entries(pages)) { const f = out + '/_p.html'; fs.writeFileSync(f, html); await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => { const w = document.querySelector('.wrap').getBoundingClientRect(); const wide = [...document.querySelectorAll('.card,.opt,.why')].some(e => e.scrollWidth > e.clientWidth + 1); return { bottom: Math.round(w.bottom), wide }; });
    if (r.bottom > 1500 || r.wide) { console.log('OVERFLOW', k, JSON.stringify(r)); bad++; }
    await p.screenshot({ path: out + '/' + k + '.png', omitBackground: true }); }
  console.log('rendered', Object.keys(pages).length, 'overflow', bad); await b.close(); })();""")
subprocess.run(["node", f"{OUT}/r.js", f"{OUT}/pages.json", OUT], check=True)

# ---------------------------------------------------------------- end cards
from PIL import Image, ImageDraw, ImageFont
import numpy as np
def endcard(brand):
    p = f"{OUT}/end_{brand}.png"
    if os.path.exists(p): return p
    if brand == "ativa":
        Image.open(f"{SP}/azenha/out/endcard.png").save(p); return p
    b = BR[brand]; F = lambda nme, s: ImageFont.truetype(FD + nme + ".otf", s)
    fr = Image.new("RGB", (1080, 1920), b["bg"]); d = ImageDraw.Draw(fr)
    ic = Image.open(f"{SP}/icons/{b['icon']}.png").convert("RGBA").resize((300, 300), Image.LANCZOS); m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 299, 299], 66, fill=255)
    ic.putalpha(Image.fromarray((np.asarray(m) * (np.asarray(ic.getchannel("A")) / 255)).astype("uint8"))); fr.paste(ic, (390, 430), ic)
    f = F("InterDisplay-Black", 120); w1 = d.textlength(b["name"][0], font=f); w2 = d.textlength(b["name"][1], font=f); x = (1080 - w1 - w2) / 2
    d.text((x, 880), b["name"][0], font=f, fill=b["tx"], anchor="lm"); d.text((x + w1, 880), b["name"][1], font=f, fill=b["ac"], anchor="lm")
    d.text((540, 1010), b["t1"], font=F("Inter-SemiBold", 42), fill=b["tx"], anchor="mm")
    d.text((540, 1070), b["t2"], font=F("Inter-Medium", 38), fill=b["ac"], anchor="mm")
    bs = [Image.open(f"{SP}/badges/b_appstore.png").convert("RGBA")] + ([] if brand == "lunario" else [Image.open(f"{SP}/badges/b_gplay.png").convert("RGBA")])
    bs = [x_.resize((round(x_.size[0] * 110 / x_.size[1]), 110), Image.LANCZOS) for x_ in bs]; x = (1080 - sum(x_.size[0] for x_ in bs) - 30) // 2
    for x_ in bs: fr.paste(x_, (x, 1240), x_); x += x_.size[0] + 30
    d.text((540, 1440), b["url"], font=F("Inter-Bold", 54), fill=b["ac"], anchor="mm"); fr.save(p); return p
def starbg():
    p = f"{OUT}/bg_lunario.mp4"
    if os.path.exists(p): return p
    import random; random.seed(7); from PIL import Image as _I, ImageDraw as _D
    im = _I.new("RGB", (1300, 2300), (11, 20, 38)); d = _D.Draw(im)
    for _ in range(2600):
        x, y = random.random() * 1300, random.random() * 2300; m = random.random() ** 3; r = 0.6 + 2.4 * m; c = int(120 + 135 * m)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(c, c, min(255, c + 12)))
    im.save(f"{OUT}/stars.png")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", f"{OUT}/stars.png", "-t", "12", "-vf", "zoompan=z='1.0+0.0006*on':x='iw/2-(iw/zoom/2)+on*0.4':y='ih/2-(ih/zoom/2)':d=360:s=1080x1920:fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "20", p], check=True)
    return p
def papabg(brand="papagaio"):
    p = f"{OUT}/bg_{brand}.mp4"; r0, g0, b0 = BR[brand]["rgb"]
    if os.path.exists(p): return p
    run_ = ["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "color=c=0x0e1a14:s=1080x1920:r=30:d=12",
            "-vf", f"geq=r='{r0}+{max(8,r0//2+6)}*sin((X+T*40)/140)*sin((Y-T*30)/180)':g='{g0}+{max(8,g0//2+6)}*sin((X+T*40)/140)*sin((Y-T*30)/180)':b='{b0}+{max(8,b0//2+6)}*sin((X+T*40)/140)*sin((Y-T*30)/180)',format=yuv420p",
            "-c:v", "libx264", "-crf", "20", p]
    subprocess.run(run_, check=True); return p
if "--preview" in sys.argv: sys.exit()

for ep in EP:
    if only and not ep["id"].startswith(only): continue
    bg = ep["bg"] or (starbg() if ep["brand"] == "lunario" else papabg(ep["brand"])); T0 = TQ + TA; T = T0 + END; ec = endcard(ep["brand"])
    mus = f"{MUS}/cottagecore.mp3" if ep["brand"] in ("papagaio", "alfacat") else f"{MUS}/calm_game.mp3"; moff = {"papagaio": 20, "alfacat": 70, "bulldozer": 60}.get(ep["brand"], 30)
    for lg in LANGS:
        o = f"{OUT}/quiz_{ep['id']}_{lg}_1080x1920.mp4"
        if os.path.exists(o): continue
        TQe = 0.01 if ep.get("card") else TQ
        fc = [f"[0:v]scale=1080:1920,setpts=1.35*PTS,fps=30,trim=duration={T0:.2f},setpts=PTS-STARTPTS,eq=brightness=-0.04[bg]",
              f"[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,setpts=PTS+0.2/TB[q];[bg][q]overlay=eof_action=pass:enable='between(t,0.2,{TQe:.2f})'[v1]",
              f"[3:v]format=rgba,{'fade=t=in:st=0:d=0.4:alpha=1,' if ep.get('card') else ''}setpts=PTS+{TQe:.2f}/TB[a];[v1][a]overlay=eof_action=pass:enable='between(t,{TQe:.2f},{T0:.2f})'[v2]",
              (f"[v2]settb=1/15360[v3]" if ep.get("card") else f"[v2]drawbox=x=56:y=1600:w=968:h=16:color=white@0.3:t=fill:enable='between(t,0.6,{TQ:.2f})',drawbox=x=56:y=1600:w='968*max(0,1-(t-0.6)/{TQ - 0.6:.2f})':h=16:color={BR[ep['brand']]['ac'].replace('#', '0x')}:t=fill:enable='between(t,0.6,{TQ:.2f})',settb=1/15360[v3]"),
              f"[1:v]fps=30,format=yuv420p,setsar=1,settb=1/15360[c];[v3]format=yuv420p,setsar=1[v4];[v4][c]xfade=transition=fade:duration=0.5:offset={T0 - 0.5:.2f}[v]",
              f"[4:a]atrim={moff}:{moff + T:.2f},asetpts=N/SR/TB,afade=t=in:d=0.4,afade=t=out:st={T - 1.6:.2f}:d=1.6,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,aformat=channel_layouts=stereo[au]"]
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-stream_loop", "-1", "-i", bg, "-loop", "1", "-t", str(END + 0.5), "-i", ec,
                        "-loop", "1", "-framerate", "30", "-t", f"{TQ:.2f}", "-i", f"{OUT}/{ep['id']}_{lg}_q.png", "-loop", "1", "-framerate", "30", "-t", f"{T0 - TQe:.2f}", "-i", f"{OUT}/{ep['id']}_{lg}_a.png",
                        "-i", mus, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-t", f"{T:.2f}", "-c:v", "libx264", "-crf", "23", "-maxrate", "6M", "-bufsize", "12M",
                        "-preset", "medium", "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", o], check=True)
        print(os.path.basename(o), flush=True)
print("QUIZ4DONE", len(EP), "episodes")
