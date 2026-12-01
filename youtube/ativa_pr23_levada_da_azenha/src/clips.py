import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); RAW = f"{H}/../alb2/raw/IMG_3663.MOV"
C = {"start": (17, 24), "wash": (37.5, 44.5), "hills": (46, 53), "wall": (66.5, 73.5), "terr": (134, 141), "gardens": (180, 187), "rock": (269.5, 276.5), "fall": (349, 356),
     "mill": (355.5, 362), "stones": (366.3, 372.5), "water": (417, 424), "walls": (504.5, 511.5), "curve": (560, 567), "bridge": (599, 606), "monstera": (113, 120)}
json.dump(C, open(f"{H}/clips.json", "w"))
for k, (a, b) in C.items():
    o = f"{H}/clips/{k}.mp4"; trf = f"{H}/clips/{k}.trf"
    if os.path.exists(o): continue
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", RAW, "-vf", f"scale=1080:1920,vidstabdetect=shakiness=6:accuracy=12:result={trf}", "-f", "null", "-"], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", RAW, "-vf", f"scale=1080:1920:flags=lanczos,vidstabtransform=input={trf}:smoothing=20:zoom=4:optzoom=0:interpol=bicubic,unsharp=5:5:0.4,fps=30,format=yuv420p",
                    "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-c:a", "aac", "-ac", "2", "-ar", "48000", o], check=True); print(k, flush=True)
