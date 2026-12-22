import sys, os, re, base64, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + "/../../engine"); sys.path.insert(0, HERE)
from lv import *; from icons import icons
import lv, data as D
from data import Y, NAT, C26, TP
# ---- numbers as words for the voice (captions and screen keep the digits)
_o = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); _t = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def W(n):
    if n < 20: return _o[n]
    if n < 100: return _t[n // 10] + ("-" + _o[n % 10] if n % 10 else "")
    if n < 1000: return _o[n // 100] + " hundred" + (" and " + W(n % 100) if n % 100 else "")
    r = n % 1000; return W(n // 1000) + " thousand" + ((" and " if r < 100 else ", ") + W(r) if r else "")
def yr(n): return "two thousand and " + _o[n - 2000] if n < 2010 else "twenty " + W(n - 2000)
NAMES = {"Madeira Ativa": "Madeira Ateeva", "Pico do Areeiro": "Peekoo doo Aree-airoo", "Pico Ruivo": "Peekoo Roo-eevoo", "Curral das Freiras": "Coorahl daz Fray-rash", "Vereda do Areeiro": "Vereda doo Aree-airoo", "Machico": "Masheekoo", "Porto Moniz": "Portoo Moneesh", "MIUT": "M I U T", "Esmiol": "Ez-mee-ol", "Hartmuth": "Hartmoot", "DNF": "D N F", "PR 1.3": "P R one point three", "PR 21": "P R twenty-one", "PR 5": "P R five"}
def N(text, cue=None, gap=.32, spoken=None):
    s = spoken or text
    for k in sorted(NAMES, key=len, reverse=True): s = s.replace(k, NAMES[k])
    s = re.sub(r"\b20[012]\d\b", lambda m: yr(int(m[0])), s)
    s = re.sub(r"(\d+)\.(\d)", lambda m: W(int(m[1])) + " point " + W(int(m[2])), s)
    s = re.sub(r"\d{1,3}(,\d{3})+|\d+", lambda m: W(int(m[0].replace(",", ""))), s)
    return say(text, cue=cue, gap=gap, spoken=s)
c_ = lambda n: f"{n:,}"
reg = {y: Y[y]["total_registered"] for y in Y}; B26 = 3300; P26 = "3,300+"          # owner's rule: 3,300+ for 2026
BUS = reg[2008] / 2; NB = math.ceil(B26 / BUS); TOTFIN = sum(v["total_finishers"] for v in Y.values())
st = {k: c["finishers"] + c["dnf"] for k, c in C26.items()}; pc = {k: 100 * c["dnf"] / st[k] for k, c in C26.items()}
LF, LD = sum(a[1] for a in D.LONG), sum(a[2] for a in D.LONG); AVG = 100 * LD / (LF + LD); share = {y: 100 * d / (f + d) for y, f, d in D.LONG}
WMAX = max(share, key=share.get); WMIN = min(share, key=share.get); L26 = C26["Legend"]; hm = lambda s: [int(v) for v in s.split(":")]
win, wom, last = hm(L26["fastest_time"]), hm(L26["top3_women"][0]["time"]), hm(L26["slowest_time"]); med = D.U["median"]
pt, fr = {y: NAT[y]["Portugal"] for y in Y}, {y: NAT[y].get("France", 0) for y in Y}
# ---- the sentences below round or compare; these checks fail if the data ever stops supporting them
# women 2013-2021: 21.8% (2014) to 26.6%, "around a quarter"
assert reg[2008] == 141 and NB == 47 and reg[2009] < reg[2008] and round(B26 / reg[2011]) == 26 and round(reg[2016] / reg[2011]) == 16 and reg[2016] > 2000 and abs(reg[2021] / reg[2019] - .5) < .01
assert Y[2021]["date"][5:7] == "11" and Y[2019]["date"][5:7] == "04" and sorted(reg, key=reg.get)[-2:] == [2026, 2024] and [len(Y[2008]["competitions"]), len(Y[2026]["competitions"])] == [2, 5]
assert 3.8 < D.GAIN["Legend"] / D.TOP < 4 and win[0] == 12 and wom[0] == 14 and wom[1] > 50 and last == [31, 43, 1] and D.SR2 < 7.72 and 75 < D.AFTER < 80 and int(med // 60) == 24
assert WMAX == 2018 and round(share[2018], 1) == 36.7 and WMIN == 2011 and 25 < AVG < 27 and fr[2024] > pt[2024] and all(pt[y] > fr[y] for y in Y if y != 2024) and NAT[2008]["Spain"] > pt[2008]
assert round(D.WOM[2008]) == 11 and round(D.WOM[2013]) == 24 and round(D.WOM[2021]) == 24 and all(21.5 < D.WOM[y] < 27 for y in range(2013, 2022) if y in Y) and round(D.WOM[2026]) == 31 and all(C26["Marathon"]["finishers"] >= c["finishers"] for c in C26.values())
FL = sorted({w[1] for w in D.WALL}); IC = icons(["flag:" + f for f in FL])
import captions
V = captions.Vid("ativa_miut_by_the_numbers", HERE, voice="af_heart", speed=1.0, theme=dict(icons=IC, isl=D.ISL, track=D.TRACK, prof=D.PROF, km=D.KM, strip=1,
          endcard=base64.b64encode(open(LV + "/endcards/m/endcards/ativa-endcard-16x9.png", "rb").read()).decode()))
SRC = "Data: Madeira Ativa, from public race records"
V.scene("hook", dict(n0=reg[2008], n1=P26, nb=NB), [N(f"In 2008, {reg[2008]} people signed up to run across Madeira.", "a", .3), N("Two city buses would have done it. If some of them stood.", "b", .35),
        N(f"In 2026 the list had more than 3,300 names. That's {NB} buses.", "c", .4), N("The island has not got any bigger.", "d")], chapter="Two buses, then forty-seven", lead=.3, tail=.6, fx=[("whoosh", "b", .1), ("whoosh", "c", 1.2)])
V.scene("title", dict(ed=len(Y), fin=TOTFIN), [N("This is the Madeira Island Ultra-Trail. MIUT, for short.", "a"), N(f"It has been run {len(Y)} times. More than 22,000 finishes.", "b", .3), N("And one course, over the top of the island.", "m", .45),
        N("The line at the bottom of the screen is that course. When the dot reaches Machico, we're done.", "s")], tail=.7)
V.scene("growth", dict(reg=[[y, reg[y] if y != 2026 else B26, c_(reg[y]) if y != 2026 else P26, len(Y[y]["competitions"])] for y in reg], src=SRC + ". Entries per edition; one dot = 10 entries."), [
        N(f"Year one: {reg[2008]} entries, two races.", "y1"), N(f"Year two: {reg[2009]}. Not every success story starts with success.", "y2"), N("2010 has no race at all.", "y3"),
        N(f"2011: {reg[2011]}. And then it goes.", "y4"), N(f"Five years later the list passes 2,000. That's sixteen times bigger.", "y5"), N(f"2019: {c_(reg[2019])}.", "y6"),
        N("2020 is missing too, and nobody needs that one explained.", "y7"), N("In 2021 the race moved to November and came back at half the size.", "y8"), N(f"A year later: {c_(reg[2022])}.", "y9"),
        N(f"2024 and 2026 are the two biggest years: {c_(reg[2024])}, and more than 3,300. Five races now, not two.", "y10")], chapter="Eighteen years of start lists", tail=1.0)
r10 = lambda v: int(round(v, -1))
V.scene("course", dict(tp=TP, gain=D.GAIN["Legend"], src="Data: official course profile (miutmadeira.com), which measures 107 km; course line: Madeira Ativa"), [
        N("So what are they signing up for? The longest race is called Legend. 110 kilometres, coast to coast.", "a"), N("It starts at midnight in Porto Moniz, beside the sea.", "b"), N("And it goes up. By kilometre 16 you're at 1,200 metres.", "c1"),
        N("Then down to 370.", "d1", .2), N("Up to nearly 1,600.", "c2", .2), N("Down to 450.", "d2", .2), N("Up to nearly 1,600 again, because it was so nice the first time.", "c3"),
        N("Down to 550, near Curral das Freiras.", "d3"), N("And then the big one: past Pico Ruivo at 1,800 metres, and along the ridge to Pico do Areeiro.", "c4"),
        N("After that it's only 35 kilometres to the sea at Machico. Most of it downhill. Knees have opinions about that.", "e")], chapter="The course: 110 km across the island", tail=.9)
V.scene("climb", dict(gain=D.GAIN["Legend"], top=D.TOP, src="Data: official course profile (miutmadeira.com)"), [N("Add up all the climbing, and it comes to 7,200 metres.", "a"), N(f"The highest point of the course is {c_(D.TOP)}. So: start at sea level, go to the top, and do that almost four times.", "b"), N("In one go.", "c")], tail=.9)
V.scene("clock", dict(win=D.hms(L26["fastest_time"]), wom=D.hms(L26["top3_women"][0]["time"]), last=D.hms(L26["slowest_time"]), sr1=D.SR1, ss=D.SS1, sr2=D.SR2, med=med / 60, bins=[[b["from"], b["count"]] for b in D.U["bins"]], after=D.AFTER, count=D.U["count"],
        l1=f"{L26['top3_overall'][0]['name']}, {L26['fastest_time'][:5]}", l2=f"{L26['top3_women'][0]['name']}, {L26['top3_women'][0]['time'][:5]}", l3=f"Last finisher, {L26['slowest_time'][:5]}",
        src=f"Legend 2026 results. Bars: {c_(D.U['count'])} finishes, all Madeira races of 100 km+, {round(100 * D.LONGFIN / D.U['count'])}% MIUT. Sun: 25 April, midnight start"), [
        N("How long does that take? In 2026 the clock started at midnight.", "a"), N(f"Vincent Esmiol of France was in Machico in {win[0]} hours and {win[1]} minutes. In time for lunch.", "w"),
        N("Katharina Hartmuth of Germany was the first woman, just before three in the afternoon.", "f"), N("The last finisher came in at a quarter to eight. The next morning. The sun had come up on them twice.", "l", .5),
        N(f"And that is normal. Here is every finish on Madeira at 100 kilometres or more. Almost 6,000, nearly all of them at this race.", "h"), N("The median is 24 hours and 43 minutes. Half the finishers need more than a full day.", "m"),
        N("More than three quarters of them run into a second night.", "n"), N("The posters show the ridge at sunrise. The usual view is a head torch.", "p")], chapter="Lunch, or the morning after", tail=1.0)
V.scene("dnf", dict(r=[[k, int(C26[k]["distance_km"]), C26[k]["finishers"], C26[k]["dnf"]] for k in ("Legend", "Advanced", "Discover", "Marathon", "Starter")], src=SRC + ". MIUT 2026; finishers and DNF only, disqualified runners left out"), [
        N(f"Who doesn't come in at all? {st['Legend']} Legend runners either finished or stopped on the way.", "a"), N(f"{L26['dnf']} stopped. That is DNF: did not finish. 22 in every hundred.", "b"),
        N("Now the shorter races.", "c", .25), N(f"80 kilometres: 6 in a hundred.", "r1", .25), N("56: 5 in a hundred.", "r2", .25), N("The marathon: just one in a hundred.", "r3", .25), N(f"And in the Starter, out of {st['Starter']} people, exactly one. We would like to hear that story.", "r4")], chapter="Who finishes", tail=.9)
assert [round(pc[k]) for k in ("Legend", "Advanced", "Discover", "Marathon")] == [22, 6, 5, 1] and C26["Starter"]["dnf"] == 1
V.scene("dnfyears", dict(s=[[y, round(share[y], 1)] for y in share], avg=round(AVG, 1), src=SRC + ". Longest race of each edition; DNF as a share of finishers plus DNF"), [
        N("Over all the years, the longest race loses about one runner in four.", "a"), N(f"The hardest year was 2018: 37 in every hundred stopped.", "b")], tail=1.1)
V.scene("wall", dict(w=[[w[1], w[2]] for w in D.WALL], yrs=sorted(Y), pn=[w[1] for w in D.WALL].index("pn"), src=SRC + ". Nationality as entered; includes territories such as Hong Kong"), [
        N("Where do they come from? In 2008: nine countries.", "a"), N("Every flag here is one that had never been on the start list before.", "b"), N("2019 alone brings thirteen new ones.", "c"), N(f"By now there are {len(D.WALL)}, counting a few territories.", "d"),
        N("One entry is from Pitcairn, a small island in the middle of the Pacific. We suspect the drop-down menu.", "e")], chapter="91 flags", tail=.9)
assert sum(w[2] == 2019 for w in D.WALL) == 13 and len(NAT[2008]) == 9
V.scene("lead", dict(pt=pt, fr=fr, es=NAT[2008]["Spain"], pt0=pt[2008], p12=round(100 * pt[2012] / reg[2012]), p26=round(100 * pt[2026] / reg[2026]), src=SRC + ". Entries by nationality"), [
        N(f"The biggest group at the first MIUT was not Portuguese. It was Spanish: {NAT[2008]['Spain']}, against {pt[2008]}.", "a"), N("Then Portugal takes over, and stays in front for fifteen years.", "b"), N("France starts with two people.", "c"), N(f"In 2017 it has {fr[2017]}. In 2022, {fr[2022]}.", "d"),
        N(f"And in 2024, France is ahead: {c_(fr[2024])} to {pt[2024]}. On a Portuguese island.", "e"), N("It lasts one year. Portugal is back in front in 2025.", "f", .25), N(f"And in 2026 it's {c_(pt[2026])} to {fr[2026]}.", "h"), N("In 2012, three in four entries were Portuguese. Now it's one in three.", "g")], chapter="France v Portugal", tail=1.0)
assert 100 * pt[2012] / reg[2012] > 75 and 31 < 100 * pt[2026] / reg[2026] < 34
V.scene("women", dict(s=[[y, round(D.WOM[y], 1)] for y in sorted(Y)], src=SRC + ". Entries with a recorded sex"), [
        N(f"And who is on the line? In 2008, {Y[2008]['female']} women out of {reg[2008]}. That's 11 in every hundred.", "a"), N("By 2013 it was 24.", "b"), N("And there it stuck. For eight years it stayed around a quarter.", "c"), N("Since 2022 it has gone up every single year. In 2026: about three in ten.", "d")], chapter="Women on the start line", tail=1.1)
assert all(D.WOM[y] > D.WOM[y - 1] for y in range(2022, 2027))
COV = D.COV; nt = [k for k in COV if "<->" not in k]
V.scene("walk", dict(tr=D.TR, cov=COV, src="Data: official PR routes (OpenStreetMap lines) laid over the course; trail counted within about 55 m of it"), [
        N("Now a surprise for people who don't run. You may have been on this course already.", "a"), N(f"If you've walked the ridge from Pico do Areeiro towards Pico Ruivo, you've done one of its best parts. {COV['PR 1']} percent of that trail is on the course.", "b"),
        N(f"It isn't the only one. {len(nt)} of the numbered trails share ground with the race.".replace(str(len(nt)), W(len(nt)).capitalize()), "c"), N("So you can do it in pieces. In daylight, with lunch. Just check the official status of the trail on the day you go.", "d")], chapter="The part you can walk", tail=.9)
S = lambda k: f"{int(C26[k]['distance_km'])} kilometres"
V.scene("choose", dict(r=[[k, int(C26[k]["distance_km"]), D.GAIN[k], round(pc[k]), C26[k]["dnf"], st[k], C26[k]["fastest_time"][:5].lstrip("0"), C26[k]["slowest_time"][:5].lstrip("0")] for k in ("Starter", "Marathon", "Discover", "Advanced", "Legend")], top=D.TOP, src="Data: MIUT 2026 results; climb and profiles from miutmadeira.com. All profiles at the same scale"), [
        N("So which one is yours? All five, at the same scale.", "a"), N(f"Starter. {S('Starter')}, 500 metres of climbing. The last finisher took under five hours.", "r0"), N(f"Marathon. {S('Marathon')}, {c_(D.GAIN['Marathon'])} metres up. It has the most finishers of the five.", "r1"),
        N(f"Discover. {S('Discover')}, {c_(D.GAIN['Discover'])} metres up. The first one that can eat the whole day.", "r2"), N(f"Advanced. {S('Advanced')}, {c_(D.GAIN['Advanced'])} metres up. The slowest needed nearly 25 hours.", "r3"), N(f"And Legend. {S('Legend')}, {c_(D.GAIN['Legend'])} metres up. The last one in took nearly 32 hours. Pack a second set of batteries.", "r4")], chapter="Which distance is yours?", tail=1.4)
assert last[0] == 31 and last[1] > 40 and hm(C26["Starter"]["slowest_time"])[0] == 4 and hm(C26["Discover"]["slowest_time"])[0] == 14 and hm(C26["Advanced"]["slowest_time"])[:2] == [24, 43] and D.GAIN["Starter"] == 500
V.theme["stripEnd"] = V.t
V.scene("pitch", {}, [N("The race results, the course profiles and the official trail status are all in one app: Madeira Ativa.", "a")], chapter="Madeira Ativa", tail=1.0, min=7)
V.scene("endcard", {}, [N("Scan the code, or use the link below.")], min=8)
V.scene("endscreen", dict(title="Next on Madeira", l1="Guess the trail from its profile", l2="More from Madeira Ativa"), [N("Next: can you recognise a trail from its elevation profile alone?")], min=20, lead=.6)
V.build()
