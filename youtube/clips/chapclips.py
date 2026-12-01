#!/usr/bin/env python3
"""Cut the long 16:9 videos into chapter clips (20-90 s) for LinkedIn, X, Telegram, Threads, Bluesky, Facebook. Source: versions with burned subtitles."""
import json, os, re, subprocess
Y = "/home/user/wt-cultural/youtube"; OUT = os.path.dirname(os.path.abspath(__file__)) + "/out"
SRC = [("bulldozer", f"{Y}/app_videos/bulldozer/bulldozer_chimp_quiz_1920x1080_{{lg}}.mp4", f"{Y}/app_videos/bulldozer/bulldozer_chimp_quiz_1920x1080_chapters.txt", ["en", "ru"]),
       ("alfacat", f"{Y}/app_videos/alfacat/alfacat_nvidia_case_file_1920x1080_{{lg}}.mp4", f"{Y}/app_videos/alfacat/alfacat_nvidia_case_file_1920x1080_chapters.txt", ["en", "ru"]),
       ("papagaio", f"{Y}/app_videos/papagaio/papagaio_day_in_madeira_1920x1080_{{lg}}.mp4", f"{Y}/app_videos/papagaio/papagaio_day_in_madeira_1920x1080_chapters.txt", ["en", "ru", "pt"]),
       ("levadas_doc", f"{Y}/video_madeira_docs/ativa_how_levadas_were_built_1920x1080_en_subs.mp4", f"{Y}/video_madeira_docs/ativa_how_levadas_were_built_1920x1080_chapters.txt", ["en"]),
       ("sport_doc", f"{Y}/video_madeira_docs/ativa_sport_and_outdoors_1920x1080_en_subs.mp4", f"{Y}/video_madeira_docs/ativa_sport_and_outdoors_1920x1080_chapters.txt", ["en"]),
       ("mills_doc", f"{Y}/video_madeira_docs/azenha_water_mills_of_madeira_1920x1080_en_subs.mp4", f"{Y}/video_madeira_docs/azenha_water_mills_of_madeira_1920x1080_chapters.txt", ["en"]),
       ("cultural_map", f"{Y}/video_cultural_map/bulldozer_cultural_map_1920x1080.mp4", f"{Y}/video_cultural_map/chapters.txt", ["en"])]
SKIP = re.compile(r"azenha or moinho|end.?screen|^next:", re.I); MINLEN = 22; index = []
for name, pat, chf, langs in SRC:
    ch = [(int(m.group(1)) * 60 + int(m.group(2)), m.group(3).strip()) for m in (re.match(r"(\d+):(\d\d)\s+(.+)", l) for l in open(chf)) if m]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", pat.format(lg=langs[0])], capture_output=True, text=True).stdout)
    ends = [t for t, _ in ch[1:]] + [dur]; groups = []; cur = None
    for (t, title), e in zip(ch, ends):
        if SKIP.search(title): cur = None; continue
        if cur is None: cur = [t, e, [title]]; groups.append(cur)
        else: cur[1] = e; cur[2].append(title)
        if cur[1] - cur[0] >= MINLEN: cur = None
    groups = [g for g in groups if g[1] - g[0] >= 12]
    for lg in langs:
        d = f"{OUT}/{name}"; os.makedirs(d, exist_ok=True)
        for i, (a, b, titles) in enumerate(groups, 1):
            slug = re.sub(r"[^a-z0-9]+", "_", titles[0].lower()).strip("_")[:40]; o = f"{d}/{name}_{i:02d}_{slug}_{lg}.mp4"
            if not os.path.exists(o):
                L = b - a
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{a:.2f}", "-t", f"{L:.2f}", "-i", pat.format(lg=lg), "-vf", f"fade=t=in:d=0.3,fade=t=out:st={L - 0.4:.2f}:d=0.4",
                                "-af", f"afade=t=in:d=0.2,afade=t=out:st={L - 0.5:.2f}:d=0.5", "-c:v", "libx264", "-crf", "23", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", o], check=True)
            if lg == langs[0]: index.append({"video": name, "n": i, "file": os.path.basename(o).replace(f"_{lg}.mp4", "_{lang}.mp4"), "start": a, "len": round(b - a), "chapters": titles, "langs": langs})
    print(name, len(groups), "clips x", len(langs), flush=True)
json.dump(index, open(f"{OUT}/index.json", "w"), indent=1); print("CLIPSDONE", len(index))
