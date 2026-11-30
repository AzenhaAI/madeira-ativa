# Levada da Serra do Faial — Shorts from the owner's footage (9:16, 4 languages)

Three vertical videos for Madeira Ativa, each in EN / PT / DE / RU with burned-in subtitles. None has been published.

| File | Length | What it is |
|---|---|---|
| `levada_serra_tour_{en,pt,de,ru}_1080x1920.mp4` | 0:58 | Walk along the levada, its history, the closure about 3 km in |
| `levada_serra_history_{en,pt,de,ru}_1080x1920.mp4` | 0:39 | How levadas were built, filmed on this levada |
| `levada_serra_quiz_{en,pt,de,ru}_1080x1920.mp4` | 0:23 | "Guess the levada": 4 text clues, then the sign as the answer. No voice. |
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
