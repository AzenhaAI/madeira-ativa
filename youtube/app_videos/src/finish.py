#!/usr/bin/env python3
"""Burn subtitles per language and build a multi-track master. Usage: finish.py <app> <name>"""
import os, subprocess, sys
H_ = os.path.dirname(os.path.abspath(__file__)); APP, NAME = sys.argv[1:3]; OUT = f"{H_}/out_{APP}"
M = f"{OUT}/{NAME}.mp4"; LANGS = ["en", "pt", "de", "ru"]; ISO = {"en": "eng", "pt": "por", "de": "deu", "ru": "rus"}
STYLE = "FontName=Inter SemiBold,FontSize=21,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,BackColour=&H38000000,BorderStyle=4,Outline=0,Shadow=0,MarginV=22,Alignment=2"
os.makedirs(f"{OUT}/final", exist_ok=True)
for lg in LANGS:
    srt = f"{OUT}/{NAME}.en.srt" if lg == "en" else f"{OUT}/{NAME}.{lg}.srt"
    aud = ["-i", M] if lg == "en" else ["-i", f"{OUT}/{NAME}.{lg}.m4a"]
    out = f"{OUT}/final/{NAME}_{lg}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", M, *aud, "-vf", f"subtitles={srt}:fontsdir=/usr/share/fonts/opentype/inter:force_style='{STYLE}'",
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "copy", "-metadata:s:a:0", f"language={ISO[lg]}", "-movflags", "+faststart", out], check=True)
    print(out)
# one file with all audio tracks and soft subtitles
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", M] + sum([["-i", f"{OUT}/{NAME}.{lg}.m4a"] for lg in LANGS[1:]], []) + \
      sum([["-i", f"{OUT}/{NAME}.{lg}.srt"] for lg in LANGS], [])
maps = ["-map", "0:v", "-map", "0:a"] + sum([["-map", f"{i}:a"] for i in (1, 2, 3)], []) + sum([["-map", f"{i}:s"] for i in (4, 5, 6, 7)], [])
meta = []
for i, lg in enumerate(LANGS):
    NM = {"en": "English", "pt": "Português (Portugal)", "de": "Deutsch", "ru": "Русский"}
    meta += [f"-metadata:s:a:{i}", f"language={ISO[lg]}", f"-metadata:s:a:{i}", f"title={NM[lg]}", f"-metadata:s:a:{i}", f"handler_name={NM[lg]}", f"-metadata:s:s:{i}", f"language={ISO[lg]}", f"-metadata:s:s:{i}", f"title={NM[lg]}"]
subprocess.run(cmd + maps + ["-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text", "-disposition:a:0", "default", "-disposition:a:1", "0", "-disposition:a:2", "0", "-disposition:a:3", "0", "-disposition:s:0", "0", "-disposition:s:1", "0", "-disposition:s:2", "0", "-disposition:s:3", "0"] + meta + ["-movflags", "+faststart", f"{OUT}/final/{NAME}_multitrack.mp4"], check=True)
for lg in LANGS:
    src = f"{OUT}/{NAME}.{lg}.srt"; subprocess.run(["cp", src, f"{OUT}/final/"])
    if lg != "en": subprocess.run(["cp", f"{OUT}/{NAME}.{lg}.m4a", f"{OUT}/final/"])
print("done")
