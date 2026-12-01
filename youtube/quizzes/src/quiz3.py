#!/usr/bin/env python3
"""Multiple-choice quiz shorts (9:16, ~13 s, music only) in EN/PT/DE/RU. Every fact is read from the apps' data files at build time.
Formats: PapaGaio Madeiran loanwords; Ativa longer trail / highest trail / shortest walk / how many trails; Madeira vs Portugal (Eurostat); MIUT then and now.
Usage: quiz2.py [--preview] [--only <id>]"""
import base64, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H); OUT = f"{H}/out"; os.makedirs(OUT, exist_ok=True)
A = "/home/user/madeira-ativa/ativa"; FD = "/usr/share/fonts/opentype/inter/"; LANGS = ["en", "pt", "de", "ru"]
TALL = f"{SP}/azenha/tall"; LEV = f"{SP}/levserra/clips"; MUS = f"{SP}/levserra/music"
TQ, TA, END = 6.4, 4.6, 2.6

# Episode data for quiz3: BullDozer higher-or-lower and guess-the-company, AlfaCat jargon quiz, PapaGaio word of the day.
# Numbers are read from the BullDozer data files at build time; glossary lines are AlfaCat's own (azenha.ai/alfacat/glossary, 1.12.2026), translated.
BD = f"{SP}/long/src/bulldozer/src/data"
def latest(f, iso):
    d = json.load(open(f"{BD}/macro/{f}")); best = None
    for r in d["data"]:
        if r["iso"] == iso and r.get("value") is not None and (best is None or r["period"] > best[0]): best = (r["period"], r["value"])
    return d["meta"], best
CN = {"JPN": ("Japan", "Japão", "Japan", "Япония"), "USA": ("USA", "EUA", "USA", "США"), "ROU": ("Romania", "Roménia", "Rumänien", "Румыния"),
      "DEU": ("Germany", "Alemanha", "Deutschland", "Германия"), "PRT": ("Portugal", "Portugal", "Portugal", "Португалия"), "BRA": ("Brazil", "Brasil", "Brasilien", "Бразилия"),
      "FRA": ("France", "França", "Frankreich", "Франция"), "KOR": ("South Korea", "Coreia do Sul", "Südkorea", "Южная Корея"), "IRL": ("Ireland", "Irlanda", "Irland", "Ирландия"),
      "CHN": ("China", "China", "China", "Китай"), "POL": ("Poland", "Polónia", "Polen", "Польша"), "ESP": ("Spain", "Espanha", "Spanien", "Испания")}
def cn(iso, lg): return CN[iso][LANGS.index(lg)]
def n(x, lg, d=0):
    s = f"{x:,.{d}f}"
    if lg in ("ru", "pt"): return s.replace(",", " ").replace(".", ",")
    if lg == "de": return s.replace(",", "#").replace(".", ",").replace("#", ".")
    return s
HL = [  # (id, file, label per lang, unit fmt, decimals, A, B, background)
 ("bigmac", "bigmac-dollar-price.json", ("Big Mac price", "Preço do Big Mac", "Big-Mac-Preis", "Цена Биг-Мака"), "${}", 2, "JPN", "USA"),
 ("download", "mlab-download-speed.json", ("Internet download speed", "Velocidade de download", "Download-Geschwindigkeit", "Скорость интернета"), "{} Mbps", 1, "DEU", "ROU"),
 ("renewables", "owid-renewables.json", ("Share of electricity from renewables", "Eletricidade de fontes renováveis", "Strom aus erneuerbaren Quellen", "Доля электричества из ВИЭ"), "{}%", 1, "PRT", "DEU"),
 ("renewables_br", "owid-renewables.json", ("Share of electricity from renewables", "Eletricidade de fontes renováveis", "Strom aus erneuerbaren Quellen", "Доля электричества из ВИЭ"), "{}%", 1, "FRA", "BRA"),
 ("life", "wb-life-expectancy.json", ("Life expectancy", "Esperança de vida", "Lebenserwartung", "Продолжительность жизни"), {"en": "{} years", "pt": "{} anos", "de": "{} Jahre", "ru": "{} года"}, 1, "KOR", "DEU"),
 ("gdp", "imf-gdp-per-capita.json", ("GDP per person", "PIB por pessoa", "BIP pro Kopf", "ВВП на человека"), "${}", 0, "USA", "IRL"),
 ("broadband", "wb-fixed-broadband.json", ("Home broadband lines per 100 people", "Banda larga fixa por 100 pessoas", "Festnetz-Breitband je 100 Einwohner", "Домашний интернет на 100 человек"), "{}", 1, "USA", "CHN"),
 ("military", "owid-military.json", ("Military spending, % of GDP", "Despesa militar, % do PIB", "Militärausgaben, % des BIP", "Военные расходы, % ВВП"), "{}%", 2, "USA", "POL")]
HQ = {"en": "{}: which country is higher?", "pt": "{}: qual país está mais alto?", "de": "{}: welches Land liegt höher?", "ru": "{}: у какой страны больше?"}
K = {"hl": ("HIGHER OR LOWER", "MAIS ALTO OU MAIS BAIXO", "HÖHER ODER NIEDRIGER", "БОЛЬШЕ ИЛИ МЕНЬШЕ"), "co": ("GUESS THE COMPANY", "ADIVINHA A EMPRESA", "ERRATE DIE FIRMA", "УГАДАЙ КОМПАНИЮ"),
     "jg": ("JARGON IN 10 SECONDS", "JARGÃO EM 10 SEGUNDOS", "FACHBEGRIFF IN 10 SEKUNDEN", "ЖАРГОН ЗА 10 СЕКУНД"), "wd": ("MADEIRAN WORD OF THE DAY", "PALAVRA MADEIRENSE DO DIA", "MADEIRA-WORT DES TAGES", "МАДЕЙРСКОЕ СЛОВО ДНЯ")}
def kk(key, lg): return K[key][LANGS.index(lg)]
EP = []
for i, (eid, f, lab, fmt, d, a, b) in enumerate(HL):
    meta, va = latest(f, a); _, vb = latest(f, b); assert va[0] == vb[0], (eid, va, vb)
    ok = 0 if va[1] > vb[1] else 1
    EP.append({"id": f"bulldozer_hl_{eid}", "brand": "bulldozer", "bg": None,
               **{lg: {"kick": kk("hl", lg), "q": HQ[lg].format(lab[LANGS.index(lg)]), "opts": [cn(a, lg), cn(b, lg)], "ok": ok,
                       "why": f"{cn(a, lg)} {(fmt[lg] if isinstance(fmt, dict) else fmt).format(n(va[1], lg, d))} · {cn(b, lg)} {(fmt[lg] if isinstance(fmt, dict) else fmt).format(n(vb[1], lg, d))} · {va[0]}",
                       "src": f"{meta['source']} · BullDozer"} for lg in LANGS}})
CO = json.load(open(f"{BD}/companies.json")); CB = {c["name"]: c for c in CO}
COQ = {"en": "Which company is this?", "pt": "Que empresa é esta?", "de": "Welche Firma ist das?", "ru": "Что это за компания?"}
def co_why(c, lg):
    cap = n(c["capBn"] / 1000, lg, 2); rev = n(c["revenueBn"], lg)
    return {"en": f"Valued at ${cap} trillion ({c['capYear']}) · revenue ${rev} bn ({c['revYear']})", "pt": f"Avaliada em {cap} biliões de dólares ({c['capYear']}) · receita {rev} mil milhões ({c['revYear']})",
            "de": f"Bewertet mit {cap} Bio. $ ({c['capYear']}) · Umsatz {rev} Mrd. $ ({c['revYear']})", "ru": f"Оценка ${cap} трлн ({c['capYear']}) · выручка ${rev} млрд ({c['revYear']})"}[lg]
def co_q(c, lg):
    return COQ[lg] + "<br><small>" + co_why(c, lg) + " · " + cn(c["iso"], lg) + "</small>" if c["iso"] in CN else COQ[lg] + "<br><small>" + co_why(c, lg) + "</small>"
for name, opts in [("SpaceX", ["Tesla", "SpaceX", "Broadcom"]), ("Nvidia", ["Apple", "Microsoft", "Nvidia"]), ("Saudi Aramco", ["Saudi Aramco", "Meta", "Tesla"]), ("TSMC", ["Broadcom", "TSMC", "Apple"])]:
    c = CB[name]
    EP.append({"id": f"bulldozer_company_{re.sub('[^a-z]', '', name.lower())}", "brand": "bulldozer", "bg": None,
               **{lg: {"kick": kk("co", lg), "q": co_q(c, lg), "opts": opts, "ok": opts.index(name), "why": f"{name} · {co_why(c, lg)}", "src": "Wikidata · BullDozer"} for lg in LANGS}})
# --- AlfaCat jargon (glossary, EN original + translations); options are short definitions
JG = [
 ("pe", "P/E", ["Years of current profit you pay for one share", "Anos de lucro atual que se paga por uma ação", "Jahre aktuellen Gewinns, die man für eine Aktie zahlt", "Сколько лет текущей прибыли стоит одна акция"],
  ["Share price ÷ earnings per share. Lower can mean cheaper — or a struggling business.", "Preço da ação ÷ lucro por ação. Mais baixo pode ser mais barato — ou um negócio em dificuldades.", "Aktienkurs ÷ Gewinn je Aktie. Niedriger kann billiger heißen — oder ein Geschäft in Schwierigkeiten.", "Цена акции ÷ прибыль на акцию. Ниже — может быть дешевле, а может быть, у бизнеса проблемы."]),
 ("rsi", "RSI", ["A 0–100 momentum gauge", "Um indicador de momento de 0 a 100", "Ein Momentum-Maß von 0 bis 100", "Индикатор импульса от 0 до 100"],
  ["Above 70 is often called overbought, below 30 oversold. A tendency, not a signal.", "Acima de 70 costuma dizer-se sobrecomprado, abaixo de 30 sobrevendido. Uma tendência, não um sinal.", "Über 70 gilt oft als überkauft, unter 30 als überverkauft. Eine Tendenz, kein Signal.", "Выше 70 часто называют перекупленностью, ниже 30 — перепроданностью. Тенденция, а не сигнал."]),
 ("beta", "Beta", ["How much a stock swings vs the market", "Quanto uma ação oscila face ao mercado", "Wie stark eine Aktie im Vergleich zum Markt schwankt", "Насколько акция качается относительно рынка"],
  ["Beta 1 moves with the market; above 1 swings more.", "Beta 1 acompanha o mercado; acima de 1 oscila mais.", "Beta 1 bewegt sich mit dem Markt; über 1 schwankt stärker.", "Бета 1 — движется вместе с рынком; выше 1 — качается сильнее."]),
 ("drawdown", "Drawdown", ["The drop from a peak to the lowest point", "A queda do pico até ao ponto mais baixo", "Der Rückgang vom Hoch bis zum Tiefpunkt", "Падение от пика до самой нижней точки"],
  ["Max drawdown is the worst such fall over a period.", "O drawdown máximo é a pior queda desse tipo num período.", "Der maximale Drawdown ist der schlimmste solche Rückgang in einem Zeitraum.", "Максимальная просадка — худшее такое падение за период."]),
 ("marketcap", "Market cap", ["Share price × shares outstanding", "Preço da ação × número de ações", "Aktienkurs × Anzahl der Aktien", "Цена акции × число акций"],
  ["The market’s price tag for the whole company.", "O preço que o mercado dá à empresa inteira.", "Das Preisschild des Marktes für die ganze Firma.", "Ценник, который рынок вешает на всю компанию."]),
 ("etf", "ETF", ["A basket of assets that trades like one stock", "Um cabaz de ativos negociado como uma ação", "Ein Korb von Werten, gehandelt wie eine Aktie", "Корзина активов, которая торгуется как одна акция"],
  ["The cheap, one-click way to own a whole index or theme.", "A forma barata de ter um índice ou tema inteiro com um clique.", "Der günstige Weg, einen ganzen Index mit einem Klick zu besitzen.", "Дешёвый способ владеть целым индексом или темой в один клик."]),
 ("bear", "Bear market", ["A sustained fall, usually 20%+ from the peak", "Uma queda prolongada, em regra 20%+ desde o pico", "Ein anhaltender Fall, meist 20 %+ vom Hoch", "Затяжное падение, обычно на 20%+ от пика"],
  ["“Being bearish” means expecting things to go down.", "Estar «bearish» é esperar que desça.", "„Bearish“ sein heißt, fallende Kurse zu erwarten.", "Быть «медведем» — значит ждать падения."]),
 ("dividendyield", "Dividend yield", ["Yearly dividend ÷ share price, in %", "Dividendo anual ÷ preço da ação, em %", "Jährliche Dividende ÷ Aktienkurs, in %", "Годовой дивиденд ÷ цена акции, в %"],
  ["Income return before any price change.", "O rendimento antes de qualquer variação do preço.", "Die Ertragsrendite vor jeder Kursänderung.", "Доходность без учёта изменения цены."])]
JQ = {"en": "What does “{}” mean?", "pt": "O que significa «{}»?", "de": "Was bedeutet „{}“?", "ru": "Что значит «{}»?"}
NIA = {"en": "Not investment advice", "pt": "Não é aconselhamento de investimento", "de": "Keine Anlageberatung", "ru": "Не инвестиционная рекомендация"}
for i, (jid, term, short, long) in enumerate(JG):
    CLASH = {"drawdown": {"bear"}, "bear": {"drawdown"}}
    pool = [x for x in JG if x[0] != jid and x[0] not in CLASH.get(jid, set())]
    d1, d2 = pool[(i + 2) % len(pool)][2], pool[(i + 4) % len(pool)][2]; pos = i % 3
    for lg in LANGS: pass
    def opts(lg):
        j = LANGS.index(lg); o = [d1[j], d2[j]]; o.insert(pos, short[j]); return o
    EP.append({"id": f"alfacat_jargon_{jid}", "brand": "alfacat", "bg": None,
               **{lg: {"kick": kk("jg", lg), "q": JQ[lg].format(term), "opts": opts(lg), "ok": pos, "why": long[LANGS.index(lg)],
                       "src": f"AlfaCat glossary · {NIA[lg]}"} for lg in LANGS}})
# --- PapaGaio word of the day (card, no question)
WD = json.load(open(f"{A}/words/word_of_the_day.json")); WB = {x["term"]: x for x in WD}
TH = {"levadas": ("levadas", "levadas", "Levadas", "левады"), "paisagem": ("landscape", "paisagem", "Landschaft", "пейзаж"), "clima": ("weather", "clima", "Wetter", "погода"),
      "natureza": ("nature", "natureza", "Natur", "природа"), "comida": ("food", "comida", "Essen", "еда"), "linguagem": ("speech", "linguagem", "Sprache", "речь")}
NOTE = {"Furado": ("As in PR 10, Levada do Furado: the levada of the tunnel", "Como no PR 10, Levada do Furado: a levada do túnel", "Wie im PR 10, Levada do Furado: die Levada des Tunnels", "Как в PR 10, Levada do Furado: левада тоннеля"),
        "Fajã": ("On the map: Fajã da Nogueira, Fajã dos Padres", "No mapa: Fajã da Nogueira, Fajã dos Padres", "Auf der Karte: Fajã da Nogueira, Fajã dos Padres", "На карте: Fajã da Nogueira, Fajã dos Padres"),
        "Achada": ("On the map: Achada do Teixeira, the start of PR 1.2", "No mapa: Achada do Teixeira, início do PR 1.2", "Auf der Karte: Achada do Teixeira, Start des PR 1.2", "На карте: Achada do Teixeira, старт PR 1.2"),
        "Poio": ("The stone terraces of Madeira's hillsides", "Os socalcos de pedra das encostas da Madeira", "Die Steinterrassen an Madeiras Hängen", "Каменные террасы на склонах Мадейры")}
PT_W = {"Levada": "aqueduto que leva a água para a rega", "Adufa": "pequena comporta no muro da levada para soltar a água", "Poio": "pequeno trato de terreno", "Fajã": "terreno fértil formado pela queda de terras",
        "Achada": "pequena planície entre terrenos acidentados", "Lombo": "encosta de terrenos elevados", "Furado": "túnel", "Leste": "vento quente e seco que sopra da costa africana",
        "Bisbis": "o pequeno pássaro único da Madeira", "Espetada": "nacos de carne num espeto, assados ao lume", "Semilha": "batata (não a batata-doce)", "Amecê": "você (do antigo «Vossa Mercê»)"}
BGW = {"Levada": "water1", "Adufa": "wash", "Poio": "terraces", "Fajã": "terraces", "Achada": "start", "Lombo": "rock", "Furado": "rock", "Leste": None, "Bisbis": None, "Espetada": None, "Semilha": None, "Amecê": None}
def wmean(t, lg):
    if lg == "pt": return PT_W[t][0].upper() + PT_W[t][1:]
    s = WB[t][lg]; s = re.sub(r"^[^:]{1,20}:\s*", "", s) if s.lower().startswith(t.lower()) else s
    return s[0].upper() + s[1:]
for t in ["Levada", "Furado", "Poio", "Fajã", "Achada", "Lombo", "Adufa", "Leste", "Bisbis", "Espetada", "Semilha", "Amecê"]:
    th = WB[t]["theme"]; bgk = BGW[t]
    EP.append({"id": f"papagaio_word_{re.sub('[^a-z]', '', t.lower().replace('ã', 'a').replace('ê', 'e'))}", "brand": "papagaio", "card": 1,
               "bg": f"{SP}/azenha/tall/{bgk}.mp4" if bgk and os.path.exists(f"{SP}/azenha/tall/{bgk}.mp4") else (f"{SP}/levserra/clips/{bgk}.mp4" if bgk else None),
               **{lg: {"kick": kk("wd", lg) + " · " + TH[th][LANGS.index(lg)], "q": t, "opts": [], "ok": 0, "why": wmean(t, lg),
                       "note": NOTE[t][LANGS.index(lg)] if t in NOTE else "", "src": "Vocabulário Popular da Madeira (1950) · PapaGaio"} for lg in LANGS}})

# ---------------------------------------------------------------- overlays
BR = {"ativa": {"bg": "#1f4d32", "ac": "#ffd229", "tx": "#f5f2ea", "icon": "ativa", "name": ("Madeira ", "Ativa"), "url": "azenha.ai/ativa"},
      "papagaio": {"bg": "#0e1a14", "ac": "#34d17b", "tx": "#f2f5f0", "icon": "papagaio", "name": ("Papa", "Gaio"), "url": "azenha.ai/papagaio", "t1": "European Portuguese as Portugal speaks it", "t2": "1,782 Madeiran words · free, no ads", "rgb": (14, 26, 20)},
      "bulldozer": {"bg": "#1a1300", "ac": "#ffb000", "tx": "#fff6e0", "icon": "bulldozer", "name": ("Bull", "Dozer"), "url": "azenha.ai/bulldozer", "t1": "The world in numbers, sourced", "t2": "Every country ranked · free, no ads", "rgb": (26, 19, 0)},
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
    d.text((540, 1010), b["t1"], font=F("Inter-SemiBold", 42), fill=b["tx"], anchor="mm")
    d.text((540, 1070), b["t2"], font=F("Inter-Medium", 38), fill=b["ac"], anchor="mm")
    bs = [Image.open(f"{SP}/badges/b_appstore.png").convert("RGBA"), Image.open(f"{SP}/badges/b_gplay.png").convert("RGBA")]
    bs = [x_.resize((round(x_.size[0] * 110 / x_.size[1]), 110), Image.LANCZOS) for x_ in bs]; x = (1080 - sum(x_.size[0] for x_ in bs) - 30) // 2
    for x_ in bs: fr.paste(x_, (x, 1240), x_); x += x_.size[0] + 30
    d.text((540, 1440), b["url"], font=F("Inter-Bold", 54), fill=b["ac"], anchor="mm"); fr.save(p); return p
def papabg(brand="papagaio"):
    p = f"{OUT}/bg_{brand}.mp4"; r0, g0, b0 = BR[brand]["rgb"]
    if os.path.exists(p): return p
    run_ = ["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "color=c=0x0e1a14:s=1080x1920:r=30:d=12",
            "-vf", f"geq=r='clip({r0}+{max(8,r0//2+6)}*sin((X+T*40)/140)*sin((Y-T*30)/180),0,255)':g='clip({g0}+{max(8,g0//2+6)}*sin((X+T*40)/140)*sin((Y-T*30)/180),0,255)':b='clip({b0 + 8}+8*sin((X+T*40)/140)*sin((Y-T*30)/180),0,255)',format=yuv420p",
            "-c:v", "libx264", "-crf", "20", p]
    subprocess.run(run_, check=True); return p
if "--preview" in sys.argv: sys.exit()

for ep in EP:
    if only and ep["id"] != only: continue
    bg = ep["bg"] or papabg(ep["brand"]); T0 = TQ + TA; T = T0 + END; ec = endcard(ep["brand"])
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
print("QUIZ3DONE", len(EP), "episodes")
