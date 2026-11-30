"""Score every people-free raw clip per 0.5 s for sharpness and shake; pick calm windows in walk order."""
import cv2, glob, json, os, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); RAW = f"{H}/../icloud/raw"
W, Hh, FPS = 180, 320, 10
res = {}
for f in sorted(glob.glob(f"{RAW}/*.MOV")):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-vf", f"fps={FPS},scale={W}:{Hh}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, Hh, W).astype(np.float32)
    sharp = np.array([cv2.Laplacian(x, cv2.CV_32F).var() for x in fr])
    sh = [0.0]
    for a, b in zip(fr[:-1], fr[1:]):
        (dx, dy), _ = cv2.phaseCorrelate(a, b); sh.append(float(np.hypot(dx, dy)))
    sh = np.array(sh)
    # jitter = deviation of motion from its 1 s moving average (walking forward is fine, shaking is not)
    k = np.ones(FPS) / FPS; jit = np.abs(sh - np.convolve(sh, k, "same"))
    res[os.path.basename(f)] = {"sharp": sharp.tolist(), "jit": jit.tolist(), "dur": len(fr) / FPS}
    print(os.path.basename(f), f"{len(fr)/FPS:.0f}s sharp med {np.median(sharp):.0f} jit med {np.median(jit):.2f}", flush=True)
json.dump(res, open(f"{H}/slow_scores.json", "w"))

# pick windows
WIN, plan = 9.0, []
for name, r in res.items():
    s = np.array(r["sharp"]); j = np.array(r["jit"]); n = len(s); w = int(WIN * FPS)
    if n < w: continue
    sn = s / np.median(s)
    score = np.array([np.mean(sn[i:i + w]) - 1.5 * np.mean(j[i:i + w]) - 3 * np.mean(sn[i:i + w] < 0.5) for i in range(n - w)])
    k = max(1, min(3, int(r["dur"] // 30)))
    picked = []
    for i in np.argsort(-score):
        if all(abs(i - p) >= w for p in picked) and i / FPS > 0.5 and (i + w) / FPS < r["dur"] - 0.5:
            picked.append(int(i))
        if len(picked) == k: break
    for i in sorted(picked): plan.append({"src": name, "t0": round(i / FPS, 1), "dur": WIN, "score": round(float(score[i]), 2)})
json.dump(plan, open(f"{H}/slow_plan.json", "w"), indent=1)
print(len(plan), "windows,", sum(p["dur"] for p in plan), "s source")
for p in plan: print(p)
