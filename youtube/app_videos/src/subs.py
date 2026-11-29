"""Subtitle cue builder shared by the English build and the dubs.
Max 42 characters per line, max 2 lines per cue, splits at clause boundaries, no flash cues under ~1.2 s,
and no overlaps (each cue ends just before the next starts)."""
import re

MAXC, MINDUR = 42, 1.2


def wrap(text, n=MAXC):
    words, lines, cur = text.split(), [], ""
    for w in words:
        c = (cur + " " + w).strip()
        if len(c) <= n or not cur: cur = c
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def split_parts(text):
    """Split text into parts that each fit in two lines, preferring sentence, then clause, then balanced word breaks."""
    if len(wrap(text)) <= 2: return [text]
    for pat in (r"(?<=[.!?…])\s+", r"(?<=[,;:—–])\s+"):
        bits = [b for b in re.split(pat, text) if b]
        if len(bits) > 1:
            # greedy: join bits while they still fit in two lines
            out, cur = [], ""
            for b in bits:
                c = (cur + " " + b).strip()
                if cur and len(wrap(c)) > 2: out.append(cur); cur = b
                else: cur = c
            out.append(cur)
            if len(out) > 1: return sum((split_parts(o) for o in out), [])
    words = text.split(); half = len(words) // 2
    return split_parts(" ".join(words[:half])) + split_parts(" ".join(words[half:]))


def make_cues(items, top=()):
    """items: [(t0, t1, text)] -> [(t0, t1, [line, line])]"""
    cues = []
    for t0, t1, text in items:
        parts = split_parts(text)
        # merge tiny parts into neighbours when the result still fits in two lines
        merged = []
        for p in parts:
            if merged and (len(p) < 18 or len(merged[-1]) < 18) and len(wrap(merged[-1] + " " + p)) <= 2: merged[-1] += " " + p
            else: merged.append(p)
        # merge parts that would be shown < 1.2 s into a neighbour when it still fits two lines
        while len(merged) > 1:
            tot = sum(len(p) for p in merged); durs = [(t1 - t0) * len(p) / tot for p in merged]
            k = min(range(len(merged)), key=lambda i: durs[i])
            if durs[k] >= MINDUR: break
            j = k - 1 if k > 0 else k + 1; lo, hi = min(j, k), max(j, k)
            joined = merged[lo] + " " + merged[hi]
            if len(wrap(joined)) > 2: break
            merged[lo:hi + 1] = [joined]
        tot = sum(len(p) for p in merged); a = t0
        for k, p in enumerate(merged):
            b = t0 + (t1 - t0) * sum(len(x) for x in merged[:k + 1]) / tot
            cues.append([a, b, wrap(p)]); a = b
    cues.sort(key=lambda c: c[0])
    for k, c in enumerate(cues):
        nxt = cues[k + 1][0] if k + 1 < len(cues) else c[1] + 2
        c[1] = min(max(c[1] + 0.25, c[0] + MINDUR), nxt - 0.03)
    for c in cues:
        if any(a <= c[0] < b for a, b in top): c[2] = ["{\\an8}" + c[2][0]] + c[2][1:]
    return [tuple(c) for c in cues]


def srt(cues, path):
    def ts(x):
        h, r = divmod(max(0, x), 3600); m, s = divmod(r, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"
    with open(path, "w") as f:
        for n, (a, b, lines) in enumerate(cues, 1): f.write(f"{n}\n{ts(a)} --> {ts(b)}\n" + "\n".join(lines) + "\n\n")
