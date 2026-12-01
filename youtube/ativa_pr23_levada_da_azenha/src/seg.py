"""Render one slow-motion segment. seg.py <key> wide|tall"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); RAW = f"{H}/../alb2/raw/IMG_3663.MOV"; SPEED = 0.6
w = next(x for x in json.load(open(os.environ.get("PLAN", f"{H}/plan.json"))) if x["key"] == sys.argv[1]); mode = sys.argv[2]
out = f"{H}/{mode}"; os.makedirs(out, exist_ok=True); o = f"{out}/{w['key']}.mp4"; trf = f"{out}/{w['key']}.trf"
if os.path.exists(o): sys.exit()
gw, gh = (608, 1080) if mode == "wide" else (1080, 1920); base = f"scale={gw}:{gh}:flags=lanczos"; d = w["dur"] / SPEED
run = lambda *a: subprocess.run(list(a), check=True)
run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(w["t0"]), "-t", str(w["dur"]), "-i", RAW, "-vf", f"{base},vidstabdetect=shakiness=6:accuracy=12:result={trf}", "-f", "null", "-")
core = (f"{base},vidstabtransform=input={trf}:smoothing=25:zoom=4:optzoom=0:interpol=bicubic,unsharp=5:5:0.4,setpts=PTS/{SPEED},"
        f"minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,trim=duration={d:.3f},setpts=PTS-STARTPTS")
if mode == "wide":
    vf = core + ",split[f][b];[b]scale=192:-2,crop=192:108,gblur=sigma=6,scale=1920:1080,eq=brightness=-0.12:saturation=0.8[bb];[bb][f]overlay=(W-w)/2:0,format=yuv420p"
    run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(w["t0"]), "-t", str(w["dur"]), "-i", RAW, "-an", "-filter_complex", vf, "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-r", "30", o + ".tmp.mp4")
else:
    run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(w["t0"]), "-t", str(w["dur"]), "-i", RAW, "-an", "-vf", core + ",format=yuv420p", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-r", "30", o + ".tmp.mp4")
os.rename(o + ".tmp.mp4", o); print("seg", w["key"], mode, flush=True)
