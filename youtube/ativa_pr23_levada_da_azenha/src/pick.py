"""Refine hand-picked windows of the PR 23 walk by local sharpness/shake; write plan.json."""
import cv2, json, subprocess, numpy as np
RAW = "../alb2/raw/IMG_3663.MOV"; FPS = 10; W, H = 180, 320
EXCL = [(7, 14.5), (54.5, 59.5), (237.5, 243.5), (313.5, 337.5), (362.5, 366)]
# (key, target start, length, fixed?)
WANT = [("start", 15.5, 9, 0), ("wash", 35.5, 8, 0), ("hills1", 45, 9, 0), ("wall", 65, 9, 0), ("monstera", 110, 9, 0), ("terraces", 137, 9, 0),
        ("hills2", 163, 9, 0), ("gardens", 177, 9, 0), ("strelitzia", 213.5, 5.5, 0), ("houses", 222.5, 9, 0), ("rock", 266.5, 9, 0), ("forest", 281, 8, 0),
        ("overhang", 296, 9, 0), ("fall", 347, 7, 0), ("mill", 355.5, 6.5, 0), ("stones", 366.3, 6.2, 1), ("rail", 400, 9, 0), ("water", 417, 9, 0),
        ("green", 447, 9, 0), ("walls", 502, 9, 0), ("curve", 560, 9, 0), ("capit", 581.4, 4.4, 1), ("bridge", 598, 9, 0)]
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", RAW, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
sharp = np.array([cv2.Laplacian(x, cv2.CV_32F).var() for x in fr]); sh = [0.0]
for a, b in zip(fr[:-1], fr[1:]): sh.append(float(np.hypot(*cv2.phaseCorrelate(a, b)[0])))
sh = np.array(sh); jit = np.abs(sh - np.convolve(sh, np.ones(FPS) / FPS, "same")); sn = sharp / np.median(sharp)
def ok(t0, d): return all(t0 + d <= a or t0 >= b for a, b in EXCL)
def score(t0, d):
    i, w = int(t0 * FPS), int(d * FPS); return float(np.mean(sn[i:i + w]) - 1.5 * np.mean(jit[i:i + w]) - 3 * np.mean(sn[i:i + w] < 0.5))
plan = []; prev_end = 0
for k, t, d, fixed in WANT:
    cands = [t] if fixed else [t + x / 4 for x in range(-8, 9)]
    cands = [c for c in cands if ok(c, d) and c >= prev_end + 0.5] or [t]
    best = max(cands, key=lambda c: score(c, d)); plan.append({"key": k, "t0": round(best, 1), "dur": d, "score": round(score(best, d), 2)}); prev_end = best + d
    print(plan[-1])
json.dump(plan, open("plan.json", "w"), indent=1)
