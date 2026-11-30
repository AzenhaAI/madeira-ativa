# Levada da Serra do Faial — Shorts from the owner's footage (9:16, 4 languages)

Three vertical videos for Madeira Ativa, each in EN / PT / DE / RU with burned-in subtitles. None has been published.

| File | Length | What it is |
|---|---|---|
| `levada_serra_tour_{en,pt,de,ru}_1080x1920.mp4` | 0:58 | Walk along the levada, its history, the closure about 3 km in |
| `levada_serra_history_{en,pt,de,ru}_1080x1920.mp4` | 0:39 | How levadas were built, filmed on this levada |
| `levada_serra_quiz_{en,pt,de,ru}_1080x1920.mp4` | 0:23 | "Guess the levada": 4 text clues, then the sign as the answer. No voice. |
| `levada_serra_quiz_en_music_1080x1920.mp4` | 0:23 | Quiz, English only, no natural sound, music "Calm Game Music" by Airwolf89 (CC0, freesound.org/s/346454) |
| `ativa_levada_serra_slow_walk_1920x1080.mp4` + `thumb_slow_walk_1280x720.jpg` | 4:28 | Slow-TV walk for YouTube (16:9): 18 calm pieces of all the people-free clips in walk order, stabilised, 0.6× slow motion with frame interpolation, vertical frame on a blurred fill. No voice, music only. Two small captions (place and date, then the closure); last 20 s: Madeira Ativa info card with store badges |
| `*.srt` | | Subtitles for the tour and history videos, for upload to Studio or TikTok |
| `cover_*.jpg` | | Covers for Reels and TikTok |

**Format:** 1080×1920, 30 fps, H.264 High at most 8 Mbit/s, AAC 48 kHz stereo, about −14 LUFS. Subtitles sit above the bottom 470 px, clear of the Shorts and Reels interface.

## Footage
- **All footage:** the owner's own, filmed 29 Nov 2026 between 13:32 and 15:01. GPS altitude 826–881 m.
- **AI label: no.** There are no generated or animated images; the voice is TTS. Tick the label only if the channel discloses AI voices.
- **People:** removed, as requested. Four album files had people or possibly people in them; they are excluded and not used anywhere: `IMG_3612.MOV`, `IMG_3591.MOV`, `IMG_3605.HEIC` and `IMG_3610.HEIC`. All the other clips were checked with a person detector (YOLOv8 at 2 frames per second) and then by eye on dense contact sheets. No people were found.
- **Muted clips:** two clips have voices on the soundtrack, so their audio is muted: `walk1` (from `IMG_3588`) and `walk2` (from `IMG_3594`). The other clips used keep low natural sound under the voice. Whisper confirmed there is no speech in them.
- **Not used:** blurry clips (`gate`, `wall`, `curve2`).

## Facts and sources
- **Route:** the levada once brought water from the Levada do Furado at Ribeiro Frio to the Caminho do Meio above Funchal. When the Levada dos Tornos and the Fajã da Nogueira hydro plant were built, the water was diverted. Source: [aroundmadeira.org](https://www.aroundmadeira.org/p/levada-da-serra-do-faial.html).
- **Status:** not a numbered PR trail, and it has no official IFCN status. Sources: [madeiralevadas.com](https://madeiralevadas.com/walks/levada-da-serra-do-faial/) and [levadas.live](https://levadas.live/trails/L-SERRAFAIAL/).
- **Closure:** about 3 km in on 29 Nov 2026, the bridge was taped off and had a warning sign. This is the owner's own observation and is in the footage. **Before posting, check whether the path has reopened.** If it has, the tour and the quiz need rebuilding, and the closure line is easy to remove.
- **Sign:** "Levada da Serra / Casinha da Água / Santo da Serra" (photo `IMG_3613`).
- **General history** (the 1460s, more than 3,000 km, rocheiros in baskets, the levadeiro): the Madeira Ativa history page, already used in the levadas documentary.
- **Not found:** a construction date for this levada. The videos do not give one.

## Voices
- **English:** Kokoro bf_emma (Apache 2.0), the same voice as the other Ativa videos.
- **PT, DE, RU:** Piper CC0 voices: tugão, thorsten-high and dmitri.
- **Speech text:** numbers and names are written out for speech in `src/script.json` → `say`. The subtitles keep the normal spelling.
- **QA:** every track was transcribed back with whisper.
  - Portuguese place names are close to right but not perfect, for example "Serra do Faial".
  - Piper PT and RU are still the weakest voices.

## Description credits
"Filmed on the Levada da Serra do Faial, 29 Nov 2026. Voice: Kokoro TTS (Apache 2.0) / Piper TTS (CC0). Route history: aroundmadeira.org. Not an official PR trail — check conditions before you go."

## Rebuild
`src/lev_build.py [tour|history|quiz]` rebuilds the videos from `src/clips.json`, `src/script.json` and the stabilised clips. The clips are not in the repository because they are large; the originals are in the iCloud album.

## Slow walk and the music quiz
- **Music** (both CC0, from freesound.org via Openverse):
  - "Calm Game Music 1" by Airwolf89 (freesound 346454);
  - "COTTAGECORE" by lindseysewell (freesound 512929).
  CC0 needs no credit, but naming the authors is good form: "Music: Airwolf89, lindseysewell (CC0, freesound.org)".
- **Natural sound:** none, at the owner's request. Breathing and voices were on the phone soundtrack.
- **Info card text:** from the Madeira Ativa site description: 44 official trails with today's status, IPMA warnings, buses, events, ships in Funchal and webcams, a free app.
- **AI label:** no.
- **Rebuild:**
  1. `src/slow_pick.py` scores sharpness and shake and writes `slow_plan.json`;
  2. `src/slowtv.py` renders the video;
  3. the repository copy is re-encoded in 2 passes at about 2.7 Mbit/s to stay under GitHub's 100 MB limit.

## Slow walk with facts
`ativa_levada_serra_slow_walk_facts_1920x1080.mp4` (4:28) is the same walk with information in the blurred side columns. The vertical picture itself stays clean.

- **Left column, fact cards with icons:**
  - what a levada is;
  - how levadas were built;
  - what they were for;
  - the levadeiro's path;
  - at the closed bridge (1:51): a "CLOSED" pill, why trails close, and "check the status on the day";
  - the story of this levada;
  - "not an official PR trail".
- **Right column:**
  - a thin progress line with the "closed bridge" mark;
  - the GPS altitude stored in the clip, shown only on the clips that have one (826–881 m);
  - a QR code to azenha.ai/ativa during the "check the status" card.
- **Brand:** a small Madeira Ativa mark at the bottom left. The bottom-right corner is empty for the channel watermark.
- **End card:** the app features plus the same QR code.
- **Languages:** the on-screen cards are English. `.en/.pt/.de/.ru.srt` carry the card texts, so one upload serves four languages: upload them in Studio → Subtitles.
- **Chapters:** `*_chapters.txt`, for the description.
- **Facts:** the same sources as above. The closure wording, "closures follow storms and landslides and change without much warning", is the app's own text.
- **No map:** the GPS under the trees is too noisy for an honest route line, so the video shows none.
- **Icons:** Lucide (ISC licence).
- **Rebuild:** `src/facts/gen_cards.py` → `src/facts/facts.py` (needs the rendered segments from `src/slowtv.py`) → `src/facts/srt_only.py`.

## Vertical facts walk (TikTok, Reels, Shorts)
`levada_serra_facts_walk_{en,pt,de,ru}_1080x1920.mp4` (0:59) and `cover_facts_walk_*.jpg`.

- **Picture:** full-frame footage at native 1080×1920, 0.6× slow motion, 7 scenes of about 8 s.
- **Cards:** one fact card per scene in the top third, clear of the app buttons and the caption area:
  1. what a levada is;
  2. built by hand;
  3. what for;
  4. the levadeiro's path;
  5. CLOSED at the bridge;
  6. why trails close, over the fallen trees;
  7. check today's status.
- **End card:** Madeira Ativa with store badges.
- **Sound:** music only, "Calm Game Music 1" (CC0).
- **Text:** burned in, in each language. No QR code, because viewers are already on a phone: the card gives azenha.ai/ativa.
- **AI label:** no.
- **Rebuild:** `src/facts/vfacts.py seg <0-6>`, then `src/facts/vfacts.py build <lang>`.
