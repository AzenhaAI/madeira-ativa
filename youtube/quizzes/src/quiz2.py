#!/usr/bin/env python3
"""Multiple-choice quiz shorts (9:16, ~13 s, music only) in EN/PT/DE/RU. Every fact is read from the apps' data files at build time.
Formats: PapaGaio Madeiran loanwords; Ativa longer trail / highest trail / shortest walk / how many trails; Madeira vs Portugal (Eurostat); MIUT then and now.
Usage: quiz2.py [--preview] [--only <id>]"""
import base64, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H); OUT = f"{H}/out"; os.makedirs(OUT, exist_ok=True)
A = "/home/user/madeira-ativa/ativa"; FD = "/usr/share/fonts/opentype/inter/"; LANGS = ["en", "pt", "de", "ru"]
TALL = f"{SP}/azenha/tall"; LEV = f"{SP}/levserra/clips"; MUS = f"{SP}/levserra/music"
TQ, TA, END = 6.4, 4.6, 2.6

# ---------------------------------------------------------------- data
W = {x["term"]: x for x in json.load(open(f"{A}/words/word_of_the_day.json"))}
TF = json.load(open(f"{A}/trail_facts.json"))["trails"]; LV = json.load(open(f"{A}/levadas.json"))["levadas"]
NUM = json.load(open(f"{A}/madeira_numbers.json"))["data"]; MIUT = {r["year"]: r for r in json.load(open(f"{A}/miut_data.json"))}
def km(code): return float(re.match(r"([\d.]+)", TF[f"{code}|Madeira"]["distance"]).group(1))
def tf(code): return TF[f"{code}|Madeira"]
def last(k, r): return NUM[k][r][-1]
def nm(code): return next(t["name"] for t in LV if t["code"] == code)
PT_GLOSS = {"Afe-nafe": "meio embriagado", "Olreite": "muito bem; aprovado", "Bicueites": "silêncio! segredo!", "Chassepana": "caçarola", "Bísenes": "dinheiro",
            "Espiche": "um pequeno discurso", "Maneja": "quem superintende um serviço", "Gengebia": "bebida refrigerante", "Chiqoemane": "homem bem apresentado"}
def gloss(term, lg):
    if lg == "pt": return PT_GLOSS[term]
    s = re.sub(r"\s*\((from English|vom englischen|от англ)[^)]*\)", "", W[term][lg]).strip()
    return s[0].upper() + s[1:]
def source(term): return re.search(r"English '([^']+)'", W[term]["en"]).group(1)
FROM = {"en": "From English “{}”", "pt": "Do inglês «{}»", "de": "Vom englischen „{}“", "ru": "От английского «{}»"}

UI = {"en": {"guess": "Guess before the answer", "word": "MADEIRAN WORD QUIZ", "wq": "What does “{}” mean in Madeira?", "src_w": "Vocabulário Popular da Madeira (1950) · PapaGaio",
             "trail": "MADEIRA TRAIL QUIZ", "longer": "Which official trail is longer?", "high": "Which official trail climbs highest?", "short": "Which official walk takes about 45 minutes?",
             "count": "How many official walking trails (PR) do Madeira and Porto Santo have?", "src_t": "Official trail data (Visit Madeira) · Madeira Ativa",
             "mvp": "MADEIRA VS PORTUGAL", "src_e": "Eurostat · Madeira Ativa", "miut": "MIUT QUIZ", "src_m": "Race results · Madeira Ativa", "one_way": "one way"},
      "pt": {"guess": "Adivinha antes da resposta", "word": "QUIZ DE PALAVRAS MADEIRENSES", "wq": "O que significa «{}» na Madeira?", "src_w": "Vocabulário Popular da Madeira (1950) · PapaGaio",
             "trail": "QUIZ DE PERCURSOS", "longer": "Qual percurso oficial é mais longo?", "high": "Qual percurso oficial sobe mais alto?", "short": "Qual percurso oficial se faz em cerca de 45 minutos?",
             "count": "Quantos percursos pedestres oficiais (PR) têm a Madeira e o Porto Santo?", "src_t": "Dados oficiais dos percursos (Visit Madeira) · Madeira Ativa",
             "mvp": "MADEIRA OU PORTUGAL", "src_e": "Eurostat · Madeira Ativa", "miut": "QUIZ MIUT", "src_m": "Resultados das provas · Madeira Ativa", "one_way": "só ida"},
      "de": {"guess": "Rate vor der Auflösung", "word": "MADEIRA-WÖRTER-QUIZ", "wq": "Was bedeutet „{}“ auf Madeira?", "src_w": "Vocabulário Popular da Madeira (1950) · PapaGaio",
             "trail": "MADEIRA-WANDERQUIZ", "longer": "Welcher offizielle Weg ist länger?", "high": "Welcher offizielle Weg führt am höchsten hinauf?", "short": "Welcher offizielle Weg dauert etwa 45 Minuten?",
             "count": "Wie viele offizielle Wanderwege (PR) haben Madeira und Porto Santo?", "src_t": "Offizielle Wegdaten (Visit Madeira) · Madeira Ativa",
             "mvp": "MADEIRA ODER PORTUGAL", "src_e": "Eurostat · Madeira Ativa", "miut": "MIUT-QUIZ", "src_m": "Rennergebnisse · Madeira Ativa", "one_way": "einfach"},
      "ru": {"guess": "Угадай до ответа", "word": "КВИЗ: МАДЕЙРСКИЕ СЛОВА", "wq": "Что значит «{}» на Мадейре?", "src_w": "Vocabulário Popular da Madeira (1950) · PapaGaio",
             "trail": "КВИЗ: ТРОПЫ МАДЕЙРЫ", "longer": "Какая официальная тропа длиннее?", "high": "Какая официальная тропа забирается выше всех?", "short": "Какой официальный маршрут проходится примерно за 45 минут?",
             "count": "Сколько официальных пеших троп (PR) на Мадейре и Порту-Санту?", "src_t": "Официальные данные троп (Visit Madeira) · Madeira Ativa",
             "mvp": "МАДЕЙРА ИЛИ ПОРТУГАЛИЯ", "src_e": "Eurostat · Madeira Ativa", "miut": "КВИЗ MIUT", "src_m": "Результаты забегов · Madeira Ativa", "one_way": "в одну сторону"}}

def n(x, lg, d=0):
    s = f"{x:,.{d}f}"
    if lg in ("ru", "pt"): return s.replace(",", " ").replace(".", ",")
    if lg == "de": return s.replace(",", "#").replace(".", ",").replace("#", ".")
    return s
def dec(x, lg): return (f"{x}".replace(".", ",")) if lg != "en" else f"{x}"
EP = []
# --- PapaGaio: loanwords from English
LOAN = [("Olreite", ["Chassepana", "Bísenes"]), ("Gengebia", ["Maneja", "Afe-nafe"]), ("Bísenes", ["Chiqoemane", "Olreite"]), ("Chassepana", ["Espiche", "Gengebia"]),
        ("Bicueites", ["Maneja", "Chassepana"]), ("Maneja", ["Bísenes", "Bicueites"]), ("Afe-nafe", ["Gengebia", "Espiche"]), ("Chiqoemane", ["Afe-nafe", "Olreite"])]
ORDER = [[0, 1, 2], [1, 0, 2], [2, 1, 0], [1, 2, 0]]
for i, (t, d) in enumerate(LOAN):
    o = ORDER[i % 4]; cands = [t] + d
    EP.append({"id": f"word_{re.sub('[^a-z]', '', t.lower())}", "brand": "papagaio", "bg": None,
               **{lg: {"kick": UI[lg]["word"], "q": UI[lg]["wq"].format(t), "opts": [gloss(cands[j], lg) for j in o], "ok": o.index(0),
                       "why": FROM[lg].format(source(t)), "src": UI[lg]["src_w"]} for lg in LANGS}})
# --- Ativa: longer trail
for a, b, bg in [("PR 2", "PR 13", "start"), ("PR 17", "PR 12", "rock"), ("PR 1.1", "PR 5", "terraces")]:
    ka, kb = km(a), km(b); ok = 0 if ka > kb else 1
    EP.append({"id": f"trail_longer_{a[3:].replace('.', '')}_{b[3:].replace('.', '')}", "brand": "ativa", "bg": f"{TALL}/{bg}.mp4",
               **{lg: {"kick": UI[lg]["trail"], "q": UI[lg]["longer"], "opts": [f"{a} {nm(a)}", f"{b} {nm(b)}"], "ok": ok,
                       "why": f"{a}: {dec(ka, lg)} km · {b}: {dec(kb, lg)} km ({UI[lg]['one_way']})", "src": UI[lg]["src_t"]} for lg in LANGS}})
# --- Ativa: highest trail
hi = [("PR 4", tf("PR 4")["alt_max"]), ("PR 3", tf("PR 3")["alt_max"]), ("PR 1", tf("PR 1")["alt_max"])]
okh = max(range(3), key=lambda i: hi[i][1])
EP.append({"id": "trail_highest", "brand": "ativa", "bg": f"{TALL}/terraces.mp4",
           **{lg: {"kick": UI[lg]["trail"], "q": UI[lg]["high"], "opts": [f"{c} {nm(c)}" for c, _ in hi], "ok": okh,
                   "why": " · ".join(f"{c}: {n(v, lg)} m" for c, v in hi), "src": UI[lg]["src_t"]} for lg in LANGS}})
# --- Ativa: the 45-minute walk
sh = ["PR 20", "PR 22", "PR 15"]; dm = {c: tf(c)["duration_min"] for c in sh}; oks = min(range(3), key=lambda i: dm[sh[i]])
EP.append({"id": "trail_45_minutes", "brand": "ativa", "bg": f"{TALL}/bridge.mp4",
           **{lg: {"kick": UI[lg]["trail"], "q": UI[lg]["short"], "opts": [f"{c} {nm(c)}" for c in sh], "ok": oks,
                   "why": " · ".join(f"{c}: {dm[c]} min" for c in sh), "src": UI[lg]["src_t"]} for lg in LANGS}})
# --- Ativa: how many trails
NT = len(LV)
EP.append({"id": "trail_how_many", "brand": "ativa", "bg": f"{TALL}/start.mp4",
           **{lg: {"kick": UI[lg]["trail"], "q": UI[lg]["count"], "opts": ["14", str(NT), "144"], "ok": 1,
                   "why": {"en": f"{NT} official PR trails, each with its status in Madeira Ativa", "pt": f"{NT} percursos PR oficiais, cada um com o seu estado na Madeira Ativa",
                           "de": f"{NT} offizielle PR-Wege, jeder mit Status in Madeira Ativa", "ru": f"{NT} официальных троп PR, у каждой статус в Madeira Ativa"}[lg], "src": UI[lg]["src_t"]} for lg in LANGS}})
# --- Madeira vs Portugal (Eurostat)
MVP = [("gdp", "gdpPpsHead", {"en": "GDP per person (PPS)", "pt": "PIB por habitante (PPC)", "de": "BIP pro Kopf (KKS)", "ru": "ВВП на человека (ППС)"}, 0, "€ PPS", "terraces"),
       ("unemployment", "unemployment", {"en": "Unemployment rate", "pt": "Taxa de desemprego", "de": "Arbeitslosenquote", "ru": "Уровень безработицы"}, 1, "%", "house"),
       ("internet", "internetHouseholds", {"en": "Homes with internet", "pt": "Casas com internet", "de": "Haushalte mit Internet", "ru": "Дома с интернетом"}, 1, "%", "wall"),
       ("life", "lifeExpectancy", {"en": "Life expectancy", "pt": "Esperança de vida", "de": "Lebenserwartung", "ru": "Продолжительность жизни"}, 1, {"en": "years", "pt": "anos", "de": "Jahre", "ru": "года"}, "curve")]
def U(u, lg):
    u = u[lg] if isinstance(u, dict) else u
    return u if u == "%" else " " + u
MQ = {"en": "{}: is Madeira higher or lower than Portugal?", "pt": "{}: a Madeira está acima ou abaixo de Portugal?", "de": "{}: liegt Madeira höher oder niedriger als Portugal?", "ru": "{}: у Мадейры выше или ниже, чем в Португалии?"}
HL = {"en": ["Higher", "Lower"], "pt": ["Acima", "Abaixo"], "de": ["Höher", "Niedriger"], "ru": ["Выше", "Ниже"]}
for eid, key, lab, d, unit, bg in MVP:
    (ym, vm), (yp, vp) = last(key, "PT30"), last(key, "PT"); assert ym == yp
    bgp = f"{TALL}/{bg}.mp4" if os.path.exists(f"{TALL}/{bg}.mp4") else f"{LEV}/{bg}.mp4"
    EP.append({"id": f"madeira_vs_portugal_{eid}", "brand": "ativa", "bg": bgp,
               **{lg: {"kick": UI[lg]["mvp"], "q": MQ[lg].format(lab[lg]), "opts": HL[lg], "ok": 0 if vm > vp else 1,
                       "why": f"{'Madeira' if lg != 'ru' else 'Мадейра'} {n(vm, lg, d)}{U(unit, lg)} · {'Portugal' if lg != 'ru' else 'Португалия'} {n(vp, lg, d)}{U(unit, lg)} · {ym}",
                       "src": UI[lg]["src_e"]} for lg in LANGS}})
# --- MIUT then and now
m08, m26 = MIUT[2008], MIUT[2026]
EP.append({"id": "miut_first_finishers", "brand": "ativa", "bg": f"{TALL}/rock.mp4",
           **{lg: {"kick": UI[lg]["miut"], "q": {"en": "How many runners finished the very first MIUT, in 2008?", "pt": "Quantos atletas terminaram o primeiro MIUT, em 2008?",
                                                  "de": "Wie viele Läufer kamen beim ersten MIUT 2008 ins Ziel?", "ru": "Сколько бегунов финишировало на первом MIUT в 2008 году?"}[lg],
                   "opts": [n(m08["total_finishers"], lg), n(m08["total_finishers"] * 10, lg), n(m26["total_finishers"], lg)], "ok": 0,
                   "why": {"en": f"{m08['total_finishers']} finishers from {m08['num_countries']} countries. In 2026: {n(m26['total_finishers'], lg)} from {m26['num_countries']}.",
                           "pt": f"{m08['total_finishers']} atletas de {m08['num_countries']} países. Em 2026: {n(m26['total_finishers'], lg)} de {m26['num_countries']}.",
                           "de": f"{m08['total_finishers']} Finisher aus {m08['num_countries']} Ländern. 2026: {n(m26['total_finishers'], lg)} aus {m26['num_countries']}.",
                           "ru": f"{m08['total_finishers']} финишёров из {m08['num_countries']} стран. В 2026: {n(m26['total_finishers'], lg)} из {m26['num_countries']}."}[lg],
                   "src": UI[lg]["src_m"]} for lg in LANGS}})

# ---------------------------------------------------------------- overlays
BR = {"ativa": {"bg": "#1f4d32", "ac": "#ffd229", "tx": "#f5f2ea", "icon": "ativa", "name": ("Madeira ", "Ativa"), "url": "azenha.ai/ativa"},
      "papagaio": {"bg": "#0e1a14", "ac": "#34d17b", "tx": "#f2f5f0", "icon": "papagaio", "name": ("Papa", "Gaio"), "url": "azenha.ai/papagaio"}}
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
.opt.no{{opacity:.42}}
.why{{margin-top:26px;background:{b['bg']};border-radius:26px;padding:26px 32px;font-weight:700;font-size:40px;line-height:1.3;border:2px solid {b['ac']}}}
.src{{position:absolute;left:56px;top:1520px;font-weight:500;font-size:26px;background:rgba(8,20,14,.7);padding:8px 16px;border-radius:12px}}
.brand{{position:absolute;left:44px;top:138px;display:flex;align-items:center;gap:16px;background:rgba(8,20,14,.62);padding:10px 22px 10px 12px;border-radius:20px}}
.brand img{{width:60px;height:60px;border-radius:14px}} .brand span{{font-family:D;font-weight:900;font-size:40px;text-shadow:0 2px 12px rgba(0,0,0,.6)}} .brand i{{font-style:normal;color:{b['ac']}}}
"""
def page(ep, lg, state):
    b = BR[ep["brand"]]; e = ep[lg]; L = "ABC"
    opts = "".join(f'<div class="opt{(" ok" if i == e["ok"] else " no") if state == "a" else ""}"><b>{L[i]}</b><span>{o}</span></div>' for i, o in enumerate(e["opts"]))
    why = f'<div class="why">{e["why"]}</div>' if state == "a" else ""
    return (f'<!doctype html><html><head><meta charset=utf-8><style>{css(b)}</style></head><body>'
            f'<div class="brand"><img src="data:image/png;base64,{b64(f"{SP}/icons/{b["icon"]}.png")}"><span>{b["name"][0]}<i>{b["name"][1]}</i></span></div>'
            f'<div class="wrap"><div class="card"><div class="k">{e["kick"]}</div><div class="q">{e["q"]}</div></div>{opts}{why}</div><div class="src">{e["src"]}</div></body></html>')

only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
pages = {f"{ep['id']}_{lg}_{s}": page(ep, lg, s) for ep in EP for lg in LANGS for s in "qa" if not only or ep["id"] == only}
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
    d.text((540, 1010), "European Portuguese as Portugal speaks it", font=F("Inter-SemiBold", 42), fill=b["tx"], anchor="mm")
    d.text((540, 1070), "1,782 Madeiran words · free, no ads", font=F("Inter-Medium", 38), fill=b["ac"], anchor="mm")
    bs = [Image.open(f"{SP}/badges/b_appstore.png").convert("RGBA"), Image.open(f"{SP}/badges/b_gplay.png").convert("RGBA")]
    bs = [x_.resize((round(x_.size[0] * 110 / x_.size[1]), 110), Image.LANCZOS) for x_ in bs]; x = (1080 - sum(x_.size[0] for x_ in bs) - 30) // 2
    for x_ in bs: fr.paste(x_, (x, 1240), x_); x += x_.size[0] + 30
    d.text((540, 1440), b["url"], font=F("Inter-Bold", 54), fill=b["ac"], anchor="mm"); fr.save(p); return p
def papabg():
    p = f"{OUT}/bg_papagaio.mp4"
    if os.path.exists(p): return p
    run_ = ["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "color=c=0x0e1a14:s=1080x1920:r=30:d=12",
            "-vf", "geq=r='14+10*sin((X+T*40)/140)*sin((Y-T*30)/180)':g='26+18*sin((X+T*40)/140)*sin((Y-T*30)/180)':b='20+12*sin((X+T*40)/140)*sin((Y-T*30)/180)',format=yuv420p",
            "-c:v", "libx264", "-crf", "20", p]
    subprocess.run(run_, check=True); return p
if "--preview" in sys.argv: sys.exit()

for ep in EP:
    if only and ep["id"] != only: continue
    bg = ep["bg"] or papabg(); T0 = TQ + TA; T = T0 + END; ec = endcard(ep["brand"])
    mus = f"{MUS}/cottagecore.mp3" if ep["brand"] == "papagaio" else f"{MUS}/calm_game.mp3"; moff = 20 if ep["brand"] == "papagaio" else 30
    for lg in LANGS:
        o = f"{OUT}/quiz_{ep['id']}_{lg}_1080x1920.mp4"
        if os.path.exists(o): continue
        fc = [f"[0:v]scale=1080:1920,setpts=1.35*PTS,fps=30,trim=duration={T0:.2f},setpts=PTS-STARTPTS,eq=brightness=-0.04[bg]",
              f"[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,setpts=PTS+0.2/TB[q];[bg][q]overlay=eof_action=pass:enable='between(t,0.2,{TQ:.2f})'[v1]",
              f"[3:v]format=rgba,setpts=PTS+{TQ:.2f}/TB[a];[v1][a]overlay=eof_action=pass:enable='between(t,{TQ:.2f},{T0:.2f})'[v2]",
              f"[v2]drawbox=x=56:y=1600:w=968:h=16:color=white@0.3:t=fill:enable='between(t,0.6,{TQ:.2f})',drawbox=x=56:y=1600:w='968*max(0,1-(t-0.6)/{TQ - 0.6:.2f})':h=16:color=0xffd229:t=fill:enable='between(t,0.6,{TQ:.2f})',settb=1/15360[v3]",
              f"[1:v]fps=30,format=yuv420p,setsar=1,settb=1/15360[c];[v3]format=yuv420p,setsar=1[v4];[v4][c]xfade=transition=fade:duration=0.5:offset={T0 - 0.5:.2f}[v]",
              f"[4:a]atrim={moff}:{moff + T:.2f},asetpts=N/SR/TB,afade=t=in:d=0.4,afade=t=out:st={T - 1.6:.2f}:d=1.6,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,aformat=channel_layouts=stereo[au]"]
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-stream_loop", "-1", "-i", bg, "-loop", "1", "-t", str(END + 0.5), "-i", ec,
                        "-loop", "1", "-framerate", "30", "-t", f"{TQ:.2f}", "-i", f"{OUT}/{ep['id']}_{lg}_q.png", "-loop", "1", "-framerate", "30", "-t", f"{TA:.2f}", "-i", f"{OUT}/{ep['id']}_{lg}_a.png",
                        "-i", mus, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-t", f"{T:.2f}", "-c:v", "libx264", "-crf", "23", "-maxrate", "6M", "-bufsize", "12M",
                        "-preset", "medium", "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", o], check=True)
        print(os.path.basename(o), flush=True)
print("QUIZ2DONE", len(EP), "episodes")
