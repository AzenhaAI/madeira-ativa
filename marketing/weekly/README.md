# «Trails this week» — weekly short from live trail status

`trails_week.py` reads Madeira Ativa's live status (`https://azenha.ai/ativa/trails_status.json`), saves a snapshot in `snapshots/`, compares it with the previous one and renders a 15-second 9:16 short in EN/PT/DE/RU (`out/trails_week_<date>_<lang>_1080x1920.mp4`). The cards are:
1. open / partly open / closed counts;
2. what changed since last week (the first edition lists the closed trails);
3. «check on the day you walk».

- **When:** every Monday morning. Post the same day to WhatsApp, Telegram and Instagram Stories, and as a Short if the calendar has room.
- **AI label:** no. **Music:** CC0 (Airwolf89).
- **First edition, 1.12.2026:** 24 open, 1 partly open, 19 closed of 44. The IFCN source was updated 28.11. PR 9 and PR 10 are among the closed.
- **Needs:** python3, Pillow, ffmpeg, node with Playwright (Chromium) and the Inter fonts.
- **Run:** `python3 trails_week.py`. Use `--no-video` for the summary only.
