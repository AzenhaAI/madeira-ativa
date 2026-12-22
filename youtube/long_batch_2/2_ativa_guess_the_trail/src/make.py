import sys, os, base64, re; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE + "/../../engine", HERE]
from lv import *; from data import *
Q12 = ["PR 10", "PR 1.1", "PR 6", "PR 11", "PR 2", "PR 22", "PR 9", "PR 13", "PR 17", "PR 1", "PR 8", "PR 20"]
T = {c: trail(c) for c in Q12 + ["PR 6.2", "PR 21"]}
icon = re.sub(r"<svg [^>]*>", '<svg viewBox="0 0 512 512" width="100%" height="100%">', open(B + "icon.svg").read())
keep = ("code", "name", "len", "rt", "time", "diff", "top", "bot", "hi", "lo", "p", "line", "bb")
V = Video("ativa_guess_the_madeira_trail", HERE, voice="bf_emma", speed=1.0,
          pron={"vereda": "veraida", "Rabaçal": "Rabba-sahl", "Madeira": "Madeera"},
          theme=dict(endcard=base64.b64encode(open(LV + "/endcards/m/endcards/ativa-endcard-16x9.png", "rb").read()).decode(), icon=icon,
                     isl=ISL["path"], pts={k: ISL["pts"][k] for k in ("funchal", "machico", "portomoniz", "picoruivo")}, net=NET, contour=contours(), order=Q12,
                     tr={c: {k: ([float(a) for a in t["bb"]] if k == "bb" else t[k]) for k in keep} for c, t in T.items()}))
PT = "pt:Charon"
def opt(code, frm, to, hint=None):
    """one arm of the signpost: start -> end as on Visit Madeira, plus its real figures for after the answer"""
    f = FACT[code]
    # Visit Madeira's heights for PR 1.2 (1857 / 1852 m) cannot be right for a climb, so its start is taken from the model
    if code == "PR 1.2": return dict(code=code, name=LEV[code]["name"], frm=frm, to=to, fig=f"{dec(km1(f['distance']))} km · starts near {num(round(LEV[code]['profile'][0], -1))} m")
    return dict(code=code, name=LEV[code]["name"], frm=frm, to=to, fig=f"{dec(km1(f['distance']))} km · {num(f['alt_max'])} to {num(f['alt_min'])} m")
def fig(c, lo=None, hi=None):
    """the four figures of the answer, official ones; PR 8 has no official heights, so the model's are used and marked"""
    t = T[c]; a = [[dec(t["len"]) + " km", (dec(t["rt"]) + " km there and back") if t["rt"] else ("a loop" if c == "PR 22" else "official length" if c == "PR 8" else "one way")], [t["time"], "official time"]]
    return a + ([[num(t["top"]) + " m", "highest"], [num(t["bot"]) + " m", "lowest"]] if t["top"] else [[num(t["hi"]) + " m", "highest*"], [num(t["lo"]) + " m", "lowest*"]])
N = 0
# the elevation model and Visit Madeira never differ by more than this on the ends of the scale (printed on every answer card)
assert max(max(abs(T[c]["hi"] - T[c]["top"]), abs(T[c]["lo"] - T[c]["bot"])) for c in Q12 if T[c]["top"]) == 89
falls = lambda c: max(LEV[c]["profile"]) == LEV[c]["profile"][0] and LEV[c]["profile"][-1] - min(LEV[c]["profile"]) <= 5
def Q(tpl, code, vmin, vmax, ticks, kms, vo_hint, vo_ans, ann=(), note="", W=1680, H=430, tail=.9, fx=(), **k):
    global N; N += 1; t = T[code]; ex = (H / (vmax - vmin)) / (W / (t["len"] * 1000))
    exs = "Heights drawn true to life" if abs(ex - 1) < .03 else f"Heights stretched {dec(round(ex, 1))} times"
    V.scene(tpl, dict(n=N, code=code, vmin=vmin, vmax=vmax, ticks=ticks, kms=kms, ann=list(ann), note=note, fig=fig(code), ex=exs, **k),
            [*vo_hint, pause(5, "timer"), pause(.2), *vo_ans], fx=[("ticks", "timer"), ("ding", "timer.end"), *fx], lead=.4, tail=tail)

# ---- hook
a, b = T["PR 6.2"], T["PR 21"]; fall = b["top"] - b["bot"]
V.scene("hook", dict(a="PR 6.2", b="PR 21", fall=fall, alen=dec(a["len"]), blen=dec(b["len"])), [
    say("This path follows running water.", cue="a", gap=.35), say(f"This one falls {fall} metres, in an hour and a half.", cue="b", gap=.45),
    say("Both are in Madeira. Here are twelve more, with the names taken off.", cue="c", gap=.35), say("See how many you can put back.", cue="d")],
    chapter="Two walks, two lines", lead=.3, tail=.8)
assert b["min"] == 90
V.scene("read", {}, [say("Two words first.", gap=.3), say("A levada is a water channel, with a path beside it.", cue="lev", gap=.3), say("Water only goes gently downhill, so the line is almost flat.", cue="flat", gap=.45),
    say("A vereda is a mountain path. It goes where the mountain goes.", cue="ver", gap=.55),
    say("Left to right is distance. Bottom to top is height.", cue="axes", gap=.3), say("The heights are stretched, so you can see the shape. We print by how much.", cue="ex", gap=.45),
    say("You get five seconds for each. One point for a right answer.", cue="rule")], chapter="How to read a trail profile", tail=.9)

# ---- round 1
V.scene("round1", {}, [say("Round one. Levada, or vereda?", cue="t", gap=.3), say("Water channel, or mountain path.", cue="s")], chapter="Round 1: levada or vereda?", fx=[("whoosh", .05)], tail=.7)
s = part("PR 10", 0, 7.5); band = max(s) - min(s); assert 48 <= band <= 54
Q("lv", "PR 10", 500, 1100, [600, 800, 1000], [0, 5, 10],
  [say("Eleven kilometres.", cue="draw", gap=.35), say("For the first seven and a half, it stays within about fifty metres of height.", cue="a1", gap=.35), say("Then it comes down.", cue="a2", gap=.4), say("Levada, or vereda?", cue="ask", gap=.25)],
  [say("A levada.", cue="ans", gap=.3), say("Levada do Furado.", PT, cue="name", gap=.55), say("From Ribeiro Frio to Portela, in five hours.", cue="stats", gap=.35, spoken="From Ree-bay-roo Free-oo to Por-tella, in five hours."),
   say("The flat part is the channel.", cue="note", gap=.3), say("At the end, the path leaves the water and drops to the road.")],
  ann=[dict(k="span", a=0, b=7.5, y=min(s), t="about 50 m of height in 7.5 km", cue="a1", side=1), dict(k="seg", a=8.2, b=11, cue="a2")],
  note="The flat part is the channel. At the end, the path leaves the water and drops to the road.", route="Ribeiro Frio → Portela", lev=1)
t = T["PR 1.1"]; d11 = t["top"] - t["bot"]
Q("lv", "PR 1.1", 400, 1800, [500, 1000, 1500], [0, 2, 4, 6, 8],
  [say("Eight point two kilometres.", cue="draw", gap=.35), say("It starts near seventeen hundred metres, and it ends near five hundred.", cue="a1", gap=.4), say("Levada, or vereda?", cue="ask", gap=.25)],
  [say("A vereda.", cue="ans", gap=.3), say("Vereda da Ilha.", PT, cue="name", gap=.55), say("Three hours, from the hut below Pico Ruivo, down to a village.", cue="stats", gap=.35, spoken="Three hours, from the hut below Peeco Roo-ee-voo, down to a village."),
   say(f"That's {num(d11)} metres down. A channel this steep would be a waterfall.", cue="note")],
  ann=[dict(k="pt", a=0, t="near 1,700 m", cue="a1", dx=24, dy=104, an="start"), dict(k="pt", a=8.2, t="near 500 m", cue="a1", off=1.6, dx=-24, dy=46, an="end")],
  note=f"{num(d11)} m down. A channel this steep would be a waterfall.", route="Pico Ruivo hut → Ilha", lev=0)
t = T["PR 6"]; fl = part("PR 6", 2.32, 4.3); assert max(fl) - min(fl) < 30
Q("lv", "PR 6", 800, 1400, [800, 1000, 1200], [0, 1, 2, 3, 4],
  [say("Four point three kilometres.", cue="draw", gap=.3), say("It loses nearly three hundred metres,", cue="a1", gap=.15), say("and then it stops falling.", cue="a2", gap=.4), say("Careful with this one. Levada, or vereda?", cue="ask", gap=.25)],
  [say("A levada.", cue="ans", gap=.3), say("Levada das Vinte e Cinco Fontes.", PT, cue="name", gap=.55), say("The first half is only the way down from the road at Rabaçal. The levada is the flat half.", cue="stats", gap=.35),
   say("And you climb all of it again on the way home.", cue="note")],
  ann=[dict(k="drop", a=2.33, y0=t["raw"][0], y1=984, t="nearly 300 m down", cue="a1"), dict(k="span", a=2.33, b=4.3, y=970, t="flat", cue="a2", side=1)],
  note="The drop is the way down from the road. The levada is the flat half, and you climb back up at the end.", route="Rabaçal → 25 Fontes", lev=1)
t = T["PR 11"]; flat = t["top"] - t["bot"]; assert flat == min(T[c]["top"] - T[c]["bot"] for c in Q12 if T[c]["top"])
Q("lv", "PR 11", 700, 700 + 430 / (1680 / 1500), [800, 900, 1000], [0, .5, 1, 1.5],
  [say("One and a half kilometres, and hardly a bump.", cue="draw", gap=.3), say("The heights here are not stretched at all.", cue="ex", gap=.35), say("A clue: this time, the name and the ground disagree.", cue="a1", gap=.4), say("Levada, or vereda?", cue="ask", gap=.25)],
  [say("A vereda. But only by name.", cue="ans", gap=.3), say("Vereda dos Balcões.", PT, cue="name", gap=.55), say("Three kilometres there and back, in an hour and a half.", cue="stats", gap=.35),
   say("Ten metres between the highest point and the lowest. It's the flattest of the twelve.", cue="note")],
  ann=[dict(k="pt", a=.75, t="the name and the ground disagree", cue="a1", dx=0, dy=78, an="middle", nodot=1)], note=f"{flat} m between the highest point and the lowest: the flattest of the twelve.", route="Ribeiro Frio → Balcões", lev=0)
assert flat == 10

# ---- round 2
V.scene("round2", {}, [say("Round two. Which trail is it?", cue="t", gap=.3), say("Three signs on the post. One of them is right.", cue="s")], chapter="Round 2: which trail is it?", fx=[("whoosh", .05)], tail=.7)
R2 = dict(W=1000, H=440)
r = T["PR 2"]["raw"]; up, dn = max(r) - r[0], max(r) - r[-1]; assert 700 < up < 800 and 900 < dn < 1000
o = [opt("PR 5", "Portela", "Maroços"), opt("PR 2", "Curral das Freiras", "Lombo do Urzal"), opt("PR 16", "Ginjas", "Ribeira do Inferno")]; mx = max(FACT["PR 5"]["alt_max"], FACT["PR 16"]["alt_max"]); assert mx == 630 and 40 <= cov("PR 2") < 50
Q("name3", "PR 2", 400, 1500, [500, 1000, 1500], [0, 5, 10],
  [say("This one is a mountain pass.", cue="draw", gap=.3), say("Up more than seven hundred metres out of one valley,", cue="a1", gap=.2), say("and down more than nine hundred into the next.", cue="a2", gap=.4), say("Which trail?", cue="ask", gap=.3)],
  [say("Vereda do Urzal.", PT, cue="name", gap=.75), say("The other two signs never get above six hundred and thirty metres.", cue="why", gap=.55),
   say("Nearly half of this one is on the course of the Madeira Island Ultra-Trail.", cue="note")],
  ann=[dict(k="rise", a=0, km=1.2, y0=r[0], y1=max(r), t="over 700 m up", cue="a1"), dict(k="fall", a=10.6, km=8.7, y0=max(r), y1=r[-1], t="over 900 m down", cue="a2")],
  clues=[["over 700 m up", "out of one valley", "a1"], ["over 900 m down", "into the next", "a2"]], opts=o, note=f"{cov('PR 2')}% of it is on the course of the Madeira Island Ultra-Trail.", **R2)
assert falls("PR 21") and falls("PR 19")
r = T["PR 22"]; assert r["min"] == min(T[c]["min"] for c in Q12)
Q("name3", "PR 22", 700, 1000, [700, 800, 900, 1000], [0, .5, 1, 1.5],
  [say("After that, a short one. Under two kilometres.", cue="draw", gap=.35), say("And it ends almost exactly as high as it started.", cue="a1", gap=.4), say("Read the signs carefully.", cue="ask", gap=.3)],
  [say("Vereda do Chão dos Louros.", PT, cue="name", gap=.75), say("The other two only go down. This one is a loop.", cue="why", gap=.55), say("Forty-five minutes, and you're back where you started.", cue="note", gap=.3), say("It's the quickest walk of the twelve.")],
  ann=[dict(k="level", y=875, t="same height", cue="a1")], clues=[["1.9 km", "start to finish", "draw"], ["start = end", "at the same height", "a1"]],
  opts=[opt("PR 21", "Encumeada", "Ribeira Grande"), opt("PR 19", "Prazeres", "Paul do Mar"), opt("PR 22", "Chão dos Louros", "Chão dos Louros")], note="A loop: you finish where you started. The quickest walk of the twelve.", **R2)
# ---- half-way: blind guessing gives 4 x 1/2 + 2 x 1/3 = 2.7 of six
V.scene("half", {}, [say("Six down, six to go.", cue="t", gap=.35), say("Blind guessing gets you two or three. Four or more is good.", cue="s")], fx=[("whoosh", .05)], tail=.8)
t = T["PR 9"]; assert t["tun"] == 13 and FACT["PR 6.2"]["alt_min"] > 1200 and 535 <= FACT["PR 18"]["alt_min"] and LEV["PR 18"]["profile"][0] == 547
Q("name3", "PR 9", 700, 1200, [800, 1000, 1200], [0, 2, 4, 6, 8],
  [say("Eight point seven kilometres, starting at about nine hundred metres.", cue="draw", gap=.35), say("All three signs are levadas. One of them is too high up, and one is too low.", cue="ask", gap=.35), say("Which one fits?", cue="ask2", gap=.25)],
  [say("Levada do Caldeirão Verde.", PT, cue="name", gap=.75), say("Sign B stays above twelve hundred metres. Sign C starts below six hundred.", cue="why", gap=.55),
   say("Thirteen tunnels on the map, so take a torch.", cue="note", gap=.3), say("The climb at the end goes on to hell's cauldron.")],
  ann=[dict(k="pt", a=0, t="about 900 m", cue="draw", off=2.2, dx=20, dy=64, an="start")], clues=[["8.7 km", "one way", "draw"], ["about 900 m", "at the start", "draw", 2.2]],
  opts=[opt("PR 9", "Queimadas", "Caldeirão do Inferno"), opt("PR 6.2", "Rabaçal", "Levada spring"), opt("PR 18", "São Jorge", "Ribeiro Bonito")],
  note="13 tunnels on the map, so take a torch. The climb at the end goes on to Caldeirão do Inferno.", **R2)
ch = ["PR 13", "PR 14", "PR 15"]; tot = sum(km1(FACT[c]["distance"]) for c in ch); down = FACT["PR 13"]["alt_max"] - FACT["PR 15"]["alt_min"]; assert abs(tot - 20.7) < .01 and down == 1020
g = {c: (LEV[c]["profile"][0], (FACT[c]["alt_max"] - FACT[c]["alt_min"]) / km1(FACT[c]["distance"])) for c in ch}; assert 300 <= g["PR 13"][0] - g["PR 14"][0] <= 330 and g["PR 15"][1] > 4 * max(g["PR 13"][1], g["PR 14"][1]) and T["PR 13"]["top"] - T["PR 13"]["bot"] == 290
Q("name3", "PR 13", 1000, 1500, [1000, 1200, 1400], [0, 2, 4, 6, 8, 10],
  [say("It starts just above fourteen hundred metres,", cue="draw", gap=.15), say("and loses less than three hundred, in nearly eleven kilometres.", cue="a1", gap=.4), say("One sign starts three hundred metres lower. One is far steeper.", cue="ask", gap=.3)],
  [say("Vereda do Fanal.", PT, cue="name", gap=.75), say("The three signs join end to end.", cue="why", gap=.55), say("Walk them all, and you come down a thousand metres in about twenty kilometres.", cue="note")],
  ann=[dict(k="pt", a=0, t="just above 1,400 m", cue="draw", off=1.4, dx=100, dy=-69, an="start")], clues=[["1,400 m", "at the start", "draw", 1.4], ["under 300 m", "down, in 10.8 km", "a1"]],
  opts=[opt("PR 14", "Fanal", "Curral Falso"), opt("PR 15", "Curral Falso", "Ribeira da Janela"), opt("PR 13", "Assobiadores", "Fanal")], also=["PR 14", "PR 15"],
  note=f"All three in a row: {dec(tot)} km, from {num(FACT['PR 13']['alt_max'])} m down to {num(FACT['PR 15']['alt_min'])} m.", **R2)
assert FACT["PR 12"]["alt_max"] == 1323 and max(LEV["PR 12"]["profile"]) < 1330 and falls("PR 1.3")
assert [c for c in Q12 if T[c]["diff"] == "Difficult"] == ["PR 17"] and T["PR 17"]["len"] == max(T[c]["len"] for c in Q12) == 15 and T["PR 17"]["tunm"] == 1511
Q("name3", "PR 17", 900, 1600, [1000, 1200, 1400, 1600], [0, 5, 10, 15],
  [say("The longest line in the quiz. Fifteen kilometres, and a top at fifteen hundred metres.", cue="draw", gap=.35), say("One sign never gets above thirteen hundred and thirty metres. One starts at its highest point.", cue="ask", gap=.3)],
  [say("Caminho do Pináculo e Folhadal.", PT, cue="name", gap=.75), say("The only one of the twelve rated difficult.", cue="why", gap=.55), say("A kilometre and a half of it is inside tunnels.", cue="note")],
  ann=[dict(k="pt", a=5, t="1,500 m", cue="draw", off=3.4, dx=-50, dy=58, an="middle")], clues=[["15 km", "the longest line here", "draw"], ["1,500 m", "at the top", "draw", 3.4]],
  opts=[opt("PR 12", "Boca da Corrida", "Encumeada"), opt("PR 17", "Lombo do Mouro", "Encumeada"), opt("PR 1.3", "Pico Ruivo hut", "Encumeada")],
  note=f"{T['PR 17']['tun']} tunnels on the map, {num(T['PR 17']['tunm'])} m of them in all. Take a torch.", tail=1.6, **R2)
r = T["PR 1"]["raw"]; assert falls("PR 3") and 175 <= r[0] - LEV["PR 1.2"]["profile"][0] <= 185 and min(r[0], r[-1]) > 1700 and cov("PR 1") == 96
Q("name3", "PR 1", 1400, 1900, [1400, 1600, 1800], [0, 2, 4, 6],
  [say("Both ends are above seventeen hundred metres.", cue="draw", gap=.3), say("In between, the path drops twice.", cue="a1", gap=.4), say("One of these signs only goes down.", cue="ask", gap=.25), say("One starts about a hundred and eighty metres lower.", gap=.3)],
  [say("Vereda do Areeiro.", PT, cue="name", gap=.75), say("Sign A starts lower. Sign B only goes down.", spoken="Sign eigh starts lower. Sign B only goes down.", cue="why", gap=.55), say("From one peak to another.", cue="note", gap=.3), say("The Madeira Island Ultra-Trail runs along ninety-six per cent of it.")],
  ann=[dict(k="pt", a=2.18, t="drop 1", cue="a1", dx=0, dy=58, an="middle"), dict(k="pt", a=4.07, t="drop 2", cue="a1", off=.5, dx=0, dy=58, an="middle")], clues=[["above 1,700 m", "at both ends", "draw"], ["two drops", "on the way", "a1"]],
  opts=[opt("PR 1.2", "Achada do Teixeira", "Pico Ruivo"), opt("PR 3", "Pico do Areeiro", "Ribeira das Cales"), opt("PR 1", "Pico do Areeiro", "Pico Ruivo")], note="The Madeira Island Ultra-Trail runs along 96% of it.", star="Figures: Visit Madeira. The profile (EU-DEM model) smooths out the deepest notch.", **R2)

# ---- round 3
V.scene("round3", {}, [say("Round three. Where on the island?", cue="t", gap=.3), say("Three pins on the map, and one profile.", cue="s")], chapter="Round 3: where on the island?", fx=[("whoosh", .05), ("pop", "s", .1), ("pop", "s", .4), ("pop", "s", .7)], tail=.7)
R3 = dict(W=560, H=200)
assert T["PR 8"]["hi"] == 81 and min(FACT["PR 6.2"]["alt_min"], FACT["PR 1"]["alt_min"]) > 1200
Q("where", "PR 8", 0, 200, [0, 100, 200], [0, 2, 4],
  [say("On the elevation model, this walk stays below about eighty metres.", cue="draw", gap=.35), say("The blue line is sea level.", cue="sea", gap=.4), say("A, B, or C?", cue="ask", gap=.25)],
  [say("A. The eastern tip.", cue="ans", gap=.3), say("Vereda da Ponta de São Lourenço.", PT, cue="name", gap=.55), say("Four kilometres, two and a half hours.", cue="stats", gap=.35), say("Both of the other pins are above twelve hundred metres.", cue="note")],
  pins=[["PR 8", "A"], ["PR 6.2", "B"], ["PR 1", "C"]], ok=0, zoom=5.2, ends=[["Baía d'Abra", 0, 0, 34, "-80%"]], where="The eastern tip", note="B and C are both above 1,200 m. There is no low ground up there.", star="* from the elevation model: Visit Madeira gives no heights here", **R3)
t = T["PR 20"]; dd = t["top"] - t["bot"]; assert FACT["PR 22"]["alt_min"] == 830 and LEV["PR 22"]["profile"][0] > 800 and 500 < t["top"] < t["hi"] < 550 and dd == 495 and t["diff"] == "Easy"
Q("where", "PR 20", 0, 600, [0, 300, 600], [0, .5, 1, 1.5],
  [say("The last one. It starts just above five hundred metres,", cue="draw", gap=.2), say("and walks down to the sea in under two kilometres.", cue="sea", gap=.35), say("You already know how high pin C gets.", cue="hint", gap=.3), say("A, B, or C?", cue="ask", gap=.25)],
  [say("B. The south-west coast.", cue="ans", gap=.3), say("Vereda do Jardim do Mar.", PT, cue="name", gap=.55), say("Pin A never drops below eight hundred metres.", spoken="Pin eigh never drops below eight hundred metres.", cue="stats", gap=.35), say(f"Visit Madeira calls it easy. It drops {dd} metres.", cue="note", gap=.3), say("Your knees may ask for a second opinion.")],
  pins=[["PR 22", "A"], ["PR 20", "B"], ["PR 8", "C"]], ok=1, zoom=8.5, ends=[["Prazeres", 0, 30, -40, "0"], ["Jardim do Mar", 1, 54, -62, "0"]], where="The south-west coast", note=f"Rated easy, and it drops {dd} m. Your knees may ask for a second opinion.", **R3)

# ---- the twelve together
V.scene("recap", {}, [say("Here are all twelve at the same scale. Pause if you want to keep it.", cue="all", gap=.7), say("Ten or more, and you can read this island without a map.", cue="s1", gap=.3), say("Take one anyway.", gap=.6),
    say("Tell us your score in the comments, and the line that fooled you.", cue="com")], chapter="All 12 at the same scale", tail=1.2, min=17)
grade = round(100 * dd / (t["len"] * 1000)); assert grade == max(round(100 * (T[c]["top"] - T[c]["bot"]) / (T[c]["len"] * 1000)) for c in ("PR 1.1", "PR 20")) and max((T[c]["top"] or 0) - (T[c]["bot"] or 0) for c in Q12) == d11
ups = {c: sum(max(0, b - a) for a, b in zip(T[c]["raw"], T[c]["raw"][1:])) for c in Q12}; assert max(ups, key=ups.get) == "PR 2"
V.scene("first", dict(items=[["PR 11", "An easy start", f"{flat} m", "between top and bottom", "i1"], ["PR 17", "The longest", "15 km", "6 h 30, rated difficult", "i2"], ["PR 2", "The biggest climb", "over 700 m", "up to the pass", "i3"], ["PR 1.1", "The biggest drop", f"{num(d11)} m", "down to the village", "i4"], ["PR 20", "The steepest", f"{grade}%", "on average, down to the sea", "i5"]]), [
    say("So which one first?", cue="q", gap=.35), say("For an easy start,", cue="i1", gap=.12), say("Vereda dos Balcões.", PT, gap=.35), say("An hour and a half, there and back, and almost level.", gap=.45),
    say("The longest is the pinnacle: fifteen kilometres.", cue="i2", gap=.4), say("The biggest climb:", cue="i3", gap=.12), say("Vereda do Urzal.", PT, gap=.3), say("Over seven hundred metres up to the pass.", gap=.4),
    say("The biggest drop:", cue="i4", gap=.12), say("Vereda da Ilha.", PT, gap=.3), say(f"{num(d11)} metres.", gap=.4), say("And the steepest:", cue="i5", gap=.12), say("Vereda do Jardim do Mar.", PT, gap=.3), say(f"{grade} per cent, on average, all the way down.", gap=.55),
    say("Whichever you pick, check its official status on the day you go.", cue="st")], chapter="Which one to walk first", tail=.9)
V.scene("pitch", dict(code="PR 13"), [say("Madeira Ativa has the profile, the official length and today's status of every trail in this quiz.", cue="look", spoken="Madeera Ateeva has the profile, the official length, and today's status, of every trail in this quiz.")], chapter="Madeira Ativa", tail=1.1, lead=.5)
V.scene("endcard", {}, [say("It's free on the App Store and Google Play.")], min=8, lead=.6)
V.scene("endscreen", dict(title="Keep walking", l1="MIUT by the numbers", l2="More about Madeira"), [say("Next, the race that crosses this island in one go.", gap=.3), say("Enjoy the walk.")], min=20, lead=.6)
if __name__ == "__main__": V.build()
