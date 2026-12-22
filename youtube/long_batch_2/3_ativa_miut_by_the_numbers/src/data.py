"""All numbers of the video, derived from the Madeira Ativa data files (read-only)."""
import json, math, re, datetime as dt
D = "/home/user/madeira-ativa/ativa/"; J = lambda f: json.load(open(D + f))
M = J("miut_data.json"); EL = {r["name"]: r for r in J("elevation.json")["races"] if r["group"] == "MIUT"}
Y = {y["year"]: y for y in M}
FIX = {"Great Britain": "United Kingdom", "Netherlands (Holland)": "Netherlands", "Morrocco": "Morocco", "Português": "Portugal", "Colombia ": "Colombia", "Macau": "Macao"}
def nat(y):
    n = {}
    for a in Y[y]["nationalities"]: k = FIX.get(a["Label"], a["Label"]); n[k] = n.get(k, 0) + a["Value"]
    return n
NAT = {y: nat(y) for y in Y}
ISO = dict(zip("""Portugal|France|Spain|Poland|Germany|Belgium|Italy|United Kingdom|Switzerland|Romania|Canada|Brazil|United States of America|Netherlands|Norway|Hungary|Sweden|Austria|Finland|Latvia|Czechia/Czech Republic|Denmark|Slovakia|Ukraine|Croatia|Slovenia|Lithuania|Ireland|Australia|Argentina|Bulgaria|Luxembourg|Japan|Hong Kong|South Africa|Ecuador|Greece|Mexico|Israel|Venezuela|Turkey|China|Iceland|Serbia|Russian Federation|Philippines|Angola|Morocco|Thailand|Colombia|Estonia|Chile|Tunisia|Macedonia|Malta|Peru|New Zealand (Aotearoa)|Kazakhstan|Singapore|Guatemala|Vietnam|Georgia|Algeria|Andorra|South Korea|Malaysia|Macao|Bosnia and Herzegovina|Cyprus|Egypt|India|Jordan|Trinidad and Tobago|Nicaragua|Belarus|Cambodia|Mauritius|Moldavia|Nepal|Pitcairn|TAIWÁN|Uganda|Costa Rica|Paraguay|Albania|El Salvador|Kyrgyzstan|Azerbaijan|Ivory Coast|Puerto Rico|Kenya""".split("|"),
 "pt fr es pl de be it gb ch ro ca br us nl no hu se at fi lv cz dk sk ua hr si lt ie au ar bg lu jp hk za ec gr mx il ve tr cn is rs ru ph ao ma th co ee cl tn mk mt pe nz kz sg gt vn ge dz ad kr my mo ba cy eg in jo tt ni by kh mu md np pn tw ug cr py al sv kg az ci pr ke".split()))
WALL = []
for y in sorted(Y):
    for k, _ in sorted(NAT[y].items(), key=lambda z: -z[1]):
        if k not in [w[0] for w in WALL]: WALL.append((k, ISO[k], y))
LONG = [(y["year"], c["finishers"], c["dnf"]) for y in M for c in [max(y["competitions"], key=lambda c: c["distance_km"])]]
WOM = {y: 100 * v["female"] / (v["male"] + v["female"]) for y, v in Y.items()}
C26 = {c["name"]: c for c in Y[2026]["competitions"]}
PROF = {k: EL[n]["profile"] for k, n in dict(Legend="MIUT Legend", Advanced="MIUT Advanced 80km", Discover="MIUT Discover 56km", Marathon="MIUT Marathon 42km", Starter="MIUT Starter").items()}
GAIN = {k: EL[n]["elevation_gain"] for k, n in dict(Legend="MIUT Legend", Advanced="MIUT Advanced 80km", Discover="MIUT Discover 56km", Marathon="MIUT Marathon 42km", Starter="MIUT Starter").items()}
TOP = EL["MIUT Legend"]["max_elevation"]
def elev(k, P=PROF["Legend"]):
    for a, b in zip(P, P[1:]):
        if a[0] <= k <= b[0]: return a[1] + (b[1] - a[1]) * (k - a[0]) / ((b[0] - a[0]) or 1)
def ext(lo, hi, f): return f((q for q in PROF["Legend"] if lo <= q[0] <= hi), key=lambda q: q[1])
TP = [ext(3, 7, min), ext(12, 20, max), ext(18, 25, min), ext(25, 34, max), ext(36, 43, min), ext(46, 50, max), ext(53, 60, min), ext(64, 70, max), ext(71, 74, max)]
# --- map: outline box <-> lat/lon (calibrated on the capes, checked: every trail and course point falls inside the outline)
LW, LN, SX, SY = -17.2657, 32.8713, 1705, 2025
XY = lambda q: [round((q[1] - LW) * SX, 1), round((LN - q[0]) * SY, 1)]
ISL = J("island.json")["path"]
_t = [r for r in J("tracks.json")["races"] if r["name"] == "MIUT"][0]["points"]
def hav(a, b):
    p = math.pi / 180; d = math.sin((b[0] - a[0]) * p / 2) ** 2 + math.cos(a[0] * p) * math.cos(b[0] * p) * math.sin((b[1] - a[1]) * p / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(d))
_c = [0]
for a, b in zip(_t, _t[1:]): _c.append(_c[-1] + hav(a, b))
KM = PROF["Legend"][-1][0]
TRACK = [XY(q) + [round(c / _c[-1] * KM, 2)] for q, c in zip(_t, _c)]
TRACK = TRACK[::3] + [TRACK[-1]]
COV = {k: r["coverage_pct"] for k, v in J("trail_races.json")["trails"].items() for r in v if r["race"] == "MIUT"}
TR = {}
for t in J("trails_geo.json")["trails"]:
    if t["code"] in COV and t["lines"][0][0][0] < 33: TR[t["code"]] = dict(name=t["name"], d=" ".join("M" + "L".join("%.1f %.1f" % tuple(XY(q)) for q in l) for l in t["lines"]))
def cover(code):   # our own check of coverage: share of trail length within 55 m of the course
    t = [t for t in J("trails_geo.json")["trails"] if t["code"] == code][0]; L = n = 0
    seg = list(zip(_t, _t[1:])); kx, ky = 111.32 * math.cos(math.radians(32.75)), 110.9
    def near(q):
        b = 9
        for a, c in seg:
            if abs(a[0] - q[0]) > .01 or abs(a[1] - q[1]) > .01: continue
            x1, y1, x2, y2 = (a[1] - q[1]) * kx, (a[0] - q[0]) * ky, (c[1] - q[1]) * kx, (c[0] - q[0]) * ky; dx, dy = x2 - x1, y2 - y1; l = dx * dx + dy * dy or 1e-12
            u = min(1, max(0, -(x1 * dx + y1 * dy) / l)); b = min(b, math.hypot(x1 + u * dx, y1 + u * dy))
        return b
    for l in t["lines"]:
        for a, b in zip(l, l[1:]): d = hav(a, b); L += d; n += d * (near(a) < .055)
    return 100 * n / L
def sun(y, m, d, lat=32.75, lon=-16.95, tz=1):   # NOAA sunrise equation, local summer time (UTC+1), decimal hours
    N = dt.date(y, m, d).timetuple().tm_yday; g = 2 * math.pi / 365 * (N - 1 + .5)
    e = 229.18 * (.000075 + .001868 * math.cos(g) - .032077 * math.sin(g) - .014615 * math.cos(2 * g) - .040849 * math.sin(2 * g))
    de = .006918 - .399912 * math.cos(g) + .070257 * math.sin(g) - .006758 * math.cos(2 * g) + .000907 * math.sin(2 * g) - .002697 * math.cos(3 * g) + .00148 * math.sin(3 * g)
    H = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(math.radians(lat)) * math.cos(de)) - math.tan(math.radians(lat)) * math.tan(de)))
    return (720 - 4 * (lon + H) - e) / 60 + tz, (720 - 4 * (lon - H) - e) / 60 + tz
SR1, SS1 = sun(2026, 4, 25); SR2, SS2 = sun(2026, 4, 26)
hms = lambda s: sum(int(v) / 60 ** i for i, v in enumerate(s.split(":")))
U = J("time_distributions.json")["Ultra 100+"]
LONGFIN = sum(c["finishers"] for y in M for c in y["competitions"] if c["distance_km"] >= 100)
AFTER = sum(b["count"] for b in U["bins"] if b["from"] >= SS1 * 60) / U["count"] * 100
if __name__ == "__main__":
    print("wall", len(WALL), [w for w in WALL if w[0] == "Pitcairn"], {y: sum(w[2] == y for w in WALL) for y in Y})
    print("turning points", TP); print("sun", SR1, SS1, SR2); print("after 2nd sunset %.1f, own %.1f%%" % (AFTER, 100 * LONGFIN / U["count"]), U["median"] / 60, U["p25"] / 60)
    print(COV); print({k: round(cover(k)) for k in ("PR 1", "PR 1.3", "PR 21", "PR 5")}); print(set(TR) ^ set(COV))
    import sys; sys.path.insert(0, "/tmp/claude-0/s/612844090896/scratchpad/lv/engine"); from icons import icons
    for w in WALL:
        try: icons(["flag:" + w[1]])
        except Exception as e: print("no flag", w)
