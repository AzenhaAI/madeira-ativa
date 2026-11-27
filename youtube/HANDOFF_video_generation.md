# Задание для сессии «SMM Video Generation»: длинное видео про культурную карту

Produce the first long horizontal YouTube video, "The Cultural Map of the World, Explained" (BullDozer), ~8–9 min, 1920×1080, English voiceover with the same voice pipeline you used for the 7 app overviews. Do not publish anything; the user uploads it.

## Sources
- Script, storyboard, title, description and chapters: this repo (AzenhaAI/madeira-ativa), branch `youtube-channel-kit`, file `youtube/PLAN.md`, section "3. Видео 2 — BullDozer".
- Ready graphics in `youtube/`: `30_bulldozer_cultural_map.png` (63-country scatter), `31_bulldozer_extremes.png` (extremes), `40_thumb_bulldozer_cultural_map.jpg` (thumbnail). `gen.py` regenerates them.
- Data: repo AzenhaAI/bulldozer (public), `src/data/surveys/wvs-secular.json` and `wvs-emancipative.json` (WVS wave 7, 2017–2022, Welzel indices 0–1, 63 countries).
- Pages to screen-record: https://azenha.ai/bulldozer/stories/cultural-map and https://azenha.ai/bulldozer/explore/?bx=wvs-secular&by=wvs-emancipative#bivariate

## Facts to use (from the data; add no others)
- Most secular: Czech Republic 0.574, South Korea 0.564, Mongolia 0.544
- Most traditional: Egypt 0.174, Jordan 0.175, Ethiopia 0.181
- Most self-expression: Germany 0.676, Netherlands 0.660, UK 0.650
- Most survival: Egypt 0.237, Pakistan 0.254, Libya 0.256
- Pairs (self-expression / secular): USA 0.560/0.381 vs Japan 0.556/0.439; Russia 0.398/0.446 vs China 0.392/0.401; Brazil 0.466/0.349
- Portugal is NOT in wave 7. Say so in the "limits" chapter.

## Structure (chapters must match the published description)
0:00 63 countries, two questions · 0:30 What the World Values Survey is · 1:30 How to read the two axes · 3:00 The four extremes · 5:00 USA vs Japan, Russia vs China · 6:30 Find your own country (screen recording of the explore page) · 7:30 What this map can't tell you · 8:30 Next: Hofstede's cultural dimensions, then 20 s of end-screen space with no text.
If the final timing differs, report the real timestamps so the description can be updated.

## Rules
- Keep the bottom-right corner free of text (the channel watermark sits there).
- No AI-generated realistic people in this video: screen, charts and voice only.
- Music only from the YouTube Audio Library or royalty-free with a licence.
- Deliver: MP4 (H.264 + AAC), an English .srt, the final chapter timestamps. Save them durably (push to a branch); the scratchpad gets wiped. Tell the user where they are.
