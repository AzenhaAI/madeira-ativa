"""Everything the video shows is computed here from the Madeira Ativa data files (read only)."""
import json, math, re
import numpy as np
B = "/home/user/madeira-ativa/ativa/"
J = lambda f: json.load(open(B + f))
LEV = {x["code"]: x for x in J("levadas.json")["levadas"] if x["island"] == "Madeira"}
FACT = {k.split("|")[0]: v for k, v in J("trail_facts.json")["trails"].items() if k.endswith("|Madeira")}
GEO = {x["code"]: x for x in J("trails_geo.json")["trails"] if x["lines"][0][0][0] < 32.95}  # the rest is Porto Santo
RACES = J("trail_races.json")["trails"]; ISL = J("island.json")

# ---- map: lat/lon -> the 1000 x 481.9 box of island.json, fitted on three named points of that file
# (their coordinates stand next to the names in ativa/ui/pages.js); checked below against every trail line.
_A = {"arieiro": (32.735, -16.929), "airport": (32.698, -16.774), "portomoniz": (32.867, -17.169)}
_fit = lambda j, i: np.polyfit([_A[n][j] for n in _A], [ISL["pts"][n][i] for n in _A], 1)
_ax, _ay = _fit(1, 0), _fit(0, 1)
xy = lambda la, lo: (_ax[0] * lo + _ax[1], _ay[0] * la + _ay[1])
assert abs(-_ay[0] / _ax[0] * math.cos(math.radians(32.75)) - 1) < .01
_poly = np.array([[float(a) for a in m.split()] for m in re.findall(r"[ML]([\d. ]+)", ISL["path"])])

def _in(x, y):
    c = False
    for i in range(len(_poly)):
        (x1, y1), (x2, y2) = _poly[i], _poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c

def chain(code):
    """segments of a trail, ordered from the start of the profile, joined where the ends touch"""
    seg = [[xy(*p) for p in l] for l in GEO[code]["lines"]]
    ends = LEV[code]["access"]["ends"]; e = min(ends, key=lambda e: abs(e["elev"] - LEV[code]["profile"][0])); cur = xy(e["lat"], e["lon"])
    out = []; d = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    while seg:
        i, r = min(((i, r) for i in range(len(seg)) for r in (0, 1)), key=lambda q: d(seg[q[0]][-q[1]], cur))
        s = seg.pop(i); s = s[::-1] if r else s
        if out and d(out[-1][-1], s[0]) < .02: out[-1] += s[1:]
        else: out.append(list(s))
        cur = s[-1]
    return out

def dpath(lines, nd=2):
    f = lambda v: ("%.*f" % (nd, v)).rstrip("0").rstrip(".")
    return "".join("M" + "L".join(f"{f(x)} {f(y)}" for x, y in l) for l in lines)

NET = {}  # every marked trail on the island of Madeira, for the faint network
for c in LEV:
    if c not in GEO: continue
    ls = [[xy(*p) for p in l] for l in GEO[c]["lines"]]; q = [p for l in ls for p in l]
    if c != "PR 8": assert sum(_in(*p) for p in q) / len(q) > .97, c
    NET[c] = dpath([l[::2] + ([l[-1]] if len(l) % 2 == 0 else []) for l in ls], 1)

# ---- profiles
def med3(a):
    a = np.array(a, float); b = a.copy(); b[1:-1] = np.median(np.stack([a[:-2], a[1:-1], a[2:]]), 0); return b

def smooth(p, n):
    """median of 3 (removes one-point spikes of the elevation model), then a monotone curve"""
    y = med3(p); x = np.linspace(0, 1, len(y)); h = np.diff(x); s = np.diff(y) / h; m = np.zeros(len(y)); m[0], m[-1] = s[0], s[-1]
    for i in range(1, len(y) - 1): m[i] = 0 if s[i - 1] * s[i] <= 0 else 2 * s[i - 1] * s[i] / (s[i - 1] + s[i])
    q = np.linspace(0, 1, n); k = np.clip(np.searchsorted(x, q, "right") - 1, 0, len(h) - 1); t = (q - x[k]) / h[k]
    return y[k] * (2 * t ** 3 - 3 * t ** 2 + 1) + m[k] * h[k] * (t ** 3 - 2 * t ** 2 + t) + y[k + 1] * (3 * t ** 2 - 2 * t ** 3) + m[k + 1] * h[k] * (t ** 3 - t ** 2)

def km1(s): return float(re.match(r"\s*([\d.,]+)", s).group(1).replace(",", "."))
def rt(s):
    m = re.search(r"\(([\d.,]+) km round trip\)", s); return float(m.group(1).replace(",", ".")) if m else None
def hm(m): return f"{m} min" if m < 60 else (f"{m // 60} h" + (f" {m % 60:02d}" if m % 60 else ""))
num = lambda v: f"{v:,.0f}"
dec = lambda v: ("%.1f" % v).rstrip("0").rstrip(".")

def trail(code):
    x, f = LEV[code], FACT[code]; L = km1(f["distance"]); raw = x["profile"]; p = smooth(raw, max(60, min(200, 3 * len(raw))))
    top, bot = f.get("alt_max"), f.get("alt_min")
    ps = chain(code); q = [a for l in ps for a in l]; bb = [min(a[0] for a in q), min(a[1] for a in q), max(a[0] for a in q), max(a[1] for a in q)]
    return dict(code=code, name=x["name"], len=L, rt=rt(f["distance"]), time=hm(f["duration_min"]), min=f["duration_min"], diff=f["difficulty"], top=top, bot=bot,
                raw=raw, hi=int(max(raw)), lo=int(min(raw)), p=[round(float(v), 1) for v in p], line=dpath(ps), bb=[round(v, 2) for v in bb], tun=x["exposure"]["tunnels"], tunm=x["exposure"]["tunnel_m"])

def at(code, km):  # raw height at a distance
    r = LEV[code]["profile"]; return float(np.interp(km / km1(FACT[code]["distance"]), np.linspace(0, 1, len(r)), r))
def part(code, a, b):  # raw heights between two distances
    r = LEV[code]["profile"]; L = km1(FACT[code]["distance"]); return [v for i, v in enumerate(r) if a <= i / (len(r) - 1) * L <= b]
def cov(code, race="MIUT"): return next(q["coverage_pct"] for q in RACES[code] if q["race"] == race)

# ---- decorative contour lines for the background (marching squares on a fixed synthetic surface)
def contours(seed=11, step=20, levels=11):
    g = np.random.default_rng(seed); X, Y = np.meshgrid(np.arange(-20, 1961, step), np.arange(-20, 1121, step)); F = np.zeros(X.shape)
    for _ in range(16):
        cx, cy, s, a = g.uniform(-100, 2020), g.uniform(-100, 1180), g.uniform(140, 420), g.uniform(-.7, 1); F += a * np.exp(-((X - cx) ** 2 + 1.5 * (Y - cy) ** 2) / (2 * s * s))
    out = []
    for lv in np.linspace(F.min(), F.max(), levels + 2)[1:-1]:
        segs = {}
        for j in range(F.shape[0] - 1):
            for i in range(F.shape[1] - 1):
                c = [(X[j, i], Y[j, i], F[j, i]), (X[j, i + 1], Y[j, i + 1], F[j, i + 1]), (X[j + 1, i + 1], Y[j + 1, i + 1], F[j + 1, i + 1]), (X[j + 1, i], Y[j + 1, i], F[j + 1, i])]; pt = []
                for a, b in zip(c, c[1:] + c[:1]):
                    if (a[2] > lv) != (b[2] > lv): t = (lv - a[2]) / (b[2] - a[2]); pt.append((round(a[0] + t * (b[0] - a[0]), 1), round(a[1] + t * (b[1] - a[1]), 1)))
                for u, v in zip(pt[::2], pt[1::2]): segs.setdefault(u, []).append(v); segs.setdefault(v, []).append(u)
        while segs:
            u = next((k for k in segs if len(segs[k]) == 1), next(iter(segs))); l = [u]
            while segs.get(u):
                v = segs[u].pop(); segs[v].remove(u)
                if not segs[u]: del segs[u]
                l.append(v); u = v
            segs.pop(u, None) if not segs.get(u) else None
            if len(l) > 4:
                d = f"M{l[0][0]:.0f} {l[0][1]:.0f}"
                for a, b in zip(l[1:-1], l[2:]): d += f"Q{a[0]:.0f} {a[1]:.0f} {(a[0] + b[0]) / 2:.0f} {(a[1] + b[1]) / 2:.0f}"
                out.append(d + f"L{l[-1][0]:.0f} {l[-1][1]:.0f}")
    return "".join(out)

if __name__ == "__main__":
    T = {c: trail(c) for c in "PR 10,PR 1.1,PR 6,PR 11,PR 2,PR 22,PR 9,PR 13,PR 17,PR 1,PR 8,PR 20,PR 6.2,PR 21".split(",")}
    for c, t in T.items(): print(c, t["name"], t["len"], t["rt"], t["time"], t["diff"], "official", t["top"], t["bot"], "| model", t["raw"][0], "->", t["raw"][-1], t["lo"], t["hi"], "| up", sum(max(0, b - a) for a, b in zip(t["raw"], t["raw"][1:])), LEV[c]["ascent_m"], "tun", t["tun"], t["tunm"], "bb", t["bb"], len(t["line"]))
    s = part("PR 10", 0, 7.5); print("PR 10 first 7.5 km", min(s), max(s)); s = part("PR 6", 2.3, 4.3); print("PR 6 flat", min(s), max(s), at("PR 6", 2.3))
    s = part("PR 9", 0, 7.3); print("PR 9 first 7.3", min(s), max(s)); print("contours", len(contours()))
