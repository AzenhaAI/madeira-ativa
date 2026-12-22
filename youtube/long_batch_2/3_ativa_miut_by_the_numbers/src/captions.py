"""Captions for this video: break at sentences and clauses, never inside a phrase if it can be avoided; hold each one long enough to read."""
from lv import Video, srt_time
import re
LINE, MINHOLD = 44, 1.2
CONJ = {"and", "or", "but", "because", "which", "that", "at", "in", "with", "to", "is", "are", "from", "against", "was", "loses", "run"}
def lines(p):   # best two-line split, or None
    if len(p) <= 42: return p
    w, best = p.split(), None
    for k in range(1, len(w)):
        a, b = " ".join(w[:k]), " ".join(w[k:])
        if max(len(a), len(b)) > LINE: continue
        if w[k - 1] == 'came': continue
        c = abs(len(a) - len(b)) + (0 if a[-1] in ".?!" else 6 if a[-1] in ",;:" else 14 if w[k].lower() in CONJ else 26) + (30 if min(len(a), len(b)) < 8 else 0)
        if best is None or c < best[0]: best = (c, a + "\n" + b)
    return best and best[1]
def split(text, sec):
    w = text.split(); n = len(w); B = [(0, [])] + [None] * n; tot = len(text)
    for j in range(1, n + 1):
        for i in range(j):
            p = " ".join(w[i:j])
            if B[i] is None or len(p) > 86 or lines(p) is None: continue
            e = w[j - 1][-1]; c = 6 + (0 if j == n or e in ".?!" else 5 if e in ",;:" else 14 if w[j].lower() in CONJ else 40) + (12 if sec * len(p) / tot < MINHOLD else 0)
            c += 4 * len(re.findall(r"[.?!] ", p)) if len(p) > 60 else 0
            if B[j] is None or B[i][0] + c < B[j][0]: B[j] = (B[i][0] + c, B[i][1] + [p])
    return B[n][1]
class Vid(Video):
    def _write_text(self):
        super()._write_text(); out = []
        for a, b, text in self.caps:
            ps = split(text, b - a); tot = sum(map(len, ps)); t = a
            for p in ps: d = (b - a) * len(p) / tot; out.append([t, t + d, lines(p)]); t += d
        for k, x in enumerate(out):
            x[1] = min(max(x[1], x[0] + MINHOLD), out[k + 1][0] - .02 if k + 1 < len(out) else self.t)
        open(f"{self.out}/{self.name}.en.srt", "w").write("".join(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{p}\n\n" for i, (a, b, p) in enumerate(out, 1)))
