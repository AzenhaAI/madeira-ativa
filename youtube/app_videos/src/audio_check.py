#!/usr/bin/env python3
"""Audio QA: transcribe every narration line (faster-whisper small) and flag lines whose words don't match the script;
then loudness, true peak and long silences of the final mp4. Usage: audio_check.py <lines.json> <vo_dir_glob_prefix> <final.mp4>"""
import json, re, subprocess, sys, glob, os, numpy as np
from faster_whisper import WhisperModel
lines_json, vodir, mp4 = sys.argv[1:4]
m = WhisperModel("small", compute_type="int8")
norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", s.lower()).split()
bad = []
for wav in sorted(glob.glob(f"{vodir}/*.wav")):
    ref = open(wav + ".txt").read().split("|")[0]
    a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    hyp = " ".join(s.text for s in m.transcribe(np.frombuffer(a, np.float32), language="en", beam_size=5)[0])
    r, h = norm(ref), norm(hyp)
    miss = [w for w in r if w not in h and not w.isdigit()]
    score = 1 - len(miss) / max(1, len(r))
    if score < 0.9: bad.append((os.path.basename(wav), round(score, 2), miss[:8], hyp[:140]))
print(f"lines checked: {len(glob.glob(vodir + '/*.wav'))}, flagged: {len(bad)}")
for b in bad: print("  FLAG", b)
o = subprocess.run(["ffmpeg", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]; TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", o)[-1]
s = subprocess.run(["ffmpeg", "-i", mp4, "-af", "silencedetect=n=-45dB:d=2.5", "-f", "null", "-"], capture_output=True, text=True).stderr
sil = re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", s)
print(f"loudness {I} LUFS, true peak {TP} dBFS, pauses > 2.5 s: {[(round(float(a) - float(b), 1), round(float(b), 1)) for a, b in sil]}")
pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,profile,sample_rate,channels,r_frame_rate,width,height", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout
print("streams:", pr.replace("\n", " | "))
