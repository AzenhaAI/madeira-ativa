# App videos: BullDozer, AlfaCat, PapaGaio (16:9, 4 languages)

None of these has been published. They are built from the reviewed concepts in `../app_video_concepts/`.

| App | Title | Length | EN voice |
|---|---|---|---|
| `bulldozer/` | Can You Beat a Chimp? Guess the Country From 5 Numbers | 4:50 | Kokoro am_michael |
| `alfacat/` | I Asked a Cat If I Should Buy Nvidia. It Refused… | 5:19 | Kokoro bm_george |
| `papagaio/` | I Tried to Survive a Day in Madeira With Only a Parrot | 4:31 | Kokoro af_heart |

## What is in each folder
- `<name>_{en,pt,de,ru}.mp4`: the video with that language's audio and burned-in subtitles.
- `<name>_multitrack.mp4`: one file holding all 4 audio tracks (English is the default) and soft subtitles, for players and the website.
- `<name>.{en,pt,de,ru}.srt`: subtitles to upload in YouTube Studio → Subtitles.
- `<name>.{pt,de,ru}.m4a`: dubbed audio to upload in YouTube Studio → Languages → Add dub. YouTube ignores extra audio tracks inside an MP4.
- `thumb_<app>_1280x720.jpg`: the thumbnail.

**Format:** 1920×1080, 30 fps, H.264 High, AAC 48 kHz stereo, about −14 LUFS.

**AI label: not needed.** The visuals are real screen recordings of azenha.ai and programmatic graphics. The voices are synthetic (TTS). Tick "Altered or synthetic content" only if the channel discloses AI voices.

**Music:** none. Add a track in YouTube Studio.

## Data date
All numbers are read from the apps' screens on 28–29 Nov 2026.
- **AlfaCat:** closes as of 27 Nov 2026. The video is not investment advice: the disclaimer is spoken twice and shown on screen throughout.
- **BullDozer:** the quiz is random. This recording landed on Samoa, Kosovo and Seychelles, and the final score was 10/50 against the chimp's 12.
- **Before posting:** re-record if the data has gone stale.

## Voices and licences
- **English:** Kokoro-82M (Apache 2.0).
- **Dubs:** Piper. PT-PT uses tugão, DE thorsten-high, RU dmitri; all three voices are CC0.
- **Subtitles vs speech:** the subtitles keep the written text. The dub audio was made from a separate spoken version (`src/i18n/*_say.json`) with numbers, dates and acronyms written out. Spoken URLs became "link in the description".

## QA
Two independent rounds of audio QA ran: whisper transcription of every track, measures of pace, pauses and pitch, subtitle timing, and checks on the multitrack flags. Reports are in the session scratchpad.
- **Fixed:**
  - countdowns;
  - answers that showed on screen before the countdown ended;
  - narration over the app's own audio (PapaGaio);
  - subtitle length and overlaps;
  - dub numbers and acronyms;
  - multitrack flags.
- **Known limits:**
  - The English voices are clear but flat in intonation; a paid TTS (ElevenLabs or OpenAI) would fix this.
  - The PT and RU Piper voices are the weakest.
  - On-screen chips and the AlfaCat badge stay in English in the dubbed versions.

## Rebuild
1. `src/rec_app.js <script.json> <recdir>` records the screen.
2. Fill the placeholders, which produces `src/*_final.json`.
3. `src/app_build.py <final.json> <recdir> <name> --voice <v> --nosubs` builds the master.
4. `src/dub.py <app> <name>` makes the dub tracks.
5. `src/finish.py <app> <name>` burns the subtitles and builds the multitrack file.
