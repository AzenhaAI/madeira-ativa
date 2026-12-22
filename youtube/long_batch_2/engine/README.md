# Long-video engine (1920x1080, 30 fps)

Python: `$LV/venv/bin/python` (has kokoro-onnx, soundfile, faster-whisper, numpy, Pillow). `LV=/tmp/claude-0/s/612844090896/scratchpad/lv`.
Finished example to copy the structure and quality bar from: `$LV/videos/pt_or_br/{make.py,scenes.js,scenes.css}`. Read all three first, then `engine/lv.py` and `engine/core.js`.

A video = folder `$LV/videos/<id>/` with
- `make.py`: imports `from lv import *` and `from icons import icons`, builds `V = Video(name, HERE, voice=, speed=, theme={...})`, adds `V.scene(template, data, [say(...), pause(sec,"cue")...], chapter="...", lead, tail, min, fx=[(sound, cue, offset)])`, ends with `V.build()`.
- `scenes.js`: `TPL.<template> = (root, sc) => { build DOM/SVG once; return t => { set state for time t } }`. t = seconds from the scene start. `sc.data`, `sc.cues[name]=[start,end]`, `sc.lines[i]=[start,end]`, `sc.dur`. Optional `window.BG = el => (globalTime, TL) => {}` for the background behind all scenes. `TL.theme` carries shared data.
- `scenes.css` (optional).

Rules of the player
- Everything must be a pure function of t (no Date, no Math.random, no CSS animation/transition, no timers): frames are captured out of order by several processes.
- Change the DOM only through `S(el,{opacity,x,y,scale,rot,...css})`, `A(el,{svg attrs})`, `T(el,text)`, `C(el,class,on)`, `rise(el,t,at)`. They mark the frame dirty; a frame where nothing changed is reused, which is what makes rendering fast. If you animate all the time, rendering is about 4x slower, so let things settle.
- helpers: `P(t,at,dur,ease)` 0..1 progress, `E.out|io|lin|back`, `lerp`, `clamp`, `h(tag,cls,html,parent)`, `svg(tag,attrs,parent)`, `fmt(n)`.
- Icons: `icons(["bus","flag:pt","noto:parrot"])` gives inline SVG strings. No prefix = Fluent Emoji (MIT), `noto:` = Noto Emoji (Apache 2.0), `flag:<iso2>` = circle-flags (MIT). Names: keys of `$LV/icons/iconify-json-*/package/icons.json`.
- Fonts: Inter (body) and `Inter Display` (class `d`, headings). Nothing under 26 px; body text 34 px or more.
- Sounds: `ticks` over a pause cue, `ding`, `rise`, `whoosh`, `pop`. No music, no other audio.
- Keep text out of the bottom-right corner (x > 1600 and y > 860): YouTube draws the channel watermark there.
- `say("...", cue="x")` gives the time window `sc.cues.x`: tie every visual to the words that talk about it.
- Kokoro reads Portuguese and place names badly. Use `spoken="..."` with a respelling (the caption keeps the right spelling), and check it with `asr.py`.

Commands (always run from `$LV`; each finishes in seconds except render)
- `timeout 110 venv/bin/python videos/<id>/make.py audio`  -> speech, mix, SRT, chapters
- `venv/bin/python videos/<id>/make.py shots all` or `shots s3,s5@.4` -> JPEG frames + contact sheets in `out/<name>/shots/` (scene index @ fraction of the scene). LOOK at them with the Read tool.
- `(timeout 1500 venv/bin/python videos/<id>/make.py render > out/<id>.log 2>&1 &)` -> `out/<name>/<name>_1920x1080.mp4`. Always in the background, `WORKERS=2` while something else renders.
- `from asr import asr` : `asr(path, lang)` = faster-whisper small, for checking speech.
